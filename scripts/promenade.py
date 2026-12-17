"""Build walk cycles on the surveyed public pavement, entirely separate from
the player's route. A coarse line is useful only after both edges and the
turns have survived downhill, shoulder, lintel and kerb tests in UE space.
"""
import sys,json,csv,re,struct,hashlib,math,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from public_sites import *
from civic_register import n,p,t
from math import pi,sin,cos
from scipy.ndimage import gaussian_filter1d
import random
STEPS=.482
FOOT=Site/'routes_people.npz'
MOVE=Site/'Pavement.bin'
def pin(i,u,d):return p[i]+u*t[i]+d*n[i]
def suggestions():
    proposals=[];types=collections.Counter()
    def offer(k,a,b,category,rank,shift=0.,rad=.499):
        delta=b-a;span=np.linalg.norm(delta)
        if span<8.96:return
        e=delta/span;v=np.array([-e[1],e[0]])
        a=a+v*shift
        # Stay within the moving area of this open project.
        if abs(a[0])>2212. or abs(a[1]+251)>1950.:return
        m=math.ceil(span/89.5)
        for j in range(m):
            lo=span*j/m;hi=span*(j+1)/m
            if j:lo+=.862
            if j<m-1:hi-=.862
            proposals.append((k,category,rank,a+lo*e,a+hi*e,rad))
            types[category]+=1
    # Dated busy pedestrian frontages. Combined bidirectional lanes with
    # staggered spacing and exact model-space endpoints, independently tested.
    for wall,start,end,dist,rad in [
       (40432,-1.,28.32,4.65,.713),(40432,-2.,34.437,7.578,.76),
       (40432,-3.,34.237,15.738,.71),(40432,13.,33.047,11.61,.756),
       (40818,29.,83.,3.411,.604),(40818,27.,93.,6.061,.694),
       (40818,28.,69.,9.4,.602),(40818,-22.,22.,7.794,.651),
       (40818,-50.,-12.,4.133,.613),(40818,-28.,23.,11.93,.601),
       (80063,.01,102.,3.249,.534),(80063,1.,83.,6.617,.645),
       (81977,-21.,64.,3.018,.561),(81977,-13.,63.,6.582,.632),
       (32246,4.,36.,3.117,.597),(32246,-3.,31.,6.11,.595),
       (41980,-15.,35.,3.673,.552),(4901,-19.,51.,3.664,.524),
       (66879,-18.,54.,4.11,.578),(67934,-21.,38.,2.771,.478),
       (68465,-7.,18.,2.41,.413)]:
        offer(-wall,pin(wall,start,dist),pin(wall,end,dist),'square',5,rad=rad)
    db=load(A/'public_realm.json')
    for k,info,v in db['way']:
        group=info.get('highway')
        if group not in ('footway','pedestrian','path'):continue
        if info.get('footway')in ('crossing','link','traffic_island')or info.get('area')=='yes':continue
        if info.get('foot')in ('no','private')or info.get('access')in ('private','customers','no','permit')or info.get('covered')=='yes':continue
        if info.get('bridge')=='yes' or info.get('tunnel')in ('yes','building_passage') or info.get('layer','0')not in ('0','ground'):continue
        if group=='footway' and info.get('footway')=='sidewalk':group='sidewalk'
        line=sh.LineString(v).simplify(.412,preserve_topology=False)
        if line.length<9.512:continue
        cut=np.asarray(line.coords)
        for a,b in zip(cut,cut[1:]):
            if np.max(abs(b-a))>420:continue
            rank=3 if group=='pedestrian'else 2 if group=='sidewalk'else 1
            centre=(a+b)*.5
            if abs(centre[0]+145.)<514 and abs(centre[1]+194)<553:continue
            offer(k,a,b,group,rank,rad=.551 if group=='pedestrian'else .473)
    print('Centerline candidates',len(proposals),types,flush=True)
    return proposals
