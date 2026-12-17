import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Sightseeing launch with the existing Waterloo River Cruises hull, deck, labels and lights.
Test an oriented hull sweep against the original traffic trajectories, pier and buoys."""
from ridecheck import *
from moving import MotionPack
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from surgery import Refit,query,material
import math
CENTER=HOME.p[[1,0]]
LENGTH=15.55;BEAM=4.49
def trackdata():
    pop=read(FROZEN/'Survey/Population.json')
    with open(FROZEN/'Survey/Circulation.bin','rb')as f:
        assert f.read(4)==b'TCL2';f.read(4)
        cs=np.fromfile(f,np.dtype('u4,u4,f4,i4,i4'),pop['streamCount'])
        v=np.fromfile(f,'<f4').reshape(-1,10)
    def track(i):
        start,n=cs[i].tolist()[:2]
        return v[start:start+n]
    return pop,track
def loop():
    def tangent(d):return HOME.world(0,d,0)[[1,0]].tolist()
    control=[tangent(0),tangent(16),tangent(36),tangent(60),tangent(80),[49,51.5],[68,45.1],[75.3,28],[68.55,10.9],[51,4.6],[21,4],[-26,2.7],[-92,-1.3],[-132,-4.99],[-161,-6.28],[-174.2,-1.42],[-179.73,11.56],[-174.1,24.4],[-161,29.49],tangent(-78),tangent(-34),tangent(-18),tangent(0)]
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(control,axis=0),axis=1))]
    straight=np.array([cos(HOME.a),-sin(HOME.a)])
    f=CubicSpline(d,control,bc_type=((1,straight),(1,straight)))
    # Use an exactly straight tangent from the first to the last pile. Even a shallow
    # spline overshoot can put the stern into the rubber fenders alongside the pontoon.
    sN=np.linalg.norm(np.array(tangent(80))-CENTER);sS=78.
    iN=control.index(tangent(80));iS=control.index(tangent(-78))
    d1=d[iN:iS+1]-d[iN];f1=CubicSpline(d1,control[iN:iS+1],bc_type=((1,straight),(1,straight)))
    d=np.array([0.,sN+d1[-1]+sS])
    def f(t,der=0):
        r=f1(np.clip(t-sN,0,d1[-1]),der)
        a=t<=sN;b=t>=sN+d1[-1]
        r[a]=straight if der else CENTER+t[a,None]*straight
        r[b]=straight if der else CENTER+(t[b,None]-d[-1])*straight
        return r
    u=np.linspace(0,d[-1],24267)
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(f(u),axis=0),axis=1))]
    L=float(dist[-1])
    u=np.interp(np.linspace(0,L,int(L*3)+1),dist,u)
    t=f(u,1);t=t/np.linalg.norm(t,axis=1)[:,None]
    return L,f(u),t
def sweep(pt,v,fore,aft,width):
    r=np.column_stack([-v[:,1],v[:,0]])
    q=np.stack([pt+v*x+r*y for x,y in [(-aft,-width),(-aft,width),(fore,width),(fore,-width)]],axis=1)
    return sh.polygons(q)
def test():
    L,P,V=loop();pop,track=trackdata()
    ids=sorted(set(int(k['track'])for k in pop['instances'] if k['family']=='71'and np.linalg.norm(np.array(k['at'][:2])*.01-CENTER)<19.4))
    assert ids==[39,40,44,58,59,60,75,76,77],ids
    assert max(np.abs(track(44)[:,:2]*.01-CENTER).flatten())<.0001
    hull=sweep(P,V,LENGTH,LENGTH,BEAM)
    print('length',round(L,2),'min radius',round(1/np.max(np.linalg.norm(np.diff(V,axis=0),axis=1))*L/(len(P)-1),2))
    margins={}
    def check(key,g,limit):
        d=sh.distance(hull,g)
        i=np.argmin(d);print(key,round(d[i],3),'at',P[i].round(1))
        margins[key]=round(float(d[i]),4)
        if d.min()<=limit:print(' ** needs adjustment',P[d<=limit][::90].round(2))
    pier=sh.Polygon([DE.world(x,y)[[1,0]]for x,y in [(-5.04,-46.),(5.,-46.),(5.,46.3),(-5.04,46.3)]])
    check('berth',pier,.019)
    for k in [43,45,81]:
        t=track(k);pt=t[:,:2]*.01
        yaw=Rotation.from_quat(t[:,3:7]).apply([0,1,0])[:,:2]
        q=sweep(pt,yaw,17.3,17.1,4.86)
        # Each hull expanded along track by at least half a step to cover between-sample motion.
        g=sh.union_all(q[::3])
        check('vessel'+str(k),g,1.7)
    for k in pop['instances']:
        if k['family']=='71'and 'buoy' in k['name'].lower():
            check(k['name'],sh.Point(np.array(k['at'][:2])*.01),1.76)
    b=np.load(ROOT/'build/green/channel.npz');v,u=np.nonzero(b['z']>1.34)
    g=sh.multipoints(np.column_stack((b['y'][v],b['x'][u])))
    check('banks',g,.018)
    o=track(44)[0].tolist()
    return dict(distance=round(L*100,6),home=o[:3],tracks=ids,curve=np.column_stack([P*100,V]).round(6).tolist(),margins=margins)
if __name__=='__main__'and '--test' in sys.argv:test()

def board():
    p=MotionPack('Excursion',['Existing Thames River Cruises hull, tracks, fittings and gangplank in the Blender project. The automatic loop is a playable route, not a scheduled trip.'])
    plan=test()
    for k,dist in plan['margins'].items():
        assert dist>(1.76 if k.startswith(('Fairway','vessel')) else .018)
    clear=Refit();detected=[]
    def pick(b,q,r,drop):
        lo=q.min(1);hi=q.max(1);x,y,z=r.T
        bridge=(lo[:,0]>3.53)&(hi[:,0]<6.19)&(lo[:,1]>7.73)&(hi[:,1]<9.429)&(lo[:,2]>1.331)&(hi[:,2]<2.74)&(b['m']!=material('Rail'))
        lines=(b['m']==material('Mooring line'))&(x>2.98)&(x<6.31)&(np.abs(y)>9.6)&(np.abs(y)<17)
        cleats=(x<4.35)&(x>2.79)&(np.abs(abs(y)-11.446)<.82)&(z>1.36)&(z<2.32)&~lines
        for name,key,mask,n in [('Gate',610,bridge,204),('Warps',611,lines,312),('Bitts',612,cleats,72)]:
            if not mask.any():continue
            assert mask.sum()==n,(name,mask.sum())
            side=-1 if np.mean(y[mask])<0 else 1
            label=name+str(side);detected.append(label)
            # Keep the exact triangles, normals, UVs and material slots of the swept detail.
            # Local coordinates relative to the landward point of rotation.
            at=(5.96,8.599,1.498)if key==610 else (5.786,16.498*side,1.599)if key==611 else (3.,11.446*side,1.64)
            local=HOME.world(*at)
            d=b.copy()
            pts=np.zeros_like(b['p']);pts[b['f'][mask]]=q[mask]
            pts=pts@rotate(HOME.a,'z').T+HOME.p
            d['p']=pts
            v=pk.choose(d,np.flatnonzero(mask),local)
            p.define(label,v)
            p.place(label,Facing(label,local,0.),key,325)
            drop[mask]=True
    clear.alter(HOME,query(['Lines, cleats']),((1,-19,-.6),(7,18,3.43)),'Animate just the Waterloo gangplank, cleats and four mooring lines',pick)
    assert sorted(detected)==['Bitts-1','Bitts1','Gate1','Warps-1','Warps1']
    p.notes=['Retract mooring lines at departure. Raise the boarding plate and lower it at return. Passenger area is the upper deck.','Tested values recorded in the excursion section of the source asset.']
    p.write();clear.save(p.name)
    src=LAYER/(p.name+'.json');j=read(src)
    # Reuse the same model assets as the other sightseeing vessel. They are already registered.
    pop,track=trackdata()
    wake=[dict(i,family='green',name='Excursion wake',at=[*plan['home'],0.,0.,0.,1.,1.,1.,1.],track=-1,local=615)for i in pop['instances'] if i['track']==53]
    assert len(wake)==2
    j['live']+=wake
    j['excursion']=plan
    pk.write(src,j)
    print('Ready',detected)
if __name__=='__main__'and '--test' not in sys.argv:board()
