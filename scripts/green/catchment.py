import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""The 1.024 km texture window is sampled on the *visible* ground, not a plan of the roads.
The final mask and all geometry decay fully inside the green union. Units are metres, x east, y north."""
from walkside import *
from scipy.ndimage import gaussian_filter,distance_transform_edt,maximum_filter,minimum_filter,uniform_filter,label
from collections import Counter
from scipy.spatial import cKDTree
from pathlib import Path
import hashlib
SIDE=4096
STEP=.25
BASE=-640.
AX=BASE+(np.arange(SIDE,dtype='f')+.5)*STEP
GRID=ROOT/'build/green/catchment.npz'
HILLS=ROOT/'build/green/shoulders.npz'
def key(a):return np.clip(np.floor((a-BASE)/STEP).astype('i'),0,SIDE-1)
def survey():
    mask=sh.contains_xy(domain(),AX[None,:],AX[:,None])
    print('Green samples',int(mask.sum()))
    code=np.zeros(mask.shape,'u1');height=np.zeros(mask.shape,'f')
    hit=bvh()
    for j in range(0,SIDE,100):
        y,x=np.nonzero(mask[j:j+100]);y+=j
        if not len(x):continue
        p=np.stack([AX[x],AX[y],np.full_like(x,6.,dtype='f')],axis=1)
        t,h=hit(p,7.,4.72)
        code[y,x]=t
        height[y,x]=np.nan_to_num(h)
    c.lib.th_end()
    # Dashes, inspection lids and the thin existing water overlay must not split a continuous road or lawn.
    n=np.load(HOMEFILE)
    c.check(c.lib.th_start(5,6))
    table=[]
    for g in ['Road','Grass','Pavement','Granite','Concrete flags','Setts','Stone','Track','Cladding']:
        v=np.ascontiguousarray(n[str(MAT.index(g))].reshape(-1,3),'f')
        f=np.arange(len(v),dtype='i').reshape(-1,3)
        c.check(c.lib.th_add(c.fp(v),len(v),c.fp(f),len(f)));table.append(MAT.index(g))
    c.check(c.lib.th_commit())
    base=code.copy()
    y,x=np.nonzero(mask&(code>0)&~np.isin(code,table))
    from_ground=height[y,x]
    p=np.stack([AX[x],AX[y],from_ground],axis=-1)
    r=c.trace(p+[0.,0.,.032],p-[0.,0.,.231])
    yes=r[:,0]>=0
    base[y[yes],x[yes]]=np.array(table)[r[yes,4].astype('i')]
    c.lib.th_end()
    np.savez(GRID,area=mask,top=code,ground=base,height=height)
    for k in np.unique(base):
        a=base==k
        if k==0:continue
        print(MAT[int(k)],'surface m2',round(a.sum()*STEP**2),'covered',round((a&(code!=k)).sum()*STEP**2),'z',np.round(np.percentile(height[a],[1,50,99]),3))
    return GRID
if __name__=='__main__':survey()