def segments(ps):
    parts={};centres=[];tangent=[];radius=[];tag=[];m=0
    for j,(k,kind,rank,a,b,r)in enumerate(ps):
        count=1+int(np.ceil(np.linalg.norm(b-a)/STEPS))
        e=(b-a)/np.linalg.norm(b-a)
        pts=np.linspace(a,b,count)
        centres.append(pts);tangent.append(e);radius.append(r)
        parts[j]=(m,m+count);m+=count
        tag.extend([j]*count)
    centres=np.vstack(centres);ids=np.asarray(tag,'i')
    print('Samples',len(ids),flush=True)
    e=np.asarray(tangent)[ids]
    r=np.asarray(radius)[ids,None]
    v=np.column_stack((-e[:,1],e[:,0]))
    keep=np.ones(len(ids),bool)
    plots=Plots();ground_heights=np.zeros(len(ids))
    for ix in np.array_split(np.arange(len(ids)),max(1,math.ceil(len(ids)/44251))):
        pos=centres[ix]
        # Reject samples in a massing footprint regardless of floor mesh.
        open0=plots.closest(pos)>r[ix,0]+.456
        keep[ix[~open0]]=False
        ii=ix[open0]
        if not len(ii):continue
        q,ok=floor(centres[ii])
        ground_heights[ii]=q[:,2]
        ok &= head(q)
        for sign in (-1.,1.):
            pt=centres[ii]+sign*r[ii]*v[ii]
            h,hit=floor(pt)
            ok &=hit&(abs(h[:,2]-q[:,2])<.127)&head(h,.145,1.982)
            along=e[ii,::-1]*.302
            normal=v[ii,::-1]*sign
            t0=h.copy();t1=h.copy()
            for j in range(3):
                off=r[ii]+.299 if j==0 else r[ii] if j==1 else r[ii]-.298
                t0[:,:2]=q[:,:2]+normal*off-along;t1[:,:2]=q[:,:2]+normal*off+along
                for z in (.237,1.217):
                    ok &= c.trace(t0+[0,0,z],t1+[0,0,z])[:,0]<0.
            t0[:,:2]=h[:,:2]-.325*normal;t1[:,:2]=h[:,:2]+.325*normal
            ok &= c.trace(t0+[0,0,.372],t1+[0,0,.372])[:,0]<0.
        keep[ii[~ok]]=False
    diff=(np.abs(np.diff(ground_heights))>.13)&(ids[1:]==ids[:-1])
    keep[1:][diff]=False;keep[:-1][diff]=False
    total=[]
    for j,(k,kind,rank,a,b,r0)in enumerate(ps):
        l,h=parts[j]
        inside=keep[l:h]
        edges=np.diff(np.r_[False,inside,False].astype('i1'))
        for low,high in zip(np.flatnonzero(edges==1),np.flatnonzero(edges==-1)):
            if high-low<(19 if rank>3 else 28):continue
            a0=centres[l+low+3];b0=centres[l+high-4]
            total.append((k,kind,rank,a0,b0,r0))
    return total
def perimeter(a,b,r,step=.361):
    l=np.linalg.norm(b-a)
    perimeter=2.*l+2.*pi*r;count=math.ceil(perimeter/step)
    along=(b-a)/l;normal=np.array([-along[1],along[0]])
    s=np.arange(count)*perimeter/count
    u=np.where(s<l,s,np.where(s<l+pi*r,l+r*np.sin((s-l)/r),np.where(s<2*l+pi*r,2*l+pi*r-s,-r*np.sin((s-2*l-pi*r)/r))))
    v=r*(np.cos(np.clip((s-l)/r,0.,pi))-(1-np.cos(np.clip((s-2*l-pi*r)/r,0.,pi)))*-1)
    return a+np.outer(u,along)+np.outer(v,normal),perimeter

