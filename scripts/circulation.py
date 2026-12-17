"""Derive seamless traffic, tides, flight and human cycles from the 1,584 source key samples.

Coordinates are UE cm and XYZW except where an explicit curve in metres is used.
The exported Life.bytes remains available as the source take (-THReplay).
"""
import numpy as np, math, collections, sys, struct, csv, json, hashlib, shutil
from pathlib import Path
from scipy.spatial.transform import Rotation as Rot
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
R=Path(__file__).resolve().parents[1]
rd=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
write=lambda f,a:f.write_text(json.dumps(a,ensure_ascii=False,separators=(',',':')),encoding='utf8')
tr=np.load(R/'raw'/'motion.npy',mmap_mode='r')
items=rd(R/'raw'/'tracks.json')['items']
scene=rd(R/'raw'/'scene.json')
groups=collections.defaultdict(lambda:collections.defaultdict(list))
for a in scene['scene']:
    if a['track']>=0:groups[a['layer'].split()[0]][a['root']].append(a['track'])
end=(tr.shape[1]-1)/24
streams={}
metadata={}
boat_paths={}
def periodic(duration,rate):
    return np.arange(round(duration*rate))*duration/round(duration*rate)
def ease(x):
    y=np.clip(x,0.,1.);return y*y*(3.-2.*y)
def unit(x):
    return x/np.maximum(1.e-12,np.linalg.norm(x,axis=-1,keepdims=True))
def sample(idx,time):
    frame=np.clip(time*24,0,tr.shape[1]-1)
    i=frame.astype(int);w=(frame-i)[:,None]
    a=tr[idx,i].astype('d');b=tr[idx,np.minimum(i+1,tr.shape[1]-1)].astype('d')
    b[np.sum(a[:,3:7]*b[:,3:7],axis=1)<0,3:7]*=-1.
    v=a*(1-w)+b*w
    v[:,3:7]=unit(v[:,3:7])
    return v
def store(i,v,period,root,category):
    assert i not in streams and len(v)>1 and v.shape[1]==10 and np.all(np.isfinite(v))
    assert np.min(np.linalg.norm(v[:,3:7],axis=1))>.99
    v=v.astype('<f4')
    if i<len(tr):
        # The reference take and the extended tracks share the same pose at t=0.
        delta=np.linalg.norm(v[0,:3]-tr[i,0,:3])
        spin=(Rot.from_quat(v[0,3:7]).inv()*Rot.from_quat(tr[i,0,3:7])).magnitude()
        if (delta>.15 or spin>.005) and abs(tr[i,0,7])>.05 and category!=4:
            raise RuntimeError(('first frame mismatch',i,delta,spin))
        if category!=4 or (delta<5 and spin<.01):
            v[0]=tr[i,0]
    streams[i]=v
    metadata[i]=(float(period),int(root),int(category))
def pose(v,origin,dest,q):
    v[:,0:3]=q.apply(v[:,0:3]-origin)+dest
    v[:,3:7]=(q*Rot.from_quat(v[:,3:7])).as_quat()
    return v
def yaw(a):return Rot.from_rotvec(np.stack([a*0,a*0,a],axis=-1))
def curve(xy,smooth=0,div=.12):
    """Fit a periodic closed centreline. Return an arc-length retimed spline."""
    xy=np.array(xy,'d')
    if np.linalg.norm(xy[0]-xy[-1])<.001:xy=xy[:-1]
    xy=xy[np.r_[True,np.linalg.norm(np.diff(xy,axis=0),axis=1)>.001]]
    def spline(p):
        p=np.vstack((p,p[0]))
        d=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
        return d[-1],CubicSpline(d,p,bc_type='periodic')
    length,c=spline(xy)
    n=round(length/div)
    points=c(np.arange(n)*length/n)
    if smooth>0:points=gaussian_filter1d(points,smooth*n/length,axis=0,mode='wrap')
    return spline(points)
def crescent(duration,accel,t):
    # Ramp, coast, brake. Position limits and velocities agree at each end.
    t=np.clip(t,0,duration+accel)
    return np.where(t<accel,t*t/(2*accel),np.where(t>duration,duration-(duration+accel-t)**2/(2*accel),t-.5*accel))
