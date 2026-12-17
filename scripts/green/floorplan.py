import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Compress room furniture and walls into a sub-decimetre plan for opening and collision tests.
Triangle/rectangle SAT avoids filling empty space behind diagonal objects and glass."""
from threshold_survey import *
from doorframe import profiles
def mask(x,y,v):
    def bounds(axis):
        low=np.searchsorted(axis,v.min(1),side='left')
    # Rasterise triangle axes conservatively with an expanded half pixel.
    step=x[1]-x[0]
    m=np.zeros((len(y),len(x)),bool)
    r=(v[:,:,:2]-[x[0],y[0]])/step
    lo=np.floor(r.min(1)+.5).astype(int).clip(0,[len(x)-1,len(y)-1])
    hi=np.floor(r.max(1)+.5).astype(int).clip(0,[len(x)-1,len(y)-1])
    close=((hi-lo).max(1)<=1)
    for i,j in [(1,0),(1,1),(0,1),(0,0)]:
        m[np.where(i,hi[close,1],lo[close,1]),np.where(j,hi[close,0],lo[close,0])]=True
    q=np.flatnonzero(~close)
    # For long, thin triangles, project edge by edge. Interior infill is not
    # needed for picking vertical partitions, but include horizontal furniture tops.
    for j in range(0,len(q),1024):
        idx=q[j:j+1024];w=hi[idx]-lo[idx]+1
        n=w[:,0]*w[:,1];d=np.repeat(np.arange(len(idx)),n)
        k=np.arange(len(d))-np.repeat(np.cumsum(n)-n,n)
        X=lo[idx[d],0]+k%w[d,0];Y=lo[idx[d],1]+k//w[d,0]
        b=r[idx];u=np.roll(b,-1,axis=1)-b
        norms=np.stack([-u[:,:,1],u[:,:,0]],axis=2)
        sides=np.einsum('ijk,ilk->ijl',norms,b)
        a=sides.min(2)-np.abs(norms).sum(2)*.5-1.e-6
        c=sides.max(2)+np.abs(norms).sum(2)*.5+1.e-6
        good=np.ones(len(d),bool)
        for f in range(3):
            h=X*norms[d,f,0]+Y*norms[d,f,1]
            good&=(h>=a[d,f])&(h<=c[d,f])
        m[Y[good],X[good]]=True
    return m
def plan(q,e,step=.125):
    left=-e.s.h.w*.5-e.s.x;right=left+e.s.h.w
    x=np.arange(max(-7.,left),min(7.,right)+.5*step,step)
    y=np.arange(-.65,e.s.depth+.261,step)
    v=np.zeros((len(y),len(x)),dtype='u1')
    for rec,d,a,ii in visible_boxes(e.s,q,[x[0],y[0],e.level+.23],[x[-1],y[-1],e.level+1.954]):
        fresh=mask(x,y,a)
        v[fresh]|=2 if rec[1]=='Walk'else 1
    return x,y,v
def peek(x,y,v,step=.25):
    n=max(1,round(step/(x[1]-x[0])))
    w=max(1,round(1.34*n))
    for j in range(len(y)-1,-1,-w):
        vv=np.bitwise_or.reduce(v[max(0,j-w+1):j+1],axis=0)
        row=np.bitwise_or.reduceat(vv,np.arange(0,len(x),n))
        print('%4.1f'%y[j],''.join((' 'if abs(x[i*n])>n*.55*(x[1]-x[0])else '|') if r==0 else '.!#'[r-1] for i,r in enumerate(row)))
if __name__=='__main__':
    out=ROOT/'build/green/Plans';out.mkdir(exist_ok=True)
    q=StreetBook('skylark')
    for e in profiles():
        if len(sys.argv)>1 and str(e.i)not in sys.argv[1:]:continue
        v=plan(q,e,.081)
        np.savez_compressed(out/(str(e.i)+'.npz'),x=v[0],y=v[1],v=v[2])
        print('Plan',e.i,e.s.name,flush=True)
