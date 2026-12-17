"""L3 proxy crowns were originally inferred from broad DSM peaks. Resolve them
after roof infill. Reuse the full original branch/leaf geometry and preserve
its wind channels, with selective wall-side growth limits where necessary.
The site evidence is kept apart from the estimated arboriculture.
"""
import sys,csv,math,functools,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from public_sites import *
from scipy.spatial import ConvexHull
from scipy.ndimage import map_coordinates
CAT=Site/'treeline.npz'
def extended(key):
    return active(key) and key not in ('oxford','tavern')
def active(key):
    import quay_patch
    return quay_patch.new(key)and key not in ('theatre','southwark','arcade','terrace')
def source():
    rows=[]
    for j,a in enumerate(pk.anchors):
        if not a['layer'].startswith('Trees'):continue
        old=int(a['layer'][-1])
        q=a['prototype'].split(' ')
        v=(int(q[1])-1 if q[1].isdigit() else int(q[-1]))%5+1
        ref=pk.fields[f'Platanus {v} • LOD 0']
        p=np.load(R/'raw'/a['file']).astype('d')
        if old:
            g,h=(pk.assets[k['geometry']]for k in (a,ref))
            scale=(g['max'][2]-g['min'][2])/(h['max'][2]-h['min'][2])
            p[:,2]+=p[:,8]*(g['min'][2]-scale*h['min'][2])
            p[:,6:]*=scale
        p[:,2]+=lv.grade(p)
        rows.append(np.column_stack((p,np.full(len(p),v),np.full(len(p),old),np.full(len(p),j),np.arange(len(p)))))
    return np.concatenate(rows)
def crown(g,v):
    # +Y faces the wall. Preserve negative Y, root flare and leader height.
    # Tangent at the onset is continuous. Positive derivative keeps branch
    # joints welded and avoids abrupt clipping or a sheet of leaves.
    if v==0:return g
    p=g['p'].copy()
    b=.51 if v==1 else .29
    cap=1.96 if v==1 else .811
    d=np.maximum(0.,p[:,1]-b)/cap
    f=1.+d**2
    p[:,1]=np.minimum(p[:,1],b)+cap*d/np.sqrt(f)
    out=dict(g,p=p)
    if 'n'in g:
        n=g['n'].astype('f')
        n[:,:,1]*=(f**1.5)[g['f']]
        n*=32767./np.maximum(1.,np.linalg.norm(n,axis=-1,keepdims=True))
        out['n']=np.rint(n).astype('i2')
        if 'motion'in g:
            m=g['motion'].copy()
            m[:,0]*=np.maximum(.166,f**-1.5)
            out['motion']=m
    return out
@functools.lru_cache(None)
def planar(v,kind):
    g=pk.fields[f'Platanus {v} • LOD 0']['geometry']
    p=crown(dict(p=pk.raw(g)['p']),kind)['p'][:,:2].astype('d')
    return p[ConvexHull(p).vertices]
def test(t,xy,v,variants,sx,sy,ang):
    ok=np.ones(len(xy),bool)
    for vi0 in range(1,6):
        for style in range(3):
            ix=np.flatnonzero((v==vi0)&(variants==style))
            if not len(ix):continue
            u=planar(vi0,style)
            a,b=np.cos(ang[ix]),np.sin(ang[ix])
            rot=np.stack((a,b,-b,a),axis=1).reshape(-1,2,2)
            poly=xy[ix,None,:]+(u[None,:,:]*np.column_stack((sx[ix],sy[ix]))[:,None,:])@rot
            targets=t.query(sh.polygons(poly),predicate='dwithin',distance=.153)
            ok[ix[targets[0]]]=False
    return ok