def walk_and_rail():
    rng=np.random.default_rng(14451)
    for family in ['70r','75']:
        train=family=='70r'
        for root,ids in groups[family].items():
            parent=items.index(root)
            if train:
                outbound=tr[parent,0,0]>30000
                length=end;slow=12.8 if outbound else 10.7;dwell=9.4 if outbound else 7.9
            else:
                length=rng.uniform(43.35,end);slow=rng.uniform(.53,1.13);dwell=rng.uniform(.88,1.57)
            leg=length+slow;half=leg+dwell;period=half*2
            t=periodic(period,12)
            local=np.where(t<half,t,t-half)
            play=crescent(length,slow,local)
            at=np.where(t<half,play,length-play)
            if not train:
                angle=(1 if (parent*13)%7<3 else -1)*np.pi*(ease((t-leg+.15)/(dwell+.15))+ease((t-half-leg+.15)/(dwell+.15)))
                turn=yaw(angle)
                base=sample(parent,at)[:,:3]
            for i in ids:
                m=sample(i,at)
                if not train:m=pose(m,base,base,turn)
                store(i,m,period,parent,1 if train else 2)
def ticking():
    for j in groups['51']['Elizabeth Tower • 96.3 m']:
        a,b=Rot.from_quat(tr[j,[0,-1],3:7])
        axis=(b*a.inv()).as_rotvec()
        period=43200. if j<5 else 3600.
        t=periodic(period,720/period)
        m=np.tile(tr[j,0],(len(t),1))
        m[:,3:7]=(Rot.from_rotvec(t[:,None]*unit(axis)*2*np.pi/period)*a).as_quat()
        store(j,m,period,j,0)
def buoy(i):
    # Small bobbing or roll. Close only the final two seconds.
    t=periodic(end,12);m=sample(i,t)
    w=ease((t-end+2.1)/2.1)
    m[:,:3]+=w[:,None]*(tr[i,0,:3]-tr[i,-1,:3])
    a,b=Rot.from_quat(tr[i,[0,-1],3:7])
    m[:,3:7]=(Rot.from_rotvec(w[:,None]*(a*b.inv()).as_rotvec())*Rot.from_quat(m[:,3:7])).as_quat()
    store(i,m,end,i,0)
def river():
    # Separate fairways. North/east metres. The bridge centres are around
    # E=-75.6, -36.8, +2.2, +38.9. Keep excursions clear of the piers and berths.
    paths={
    81:(4.175,[[36,-17],[-22,-20.32],[-130,-26.505],[-240,-32.81],[-323,-36.69],[-383,-39.27],[-474,-41],[-511,-42],[-524,-46],[-530,-56],[-530,-65],[-523,-74],[-508,-76.8],[-448,-77],[-350,-75.7],[-313,-73.2],[-283,-62],[-249,-52.7],[-186,-48.5],[-49,-42.7],[24,-47.2],[58,-48.9],[73,-44.2],[78,-34.9],[76,-24.5],[68,-18.8],[55,-16.55]]),
    43:(3.780,[[-213,-79],[-188,-77.304],[-96,-71.056],[-25,-66.25],[-8,-65.55],[5,-70.3],[11,-80],[11,-92],[5,-102],[-6,-106.5],[-53,-107.5],[-110,-107],[-165,-107.6],[-201,-108.5],[-215,-107.4],[-224,-101],[-225,-90],[-221,-82.4]]),
    45:(3.634,[[-524,-3.421],[-463,-2.03],[-380,-.137],[-305,1.57],[-256,2.72],[-245,5.9],[-238,14],[-238,26],[-245,35.3],[-257,39.5],[-282,40.4],[-346,40.2],[-399,39.1],[-493,31.5],[-554,29.7],[-571,27.3],[-580,21],[-582,11],[-578,1.8],[-569,-2.43],[-550,-3.92]])
    }
    for ids in groups['10b'].values():
        for i in ids:buoy(i)
    for name,ids in groups['71'].items():
        ship=next((j for j in ids if j in paths),None)
        if ship is None:
            for i in ids:buoy(i)
            continue
        speed,x=paths[ship];length,route=curve(x)
        period=length/speed;t=periodic(period,9)
        xy=route(t*speed);tangent=route(t*speed,1)
        angles=np.unwrap(np.arctan2(tangent[:,1],tangent[:,0]))
        rot=yaw(angles-angles[0])
        # Repeat the original heave and roll with a closing overlap.
        times=t*(round(period/end)*end)/period%end
        w=ease((times-end+2.0)/2.)
        m=sample(ship,times)
        p=m[:,:3].copy();p[:,:2]=xy*100
        boat_paths[ship]=np.column_stack((xy,unit(tangent)))
        for j in ids:
            q=sample(j,times)
            q[:,:2]-=m[:,:2]
            q[:,2]+=w*(tr[j,0,2]-tr[j,-1,2])
            correction=(tr[j,0,:2]-tr[ship,0,:2])-(tr[j,-1,:2]-tr[ship,-1,:2])
            q[:,:2]+=w[:,None]*correction
            a,b=Rot.from_quat(tr[j,[0,-1],3:7])
            q[:,3:7]=(Rot.from_rotvec(w[:,None]*(a*b.inv()).as_rotvec())*Rot.from_quat(q[:,3:7])).as_quat()
            q=pose(q,np.zeros(3),np.column_stack([p[:,:2],p[:,0]*0]),rot)
            store(j,q,period,ship,3)
    for i,p in boat_paths.items():
        print('Vessel',i,'period',round(metadata[i][0],1),
            'pier crossing E',p[np.abs(p[:,0]+338.32)<.4,1].round(1).tolist(),
            'centreline gap',[(k,round(float(cKDTree(q[:,:2]).query(p[:,:2])[0].min()),1)) for k,q in boat_paths.items() if i<k])
