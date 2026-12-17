"""Copy-on-write edits to uniquely placed shop details.
Use the frozen scene only as input. Verify that all edited triangles are
inside the scope and that each substitution affects only one placement.
"""
import sys,struct,hashlib,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from film_zone import *
from scipy.spatial.transform import Rotation
import pack as pk
from functools import lru_cache
@lru_cache(None)
def shelf():
    return {m['id']:m for m in read(BASE/'geometry.json')['meshes']}
@lru_cache(None)
def props():
    return read(BASE/'map.json')['actors']
def mesh(number):
    m=shelf()[number]
    with (pk.dm/(number+'.bin')).open('rb')as f:
        tag,n,k,ch=struct.unpack('<4sIII',f.read(16))
        assert tag==b'TMS4' and (n,k,ch)==(m['verts'],m['triangles'],2)
        get=lambda dtype,d:np.fromfile(f,dtype,int(np.prod(d))).reshape(d)
        p=get('<f4',(n,3))[:,[1,0,2]].astype('d')*.01
        i=get('<i4',(k,3));norm=get('<i2',(k,3,3))[:,:,[1,0,2]]
        uv=get('<f4',(k,3,2));tint=get('<f4',(k,3,2))
        assert len(f.read())==0
    assert np.array_equal(tint[:,:,0],np.repeat(tint[:,0:1,0],3,axis=1))
    mat=tint[:,0,0].copy()
    ids=np.concatenate([np.full(r,pk.groups[s],dtype='u1') for s,r in m['materials']])
    return dict(p=p,f=i,n=norm,uv=uv,m=mat,tint=tint,nav=False,id=ids)
def locate(number):
    uses=[(a['label'],c) for a in props() for c in a['components']if c['mesh']==number]
    assert len(uses)==1 and len(uses[0][1]['items'])==1,(number,len(uses))
    label,c=uses[0];t=c['items'][0]
    conv=lambda p:Rotation.from_quat(t[3:7]).apply(p[:,[1,0,2]]*t[7:])[:,[1,0,2]]+np.asarray(t[:3])[[1,0,2]]*.01
    return label,conv
def variant(number,new,drop,reason):
    src=shelf()[number]
    tag,world=locate(number)
    f=new['f']
    changed=(mesh(number)['m']!=new['m'])|drop
    xy=world(new['p'][np.unique(f[changed])])[:,:2]
    assert len(xy) and permitted(xy).all()
    # Preserve UVs, normals, baked AO and interior selectors including positive tint values.
    # Keep the same vertex pool and section order for byte-by-byte validation.
    t=new['tint'].copy();t[:,:,0]=new['m'][:,None]
    n=int((~drop).sum());count=len(new['p'])
    srcbytes=(pk.dm/(number+'.bin')).read_bytes()
    blob=struct.pack('<4sIII',b'TMS4',count,n,2)+srcbytes[16:16+count*12]
    for part in [f,new['n'][:,:,[1,0,2]],new['uv'],t]:
        blob+=part[~drop].tobytes()
    sections=[[s,int((new['id'][~drop]==pk.groups[s]).sum())]for s,_ in src['materials']]
    assert all(n1 for _,n1 in sections) and sum(k for _,k in sections)==n
    args=[sections,src['nanite'],src['distance'],False,False,'v4']
    digest=hashlib.sha256(blob+json.dumps(args,separators=(',',':')).encode()).hexdigest()
    fresh=number[:2]+digest[:22]
    assert fresh!=number and len(blob)==16+count*12+n*78
    path=pk.dm/(fresh+'.bin')
    if path.is_file():assert path.read_bytes()==blob
    else:path.write_bytes(blob)
    pk.all_meshes[fresh]=dict(src,id=fresh,dir=fresh[2:4],hash=digest,triangles=n,materials=sections)
    return dict(actor=tag,original=number,new=fresh,mesh=pk.all_meshes[fresh],removed=int(drop.sum()),
                retinted=int((changed&~drop).sum()),reason=reason)
def attach(file,changes):
    doc=read(file);doc['substitutions']=[]
    for j in changes:
        doc['meshes'].append(j['mesh'])
        doc['substitutions'].append({k:v for k,v in j.items()if k!='mesh'})
    pk.write(file,doc)
def apply(parts,tmp,docs,db,data,report):
    changes=[c for part in parts for c in part.get('substitutions',())]
    if not changes:return []
    switches={c['original']:c for c in changes}
    assert len(switches)==len(changes)
    def patch(all_actors):
        updated=[]
        for a in all_actors:
            for c in a['components']:
                for kind in ('mesh','proxy'):
                    x=switches.get(c.get(kind))
                    if x is None:continue
                    assert a['label']==x['actor'] and len(c['items'])==1
                    assert db[x['new']]['proxy']==(kind=='proxy')
                    updated.append(c[kind]);c[kind]=x['new']
        return updated
    assert sorted(patch(data['actors']))==sorted(switches)
    pk.write(tmp/'map.json',data)
    altered=[];newpages=read(tmp/'pages.json')
    for f in newpages['pages']:
        if f not in docs:continue
        raw=(tmp/f).read_bytes()
        if not any(k.encode()in raw for k in switches):continue
        page=read(tmp/f);keys=patch(page['actors'])
        if not keys:continue
        altered.extend(keys)
        # Only the fixed-length hash identifiers change. Reverse and verify byte-for-byte.
        orig=raw
        for k in keys:
            assert raw.count(k.encode())==1
            raw=raw.replace(k.encode(),switches[k]['new'].encode())
        assert json.loads(raw.decode('utf-8-sig'))==page
        (tmp/f).write_bytes(raw)
        docs.pop(f)
    assert sorted(altered)==sorted(switches)
    file=tmp/'crosswalk.csv';raw=file.read_bytes()
    for k,x in switches.items():
        assert raw.count(k.encode())>=1
        raw=raw.replace(k.encode(),x['new'].encode())
        a=next(a for a in data['actors'] if a['label']==x['actor'])
        if not db[k]['proxy']:report['tiers'][a['tier']]['triangles']-=x['removed']
    file.write_bytes(raw)
    return changes
