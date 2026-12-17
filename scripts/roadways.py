"""Create lane geometry from surveyed carriageways. Curves are UE north, east in metres.
At each end of the bridge, the sources are continued around the square and the
Westminster Bridge Road one-way streets, instead of wrapping on the bridge.
"""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation as Rot
from scipy.spatial import cKDTree
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from circulation import R,rd,write,items,metadata,streams,groups,store,tr,periodic,unit,curve,ease,scene
import json,csv,shutil
WB=np.array([-338.32,-37.])
axis=np.array([np.sin(-.0184),np.cos(-.0184)])
left=np.array([axis[1],-axis[0]])
def wb(x,y):
    return WB+np.outer(x,axis)+np.outer(np.broadcast_to(y,np.shape(x)),left)
def street_plane(xy):
    # Same datum offsets as the Blender project's western bank. Outside
    # the resampled DTM (east bank) the project uses a constant datum.
    with np.load(Path('D:/伦敦复刻/build/bng_tin.npz')) as src:
        W,N,H=(src[k] for k in 'xyd')
    x,y=xy[:,1],xy[:,0]
    i=np.clip(np.searchsorted(W,x)-1,0,len(W)-2)
    j=np.clip(np.searchsorted(N,y)-1,0,len(N)-2)
    u=np.clip((x-W[i])/(W[i+1]-W[i]),0,1)
    v=np.clip((y-N[j])/(N[j+1]-N[j]),0,1)
    g=np.minimum(u,v)
    d=(1-np.maximum(u,v))*H[j,i]+(u-g)*H[j,i+1]+(v-g)*H[j+1,i]+g*H[j+1,i+1]
    return np.where((x>W[0])&(x<W[-1])&(y>N[0])&(y<N[-1]),d,0)+np.where(x<0,5.198,5.178)
def bridge_z(x):
    a=np.abs(x);run=np.where(x<0,297.41,269.15)
    return np.where(a<124.4,10.57-1.82*(x/124.5)**2,np.interp(124.36,[0,125],[10.57,8.74])+
       (a-124.36)/(run-124.36)*(np.where(x<0,5.12,5.10)+.041-8.754))+.016
