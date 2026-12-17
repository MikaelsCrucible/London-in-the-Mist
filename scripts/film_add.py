"""Independent additive detail packages above the frozen City_21 geometry.
No static or moving object from the base map is re-exported. All horizontal
coordinates stay in OS survey metres until pack.xyz applies the UE convention.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

import os,collections,hashlib
from film_zone import *
from craft import Module,basis,rotate
import pack as pk
from math import sin,cos
def shader_groups(b):
    kinds=pk.family[b['id']]
    for j in np.unique(kinds):
        yield pk.choose(b,np.flatnonzero(kinds==j),np.zeros(3))
def shift(b,org,turn):
    if abs(turn)<1e-9:return dict(b,p=b['p'].astype('d')+org)
    rot=rotate(turn,'z')
    v=dict(b,p=b['p'].astype('d')@rot.T+org)
    if not b['nav']:v['n']=np.rint(b['n'].astype('d')@rot.T).astype('<i2')
    return v
class Package:
    def __init__(self,label,credit):
        self.name=label;self.credit=credit
        self.parts=collections.defaultdict(list)
        self.sources=collections.defaultdict(set)
        self.tests=[];self.notes=[];self.lamps=[]
        self.prototypes={};self.instances=[]
    def block(self,m,org,turn,owner,tier='Street',shadow=True):
        if isinstance(m,Module) and not m.p:return
        raw=m.block()if isinstance(m,Module)else m
        b=shift(raw,np.asarray(org),turn)
        p=b['p'];f=b['f']
        # The mask applies to the actual position of every point, not the cell
        # centre. None of these small fittings can leak into a different street.
        allowed=permitted(p[:,:2])
        if not allowed.all():
            raise ValueError((self.name,owner,'out of scope',len(p)-allowed.sum(),p[~allowed][0].round(2)))
        size=pk.sector_size(tier)
        where=np.floor(p[f,:2].mean(1)/size).astype('i')
        for k,face in pk.grid(where):
            key=(tier,k,bool(shadow))
            # Work at the cell origin before the first cast to float32. At
            # 2 km a sub-millimetre type serif can collapse in world space.
            self.parts[key].append(pk.choose(b,face,pk.core(tier,*k)))
            self.sources[key].add(str(owner))
    def marker(self,comment,xy,z,yaw,pitch=0.,fov=72.):
        self.tests.append([str(comment),*np.asarray(xy)[::-1].tolist(),float(z),float(pitch),float(yaw),float(fov)])
    def save(self):
        actors=[];meshes={};ledger=[];summary=collections.Counter()
        for (tier,k,shadow),group in sorted(self.parts.items()):
            origin=pk.core(tier,*k)
            label=('Fin_'+self.name+'_'+tier+'_%+04d_%+04d_%d'%(*k,shadow)).replace('-','n').replace('+','p')
            names=sorted(self.sources[tier,k,shadow])
            obj=dict(label=label,tier=tier,cell=[int(v)for v in k],at=pk.xyz(origin),builder=False,components=[])
            merged=pk.union(group)
            for b in shader_groups(merged):
                mesh=pk.binary(b,'Tile',not b['nav'],shadow and not b['nav'])
                if not mesh:continue
                meshes[mesh]=pk.all_meshes[mesh]
                obj['components'].append(dict(mesh=mesh,proxy='',items=[pk.identity(origin)],kind=0))
                ledger.append([label,mesh,'','First / '+self.name,' · '.join(names),'first/'+self.name+'.json',0,1])
                summary[tier]+=meshes[mesh]['triangles']
            if obj['components']:actors.append(obj)
        assert len(actors) and not any(pk.dropped.values()),str(pk.dropped)
        rec=dict(name=self.name,source=self.credit,actors=actors,meshes=list(meshes.values()),triangles=dict(summary),
            crosswalk=ledger,tests=self.tests,notes=self.notes,lamps=self.lamps)
        pk.write(LAYER/(self.name+'.json'),rec)
        pk.log(self.name,len(actors),'cells',len(meshes),'models',dict(summary))
