import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Small-object joinery. Preserve old material ids; pack finish, colour and visibility in three UV sets."""
from core import *
import contacts as ct
import ctypes as c
from surgery import LUT
import pack as pk
LIB=c.CDLL(str(ROOT/'build'/'ThamesAO.dll'))
_ptr=c.c_void_p; _i=c.c_int
LIB.th_start.argtypes=[_i,_i];LIB.th_add.argtypes=[_ptr,_i,_ptr,_i]
LIB.th_commit.argtypes=[];LIB.th_sample.argtypes=[_ptr,_ptr,_i,_ptr,_ptr]
LIB.th_end.argtypes=[];LIB.th_end.restype=None
def send(a,b):
    p=np.ascontiguousarray(a,'<f4');f=np.ascontiguousarray(b,'<i4')
    ct.check(LIB.th_add(ct.fp(p),len(p),ct.fp(f),len(f)))
def visibility(b,solid,mats,rays,scale,ground):
    # Geometric visibility on the complete prop before it is cut at stream boundaries.
    # Two radii distributed across the same hemisphere. Never trace through glass as if it were opaque.
    occ=solid & (mats!=189)
    p=np.ascontiguousarray(b['p']*scale,'<f4')
    f=np.ascontiguousarray(b['f'][occ],'<i4')
    n=np.ascontiguousarray(b['n'][occ],'<i2')
    angle=np.zeros((len(f),3),'u1')
    ct.check(LIB.th_start(6,rays))
    try:
        send(p,f)
        if ground is not None:
            g=ground*scale-.012
            send([(-83,-83,g),(83,-83,g),(83,83,g),(-83,83,g)],[(0,1,2),(2,3,0)])
        ct.check(LIB.th_commit())
        ct.check(LIB.th_sample(ct.fp(p),ct.fp(f),len(f),ct.fp(n),ct.fp(angle)))
    finally:LIB.th_end()
    # Convert angle coverage to per-vertex visibility. Split box edges by projection plane.
    z=np.zeros_like(b['f'],'f')
    z[occ]=angle.astype('f')/255.
    if 'ao'in b:z=z+(1.-z)*b['ao'].astype('f')*(.45/255)
    return z
CODES={'Old oak':0,'Teak':1,'Wrought':2,'Tarred iron':2,'Black bronze':2,'Old gilt':4,'Gilt':4,'Tarnished copper':4,
       'Nickel':5,'Gunmetal':5,'Black label':7,'Vellum':9,'Rattan':9,'Red cloth':9,'Lamp globe':10}
def dress(m,site,over=None,ground=.0,rays=36,scale=6.45):
    b=m.block() if hasattr(m,'block') else m
    assert not b['nav'] and 'motion' not in b
    solid=b['id']==pk.groups['Solid']
    f=b['f'];p=b['p'];mats=(b['m']*512).astype('i')
    kinds=CODES.copy()
    if site=='fair':kinds.update({'Old oak':8,'Teak':1,'Black bronze':6})
    if site=='cab':kinds.update({'Marine':3})
    if over:kinds.update(over)
    cls=np.array([kinds.get(LUT.get(k,''),{'cab':3,'motor':12,'saloon':13}.get(site,6))for k in range(512)],'i')[mats]
    cls[~solid]=-1
    q=visibility(b,solid,mats,rays,scale,ground)
    # Metric local projection, shared by bent joints, slats and hardware. Retains the original UVs for clear glass.
    v=p[f];normal=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
    axis=np.argmax(np.abs(normal),axis=1)
    uv=b['uv'].copy().astype('f')
    for k,(a,d) in enumerate([(1,2),(0,2),(0,1)]):
        pick=(axis==k)&solid
        uv[pick, :,0]=v[pick,:,a]
        uv[pick, :,1]=v[pick,:,d]*(-1 if d==2 else 1)
    if site=='bench':
        # Project each member into its own continuous board interval: no painted lines across timber.
        wood=(cls<2)&solid
        seat=wood&(axis==2)&(v[:,:,2].mean(1)<.49)
        rest=wood&(axis==1)&(v[:,:,2].mean(1)>.50)
        for slat in [seat,rest]:
            if not np.any(slat):continue
            coord=v[slat,:,1 if slat is seat else 2]
            j=np.rint((coord.mean(1)-(-.217 if slat is seat else .549))/(.083 if slat is seat else .087)).astype('i')
            index=j+(0 if slat is seat else 6)
            delta=coord-((-.217 if slat is seat else .549)+j[:,None]*(.083 if slat is seat else .087))
            target=(index+1)/13 if cls[slat][0]==0 else np.array([.111,.342,.62,.872])[index%4]
            freq=.771 if cls[slat][0]==0 else .443
            uv[slat,:,1]=(target[:,None]-.523+delta*(.764 if slat is seat else -.764))/freq
            uv[slat,:,0]+=(index%3)[:,None]*.121
    # Split at hard corners to avoid the underside bleeding through the top of a seat or roof.
    key=f.astype('i8')*72+((cls+1)*4+axis)[:,None]
    keys,inv=np.unique(key.ravel(),return_inverse=True)
    inv=inv.ravel()
    verts=keys//72;faceclass=(keys%72)//4-1
    face=inv.reshape(-1,3).astype('i')
    old=b.get('fabric',np.zeros(len(p),'f'))[verts]
    coverage=np.bincount(inv,q.ravel())/np.maximum(1,np.bincount(inv))
    lay=np.zeros((len(verts),2),'f')
    lay[:,0]=old
    lay[:,1]=np.clip(coverage,0.,1.)
    fabric=old.copy()
    active=faceclass>=0
    foot=np.clip(p[verts,2]-(ground or 0),0,1.)
    fabric[active]=-4-faceclass[active]-.671875*foot[active]
    b.update(p=p[verts],f=face,uv=uv,fabric=fabric,motion=lay)
    b.pop('ao',None)
    assert (np.ptp(np.floor(-b['fabric'][face[solid]]+0.001),axis=1)==0).all()
    assert np.isfinite(uv).all() and np.isfinite(lay).all()
    print('Joinery',site,len(f),'triangles, types',np.unique(cls).tolist(),'coverage',np.round(np.percentile(coverage,[10,50,90]),3))
    return b
