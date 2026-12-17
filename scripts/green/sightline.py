import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Trace the first opaque survey face at a review position. Identify the exact
layer to change and reject unrelated work outside the green footprint. These
are geometry diagnostics only. Real screens are still reviewed in the game."""
from locality import *
from scout import *
from functools import lru_cache

def camera(i):
    k=next(v for v in read(ROOT/'build/green/stroll.json') if v['idx']==i)
    return np.array(k['p'])+[0,0,1.629],k['angle']
class Survey:
    def __init__(self,q):
        self.q=q
        self.surface=np.array([not q.db[e[10]]['collision'] for e in q.raw],bool)
    def beams(self,eye,directions,limit=88,tiers=None):
        eye=np.array(eye)
        v=np.atleast_2d(np.array(directions,'d'))
        v/=np.linalg.norm(v,axis=1)[:,None]
        lo=self.q.bounds[:,:3]-eye-.001
        hi=self.q.bounds[:,3:]-eye+.001
        found=[None]*len(v)
        hits=np.full(len(v),float(limit))
        which={}
        for j,d in enumerate(v):
            inv=1./np.where(abs(d)>1.e-8,d,1.e-9)
            near=np.minimum(lo*inv,hi*inv).max(1)
            far=np.maximum(lo*inv,hi*inv).min(1)
            for k in np.flatnonzero(self.surface & (near<=limit) & (far>0.) & (near<=far)):
                which.setdefault(k,[]).append((j,near[k]))
        for k in sorted(which,key=lambda k:min(t for j,t in which[k])):
            panel=[j for j,t in which[k] if t<hits[j]]
            if not panel:continue
            a,tier,_,_,g,_,_,trans=self.q.raw[k][6:]
            if tiers and tier not in tiers:continue
            data=buf(g)
            pts=position(trans,data['p'])-eye
            pa,pb,pc=pts[data['f']].swapaxes(0,1)
            n=np.cross(pb-pa,pc-pa)
            w=np.einsum('ij,ij->i',pa,n)
            tag=mat(data)
            for j in panel:
                d=v[j]
                den=n@d
                depth=w/np.where(abs(den)>1.e-10,den,1.)
                rule=np.flatnonzero((abs(den)>1.e-10)&(depth>.004)&(depth<hits[j]))
                if not len(rule):continue
                a0=pa[rule];a1=pb[rule];a2=pc[rule];a3=n[rule]
                p=depth[rule,None]*d
                ok=np.ones(len(p),bool)
                for b,c in [(a0,a1),(a1,a2),(a2,a0)]:
                    ok &= np.einsum('ij,ij->i',np.cross(c-b,p-b),a3)>=-1e-12
                if not np.any(ok):continue
                ii=rule[ok][np.argmin(depth[rule[ok]])]
                hits[j]=depth[ii]
                pt=eye+hits[j]*d
                found[j]=dict(i=j,point=pt,normal=n[ii]/np.linalg.norm(n[ii]),distance=hits[j],
                               key=g[2:8],material=tag[ii],tier=tier,label=a,inZone=bool(permitted(pt[:2])))
        return found
    def look(self,i,offsets=(-29.,-14.,0.,14.,29.),angle=3.35,limit=88.,tiers=None):
        p,az=camera(i) if isinstance(i,int) else i
        vv=[[sin(radians(az+o)),cos(radians(az+o)),np.tan(radians(angle))] for o in offsets]
        seen=self.beams(p,vv,limit,tiers)
        for u,v in zip(offsets,seen):
            if not v:print(i,u,'→');continue
            print(i if isinstance(i,int)else '-',u,v['key'],v['tier'],v['material'],v['point'].round(2),'inside' if v['inZone']else 'outside')
        return seen
if __name__=='__main__':
    s=Survey(StreetBook('greenlane'))
    for i in sys.argv[1:]:s.look(int(i))