def shapes():
    # Join two measured direction vectors. Three concentric routes share the bridge.
    # Hand-fitted OSM metre coordinates use (east,north) at junctions.
    east=np.array([(236,-337),(248,-337.0),(258,-339.3),(274,-349.5),(290,-362.3),(304,-370),
       (315,-371.6),(327,-364.9),(335,-359.5),(354,-345.7),(365,-339.3),(376,-333.1),
       (383,-333.2),(389,-339.4),(389,-346.8),(383,-352.3),(373,-351.1),(366,-351.4),
       (358,-355.6),(336,-372.5),(326,-379.7),(317,-383),(307,-381.8),(300,-377),
       (292,-369.4),(274,-357.6),(259,-347.8),(246,-345.7),(235,-345.8)])[:,::-1]
    west=np.array([(-325,-336.7),(-332.6,-338.6),(-338.3,-345),(-340,-354),(-340,-380),
       (-341,-392),(-346,-406),(-353,-414),(-365,-416.4),(-394,-416.2),(-408,-415.7),
       (-422,-411),(-430,-404),(-433.5,-391),(-433.2,-364),(-432,-349),(-427,-336),
       (-419,-329),(-408,-324),(-392,-325.1),(-377,-326.5),(-357,-328),(-342,-328.3),(-329,-328.8)])[:,::-1]
    s=np.linspace(-276,260,90)
    mid=np.vstack((wb(s,3.196),east,wb(s[::-1],-3.196),west))
    l,b=curve(mid,4.27)
    samples=b(np.arange(0,l,.32));forward=unit(b(np.arange(0,l,.32),1))
    Q=(samples-WB)@axis
    across=(samples-WB)@left
    lanes={}
    normal=np.column_stack([forward[:,1],-forward[:,0]])
    for lane,offset in [('bus',1.585),('car',-1.585),('cycle',4.583)]:
        # Cycling paths pull in at the tightest curves.
        narrow=ease((Q-242)/36)+ease((-Q-263)/39)
        side=offset if lane!='cycle' else (4.583-.28*np.minimum(1,narrow))[:,None]
        xy=samples+normal*side
        def nudge(e,n,r,d):
            nonlocal xy
            w=np.exp(-np.sum((xy-[n,e])**2,axis=1)/(r*r))
            xy+=normal*(d*w)[:,None]
        nudge(331.5,-377.8,10.,.81)
        if lane!='cycle':nudge(304.8,-371.7,7.4,.69 if lane=='car' else .38)
        nudge(304,-366.1,9.,.48 if lane=='cycle' else -.33 if lane=='bus' else -.18)
        nudge(385.,-349.5,12.,1.28 if lane=='bus' else 1.32 if lane=='car' else 2.2)
        if lane=='car':nudge(387.2,-347.5,4.8,.74)
        if lane=='bus':nudge(390.5,-349.,4.4,.57)
        nudge(290,-363.,12.,.82)
        nudge(289,-365.8,12.,.82)
        nudge(252.2,-349.7,9.,-1.67 if lane=='cycle' else -1.09)
        if lane=='cycle':
            nudge(339.,-355.,23.,-1.19)
            nudge(360.,-336.,9.,-.80)
            nudge(276.,-365.,9.,-.8)
            nudge(-328.,-342.,12.,-.8)

        elif lane in ('bus','car'):
            nudge(335.,-357.,17.,-.52)
            nudge(359.,-340.,8.,-.45)
            nudge(278.,-363.,7.,-.47)
        raw=street_plane(xy)
        weight=ease((np.where(Q<0,297.4,269.15)-np.abs(Q))/13)*ease((12.8-np.abs(across))/2.3)
        deck=bridge_z(Q)-(lane=='cycle')*.007
        z=raw*(1-weight)+deck*weight
        lanes[lane]=np.column_stack([xy,z])
    # Whitehall has two offset carriageways, separated by the Cenotaph and islands.
    # Interpolate actual wheel paths so turn-ins honour all the central islands.
    paths=[]
    for sign in (1,-1):
        M=[]
        for key in groups['72']:
            if 'Whitehall' not in key:continue
            j=items.index(key)
            p=tr[j,:,:3]*.01
            if sign*(p[-1,0]-p[0,0])>0:M.append(p)
        p=np.concatenate(M);p=p[np.argsort(p[:,0])]
        x=np.arange(-275 if sign>0 else -248,137,.72)
        e=np.interp(x,p[:,0],p[:,1])
        if sign>0:paths.append(np.column_stack([x,e]));paths.append(np.array([[143,-390.65],[149.16,-388.0],[150.1,-382.3],[145.1,-378.1]]))
        else:
            paths.append(np.column_stack([x,e])[::-1])
            paths.append(np.array([[-262,-335.7],[-276,-336.4],[-282,-338.6],[-284.6,-344.3],[-281.3,-350.3]]))
    l,b=curve(np.vstack(paths),2.3)
    xy=b(np.arange(0,l,.32))
    lanes['hall']=np.column_stack([xy,street_plane(xy)])
    return lanes
