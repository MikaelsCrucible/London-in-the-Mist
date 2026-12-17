"""Public-realm profile, independent from the source TIFFs and .blend.
EA composite DTM in EPSG:27700. Drape the road, kerb, floor contact geometry
and material coordinates on the same piecewise-affine triangular grade.
"""
import sys,ctypes as C
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
from address_book import R,A,SRC,np,save
from scipy.ndimage import gaussian_filter,map_coordinates,minimum_filter,maximum_filter
from scipy.spatial import cKDTree
OUT=R/'build/fabric/grade.npz'
STEP=24.
CX=117
FIELD=None
LIB=C.CDLL(str(R/'build/ThamesGrade.dll'))
LIB.th_grade.argtypes=[C.c_void_p,C.c_int,C.c_double,C.c_void_p,C.c_void_p,C.c_int]
LIB.th_grade.restype=C.c_int
def smooth(x):
    a=np.clip(x,0.,1.)
    return a*a*(3.-2.*a)
def outward(p):
    return np.maximum.reduce((p[...,0]-2150.,-2150.-p[...,0],p[...,1]-1600.,-2150.-p[...,1]))
def envelope(p):
    e,n=p[...,0],p[...,1]
    return np.hypot(np.maximum(0.,np.maximum(e-804.,-936.-e)),np.maximum(0.,np.maximum(n-696.,-1032.-n)))
def gendata():
    import rasterio as rio
    import rasterio.enums
    # Average before filtering. Robust to high-frequency cellar and
    # retaining-wall variation. Use the local datum at shoreline crossings.
    atlas=np.zeros((2500,2500),'f')
    for t,col in enumerate(('25','30')):
        for j,strip in enumerate(('80','75')):
            with rio.open(SRC/('source/geo/dtmTQ'+col+strip+'.tif'))as raster:
                assert raster.crs.to_epsg()==27700
                g=raster.read(1,out_shape=(1250,1250),masked=True,resampling=rio.enums.Resampling.average).filled(5.11)
                atlas[1250*j:1250*(j+1),1250*t:1250*(t+1)]=g
    data=gaussian_filter(np.clip(atlas,0.,70.),8.963)
    xy=np.arange(-CX,CX+1)*STEP
    P=np.stack(np.meshgrid(xy,xy),axis=-1)
    e,n=P[...,0],P[...,1]
    EA=map_coordinates(data,[(5000.-n)/4.-.5,(5500.+e)/4.-.5],order=1,mode='nearest').astype('d')
    waterfront=pk.prep(pk.objs[0],True)['p']
    coast=waterfront[(waterfront[:,2]<-5.8)&(outward(waterfront)<-.34),:2]
    # Remove any central isolated control patches, which are protected by
    # the core margin independently. Preserve the profile of existing piers.
    coast=coast[envelope(coast)>-1]
    tide=pk.prep(pk.objs[2838],True)['p']
    co=np.vstack([coast,tide[tide[:,2]<1.,:2]])
    # Clamp within the river strip and at all central bridge route points.
    edge=cKDTree(co).query(P.reshape(-1,2))[0].reshape(e.shape)
    pref=smooth((edge-74.)/216.)*smooth(envelope(P)/558.)
    raw=np.clip(EA-5.11,-1.57,45.83)
    grid=raw*pref
    initial=grid.copy()
    # Temper steep ramps. Project onto the nearest permitted local slopes,
    # and keep designated river/core vertices fixed.
    for _ in range(45):
        old=grid.copy()
        for axis in (0,1):
            for shift in (1,-1):
                near=np.roll(grid,shift,axis)
                near[(slice(None),0 if shift==1 else -1) if axis==1 else (0 if shift==1 else -1,slice(None))]=grid[(slice(None),0 if shift==1 else -1) if axis==1 else (0 if shift==1 else -1,slice(None))]
                grid=np.clip(grid,near-STEP*.0665,near+STEP*.0665)
        grid[pref==0.]=0.
        if abs(grid-old).max()<1.e-5:break
    grid=gaussian_filter(grid,.822)
    grid[pref==0.]=0.
    slope=np.hypot(*np.gradient(grid,STEP))
    w=outward(P)<96
    np.savez(OUT,grid=grid,source=EA,water_distance=edge,step=STEP)
    print('Public terrain vertices',P.shape,'coast',len(co),'grid range',np.percentile(grid[w],[0,25,50,95,100]),'grade',np.percentile(slope[w],[50,95,99,100]),flush=True)
def init():
    global FIELD
    if FIELD is None:
        if not OUT.exists():gendata()
        obj=np.load(OUT)
        assert obj['step']==STEP
        FIELD=obj['grid']
