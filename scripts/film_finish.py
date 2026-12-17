"""Per-premises finishes & furniture placement. Clone only the changed TMS streams.
Closed modules can be re-used. No mutations of the commercial kit or BASE pages.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import struct,json,hashlib
from functools import lru_cache
import numpy as np
from film_recut import mesh,shelf
from film_zone import permitted,read,BASE,LAYER
import pack as pk
from joinery import rotate

@lru_cache(None)
def recipes():
    return {a['code']:a['meshes']for a in read(BASE/'architecture.json')['roles']}

def value(name):
    return (pk.palette[name]['id']+.5)/512.

def recolour(b,paints):
    before=b['m'].copy()
    for old,new in paints.items():
        count=(before==value(old))
        if not count.any() or old==new:continue
        assert pk.palette[old]['shader']==pk.palette[new]['shader'],(old,new)
        b['m'][count]=value(new)
    return int((before!=b['m']).sum())

def transcribe(name,b,shift=None,drop=None):
    src=shelf()[name]
    assert not src['collision'] and not src['leaves'] and not src['proxy'] and src['uvsets']==2
    n=src['triangles'];v=src['verts']
    t=b['tint'].copy();t[:,:,0]=b['m'][:,None]
    if drop is None:drop=np.zeros(n,bool)
    assert drop.dtype==bool and drop.shape==(n,)
    count=int((~drop).sum());assert count
    g=(pk.dm/(name+'.bin')).read_bytes()
    pp=g[16:16+v*12]
    if shift is not None and any(shift):
        pos=np.frombuffer(pp,'<f4').reshape(-1,3).copy()
        pos+=np.asarray(shift)[[1,0,2]]*100.
        pp=pos.tobytes()
    blob=struct.pack('<4sIII',b'TMS4',v,count,2)+pp
    for data in (b['f'],b['n'][:,:,[1,0,2]],b['uv'],t):
        blob+=data[~drop].tobytes()
    assert len(blob)==16+12*v+78*count
    sections=[[s,int((b['id'][~drop]==pk.groups[s]).sum())]for s,_ in src['materials']]
    assert all(n1 for _,n1 in sections) and sum(k for _,k in sections)==count
    args=[sections,src['nanite'],src['distance'],False,False,'v4']
    digest=hashlib.sha256(blob+json.dumps(args,separators=(',',':')).encode()).hexdigest()
    number=name[:2]+digest[:22]
    assert number!=name
    path=pk.dm/(number+'.bin')
    if path.is_file():assert path.read_bytes()==blob
    else:path.write_bytes(blob)
    return dict(src,id=number,dir=number[2:4],hash=digest,triangles=count,materials=sections)

class Finish:
    def __init__(self):
        self.changes=[];self.variants={};self.omitted=[]
    def edit(self,h,a,k,source,paints=None,shift=(0.,0.,0.),excise=None):
        org=h.p[:2]+rotate(h.a,'z')[:2,:2]@np.array([a[1]-h.left,-a[3]])
        loc=[round(float(xx)*100,3)for xx in [org[1],org[0],a[2]]]
        for old in recipes()[int(a[7])]:
            b=mesh(old)
            n=recolour(b,paints)if paints else 0
            drop=excise(b)if excise else np.zeros(len(b['f']),bool)
            if not(n or any(shift)or drop.any()):continue
            # Shift is expressed in facade metres, before local component scaling.
            local=np.asarray(shift)/a[4:7]
            for v in (b['p'],b['p']+local):
                world=(v[:,:2]*a[4:6])@rotate(h.a,'z')[:2,:2].T+org
                if not permitted(world).all():
                    self.omitted.append([h.i,k,loc]);break
            else:
                variant=transcribe(old,b,local,drop);new=variant['id']
                self.variants[new]=variant
                self.changes.append(dict(previous=old,replacement=new,location=loc,
                    wall=h.wall,record=h.desc,fromRecipe=k,toRecipe=k,source=source,
                    localShift=list(map(float,shift)),retinted=n,excised=int(drop.sum())))
    def save(self,p):
        p.save()
        f=LAYER/(p.name+'.json');doc=read(f)
        doc['instanceReplacements']=self.changes
        doc['meshes']+=list(self.variants.values())
        doc['notes'].append(dict(retouched=len(self.changes),instancesPreserved=len(self.omitted),skipped=self.omitted))
        pk.write(f,doc)
        print('Replaced',len(self.changes),'pieces;',len(self.variants),'variants;',len(self.omitted),'outside')
