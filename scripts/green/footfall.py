import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Change population only on the promenade and public streets in Green.
A survey anchor owns a whole person and any handheld item, never half a body.
Keep passing paths intact at the boundary. No global chance per frame."""
from core import *
from collections import defaultdict,Counter
from locality import StreetBook,position,buf
from functools import lru_cache
import csv
def inactive(q):
    rows=[r for r in q.raw if r[7]=='Crowd'and sh.contains_xy(domain(),r[13][1]*.01,r[13][0]*.01)]
    sources={r[10]for r in rows}
    names={}
    for c in csv.reader(open(q.src/'crosswalk.csv',encoding='utf8')):
        if c[1]in sources:names[c[1]]=c[4].split('×')[0].strip()
    @lru_cache(None)
    def hull(g):
        from scipy.spatial import ConvexHull
        p=buf(g)['p']
        return p[ConvexHull(p[:,:2]).vertices]
    ls=[];objects=Counter()
    for r in rows:
        g,t=r[10],r[13];key=names[g].split(' • ')[0].split(' ')[0]
        assert key in ['Londoner','Passenger','Observer','Shelter','EOS','Umbrella'] and not r[11],(key,r[11])
        prop=key in ['EOS','Umbrella']
        lag=position(t,hull(g))
        a=np.array(t[:2][::-1])*.01
        assert sh.contains_xy(domain(),*a)
        assert np.max(np.linalg.norm(lag[:,:2]-a,axis=1))<1.4
        objects[key]+=1
        ls.append(dict(actor=r[6],mesh=g,transform=t,personAnchor=True,reason='Promenade props' if prop else 'Static street figure'))
    assert objects['Observer']==objects['EOS'] and objects['Shelter']==objects['Umbrella']
    return ls,len(ls)-objects['EOS']-objects['Umbrella'],dict(objects)
def evaluate():
    q=StreetBook('skylark')
    retired,total,counts=inactive(q)
    d=read(q.src/'Survey/Population.json')
    with (q.src/'Survey/Circulation.bin').open('rb')as f:
        _,n=np.fromfile(f,'I',2)
        c=np.fromfile(f,'<u4,<u4,<f4,<i4,<i4',int(n))
        poses=np.fromfile(f,'<f4').reshape(-1,10)
    covered=defaultdict(list);body={};seats=defaultdict(list)
    from outlets import green_shops
    stores=green_shops()
    for key,t in enumerate(d['instances']):
        if t['family']=='74' and t['role']=='level':
            seats[tuple(t['pivot'])].append(key)
        if t['family']!='75':continue
        i=int(t['track'])
        off,k,period,parent,kind=c[i]
        if t['name'].startswith('Umbrella'):
            covered[int(parent)].append(i); continue
        assert i==parent
        p=poses[off:off+k,:3][:,[1,0,2]]*.01
        inside=sh.contains_xy(domain(),p[:,0],p[:,1])
        speed=np.linalg.norm(np.diff(p,axis=0)[:,:2],axis=1)*k/period
        points=p[::5]
        cells=set(map(tuple,np.floor(points[:,:2]/7.).astype(int)))
        speed_bad=(speed<.48)|(speed>2.)
        shop=0
        for s in stores:
            if np.linalg.norm(s.door.p-p[len(p)//2])>90.:continue
            local=s.door.local(points)
            shop+=int(((abs(local[:,0])<s.opening*.57)&(np.abs(local[:,1])<.53)&(abs(local[:,2])<.6)).sum())
        body[i]=dict(cells=cells,rate=inside.mean(),rep=t['id'],speed=np.median(speed),bad=float(speed_bad.mean()),entrance=shop)
    assert set(covered)<=set(body)
    # Protect every path outside or crossing the boundary so nobody vanishes while walking.
    roots=set(body);fixed={i for i,b in body.items()if b['rate']<1.}
    active=set(fixed);seen=Counter();used=Counter();near=set()
    for i in fixed:
        seen.update(body[i]['cells']);used[body[i]['rep']]+=1
    def benefit(i):
        b=body[i]
        novelty=sum(1./(1.+seen[v])**1.9 for v in b['cells'])
        return novelty/np.sqrt(len(b['cells']))-.29*used[b['rep']]-b['bad']*4.-min(5.,b['entrance']*.34)
    original=total+sum(b['rate']for b in body.values())
    want=round(original*.10)
    while sum(body[i]['rate'] for i in active)<want-.33:
        i=max(sorted(roots-active),key=benefit);active.add(i)
        seen.update(body[i]['cells']);used[body[i]['rep']]+=1
    skip=roots-active
    assert not (skip&fixed)
    withdrawn=skip.union({j for i in skip for j in covered[i]})
    # Keep approximately one visitor on every second cabin. Do not remove the cabin itself.
    keep=[]
    for j,(pivot,v)in enumerate(sorted(seats.items())):
        if j%2==0:keep.append(v[(j*13+3)%len(v)])
    assert len(seats)==32
    seated=[j for v in seats.values()for j in v]
    report=dict(still=total,components=counts,activeTracksBefore=len(roots),greenMeanBefore=round(original,2),greenMeanAfter=round(sum(body[i]['rate']for i in active),2),
        protectedCrossings=int(sum(0.<b['rate']<1. for b in body.values())),newWalkingTracks=len(active),keptCabinOccupants=len(keep),
        speedRange=[round(float(f(body[i]['speed']for i in active)),2)for f in (min,max)],allLanesIntact=True)
    assert all(body[i]['speed']>.82 for i in active)
    print(report)
    layer=dict(name='Footfall',source=['Source street tracks, linear speed, footprint intersection, signs and placements only.'],actors=[],meshes=[],triangles={},crosswalk=[],tests=[],
           notes=[report],lamps=[],retiredInstances=retired,
           casual=dict(skip=sorted(withdrawn),cabin=sorted(set(seated)-set(keep)),keep=keep))
    pk.write(LAYER/'Footfall.json',layer)
    pk.write(ROOT/'build/green/footfall.json',dict(report=report,protected=sorted(fixed),passers=sorted(active),dropped=sorted(skip)))
if __name__=='__main__':evaluate()
