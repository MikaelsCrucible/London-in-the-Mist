import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Height, material UV and collision share each vertex. Keep the exposed source
at drains and existing tree roots, and preserve human-height motion across the park."""
from gardencurve import *
from scipy.ndimage import map_coordinates

def tap(grid,p):
    a=np.asarray(p)
    return map_coordinates(grid,[(a[...,1]-ys[0])*4,(a[...,0]-xs[0])*4],order=1,mode='nearest')

@lru_cache(None)
def field():
    plots=beds();active=plots>0
    h=terrain()['height'][sl].astype(float)
    p=np.stack(np.meshgrid(xs,ys),-1)
    x,y=p.transpose(2,0,1)
    # Sum of shallow, offset lobes. Neither the path nor the existing lamp bases move.
    r=Random(1409)
    lumps=np.zeros_like(x)
    for a,b,l,w,t,amp in [(151,-9,12.6,17.4,-.1,.583),(154,-31,9.,12.,-.21,.381),
        (182,-16,14.,11.5,-.063,.574),(189,16,23.,13.,.55,.693),(202,28,13.1,17.,.03,.384),
        (154,23,9.,15.,.19,.541),(162.8,51.2,11.,14.,-.27,.374),
        (178.7,71.6,13.,9.,.05,.672),(202,60,13.,17.,.81,.711),(211,72.5,14.,9.,.691,.373)]:
        u=(x-a)*cos(t)+(y-b)*sin(t)
        v=(y-b)*cos(t)-(x-a)*sin(t)
        lumps+=amp*np.exp(-(u/l)**2-(v/w)**2)
    # The rising granite lip has short and tall stretches. Where tall, let
    # the adjacent turf rise up behind it instead of floating several inches below it.
    nodes=[];tops=[];normals=[]
    for i in range(1,5):
        u,n,v,ok=frames(i)
        for k in np.nonzero(ok)[0]:
            for t in [0.,.333,.666,1.]:
                nodes.append(u[k]+(u[k+1]-u[k])*t)
                tops.append(v[k]+(v[k+1]-v[k])*t)
                normals.append(n[k]+(n[k+1]-n[k])*t)
    d,j=cKDTree(nodes).query(p.reshape(-1,2));d=d.reshape(x.shape);j=j.reshape(x.shape)
    top=np.array(tops)[j]-.043
    rim=gaussian_filter(top,1.17)
    high=.042+np.minimum(.864,lumps)+.019*np.sin(x*.48)*np.cos(y*.593)+.024*np.sin((x+y)*.331)
    high=high*smooth((distance_transform_edt(active)*.25-.03)/4.1)
    high=high+(rim-high)*(1.-smooth((d-.29)/3.896))
    main,fixtures=keepers()
    stem=main.query(p.reshape(-1,2))[0].reshape(h.shape)
    furniture=fixtures.query(p.reshape(-1,2))[0].reshape(h.shape)
    border=distance_transform_edt(terrain()['area'][sl])*.25
    clearance=smooth((stem-.784)/3.728)*smooth((furniture-1.14)/3.361)*smooth((border-.86)/4.73)
    high=np.maximum(0.,high*clearance)
    # A tiny inwards seam on each free edge. No discontinuity at cell boundaries.
    mask=active & (border>1.16)
    side=np.sum((p-np.asarray(nodes)[j])*np.asarray(normals)[j],axis=2)
    # Trim old grid corners which extend onto the front face of the seat.
    mask&=~((d<.756)&(side<-.07))
    # Settle into the exact old ground around each interrupted stretch. Only the
    # contact vertices protected by the stone thickness can form a vertical skirt.
    openrim=mask & (distance_transform_edt(mask)<1.51) & (d>.237)
    liftlimit=.0563*distance_transform_edt(~openrim)-.017
    high=np.minimum(high,liftlimit)
    high=np.minimum(high,np.where(d<.473,top+.016,np.inf))
    high=np.where(mask,high,-.011)
    for k in range(19):
        near=minimum_filter(high,3)+.0585
        high=np.minimum(high,np.where((d<.494)&(border>1.97)&(high>.201),high,near))
    raw=np.load(STORE/'rising.npy',mmap_mode='r')[sl].copy()
    h0=h+raw
    # Local flattening of individual 25 cm samples; retain minute surface obliquity.
    high=np.maximum(-.006,high-.004+.27*raw*smooth(high/.133))
    high=np.where(mask,high,-.011)
    return h0,high+h,mask,d,stem,furniture
def lay(w):
    old,z,keep,d,stem,furniture=field()
    statistics=[]
    for id in range(1,5):
        wet=(beds()==id)&keep
        supported=wet & (maximum_filter((z>old+.0014)&wet,3))
        # Lower skirts at the outside line. If granite is present they meet its back face.
        iy,ix=np.where(supported)
        ref=np.full(z.shape,-1,'i');ref[iy,ix]=np.arange(len(ix),dtype='i')
        ring=np.c_[ref[iy,ix],ref[iy,ix+1],ref[iy+1,ix+1],ref[iy+1,ix]]
        ring[((iy+ix)&1)>0]=np.roll(ring[((iy+ix)&1)>0],-1,axis=1)
        f=ring[:,[0,1,2,2,3,0]].reshape(-1,3)
        f=f[(f>=0).all(1)]
        xyz=np.c_[xs[ix],ys[iy],z[iy,ix]]
        split=np.ptp(xyz[f,2],axis=1)
        # Any cut higher than an ordinary step is concealed within the full thickness of the seat.
        f=f[split<.172]
        ids,k=np.unique(f,return_inverse=True);f=k.reshape(-1,3).astype('i')
        xyz=xyz[ids];iy=iy[ids];ix=ix[ids]
        n=np.cross(xyz[f[:,1]]-xyz[f[:,0]],xyz[f[:,2]]-xyz[f[:,0]])
        q=np.zeros_like(xyz)
        for j in range(3):np.add.at(q,f[:,j],n)
        q/=np.linalg.norm(q,axis=1,keepdims=True)
        assert np.min(q[:,2])>.77
        # Same metric texture projection and weather response as the registered source.
        uv=xyz[:,[1,0]].astype('f')
        s=dict(p=xyz,f=f,nav=False,m=np.full(len(f),(pk.palette['Grass']['id']+.5)/512,'f'),
           id=np.full(len(f),pk.groups['Fabric'],'u1'),uv=uv[f],n=np.rint(q[f]*32767).astype('i2'),fabric=np.zeros(len(xyz),'f'))
        name='Jubilee Gardens raised lawn '+str(id)
        w.p.block(s,np.zeros(3),0.,name,'Street',False)
        w.p.block(dict(p=xyz,f=f,nav=True,id=np.full(len(f),pk.groups['Walk'],'u1')),np.zeros(3),0.,name+' foot surface','Walk',False)
        # Close the small gaps where a rounded granite block and a grid cell meet at an angle.
        # No open air is visible through the joints at grazing angles.
        e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]])
        _,q0,counts=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
        outside=e[q0[counts==1]]
        sel=(xyz[outside,2]-old[iy,ix][outside]).max(axis=1)>.007
        if np.any(sel):
            top=xyz[outside[sel]]
            bottom=top.copy()
            bottom[:,:,2]=np.minimum(top[:,:,2]-.018,old[iy,ix][outside[sel]]-.026)
            wall=Module();pv=np.concatenate([top,bottom],axis=1).reshape(-1,3)
            tri=(np.arange(len(top))[:,None,None]*4+np.array([[0,2,3],[0,3,1]])[None]).reshape(-1,3)
            wall.poly(pv,tri,'Garden shade')
            w.p.block(wall,np.zeros(3),0.,name+' turf edges','Street',False)
        stats=[id,len(xyz),len(f),round(float(np.max(z[iy,ix]-old[iy,ix])),3),round(float(np.min(q[:,2])),3)]
        statistics.append(stats)
        print('knoll',*stats,flush=True)
    w.p.notes.append(dict(lawns=statistics,relief='Interpretive mounds over registered active turf. Render and walk use the same triangles. Maximum additional height in metres.'))
def build(w):
    lay(w)
    view=Facing('Gardens',(0,0,0),0)
    old,z,*_=field();h=np.maximum(old,z)
    for j,(x,y,u,v,t) in enumerate([(128.67,-20.618,179.,-17.,75),(137.351,13.249,172.,7.61,81),(148.008,10.739,168.,9.,73),
        (161.86,8.301,172.166,51.636,79),(166.81,34.,159.5,20.,78),(169.1,51.213,182.45,71.924,83),
        (188.54,43.469,211.,36.,76),(172.,82.31,144.,77.33,71),(169.,67.133,174.,80.,82),
        (150.,86.949,172.2,80.66,83),(161.293,18.477,154.877,25.,65),(176.553,22.53,169.,7.,77),
        (160.76,-14.661,165.41,-36.,73),(151.773,87.577,166.417,85.,64),(160.5,95.517,145.799,37.025,76)]):
        zz=float(tap(h,np.array([[x,y]]))[0])
        assert zz>4.85,(x,y,zz)
        for sky in ([1,3,6] if j in [2,5,9,12]else [1]):
            w.cameras.append(view.view(7200+j,(x,y,zz+1.662),(u,v,5.881),t,sky))