def grade(points,gradient=False):
    init()
    p=np.asarray(points,dtype='d')
    shape=p.shape[:-1]
    p=p.reshape(-1,p.shape[-1])
    v=np.clip(p[:,:2]/STEP+CX,.000001,2*CX-.000001)
    i=v.astype('i')
    a,b=i.T;u,v=(v-i).T
    left,top=FIELD[b,a],FIELD[b+1,a+1]
    dx=np.where(u>=v,FIELD[b,a+1]-left,top-FIELD[b+1,a])
    dy=top-left-dx
    elevation=(left+dx*u+dy*v).reshape(shape)
    if gradient:return elevation,np.stack((dx,dy),1).reshape((*shape,2))/STEP
    return elevation
def clip(pts):
    x=np.ascontiguousarray(pts[:,:,:2],dtype='d')
    count=LIB.th_grade(x.ctypes.data,len(x),STEP,None,None,0)
    if count<0:raise ValueError('Native grading error '+str(count))
    idx=np.empty(count,'i');tri=np.empty((count,3,3),'d')
    assert LIB.th_grade(None,0,STEP,idx.ctypes.data,tri.ctypes.data,count)==count
    signed=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])[:,0]
    assert np.min(signed)>-1.e-9
    assert np.max(np.abs(np.bincount(idx,weights=signed,minlength=len(x))-1.))<1.e-5
    return idx,tri
def transform(b,mask=None,far=False,inside_cut=False,outer_streets=False):
    # No subdivision required on the original completely level route grid.
    assert not ('motion'in b or 'fabric'in b)
    f=b['f'];p=b['p'];nav=b['nav']
    pts=p[f]
    inside=outward(pts)
    active=(envelope(pts).max(1)>1.)&(inside.min(1)<533.)
    if inside_cut:active[:]=True
    if mask is not None:active&=mask
    if not np.any(active):return b
    retained=pk.choose(b,np.flatnonzero(~active),np.zeros(3))if np.any(~active)else None
    out=[retained]if retained is not None else []
    ids=np.flatnonzero(active)
    for batch in np.array_split(ids,max(1,int(np.ceil(len(ids)/22641)))):
        q=pts[batch].astype('d')
        sub,weights=clip(q)
        row=batch[sub]
        h=weights@q[sub]
        delta,grad=grade(h,True)
        if far:
            # Blend into the inherited regional DTM mesh beyond the city
            # boundary and keep the old distant landscape intact.
            # Keep this blend outside the final ground-contact tile, including
            # the northern and eastern fringe of the playable survey.
            ramp=1.-smooth((outward(h)-218.)/293.) if outer_streets else 1.-smooth((outward(h)-122.)/369.)
            prev=h[:,:,2]
            new=5.11+delta
            diff=(new-prev)*ramp
            h[:,:,2]+=diff
        else:h[:,:,2]+=delta
        a=dict(p=h.astype('f').reshape(-1,3),f=np.arange(len(h)*3,dtype='i').reshape(-1,3),nav=nav,id=b['id'][row])
        if not nav:
            a['m']=b['m'][row]
            a['uv']=(weights@b['uv'][row]).astype('f')
            nt=weights@b['n'][row]
            if far:
                face_n=np.cross(h[:,1]-h[:,0],h[:,2]-h[:,0])
                face_n*=np.where(face_n[:,2:]<0.,-1.,1.)
                nt=np.repeat(face_n[:,None,:],3,axis=1)
            else:
                # Contravariant normal transform for q=(x,y,z+g(x,y)).
                nt[:,:,:2]-=nt[:,:,2:3]*grad
            nt*=32767./np.maximum(1.e-8,np.linalg.norm(nt,axis=-1,keepdims=True))
            a['n']=np.rint(nt).astype('i2')
            if 'ao'in b:a['ao']=np.rint(weights@b['ao'][row,:,None]).reshape(-1,3).astype('u1')
        out.append(a)
    return pk.union(out)
def check():
    for j in [0,75,76,78,2839]:
        b=pk.prep(pk.objs[j],True)
        a=transform(b,far=j==2839)
        flat=a['p'][a['f']]
        pos=flat.mean(1)
        idx=(envelope(pos)>12.)&(outward(pos)<93.)
        z=grade(pos[idx])
        h=pos[idx,2].astype('d')-z
        print(j,len(b['f']),len(a['f']),np.percentile(h,[0,5,50,95,100]).round(4),flush=True)
if __name__=='__main__':
    gendata()
    check()
