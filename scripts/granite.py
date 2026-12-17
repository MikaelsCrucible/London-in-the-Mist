"""Extrude the edge of each continuous carriageway polygon, not each way.
Open ends of incomplete survey tiles and driveway thresholds are kept flush.
All stone curbs have shoulder clearance at the measured crossing nodes.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from paving_tiles import *
from shapely import get_coordinates
from scipy.ndimage import maximum_filter1d
import gc

def ramps():
    way=database()
    pts=[]
    for k,t,x,y in load(A/'public_realm.json')['node']:
        if t.get('kerb') in ('flush','lowered','no')or t.get('highway')=='crossing':pts.append([x,y])
    for k,t,v in way:
        if t.get('bridge','no')!='no'or t.get('tunnel','no')!='no' or t.get('level','0')not in ('0','0.0','G'):continue
        if (t.get('footway') in ('crossing','traffic_island') or
            t.get('kerb')in ('lowered','flush') or
            t.get('highway') in ('pedestrian','cycleway') and t.get('area')!='yes'):
            pts+=sh.get_coordinates(sh.segmentize(sh.LineString(v),.749)).tolist()
        elif t.get('highway')=='service'and t.get('access')=='private':pts.extend(v[:1]+v[-1:])
    return cKDTree(np.array(pts))
def ringdata(poly,drop):
    a=sh.orient_polygons(poly)
    loops=sh.get_rings(sh.get_parts(a))
    q=sh.get_coordinates(loops)
    lengths=sh.get_num_coordinates(loops)
    cuts=np.cumsum(lengths)
    start=np.r_[0,cuts[:-1]]
    origin=np.repeat(start,lengths)
    step=np.arange(len(q))+1;step[cuts-1]=start
    delta=q[step]-q
    length=np.linalg.norm(delta,axis=1)
    hit=drop.query(q+.5*delta)[0]
    count=np.ceil(length/np.where(hit<.5*length+3.174,.692,3.931)).astype('i')
    count[(length<.001)]=0
    which=np.repeat(np.arange(len(count)),count)
    first=np.r_[0,count.cumsum()[:-1]]
    arc=(np.arange(len(which))-first[which])/count[which]
    p=q[which]+delta[which]*arc[:,None]
    next_id=np.arange(len(which))+1
    prev_id=next_id-2
    # Ignore degenerate closed rings after lifting duplicate points.
    ends=first[cuts-1]
    st=first[start];valid=ends>st
    next_id[ends[valid]-1]=st[valid]
    prev_id[st[valid]]=ends[valid]-1
    e=p[next_id]-p
    size=np.linalg.norm(e,axis=1)
    e/=np.maximum(1.e-8,size[:,None])
    edge=np.stack([e[:,1],-e[:,0]],axis=1)
    mt=(edge+edge[prev_id])
    mt/=np.maximum(.665,(mt*edge).sum(1))[:,None]
    # Limit the internal miter locally. Very short sharp turns get a taper.
    inset=(mt*e).sum(1);end=(mt[next_id]*e).sum(1)
    width=np.where(inset>end,.884*size/np.maximum(inset-end,.001),1.933)
    width=np.minimum(width,width[prev_id])
    dist=np.cumsum(size)-size
    stride=dist-dist[first[origin[which]]]
    pk.log('Boundary knots',len(size),'length',int(size.sum()),'short sections',int((width<.302).sum()))
    return p,next_id,prev_id,e,mt,width,size,stride
def raywidth(p,n,edge,narrow):
    # Restrict the rear ramp to the edge of traffic islands and narrow
    # corners. Avoid a dropped side invading the next carriageway.
    limit=np.minimum(narrow,1.497)
    for a in np.array_split(np.arange(len(p)),1+len(p)//41737):
        rays=sh.linestrings(np.stack((p[a]+n[a]*.016,p[a]+n[a]*1.52),axis=1))
        X,Y=edge.query(rays,predicate='intersects')
        if not len(X):continue
        d=sh.distance(sh.points(p[a[X]]),edge.geometries[Y])
        np.minimum.at(limit,a[X],np.maximum(.0,d-.028)*.481)
    return limit
def edges():
    mat=geometry('motor')
    drop=ramps()
    p,nxt,prev,e,side,width,size,u=ringdata(mat,drop)
    segments=sh.STRtree(sh.linestrings(np.stack([p,p[nxt]],1)))
    width=raywidth(p,side,segments,width)
    del segments
    p0=p-side*.144
    existing=geometry('old');sh.prepare(existing)
    anchored=sh.contains_xy(existing,*p0.T)
    # Match upper street datum and lower it continuously at road crossings.
    base=np.where(anchored,np.where(p0[:,0]>0,5.171,5.191),5.1584)
    apron=geometry('limits');sh.prepare(apron)
    room=~sh.contains_xy(apron,*(p+side*.219).T)
    dropdist=drop.query(p)[0]
    gradient=lv.smooth((dropdist-1.452)/.89)
    for key in ('stone_lanes','service','pedestrian'):
        q=geometry(key);sh.prepare(q)
        flag=sh.contains_xy(q,*p0.T)
        gradient[flag]=0.
    inner=sh.distance(sh.points(p),CORE)
    outer=np.minimum.reduce((2308.-p[:,0],2308.+p[:,0],1768.-p[:,1],2307.+p[:,1]))
    bound=np.minimum(inner,outer)
    gradient*=lv.smooth((bound-.33)/1.21)
    gradient*=lv.smooth((width-.121)/.322)
    gradient*=room
    # A single service-road contact does not form a kerb spike.
    mean=gradient*.742+(gradient[nxt]+gradient[prev])*.129
    gradient=np.minimum(gradient+.076,mean)
    h=base+.0054+gradient*.0929
    top=np.minimum(.301,width*.85)
    back=np.minimum(1.501,width)
    # Cut the infill slope off near a facade. Keep a soft transition to the old floor
    # and preserve the existing entry datum on the inner side of a sidewalk.
    for d in (.421,.647,.963,1.216):
        inside=sh.contains_xy(apron,*(p+side*d).T)
        back[inside]=np.minimum(back[inside],d)
    sideheight=np.minimum(h-.002,np.where(p[:,0]<0,5.1551,5.1452))
    # Hard vertical faces stop at the visible underlying pavement; the upper plane
    # tapers independently. Every specific ramp position remains within 12 mm.
    alive=(bound>.119)&room&(top>.049)&(size>.002)
    ok=alive&alive[nxt]
    from river_profile import public_spans
    intrusion=public_spans((p+p[nxt])*.5,.72)
    ok&=~intrusion
    pk.log('Road ends rebuilt with bridge deck',int((intrusion&alive).sum()))
    # Avoid exposed edges on tiny unwalkable triangle fragments.
    ok&=(ok[prev]|ok[nxt]|(size>1.59))
    pk.log('Raised / lowered / suppressed m',*[round(size[k].sum())for k in [ok&(gradient>.2),ok&(gradient<=.2),~ok]])
    np.savez(Root/'profiles.npz',p=p,nxt=nxt,prev=prev,along=e,side=side,width=width,top=top,back=back,h=h,heel=sideheight,base=base,u=u,active=np.flatnonzero(ok),drop=dropdist)
    return ok


def ribbon(a,b,u0,u1,w0,w1,material,ao,stop=False):
    # Local Y on this ribbon is the profile in metres; X is metres along
    # the stones, aligned to the observed edge even through a bend.
    ix=np.array([[0,1,3],[0,3,2]])
    pos=np.stack((a[:,0],b[:,0],a[:,1],b[:,1]),axis=1)
    xy=np.stack((np.stack((u0,w0),1),np.stack((u0,w1),1),np.stack((u1,w0),1),np.stack((u1,w1),1)),1)
    dim=np.stack((ao[0],ao[1],ao[0],ao[1]),axis=1)
    tri=pos[:,ix].reshape(-1,3,3)
    uv=xy[:,ix].reshape(-1,3,2)
    fade=dim[:,ix].reshape(-1,3)
    return flatblock(tri,material,uv=uv,dirt=fade)
def local(p,side,u,z):return np.concatenate((p+side*u[:,:,None],z[:,:,None]),axis=2)
def generate(dic,subset):
    # Two columns of knots per strip. Keep corners identical for collision,
    # joints, the face, top and return even on a sloping grade.
    x=np.stack((subset,dic['nxt'][subset]),1)
    p=dic['p'][x];m=dic['side'][x]
    z=dic['h'][x];base=dic['base'][x]
    w=dic['top'][x];end=dic['back'][x]
    u0=dic['u'][subset]%90.
    u1=u0+np.linalg.norm(p[:,1]-p[:,0],axis=1)
    start=local(p,m,np.zeros_like(w),np.minimum(z-.014,base-.074))
    chamfer=local(p,m,np.zeros_like(w),z-.011)
    lip=local(p,m,np.full_like(w,.013),z)
    back=local(p,m,w,z-.003)
    bottom=local(p,m,end,dic['heel'][x])
    join=local(p,m,end+.002,np.minimum(dic['heel'][x]-.014,5.086))
    def f(a):return np.broadcast_to(a,len(p))
    patches=[
       ribbon(start,chamfer,u0,u1,f(-.178),f(-.015),'Granite',(f(99),f(31))),
       ribbon(chamfer,lip,u0,u1,f(-.015),f(.003),'Granite',(f(24),f(1))),
       ribbon(lip,back,u0,u1,f(.003),f(.301),'Granite',(f(2),f(28))),
       ribbon(back,bottom,u0,u1,f(.301),f(1.497),'Concrete flags',(f(38),f(5))),
       ribbon(bottom,join,u0,u1,f(1.497),f(1.536),'Concrete flags',(f(5),f(74)))]
    q=grade(pk.union([item for item in patches if item]))
    # Identify the street surface in the original material without
    # changing sandstone already used on heritage architecture.
    q.pop('ao',None) # This packed channel carries the stone cross-section tag.
    q['fabric']=np.full(len(q['p']),880.,dtype='<f4')
    return q
def bake():
    data=dict(np.load(Root/'profiles.npz'))
    current=data['active']
    mid=(data['p'][current]+data['p'][data['nxt'][current]])*.5
    batch=Batch('Kerb')
    for j,(k,rows)in enumerate(pk.grid(np.floor(mid/128.).astype('i'))):
        obj=generate(data,current[rows])
        # A bevel against a footway does not require individual collision
        # for the 11 mm arris. The real ground and ramp stay unchanged.
        walk=floor_block(obj)
        tri=walk['p'][walk['f']]
        normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        keep=np.abs(normals[:,2])>.275*np.linalg.norm(normals,axis=1)
        keep&=np.abs(normals[:,2])>.000006
        batch.mesh(k,'Street',obj,128)
        if keep.any():batch.mesh(k,'Walk',pk.choose(walk,np.flatnonzero(keep),np.zeros(3)),128)
        if j%250==0:pk.log('Kerb cells',j)
    segment=np.linalg.norm(data['p'][data['nxt'][current]]-data['p'][current],axis=1)
    tol=abs(data['h']-data['base'])
    near=data['drop'][current]<1.21
    stats=dict(metres=round(float(segment.sum()),3),runs=int(len(current)),
              maxHeight=round(float(tol.max()),4),atCrossing=round(float(tol[current[near]].max()),4),
              rampKnots=int(near.sum()),approach='Geometry inferred between mapped points; variable widths are reconstruction.')
    batch.publish(extra=stats)
    print(stats)
if __name__=='__main__':
    if '--reuse'not in sys.argv:edges()
    if '--bake'in sys.argv:bake()