def trace_all(paths):
    # Validate all round trips, including the two arcs, at adult eye level.
    checks=collections.Counter()
    results=[]
    for k in range(0,len(paths),445):
        segs=paths[k:k+445];loops=[perimeter(a,b,r) for g,s,rank,a,b,r in segs]
        xy=np.concatenate([q[0]for q in loops])
        end=np.cumsum([len(q[0])for q in loops])
        start=np.r_[0,end[:-1]]
        nxt=np.arange(len(xy))+1;nxt[end-1]=start
        back=np.arange(len(xy))-1;back[start]=end-1
        diff=xy[nxt]-xy[back]
        yaw=np.arctan2(diff[:,1],diff[:,0])
        left=np.stack([-np.sin(yaw),np.cos(yaw)],1)
        normal=np.column_stack([left[:,::-1],np.zeros(len(xy))])
        q,ok=floor(xy)
        ok&=head(q,.167,1.965)
        ok&=np.abs(q[nxt,2]-q[:,2])<.134
        for sign in (-1.,1.):
            h,hit=floor(xy+.224*sign*left)
            ok&=hit&(np.abs(h[:,2]-q[:,2])<.133)&head(h,.22,1.776)
        for z in (.239,.779,1.426):
            z0=q+[0,0,z]
            for side in (-.274,0.,.274):
                edge=z0+side*normal
                ok &= c.trace(edge,edge[nxt])[:,0]<0.
            ok &= c.trace(z0-.319*normal,z0+.319*normal)[:,0]<0.
        for j,(l,h)in enumerate(zip(start,end)):
            a=segs[j]
            if not ok[l:h].all():
                checks['rejected']+=1;continue
            # Gentle terrain motion only. Do not smooth a stair step into
            # the next pedestrian's path or move horizontal VAT root positions.
            pts=q[l:h].copy()
            feet=pts[:,2].copy()
            pts[:,2]=np.clip(gaussian_filter1d(feet,.811,mode='wrap'),feet-.009,feet+.017)+.009
            checks['approved']+=1
            results.append((*a,pts,loops[j][1]))
    print('Physical checks',checks,flush=True)
    return results
def space(roads):
    # All footprints of all accepted loops are disjoint at rest, including
    # the two turning ends. There is no untested shortcut through buildings.
    shapes=[sh.LineString(np.vstack([q[-2][:,:2],q[-2][:1,:2]]))for q in roads]
    kd=sh.STRtree(shapes);x,y=kd.query(shapes,predicate='dwithin',distance=.723)
    conflict=collections.defaultdict(set)
    for j,k in zip(x.tolist(),y.tolist()):
        if j!=k:conflict[j].add(k)
    blocked=set()
    priority=sorted(range(len(roads)),key=lambda j:(-roads[j][2],-roads[j][-1],roads[j][0]))
    chosen=[]
    for j in priority:
        if j in blocked:continue
        blocked.update(conflict[j]);chosen.append(roads[j])
    return chosen

def plan(recut=False):
    floor_init(False)
    src=Site/'pavement_segments.json'
    if recut or not src.exists():
        paths=segments(suggestions())
        src.write_text(json.dumps([[k,s,rank,a.tolist(),b.tolist(),r]for k,s,rank,a,b,r in paths],separators=(',',':')))
    else: paths=[(k,s,rank,np.array(a),np.array(b),r)for k,s,rank,a,b,r in json.loads(src.read_text())]
    all_roads=trace_all(paths)
    roads=space(all_roads)
    print('Chosen',len(roads),'length',sum(q[-1] for q in roads),collections.Counter(q[1] for q in roads))
    print('Special:',[(k,round(l,2))for k,s,rank,a,b,r,g,l in roads if k<0])
    np.savez(FOOT,keys=np.array([r[0]for r in roads],'<i8'),kinds=np.array([r[1]for r in roads]),
             lens=np.array([r[-1]for r in roads]),starts=np.cumsum([0]+[len(r[-2])for r in roads]),
             xyz=np.concatenate([r[-2]for r in roads]).astype('<f4'))
    return roads

MODELS=[534,535,536,546,553,554,560,565,566,569,570,579]
MPS=[1.142,1.142,1.142,1.146,1.145,1.145,1.113,1.113,1.096,1.034,1.034,1.134]
def separation(k,s,e,north):
    if k==-40432:return 6.28
    if k in (-40818,-81977,-80063):return 9.27
    if k==-32246:return 11.85
    if k in(-67934,-68465):return 40.9
    if k<0:return 20.32
    if -1181<e<218 and 393<north<1446:return 13.83 if s=='pedestrian' else 25.12 if s=='sidewalk' else 35.
    if 490<e<1499 and -811<north<650:return 18.8 if s=='pedestrian'else 29.8
    if -1478<e<-889 and -1246<north<-502:return 24.1 if s=='pedestrian'else 39.7
    return dict(sidewalk=48.27,pedestrian=22.47,footway=58.34,path=71.33)[s]