def fit(plots,p,dist,vec):
    xy=p[:,:2];v=p[:,9].astype('i');x,y,rot=p[:,6].copy(),p[:,7].copy(),p[:,5].copy()
    goal=np.arctan2(vec[:,1],vec[:,0])-np.pi*.5
    mode=np.zeros(len(xy),'i')
    minor=dist<10.5*np.maximum(x,y)+.3
    remain=np.flatnonzero(minor)
    for style,orientation,a,b in [
      (0,None,1.,1.),(0,0.,1.,1.),(0,3.14159265,1.,1.),(0,1.570796,1.,1.),(0,-1.570796,1.,1.),
      (1,0.,1.,1.),(1,.104,1.,1.),(1,-.104,1.,1.),(1,0.,.952,.861),
      (2,0.,1.,1.),(2,0.,.841,.819),(2,0.,.676,.732),(2,0.,.614,.568)]:
        if not len(remain):break
        ang=rot[remain]if orientation is None else goal[remain]+orientation
        good=test(plots.tree,xy[remain],v[remain],mode[remain]*0+style,x[remain]*a,y[remain]*b,ang)
        i=remain[good]
        p[i,5]=ang[good];p[i,6]=x[i]*a;p[i,7]=y[i]*b
        mode[i]=style
        remain=remain[~good]
    mode[remain]=-1
    return mode
def returns(xy):
    dtm=np.load(A/'dtm-1m.npy',mmap_mode='r')
    surf=np.load(A/'dsm-1m.npy',mmap_mode='r')
    off=np.array([(u,v) for u in range(-2,3)for v in range(-2,3)if u*u+v*v<=5])
    at=np.floor(xy).astype('i')[:,None,:]+off[None,:,:]
    j=np.clip(1699-at[:,:,1],0,len(surf)-1)
    i=np.clip(2250+at[:,:,0],0,surf.shape[1]-1)
    d=surf[j,i]-dtm[j,i]
    d[(d<=0.)|(d>=33.)]=0.
    return np.quantile(d,[.32,.71,.863],axis=1)
def saved_npz(data):
    with (Site/'trees.tmp').open('wb') as fp:np.savez_compressed(fp,**data)
    (Site/'trees.tmp').replace(CAT)
