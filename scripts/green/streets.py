import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Instanced street-life assets. This adapter owns only the green additive layer."""
from core import *
from surgery import position
from collections import defaultdict,Counter
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation
from film_add import shader_groups
def transform(h,scale=(1.,1.,1.)):
    z=np.array([[0,1,0],[1,0,0],[0,0,1.]])
    return [*pk.xyz(h.p),*Rotation.from_matrix(z@rotate(h.a,'z')@z).as_quat().round(7).tolist(),float(scale[1]),float(scale[0]),float(scale[2])]
def walk(b):
    return dict(nav=True,p=b['p'],f=b['f'],id=np.full(len(b['f']),pk.groups['Walk'],dtype='u1'))
class Collection:
    def __init__(self,name,sources):
        self.name=name;self.notes=[];self.sources=sources
        self.shapes={};self.groups=defaultdict(lambda:defaultdict(list));self.origins={}
        self.meshes={};self.titles={}
    def add(self,name,m,tier='Street',material=None):
        assert name not in self.shapes
        q=m.block() if isinstance(m,Module)else m
        if tier=='Walk' and not q.get('nav'):q=walk(q)
        if material:q['id'][:]=pk.groups[material]
        hull=q['p'][ConvexHull(q['p'][:,:2]).vertices]
        ids=[]
        for b in shader_groups(q) if tier not in ('Foliage','Walk')else [q]:
            uid=pk.binary(b,self.name,not b['nav'],tier in ('Street','Blocks'))
            assert uid
            ids.append(uid);self.meshes[uid]=pk.all_meshes[uid];self.titles[uid]=name
        assert not pk.dropped,pk.dropped
        self.shapes[name]=tier,ids,hull
    def fits(self,name,t):
        outline=position(t,self.shapes[name][2])[:,:2]
        return bool(sh.covers(domain(),sh.Polygon(outline)))
    def place(self,name,t):
        tier,ids,hull=self.shapes[name]
        assert self.fits(name,t),(name,t[:3])
        k=tuple(np.floor(np.array([t[1],t[0]])*.01/pk.sector_size(tier)).astype(int).tolist())
        g=self.groups[tier,k]
        for uid in ids:g[uid].append(t)
    def fit_all(self,names,t):
        if not all(self.fits(name,t)for name in names):return False
        for name in names:self.place(name,t)
        return True
    def write(self):
        actors=[];ledger=[];summary=Counter()
        used=set()
        for (tier,k),items in sorted(self.groups.items()):
            label=('Fin_'+self.name+'_'+tier+'_%+04d_%+04d'%tuple(k)).replace('-','n').replace('+','p')
            obj=dict(label=label,tier=tier,cell=list(k),at=pk.xyz(pk.core(tier,*k)),builder=False,components=[])
            for g,placements in sorted(items.items()):
                obj['components'].append(dict(mesh=g,proxy='',items=placements,kind=0))
                used.add(g);summary[tier]+=self.meshes[g]['triangles']*len(placements)
                ledger.append([label,g,'','Green / '+self.name,self.titles[g],'green/'+self.name+'.json',0,len(placements)])
            actors.append(obj)
        assert used and actors
        collision=sum(len(c['items']) for a in actors if a['tier']=='Walk' for c in a['components'])
        rec=dict(name=self.name,source=self.sources,actors=actors,meshes=[self.meshes[g]for g in sorted(used)],triangles=dict(summary),crosswalk=ledger,tests=[],notes=self.notes,lamps=[])
        pk.write(LAYER/(self.name+'.json'),rec)
        pk.log(self.name,len(actors),'cells',len(used),'models',collision,'collision instances',dict(summary))
