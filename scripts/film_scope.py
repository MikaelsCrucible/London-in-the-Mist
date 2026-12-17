"""GPU footprint of the first edition. One pinned 4 MiB mask, no changes to the material atlas.
Coordinates exactly as T_Court. Alpha uses an inward feather and no mips.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import hashlib,os
import numpy as np
import scipy.ndimage as nd
from scipy.spatial import cKDTree
from film_zone import *
def build():
    n=2048;dm=4480./n
    x=(np.arange(n)+.5)*dm-2240.
    y=(np.arange(n)+.5)*dm-2520.
    cover=sh.intersects_xy(domain(),x[None,:],y[:,None])
    # Erode even a one-texel crack before filtering. At corners, the strictest
    # bound for bilinear support is 1.42 texels including half a pixel.
    radius=nd.distance_transform_edt(cover)
    alpha=np.clip((radius-2.17)/3.44,0.,1.)
    alpha=alpha*alpha*(3-2*alpha)
    assert not (nd.maximum_filter(alpha,3)[~cover]>0.).any()
    yy,xx=np.where(cover)
    p=np.column_stack((x[xx],y[yy]))
    q=np.load(BASE/'public_levels.npz')
    f=walls();u=np.linspace(.0,1.,5)
    pp=f['p'][:,None]+f['t'][:,None]*f['L'][:,None,None]*u[None,:,None]
    vec=pp.reshape(-1,2)
    height=q['road'].ravel().astype(float)
    ok=permitted(vec)&np.isfinite(height)
    vec=vec[ok];height=height[ok]
    # Explicit walking decks, quays and steps take priority along their own paths.
    routes=np.concatenate([np.asarray(r['waypoints'],float)[:,[2,1,3]]*.01 for r in read(BASE/'Survey/Survey.json')['routes']])
    vector=np.vstack([vec,routes[:,:2]]);H=np.r_[height,routes[:,2]]
    d,i=cKDTree(vector).query(p,k=3,workers=3)
    w=1./(d+.75)**2
    around=np.sum(w*H[i],axis=1)/w.sum(1)
    row=np.clip(1699-np.floor(p[:,1]).astype(int),0,3979)
    col=np.clip(2250+np.floor(p[:,0]).astype(int),0,4499)
    dtm=np.load(ROOT/'data/addresses/dtm-1m.npy',mmap_mode='r')[row,col]
    dsm=np.load(ROOT/'data/addresses/dsm-1m.npy',mmap_mode='r')[row,col]
    dtm=np.where(np.isfinite(dtm)&(dtm>-2)&(dtm<37.),dtm,around)
    blend=np.clip((d[:,0]-3.44)/9.81,0.,1.)
    z=np.clip(around+(dtm-around)*blend,-3.5,34.6)
    # RGB stores the grade, distance to register and local skyline. Neither sky
    # nor ground heights are applied to the actual collision or vertex data.
    rgba=np.zeros((n,n,4),'u1')
    rgba[yy,xx,0]=np.rint(np.clip((z+4.)/40.,0.,1.)*255.)
    rgba[yy,xx,1]=np.rint(np.clip(cKDTree(vec).query(p,workers=2)[0]/31.,0.,1.)*255.)
    rgba[yy,xx,2]=np.rint(np.clip(np.nan_to_num((dsm-dtm)/40.),0.,1.)*255.)
    rgba[:,:,3]=np.rint(alpha*255)
    name='T_Frontage';dest=ROOT/('build/textures/'+name+'.bin')
    rgba[:,:,[2,1,0,3]].tofile(dest)
    assert dest.stat().st_size==n*n*4 and np.isfinite(z).all()
    info=ROOT/'build/textures.json'
    d=read(info)
    desc=dict(file=str(dest),width=n,height=n,mode='Masks',slices=1,sha=hashlib.sha256(dest.read_bytes()).hexdigest())
    d[name]=desc
    info.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf8')
    print(name,desc['sha'][:12],cover.sum(),'inside',np.count_nonzero(alpha),'nonzero',np.count_nonzero(alpha[~cover]),'outside')
    print('Levels',np.percentile(z,[0,10,50,90,100]).round(2))
if __name__=='__main__':build()