def bake():
    db=np.load(FOOT)
    xyz=db['xyz'].astype('f8')
    runs=[];actors=[];path=[];records=[]
    points=0;protected=0
    def add(loop,k,s,points):
        e,north=loop[:,1].mean(),loop[:,0].mean()
        l=np.linalg.norm(np.diff(np.vstack((loop[:,:2],loop[:1,:2])),axis=0),axis=1)
        assert .27<l.min()and l.max()<.372,(l.min(),l.max(),k)
        L=l.sum()
        rnd=random.Random('%s:%d:%d'%(k,int(north*10.),int(e*10.)))
        qty=math.floor(rnd.random()+L/separation(k,s,e,north))
        if qty<1:return 0
        speed=rnd.uniform(1.054,1.137)
        cushion=max(.8,min(2.69,L/qty*.76))
        spaces=np.array([rnd.uniform(.284,1.96)for _ in range(qty)])
        spaces*= (L-cushion*qty)/spaces.sum()
        phases=(rnd.random()+np.cumsum(spaces+cushion)/L)%1.
        edges=loop[:,:2]-[north,e]
        radius=math.sqrt((edges**2).sum(axis=1).max())+.18
        runs.append(struct.pack('<IIIIf3f',points,len(loop),len(actors),qty,speed/L,north*100,e*100,radius*100))
        path.append(loop)
        available=[]
        row=[]
        for phase in phases:
            if not available:
                available=list(range(12));rnd.shuffle(available)
                if row and row[-1]==available[-1]:available=available[1:]+available[:1]
            j=available.pop();row.append(j)
            actors.append(struct.pack('<Iff',MODELS[j],phase,speed/MPS[j]))
        records.append(dict(reference=int(k),road=s,people=qty,east=round(e,3),north=round(north,3),length=round(L,3),max_radius=round(radius,3),speed=round(speed,3)))
        return len(loop)
    for k,s,j,h in zip(db['keys'],db['kinds'],db['starts'],db['starts'][1:]):
        points+=add(xyz[j:h],int(k),str(s),points)
    assert points==sum(map(len,path)) and max(q['max_radius']for q in records)<48.
    with MOVE.with_suffix('.temp').open('wb')as f:
        f.write(struct.pack('<4sIII',b'PW02',len(runs),len(actors),points))
        f.write(b''.join(runs));f.write(b''.join(actors))
        f.write((np.vstack(path)*100.).astype('<f4').tobytes())
    MOVE.with_suffix('.temp').replace(MOVE)
    with (Site/'walkers.csv').open('w',newline='',encoding='utf-8-sig')as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    info=dict(segments=len(runs),people=len(actors),samples=points,
            km=round(sum(q['length']for q in records)*.001,3),
            max_radius=max(q['max_radius']for q in records),sha256=hashlib.sha256(MOVE.read_bytes()).hexdigest(),
            basis='Simulated pedestrian activity. Public footways, surveyed frontages and checked ground samples. Not a pedestrian count.')
    pk.write(Site/'pedestrians.json',info,True)
    print(info)
    return info

def stage(root):
    import shutil
    data=pk.read(Site/'pedestrians.json')
    assert data['sha256']==hashlib.sha256(MOVE.read_bytes()).hexdigest()
    f=root/'Survey'/'Population.json'
    pop=pk.read(f)
    tracks={q['track']:q['id'] for q in pop['instances'] if q['family']=='75'and q['track'] in MODELS}
    assert len(set(tracks.values()))==12
    pop['streetPopulation']=data['people']
    pk.write(f,pop)
    shutil.copy2(MOVE,f.with_name(MOVE.name))
    for name in ('walkers.csv','pedestrians.json'):shutil.copy2(Site/name,root/name)

if __name__=='__main__':
    if '--arrange'in sys.argv:plan('--recut'in sys.argv)
    bake()
    if '--stage'in sys.argv:stage(c.B)