def ground_check(lanes):
    import contacts
    contacts.init()
    for lane,q in lanes.items():
        p=q[:,:2];heading=unit(np.roll(p,-2,axis=0)-np.roll(p,2,axis=0))
        side=np.column_stack([heading[:,1],-heading[:,0]])*(.39 if lane=='cycle' else 1.31 if lane in ('bus','hall') else .99)
        floor=contacts.trace(q+[0,0,.36],q-[0,0,.5])
        ok=(floor[:,0]>=0)&(np.abs(floor[:,3])>.58)
        delta=.36-.86*floor[:,0]
        high=np.zeros(len(p),bool)
        for offset in np.linspace(-1,1,13):
            u=side*offset
            a=q.copy();a[:,:2]+=u
            r=contacts.trace(a+[0,0,.32],a+[0,0,1.84 if lane in ('cycle','car') else 4.36])
            h=contacts.trace(a+[0,0,.81],np.roll(a,-2,axis=0)+[0,0,.81])
            high|=(r[:,0]>=0)|(h[:,0]>=0)
        print('Ground',lane,len(p),'clear',int(ok.sum()),'height',np.percentile(delta[ok],[1,50,99]).round(3),'walls',high.sum())
        for desc,flags in [('hit',high),('miss',~ok | (np.abs(delta)>.23))]:
            indices=np.flatnonzero(flags)
            if not len(indices):continue
            parts=np.split(indices,np.where(np.diff(indices)>3)[0]+1)
            print(lane,desc,[(len(ix),[round(float(a),1) for a in q[ix[len(ix)//2],[1,0,2]]]) for ix in parts[:12]])
        # Road collision includes kerbs and footpaths, so only remove small grade mismatches.
        bias=np.where(ok&(np.abs(delta)<.23),delta+.016,0.)
        q[:,2]+=gaussian_filter1d(bias,2.4,mode='wrap')
    contacts.lib.th_end()
if __name__=='__main__':
    lanes=shapes()
    ground_check(lanes)
    np.savez(R/'analysis'/'carriageways.npz',**lanes)

class Lane:
    def __init__(self,tag,positions):
        self.tag=tag
        self.length,self.route=curve(positions)
        self.speed={'cycle':4.816,'bus':5.05,'car':6.011,'hall':3.182}[tag]
        self.period=self.length/self.speed
        self.life=periodic(self.period,14 if tag!='hall' else 12)/self.period
        self.used=[]
        self.d=np.arange(0,self.length,.13)
        self.tree=cKDTree(self.route(self.d)[:,:2])
    def near(self,xy):
        gap,i=self.tree.query(xy[:2]);u=self.d[i]
        u+=np.dot(xy[:2]-self.route(u)[:2],self.route(u,1)[:2])
        return gap,u%self.length
    def allocate(self,xy=None,clearance=13):
        a=np.sort(self.used)
        if xy is not None:
            gap,q=self.near(xy)
            if len(a):
                delta=np.abs(a-q)
                if np.minimum(delta,self.length-delta).min()<clearance:q=None
        else:q=None
        if q is None:
            dist=np.diff(np.r_[a,a[0]+self.length]);j=np.argmax(dist)
            q=(a[j]+dist[j]*.5)%self.length
        self.used.append(q);return q
    def transforms(self,start):
        dist=self.length*self.life
        p=self.route(start+dist)
        f=unit(self.route(start+dist+.82)-self.route(start+dist-.82))
        if self.tag=='cycle':f[:,2]=0;f=unit(f)
        x=unit(np.column_stack([f[:,1],-f[:,0],f[:,0]*0]))
        z=np.cross(x,f)
        orientation=Rot.from_matrix(np.stack((x,f,z),axis=2))
        return p*100,orientation
    def attach(self,root,ids,start):
        parent=items.index(root)
        position,orientation=self.transforms(start)
        idx=int(np.flatnonzero(tr[parent,:,7]>.5)[0])
        q0=Rot.from_quat(tr[parent,idx,3:7]).inv()
        for j in ids:
            offset=q0.apply(tr[j,idx,:3]-tr[parent,idx,:3])
            rotation=q0*Rot.from_quat(tr[j,idx,3:7])
            if items[j].startswith(('Axle','700c')):
                nxt=q0*Rot.from_quat(tr[j,idx+1,3:7])
                diff=(nxt*rotation.inv()).as_rotvec()
                # Match angular displacement from the surveyed axle and close on a full turn.
                diameter=2*(.343 if items[j].startswith('700c') else float(items[j].split('• ')[1].split(' m')[0]))
                turns=round(self.length/(np.pi*diameter))
                angle=2*np.pi*turns*(self.life-self.speed*idx/24/self.length)
                rotation=Rot.from_rotvec(np.outer(angle,unit(diff)))*rotation
            p=position+orientation.apply(offset)
            q=(orientation*rotation).as_quat()
            scale=np.repeat(tr[j,idx:idx+1,7:],len(p),axis=0)
            store(j,np.column_stack([p,q,scale]),self.period,parent,4)
    def single(self,index,xy):
        u=self.allocate(xy)
        p,q=self.transforms(u)
        store(index,np.column_stack([p,q.as_quat(),np.ones((len(p),3))]),self.period,index,4)

def dispatch(lanes):
    later=[]
    for family in ['72','76']:
        for root,ids in groups[family].items():
            j=items.index(root)
            p=tr[j,0,:3].astype('d')*.01
            side=abs((p[:2]-WB)@left)
            k='hall' if 'Whitehall' in root else 'cycle' if family=='76' else 'bus' if side>3 else 'car'
            lane=lanes[k]
            if tr[j,0,7]>.1:
                gap,u=lane.near(p)
                assert gap<1.2,(root,k,p,gap)
                lane.attach(root,ids,lane.allocate(p))
            else:later.append((lane,root,ids))
    return later
def enlist(lanes,inputs,dst):
    # Promote only district cars in the continuation lanes. All 831 source cars
    # remain accounted for, with no copy of a moving car left in the road.
    m=rd(inputs/'map.json');pop=rd(inputs/'Survey'/'Population.json')
    with (inputs/'crosswalk.csv').open(encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    types={r['UE static mesh']:r for r in rows if r['Blender collection'].startswith('73 ')}
    by_object={(r['UE cell'],r['UE static mesh']):r for r in rows if r['Blender collection'].startswith('73 ')}
    parked=0;queue=[];empty=set()
    for actor in m['actors']:
        for c in actor['components']:
            mesh=c['mesh']
            if mesh not in types:continue
            row=by_object[actor['label'],mesh];keep=[]
            for j,at in enumerate(c['items']):
                xy=np.array(at[:3])*.01
                name=row['Blender name'].split('   ×')[0]
                gap,k=min((l.near(xy)[0],k) for k,l in lanes.items())
                if gap>4.36:
                    keep.append(at);parked+=1;continue
                mark=dict(row)
                mark['UE cell']='Moving';mark['Count']='1';mark['Index within component']='0'
                mark['Blender name']=f"{row['Blender name']} · {row['UE cell']}[{j}]"
                queue.append((gap,k,mesh,xy,name,at,mark))
            c['items']=keep;row['Count']=str(len(keep))
        actor['components']=[c for c in actor['components'] if c['items']]
        if not actor['components']:empty.add(actor['label'])
    assert parked+len(queue)==831
    report=[]
    for gap,k,mesh,xy,name,at,mark in sorted(queue,key=lambda a:a[0]):
        if 'double deck' in name:k='bus'
        if k=='cycle':k='bus'
        index=len(items)+len(report)
        lanes[k].single(index,xy)
        pop['instances'].append(dict(id=mesh,name=mark['Blender name'],family='73',role='follow',at=at,pivot=at[:3],track=index,distance=285))
        report.append(dict(track=index,name=name,old=at,lane=k,pose0=streams[index][0,:].tolist()))
        rows.append(mark)
    m['actors']=[a for a in m['actors'] if a['label'] not in empty]
    rows=[r for r in rows if int(r['Count'])>0]
    with (dst/'crosswalk.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    pop['streamCount']=len(items)+len(report)
    write(dst/'Survey'/'Population.json',pop)
    write(dst/'dynamic.json',dict(meshes=sorted({u['id'] for u in pop['instances']})))
    write(dst/'map.json',m)
    write(dst/'new_traffic.json',dict(district_static=parked,moving=report,removed_empty_cells=sorted(empty)))
    print('District',parked,'stationary,',len(queue),'circulating,',len(m['actors']),'cells')
def activate(inputs,dst):
    with np.load(R/'analysis'/'carriageways.npz') as data:
        lanes={k:Lane(k,data[k])for k in data}
    delayed=dispatch(lanes)
    enlist(lanes,inputs,dst)
    for lane,root,ids in delayed:lane.attach(root,ids,lane.allocate())
    out={}
    for k,l in lanes.items():
        a=np.sort(l.used)
        distances=np.diff(np.r_[a,a[0]+l.length])
        row=dict(agents=len(a),length_m=round(l.length,2),period_s=round(l.period,2),spacing_m=[round(float(g),2) for g in np.percentile(distances,[0,50,100])])
        print(k,row);out[k]=row
        assert float(distances.min())>=12.0
    return out
