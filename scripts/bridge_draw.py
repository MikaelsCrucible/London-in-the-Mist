"""Consistent near-field, silhouette and walking geometry for measured bridges.
All drawings use local distance, left offset and absolute survey height.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from river_profile import *
from paving_tiles import Batch,flatblock,floor_block
from joinery import Module,rotate
from collections import defaultdict,Counter
from math import pi
V=np.asarray
UP=np.array([0.,0.,1.])
def xyz(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),-1).astype('d')
def translate(p,h):return p+np.asarray(h)[...,None]*UP
def facepair(p,q):
    # increasing x=longitudinal from p to q sweeps positive y, positive normal z.
    return np.stack([p[:-1],p[1:],q[1:],q[:-1]],axis=1)[:,[[0,1,2],[0,2,3]]].reshape(-1,3,3)
def extend(p,q,a,b):
    d=np.asarray(q)-p
    return xyz(p[0]+d[0]*a,p[1]+d[1]*a,p[2]+d[2]*a),xyz(p[0]+d[0]*b,p[1]+d[1]*b,p[2]+d[2]*b)
def beam(m,a,b,w,h,mat,bev=0.,shade=0.):
    a=V(a);b=V(b);d=b-a;D=np.linalg.norm(d)
    if D<.00001:return
    rot=rotate(atan2(d[1],d[0]),'z')@rotate(-asin(np.clip(d[2]/D,-1.,1.)),'y')
    m.box(.5*(a+b),(D,w,h),mat,bev,rot=rot,shade=shade)
def fasten(m,p,r,mat,n=10):
    for a,b in zip(p,p[1:]):
        if np.linalg.norm(a-b)>1.e-5:m.tube(a,b,r,mat,n)
def frame(m,p,w,h,mat,bevel=.0,shade=0.):
    for a,b in zip(p,p[1:]):beam(m,a,b,w,h,mat,bevel,shade)
def xpoints(x0,x1,d):
    return np.linspace(x0,x1,ceil(abs(x1-x0)/d)+1)
def axis_at(x,xs,p):return np.column_stack([np.interp(x,xs,p[:,i])for i in range(3)])
class BridgeDraw(Section):
    def __init__(self,b):
        super().__init__(b)
        self.vis=Module()
        self.close=Module()
        self.barrier=Module()
        self.surfaces=defaultdict(list)
        self.hit=[]
        self.notes=Counter()
        self.features=defaultdict(list)
        self.tests=[]
        self.matrix=rotate(b.bearing,'z')
    def at(self,x,y,offset=0.):
        return xyz(x,y,self.profile(x,y)+offset)
    def band(self,left,right,mat='Granite',mode='Vista',block=True,flip=False):
        tri=facepair(right,left)if flip else facepair(left,right)
        if mode:self.surfaces[mode,mat].append(tri)
        if block:self.hit.append(tri)
    def sidewall(self,p,h0,h1):
        self.band(translate(p,h0),translate(p,h1),mode='',block=True)
    def guard(self,a,c,d=.99):
        p=np.stack((a,c))
        self.sidewall(p,-.02,d)
    def lane(self,p,y0,y1,top,mat='Road',tier='Vista',block=True):
        a,b=self.at(p,y0,top),self.at(p,y1,top)
        self.band(a,b,mat,tier,block)
    def slab(self,p,q,topmat='Road',edge='Granite',thick=.923,under=True,side=True):
        self.band(p,q,topmat)
        low=translate(p,-thick);high=translate(q,-thick)
        self.band(p,low,edge,block=side,flip=True)
        self.band(q,high,edge,block=side)
        self.band(high,low,edge,block=under)
        self.band(np.stack([low[0],p[0]]),np.stack([high[0],q[0]]),edge,block=side)
        self.band(np.stack([low[-1],high[-1]]),np.stack([p[-1],q[-1]]),edge,block=side)
    def ledger(self,label,pts):
        q=np.asarray(pts);t=q.copy()
        t[:,:2]=self.b.origin(*q[:,:2].T)
        self.tests.append(dict(id=self.b.label+'_'+label,p=t.round(5).tolist()))
    def batches(self):
        on=self.surfaces
        by=defaultdict(list)
        for (mode,mat),chunks in on.items():
            q=flatblock(np.concatenate(chunks),mat)
            if q:by[mode].append(q)
        if self.hit:
            triangles=np.concatenate(self.hit)
            by['Walk'].append(floor_block(flatblock(triangles,'Road')))
        if self.vis.p:by['Vista'].append(self.vis.block())
        if self.close.p:by['Street'].append(self.close.block())
        if self.barrier.p:by['Walk'].append(floor_block(self.barrier.block()))
        for tier,layers in by.items():
            raw=pk.union(layers)
            pts=raw['p'].astype('d')
            pts[:,:2]=self.b.origin(*pts[:,:2].T)
            raw['p']=pts
            if not raw['nav']:
                raw['n']=np.rint(raw['n'].astype('d')@self.matrix.T).astype('<i2')
            yield tier,raw
    def generate(self,collector):
        for tier,raw in self.batches():
            size=256 if tier=='Vista' else 128
            tri=raw['p'][raw['f'],:2]
            assert np.isfinite(tri).all()
            extent=np.ptp(tri,axis=1).max()
            assert extent<.62*size,(tier,extent)
            for k,idx in pk.grid(np.floor(tri.mean(1)/size).astype('i')):
                collector[tier,k].append(pk.choose(raw,idx,np.zeros(3)))
            self.notes[tier]=int(len(raw['f']))
def deposit(collector,tests,stats,name='Spans'):
    batch=Batch(name)
    for (tier,k),arr in sorted(collector.items()):
        v=pk.union(arr)
        batch.mesh(k,tier,v,256 if tier=='Vista' else 128)
    pk.write(pk.R/'build'/'public'/'roads'/(name.lower()+'_walks.json'),tests)
    batch.publish(sources=EVIDENCE,extra=stats)
