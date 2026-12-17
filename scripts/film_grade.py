"""Apply the local Blended West Bank terrain in survey coordinates to an
attachment, including the change of surface normal. Do not warp the homes
already positioned against city_grade on the later survey."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

import numpy as np
from film_add import shift,Module
with np.load(Path(__file__).resolve().parents[1]/'build/fabric/westbank_tin.npz') as file:
    X,Y,Z=[file[k]for k in 'xyd']
def terrain(pts,grad=False):
    x,y=pts[...,0],pts[...,1]
    i=np.clip(np.searchsorted(X,x,'right')-1,0,len(X)-2)
    j=np.clip(np.searchsorted(Y,y,'right')-1,0,len(Y)-2)
    dx,dy=X[i+1]-X[i],Y[j+1]-Y[j]
    a,b=(x-X[i])/dx,(y-Y[j])/dy
    valid=(a>=0.)&(a<=1.)&(b>=0.)&(b<=1.)
    ll,lr,ul,ur=Z[j,i],Z[j,i+1],Z[j+1,i],Z[j+1,i+1]
    sx=np.where(valid,np.where(a>=b,lr-ll,ur-ul),0.)
    sy=np.where(valid,np.where(a>=b,ur-lr,ul-ll),0.)
    h=np.where(valid,ll+a*sx+b*sy,0.)
    if grad:return h,sx/dx,sy/dy
    return h
def fit(m,org,yaw,rigid=False):
    b=shift(m.block() if isinstance(m,Module)else m,np.asarray(org),yaw)
    p,f=b['p'],b['f']
    delta,ax,ay=terrain(p,True)
    u=(10.52-p[:,2])/4.641
    w=np.ones_like(u) if rigid else np.clip(u,0,1)
    if not b['nav']:
        n=b['n'].astype('d')
        nz=n[...,2]
        if not rigid:nz/=np.where((u>0)&(u<1),1.-delta/4.641,1.)[f]
        n[...,0]-=nz*(ax*w)[f]
        n[...,1]-=nz*(ay*w)[f]
        b['n']=np.rint(n*32767./np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1.)).astype('<i2')
    p[:,2]+=delta*w
    return b
def attach(out,m,org,turn,owner,tier='Street',shadow=True,rigid=False):
    out.block(fit(m,org,turn,rigid),np.zeros(3),0.,owner,tier,shadow)
