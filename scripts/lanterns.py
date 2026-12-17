"""Index actual waterfront fixtures by direction over the river. No camera or
weather is baked. Each lookup contains XYZ in metres and a visibility-weighted
wattage value. The moving, view-dependent lobe is evaluated by M_Tide.
"""
from pathlib import Path
import sys,hashlib,math,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from channel import reach_geometry,read,write,R
import numpy as np

def bake():
    st=time.monotonic()
    nx,ny,nb,nr=64,96,64,4
    w,h=nx*8*nr,ny*8
    prefix=('Pier light','Sturgeon','Tyburn • downlight','Pontoon • berth')
    items=[l for l in read('build/city/Survey/Lights.json')['fixtures'] if l['name'].startswith(prefix)]
    xy=np.array([l['at'] for l in items])[:,[1,0,2]]*.01
    gain=np.array([l['watts']*(1.34 if l['name'].startswith('Pier') else .82 if l['name'].startswith('Pontoon') else 1.)/165 for l in items])
    c,tri,n,names=reach_geometry()
    yy,xx=np.indices((ny,nx))
    p=np.stack([12*xx.ravel()-346,16*yy.ravel()-952,np.full(nx*ny,1.348)],axis=1)
    rel=xy[None,:,:]-p[:,None,:]
    d=np.linalg.norm(rel,axis=2)
    radii=np.clip(1.45/d,0.,.8)
    vis=np.zeros_like(d)
    m=d<632.
    hit=np.where(m)
    for dx,dy in [(0,0),(-3.6,0),(3.6,0),(0,-5.4),(0,5.4),(-4.,-5.),(4.,5.),(-4.,5.),(4.,-5.)]:
        q=p[hit[0]]+[dx,dy,0]
        end=xy[hit[1]]
        z=c.trace(q,end+(q-end)*radii[hit][:,None])
        vis[hit]+=(z[:,0]<0)/9
    c.lib.th_end()
    # Glazed globes sit behind ironwork. Allow some scattered light around
    # the posts while keeping submerged or fully hidden fixtures dark.
    vis=vis**.738
    ang=np.arctan2(rel[:,:,1],rel[:,:,0])
    pad=np.arcsin(np.minimum(1,14.7/d))+.061
    base=vis*gain[None,:]
    scores=base/(.44+d/130.)
    tex=np.zeros((h,w,4),'<f2')
    ids=np.arange(len(p))[:,None]
    for j in range(nb):
        delta=np.abs((ang-j*(2*math.pi/nb)+math.pi)%(2*math.pi)-math.pi)
        score=scores*np.exp(-.795*(delta/(pad*.67+.029))**2)*(delta<pad+.043)
        rank=np.argpartition(-score,nr,axis=1)[:,:nr]
        score=score[ids,rank]
        idx=rank[ids,np.argsort(-score,axis=1)]
        coords=rel[ids,idx].copy()
        coords[:,:,2]+=p[:,2:3]
        power=base[ids,idx]*(np.take_along_axis(delta<pad+.043,idx,axis=1))
        data=np.concatenate([coords,power[:,:,None]],axis=2)
        data[power<=0]=0
        x=(j%8)*nx*nr;y=(j//8)*ny
        tex[y:y+ny,x:x+nx*nr]=data.reshape(ny,nx*nr,4)
    path=R/'build/textures/T_Lanterns.bin'
    tex.tofile(path)
    checksum=hashlib.sha256(path.read_bytes()).hexdigest()
    report=dict(layout=[nx,ny,nb,nr],bounds=[-352,-960,416,576],size=[w,h],rays=int(m.sum()*9),
        input_lamps=len(items),visible=int((vis>0).any(axis=0).sum()),geometry=n,triangles=tri,sha256=checksum,
        cov=float((tex[:,:,3]>0).mean()),occluders=hashlib.sha256(str(names).encode()).hexdigest())
    write(R/'reports'/'lanterns.json',report,True)
    tab=read('build/textures.json')
    tab['T_Lanterns']=dict(file=str(path),width=w,height=h,mode='Lookup',slices=1,sha=checksum)
    write(R/'build/textures.json',tab,True)
    print(report,'duration',round(time.monotonic()-st,1))
if __name__=='__main__':bake()