def flight():
    rng=np.random.default_rng(758)
    for name,ids in groups['78'].items():
        body=next(i for i in ids if items[i].startswith('Larus'))
        length=rng.uniform(34,57)
        ab=sample(body,np.array([0.,length]))[:,:3]
        speed=np.linalg.norm(np.diff(ab[:,:2],axis=0))/length
        turn=rng.uniform(3.5,5.6);radius=turn*speed/np.pi
        hand=(1 if body%2==0 else -1)
        half=length+turn;period=2*half
        t=periodic(period,20)
        first=t<half;u=t%half;at=np.where(first,np.minimum(length,u),np.maximum(0,length-u))
        xyz=sample(body,at)[:,:3]
        # Offset the return leg and bank into two continuous U turns.
        forward=unit(ab[1,:2]-ab[0,:2])
        side=np.array([-forward[1],forward[0]])*hand
        angle=np.clip((u-length)/turn,0,1)*np.pi+(~first)*np.pi
        path=xyz.copy()
        path[:,:2]+=radius*(np.sin(angle)[:,None]*forward+(1-np.cos(angle))[:,None]*side)
        # Overfly the bridge girders and masts. Feather up from the source take.
        n=path[:,0]*.01;e=path[:,1]*.01
        gate=ease(np.minimum(t,period-t)/4)
        flyover=np.maximum(ease((98-np.abs(n+338+.0184*(e+37)))/67)*21,
                           ease((106-np.abs(n-275+.425*(e+45)))/72)*33)
        path[:,2]+=gate*np.maximum(0,100*flyover-path[:,2])
        q=yaw(hand*angle)
        for j in ids:
            if j==body:m=sample(j,at)
            else:
                # Keep the original wing beat through the turn. Retime the flap
                # in the bird's frame instead of holding a pose through the arc.
                w=t*round(period/end)*end/period%end
                b=sample(body,w);m=sample(j,w)
                k=Rot.from_quat(sample(body,at)[:,3:7])*Rot.from_quat(b[:,3:7]).inv()
                m=pose(m,b[:,:3],xyz,k)
                blend=ease((w-end+.38)/.38)
                seam=sample(j,np.zeros(1))
                f0=sample(body,np.zeros(1))
                z=Rot.from_quat(sample(body,at)[:,3:7])*Rot.from_quat(f0[:,3:7]).inv()
                target=pose(np.repeat(seam,len(at),axis=0),f0[:,:3],xyz,z)
                target[np.sum(target[:,3:7]*m[:,3:7],axis=1)<0,3:7]*=-1
                m=m*(1-blend[:,None])+target*blend[:,None]
            store(j,pose(m,xyz,path,q),period,body,5)

def metrics():
    report={}
    for typ in sorted({v[-1] for v in metadata.values()}):
        spikes=[];collars=[];count=0;vol=0
        for j,(period,root,category) in metadata.items():
            if category!=typ:continue
            count+=1;v=streams[j];vol+=v.nbytes
            speed=np.linalg.norm((np.roll(v[:,:3],-1,axis=0)-v[:,:3])*(.01*len(v)/period),axis=1)
            spikes.append((float(speed.max()),j,int(np.argmax(speed))))
            collars.append((float(speed[-1]),j))
        row=dict(count=count,mib=round(vol/2**20,2),peak=max(spikes),seam=max(collars))
        print('Group',typ,row);report[typ]=row
    return report
def save(path):
    assert len(streams)==max(streams)+1 and set(range(len(items))).issubset(streams)
    index=0
    with path.open('wb') as f:
        f.write(struct.pack('<4sI',b'TCL2',len(streams)))
        for i in range(len(streams)):
            period,root,kind=metadata[i]
            n=len(streams[i])
            f.write(struct.pack('<IIfii',index,n,period,root,kind))
            index+=n
        for i in range(len(streams)):streams[i].tofile(f)
    print(path,'tracks',len(streams),'keys',index,round(path.stat().st_size/(1<<20),2),'MiB')