def run():
    allpts=source()
    orig=allpts[allpts[:,10]<3].copy()
    fringes=allpts[allpts[:,10]==3].copy()
    pk.log('Trees in original',len(orig),len(fringes))
    tags=load(A/'public_realm.json')['node']
    tagged=[r for r in tags if r[1].get('natural')=='tree'and 'pit'not in r[1].get('species','').lower()]
    ids=np.array([r[0]for r in tagged],np.int64)
    xy=np.array([r[2:]for r in tagged])
    keep=(np.abs(xy[:,0])<2191)&(xy[:,1]<1666)&(xy[:,1]>-2191)
    d,back=cKDTree(xy).query(orig[:,:2])
    for idx in back[d<.62]:keep[idx]=False
    fixed=np.where(d<.62,ids[back],0)
    fixed[fixed==0]=-1
    same=cKDTree(orig[:,:2]).query(xy)[0]
    keep&=same>1.36
    o=np.flatnonzero(keep);xy=xy[o];ids=ids[o]
    hints=[tagged[i][1]for i in o]
    planting=Safeguard();floor_init()
    fd=planting.plots.closest(fringes[:,:2])
    pk.log('Outer under/near walls',sum(fd<.005),sum(fd<1.375))
    # Where a canopy has a mapped trunk, use the mapped trunk. Discard
    # derived returns on roofs, in thresholds and on unconfirmed hollow cells.
    kd=cKDTree(np.vstack((orig[:,:2],xy)))
    separation=kd.query(fringes[:,:2])[0]
    lo,med,hi=returns(fringes[:,:2])
    add=(fd>4.754)&(med>4.61)&(hi>5.18)&(separation>4.47)&(hi<27.5)&(lo>1.2)
    extra=fringes[add]
    # A tiny residual distance between tags may represent a mapped pair, or
    # two reports of the same trunk. Preserve pairs separated by at least 65cm.
    others=cKDTree(xy)
    unique=np.ones(len(xy),bool)
    for ii,jj in sorted(others.query_pairs(.652)):unique[jj]=False
    nearby=others.query(xy,k=2)[0][:,1]
    xy=np.vstack((xy,extra[:,:2]))
    q,valid=floor(xy)
    clearance,vec=planting.plots.closest(xy,True)
    guard=planting.distance(xy)
    valid &=head(q,.215,3.416)&sides(q,.302)
    valid &=(clearance>1.039)&(guard>.282)
    valid[:len(ids)]&=unique
    bottom,middle,top=returns(xy)
    rng=np.random.default_rng(861103)
    v=rng.integers(1,6,len(xy))
    height=np.array([14.07,13.89,14.15,13.15,12.53])[v-1]+.13
    h=np.where((middle>2.7)&(top<29.)&(top<1.8*middle),.35*middle+.65*top,8.47+rng.uniform(-1.,2.,len(xy)))
    caps=np.array([8.0 if any(word in ' '.join([a.get('species',''),a.get('genus','')])for word in ['Prunus','Malus','Magnolia','Crataegus','Sorbus'])else 20.85 for a in hints])
    h[:len(ids)]=np.minimum(h[:len(ids)],caps)
    h=np.clip(h,5.52,20.85)
    spread=h/height
    spread[:len(ids)]=np.minimum(spread[:len(ids)],.445+nearby*.128)
    spread=np.minimum(spread,np.maximum(.363,guard/.663))
    spread=np.minimum(spread,.47+clearance*.195)
    poses=np.zeros((len(xy),13))
    poses[:,:2]=xy;poses[:,2]=q[:,2]-.037+.13*h/height;poses[:,5]=rng.uniform(-np.pi,np.pi,len(xy))
    poses[:,6]=spread*rng.uniform(.861,1.018,len(xy));poses[:,7]=spread*rng.uniform(.861,1.018,len(xy))
    poses[:,8]=h/height;poses[:,9]=v;poses[:,10]=4
    poses[:len(ids),11]=-1;poses[:len(ids),12]=np.arange(len(ids))
    poses[len(ids):]=extra
    poses[len(ids):,2]=q[len(ids):,2]-.056+.13*extra[:,8]
    ids=np.concatenate((ids,np.zeros(len(extra),'i8')))
    frame=np.vstack((orig,poses[valid]))
    keys=np.concatenate((fixed,ids[valid]))
    dist,where=planting.plots.closest(frame[:,:2],True)
    pk.log('Preflight',len(frame),'modelled new',int(sum(valid)),'from retained measured-but-untagged',int(sum(valid[len(o):])))
    mode=fit(planting.plots,frame,dist,where)
    # Legacy survey trunks have authored collision. Check each problematic
    # trunk separately and suppress only those internal to updated masonry.
    inside=(mode==-1)&(frame[:,10]<3)&(dist>.024)
    for factor in (.45,.32,.2):
        k=np.flatnonzero(inside)
        if not len(k):break
        angle=np.arctan2(where[k,1],where[k,0])-np.pi*.5
        good=test(planting.plots.tree,frame[k,:2],frame[k,9].astype('i'),np.full(len(k),2),frame[k,6]*max(.61,factor),frame[k,7]*factor,angle)
        jj=k[good];frame[jj,5]=angle[good];frame[jj,6]*=max(.61,factor);frame[jj,7]*=factor
        mode[jj]=2;inside[jj]=False
    # The few remaining inner courtyards can have walls on all four sides.
    # Keep these narrow poles upright. Preserve canopy detail and root position.
    for shape in (.515,.448,.384,.323,.256,.209):
        i=np.flatnonzero(inside&(dist>1.11))
        if not len(i):break
        good=test(planting.plots.tree,frame[i,:2],frame[i,9].astype('i'),np.zeros(len(i)),frame[i,6]*shape,frame[i,7]*shape,frame[i,5])
        jj=i[good];frame[jj,6:8]*=shape;mode[jj]=0;inside[jj]=False
    approved=mode>=0
    pk.log('Pruned / unmodified / held',collections.Counter(mode.tolist()),'level mix',collections.Counter(frame[approved,10].tolist()))
    a=frame[approved];k0=keys[approved];m0=mode[approved]
    wrong=~test(planting.plots.tree,a[:,:2],a[:,9].astype('i'),m0,a[:,6],a[:,7],a[:,5])
    assert not wrong.any(),np.sum(wrong)
    saved_npz(dict(data=a,osm=k0,clip=m0,margin=dist[approved]))
    with (Site/'trees.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        w=csv.writer(fp)
        w.writerow(['Source node','east','north','metres','prototype','profile','wall m','sourceLevel','legacyField','legacyIndex','status'])
        for i,r in enumerate(frame):
            w.writerow([keys[i],round(r[0],3),round(r[1],3),round(r[2],3),int(r[9]),mode[i],round(dist[i],3),*map(int,r[10:]),'registered'if approved[i]else'held'])
    pk.write(Site/'tree_notes.json',dict(originalFixed=len(orig),outerCandidates=len(fringes),outerInside=int(sum(fd<.005)),mappedPositions=int(sum(k0>0)),accepted=len(a),crownsModified=int(sum(m0>0)),urbanWallConflicts=int(np.sum(wrong)),source='© OpenStreetMap contributors (ODbL). EA composite LiDAR. Plane trees from original .blend. Other species are approximated by age, branching and size.',baseline=c.B.name),True)
    c.lib.th_end()
if __name__=='__main__':run()

def grow(v,kind,old=False):
    ref=pk.fields[f'Platanus {v} • LOD {int(old)}']
    if not kind:return pk.prototype(ref)
    b=crown(pk.prep(ref,False),kind)
    gl=pk.family[b['id']]
    out=[]
    for slot in sorted(np.unique(gl)):
        q=pk.choose(b,np.flatnonzero(gl==slot),np.zeros(3))
        out.append(pk.binary(q,'Proto',True,False))
    return out
def restore(changes,counts):
    from fabric_survey import trunk_geometry
    aa=np.load(CAT)
    poses=aa['data'];kind=aa['clip']
    origin=R/'build/public/trees.csv'
    import shutil
    for f in (origin,Site/'tree_notes.json'):shutil.copy2(f,pk.root/f.name)
    record=read('build/public/tree_notes.json')
    counts.update(botanicalTrees=len(poses),recordedTrees=record['mappedPositions'],constrainedCrowns=record['crownsModified'])
    for j in range(5):counts['treesL'+str(j)]+=int(np.sum(poses[:,10]==j))
    for v in range(1,6):
        ref=pk.fields[f'Platanus {v} • LOD 0']
        for mode in range(3):
            ids=np.flatnonzero((poses[:,9]==v)&(kind==mode))
            if not len(ids):continue
            models=grow(v,mode,False)
            proxy=grow(v,mode,True)[0]
            name=ref['prototype']+' • '+('full','street','wall')[mode]
            model_group(name,poses[ids,:9],models,'Foliage','Trees • civic register','trees.csv',proxy)
            changes.append(dict(original=ref['geometry'],originalField=ref['file'],prototype=ref['geometry'],models=models,proxy=proxy,scale=1.,instances=len(ids),was=-1,role='Foliage',source=name,ledger='trees.csv'))
    # The legacy inner walking cache already contains the trunks of the
    # original 0..2 fields. Templates added later get fresh collision.
    keep=(poses[:,10]>=3)|(poses[:,0]<-651)|(poses[:,0]>411)|(poses[:,1]<-788)|(poses[:,1]>461)
    raw=poses[keep,:9].copy()
    p,f=trunk_geometry(None,np.array([[0.,0.,0.,0.,0.,0.,1.,1.,1.]]))
    # Extend below roots and beyond eye height even for saplings.
    p[p[:,2]<0,2]=-.45
    p[p[:,2]>0,2]=4.39
    p[:,:2]*=.935
    raw[:,8]=np.maximum(raw[:,8],.603)
    mesh=obstacle(dict(p=p,f=f))
    walk_group('Street tree trunk',raw,mesh,'Trees • civic register','trees.csv')
    counts['reregisteredTrunks']=len(raw)
    pk.log('Urban trees',counts['botanicalTrees'],counts['reregisteredTrunks'])
