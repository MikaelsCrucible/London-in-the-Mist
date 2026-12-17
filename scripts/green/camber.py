import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Adaptive sub-metre road triangles. Reproject thin paint, mastic and rainwater onto the same profile.
All pre-existing channels, normals and texture seams outside the active green zone are retained."""
from verge import *
from catchment import SIDE,BASE,STEP,key,GRID,HILLS,MAT
from scipy.ndimage import map_coordinates
from hashlib import sha256
def chunks(a,g,b,pts,t,src):
    p=b['p'].copy()
    ff=b['f']
    mat=(b['m']*512).astype('i')
    ii=np.array([LUT.get(k,'')in ('Road','Signal','Stripe','Puddle','Mastic','Seal','Reinstated','Light grey','Track','Inspection cover','Crosswalk white','Yellow kerb') for k in range(512)])[mat]
    # Keep the survey at its original precision until the prescribed 1 cm unit conversion.
    val=src['depth']
    elev=src['height']
    def box(x):
        z=x[:,:,2]
        col=key(x[:,:,0]);row=key(x[:,:,1])
        x0=np.maximum(0,col.min(1)-2);x1=np.minimum(SIDE,col.max(1)+3)
        y0=np.maximum(0,row.min(1)-2);y1=np.minimum(SIDE,row.max(1)+3)
        return (val[y1,x1]+val[y0,x0]>val[y0,x1]+val[y1,x0])&(z.max(1)>2.1)&(z.min(1)<12.4)
    i=np.flatnonzero(ii)
    if not len(i):return
    take=ff[i];wanted=box(pts[take])
    i=i[wanted]
    if not len(i):return
    assert np.allclose(t[3:],[0,0,0,1,1,1,1])
    origin=pts[0]-p[0]
    X=pts[ff[i]]
    long=np.max(np.sum((X-np.roll(X,1,axis=1))**2,axis=2),axis=1)>.412
    # Only split a long edge if its neighbouring raster footprint has an actual change.
    # Shared edges use identical recursive midpoint rules; thin wedges stay conforming.
    change=i[long]
    # Large, nearly horizontal carrier planes under the whole city are not local pavement.
    # Filter out the broad undersides and hidden massing by height, material and triangle normal.
    if len(change):
        v0=pts[ff[change]]
        cr=np.cross(v0[:,1]-v0[:,0],v0[:,2]-v0[:,0])
        cap=(np.abs(cr[:,2])>np.linalg.norm(cr,axis=1)*.66)&(v0[:,:,2].max(1)>2.35)&(v0[:,:,2].min(1)<12.9)
        probe=np.stack([v0.mean(1),v0[:,0],v0[:,1],v0[:,2],(v0[:,0]+v0[:,1])*.5,(v0[:,1]+v0[:,2])*.5,(v0[:,0]+v0[:,2])*.5],axis=1)
        py,px=key(probe[:,:,1]),key(probe[:,:,0])
        cap&=np.any((abs(probe[:,:,2]-elev[py,px])<.116)&(src['active'][py,px]),axis=1)
        change=change[cap]
        if len(change)>25:print('chunk',a['label'],g[:10],len(change),len(ff),flush=True)
    f=ff[change];norm=b['n'][change].astype('f')
    attrs=np.concatenate([norm,b['uv'][change],b['tint'][change]],axis=2).astype('f')
    groups=b['id'][change]
    extras=[]
    budget=0
    for iteration in range(38):
        if len(f)+budget>495000:raise RuntimeError(('refine in smaller patches',g,iteration,len(f),budget))
        if not len(f):break
        v=pts[f];span=np.sum((v-np.roll(v,-1,axis=1))**2,axis=2)
        k=span.argmax(1)
        split=(span.max(1)>.412)&box(v)
        hold=~split
        budget+=int(hold.sum())
        if np.any(hold):extras.append((f[hold],attrs[hold],groups[hold]))
        if not split.any():break
        row=np.flatnonzero(split)
        pos=(k[row,None]+np.arange(3))%3
        if iteration<2:
            pair=v[row[:,None],pos[:,:2]]
            assert np.allclose(((pair[:,0]-pair[:,1])**2).sum(1),span[row].max(1))
        slots=f[row[:,None],pos]
        u=attrs[row[:,None],pos]
        # Original vertices have already been stored at the actor origin. Midpoints with matching
        # index pairs are stored once per round to avoid needlessly increasing Nanite input.
        e,reindex=np.unique(np.sort(slots[:,:2],axis=1),axis=0,return_inverse=True)
        mm=(pts[e[:,0]]+pts[e[:,1]])*.5
        j=len(pts)+reindex.ravel()
        faces0=slots.copy();faces1=slots.copy();faces0[:,1]=j;faces1[:,0]=j
        pts=np.concatenate([pts,mm])
        mid=(u[:,0]+u[:,1])*.5
        s0=u.copy();s0[:,1]=mid
        u[:,0]=mid
        f=np.concatenate([faces0,faces1])
        attrs=np.concatenate([s0,u]);groups=np.tile(groups[split],2)
    else:raise ValueError((g,len(f)))
    pick=np.flatnonzero(ii)
    mask=np.zeros(len(pts),bool);mask[ff[pick].ravel()]=True
    mask[len(p):]=True
    use=np.flatnonzero(mask);u=pts[use]
    y,x=key(u[:,1]),key(u[:,0])
    ok=(np.abs(u[:,2]-elev[y,x])<.106)
    xy=np.stack([(u[:,1]-BASE)/STEP-.5,(u[:,0]-BASE)/STEP-.5])
    dz=map_coordinates(src['mm'],xy,order=1,mode='constant',cval=0.)*.001
    k=np.flatnonzero((np.abs(dz)>.000039)&ok);ids=use[k]
    if not len(ids):return
    assert permitted(pts[ids,:2]).all()
    pts[ids,2]+=dz[k]
    outside=pts[:len(p)]-origin
    # If an original vertex moved, every one of its referencing triangles receives the identical correction.
    assert np.max(abs(outside-p))<.0151
    stay=np.ones(len(ff),bool);stay[change]=False
    tint=b['tint'][stay];face=ff[stay];normal=b['n'][stay];uv=b['uv'][stay];sid=b['id'][stay]
    if extras:
        ef=np.concatenate([row[0]for row in extras])
        data=np.concatenate([row[1]for row in extras])
        eg=np.concatenate([row[2]for row in extras])
        face=np.concatenate([face,ef]);sid=np.concatenate([sid,eg])
        tint=np.concatenate([tint,data[:,:,5:7]])
        uv=np.concatenate([uv,data[:,:,3:5]])
        nn=data[:,:,:3]
        nn/=np.maximum(1.e-6,np.linalg.norm(nn,axis=2,keepdims=True))
        normal=np.concatenate([normal,np.rint(nn*32767).astype('<i2')])
    # Rotate only the normals for car, road or water surfaces actually raised.
    if len(ids):
        inc=np.zeros(len(pts),'f');inc[ids]=dz[k]
        altered=np.any(np.abs(inc[face])>.00001,axis=1)
        nn=normal[altered].astype('f')/32767.
        e=face[altered]
        q=pts[e];s=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
        q[:,:,2]-=inc[e]
        flat=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
        s/=np.maximum(1.e-10,np.linalg.norm(s,axis=1,keepdims=True));flat/=np.maximum(1.e-10,np.linalg.norm(flat,axis=1,keepdims=True))
        v=nn+(s-flat)[:,None,:]
        v/=np.maximum(1.e-8,np.linalg.norm(v,axis=2,keepdims=True))
        normal[altered]=np.rint(v*32767).astype('<i2')
    srcmesh=rc.shelf()[g];sections=srcmesh['materials']
    sections=[[s,int((sid==pk.groups[s]).sum())]for s,_ in sections]
    sequence=np.argsort(sid,kind='stable')
    assert sum(n for _,n in sections)==len(face)
    # Check that all unmodified positions in the old pool are byte-identical.
    local=(pts-origin)[:,[1,0,2]]*100.
    blob=bytearray(struct.pack('<4sIII',b'TMS4',len(local),len(face),2))
    rawp=local.astype('<f4')
    old=np.fromfile(pk.dm/(g+'.bin'),offset=16,count=3*len(p),dtype='<f4').reshape(-1,3)
    original=np.ones(len(p),bool);original[ids[ids<len(p)]]=False
    rawp[:len(p)][original]=old[original]
    assert np.array_equal(rawp[:len(p)][original],old[original])
    for v in [rawp,face[sequence].astype('<i4'),normal[sequence][:,:,[1,0,2]].astype('<i2'),uv[sequence].astype('<f4'),tint[sequence].astype('<f4')]:blob.extend(v.tobytes())
    sig=[sections,srcmesh['nanite'],srcmesh['distance'],False,False,'v4']
    digest=sha256(blob+json.dumps(sig,separators=(',',':')).encode()).hexdigest()
    fresh=g[:2]+digest[:22]
    assert fresh!=g and len(blob)==16+len(pts)*12+len(face)*78
    path=pk.dm/(fresh+'.bin')
    if path.is_file():assert path.read_bytes()==blob
    else:path.write_bytes(blob)
    details=dict(srcmesh,id=fresh,dir=fresh[2:4],hash=digest,verts=len(pts),triangles=len(face),materials=sections)
    return dict(actor=a['label'],original=g,new=fresh,mesh=details,removed=int(len(ff)-len(face)),retinted=0,
        raised=int(len(ids)),reason='Survey-constrained carriageway camber and wear, preserved markings and rain film')
def pave():
    grid=np.load(GRID);u=np.load(HILLS);m=u['mm']
    ii=np.pad((abs(m)>.01).astype('i'),((1,0),(1,0))).cumsum(0,dtype='i').cumsum(1,dtype='i')
    src=dict(mm=m,height=grid['height'],depth=ii,active=grid['ground']==MAT.index('Road'))
    import gc
    done=[];count=0
    for a,comp,g,t,b,q in cropper():
        work=chunks(a,g,b,q,t,src)
        if work:
            done.append(work);count+=work['raised']
            if len(done)%18==0:
                gc.collect()
                print('completed',len(done),count,flush=True)
    assert len(done)>54
    rec=read(LAYER/'Commons.json')
    if rec.get('substitutions'):
        old={r['new']for r in rec['substitutions']}
        rec['meshes']=[v for v in rec['meshes']if v['id']not in old]
        pk.write(LAYER/'Commons.json',rec)
    rc.attach(LAYER/'Commons.json',done)
    print('Road, drain, paint and puddle components',len(done),count,'raised or depressed vertices',-sum(v['removed']for v in done),'new triangles')
if __name__=='__main__':pave()
