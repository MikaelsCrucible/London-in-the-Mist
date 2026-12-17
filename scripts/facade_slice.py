"""Carve a stepped roof over a surveyed, partial street elevation.
Plane/triangle cut uses per-corner barycentrics for the existing AO, tangent
frame, metre UVs, and material indices. Retain every other polygon.
"""
import sys,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
import numpy as np
def pieces(poly,scalar):
    inside=[];outside=[]
    a=poly[-1];ea=scalar@a
    for b in poly:
        eb=scalar@b
        if (ea>=0)!=(eb>=0):
            g=(a*eb-b*ea)/(eb-ea)
            inside.append(g);outside.append(g)
        if eb>=0:inside.append(b)
        else:outside.append(b)
        a=b;ea=eb
    return inside,outside
def crop(b,o,t,n,l,r,front,back,z,z1=1.e5):
    p=b['p'];f=b['f']
    xy=p[:,:2]-o
    loc=np.column_stack([xy@t,-xy@n,p[:,2]])[f]
    planes=np.concatenate((loc-[l,front,z],[r,back,z1]-loc),axis=2).transpose((0,2,1))
    affected=np.all(planes.max(2)>1.e-6,axis=1)
    if not affected.any():return b
    out=[];idx=[]
    for v in np.flatnonzero(affected):
        kept=list(np.eye(3))
        for norm in planes[v]:
            kept,side=pieces(kept,norm)
            for j in range(1,len(side)-1):
                tri=np.stack((side[0],side[j],side[j+1]))
                if np.linalg.det(tri)<1.e-10:continue
                idx.append(v);out.append(tri)
            if len(kept)<3:break
    other=np.flatnonzero(~affected)
    assert len(other)>0
    base=pk.choose(b,other,np.zeros(3))
    if not out:return base
    W=np.asarray(out)
    idx=np.asarray(idx,'i')
    pts=W@p[f[idx]]
    q=dict(p=pts.reshape(-1,3).astype('f'),f=np.arange(3*len(W),dtype='i').reshape(-1,3),nav=b['nav'],id=b['id'][idx])
    if not b['nav']:
        q['uv']=(W@b['uv'][idx]).astype('f')
        q['m']=b['m'][idx]
        nt=W@b['n'][idx]
        q['n']=np.rint(nt*(32767./np.maximum(.1,np.linalg.norm(nt,axis=2,keepdims=True)))).astype('i2')
        if 'ao'in b:q['ao']=np.rint(W@b['ao'][idx,:,None]).reshape(-1,3).astype('u1')
    return pk.union([base,q])
def adjust(x,obj,b,operations):
    for i,a,c,d,z in operations.get(obj,[]):
        b=crop(b,x.p[i],x.t[i],x.norm[i],a,c,-.877,d,z)
    return b
