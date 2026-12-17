"""Plan and audit independent walk tests, including locations beyond any guided walk.
The result is a list of sparse targets. The packaged game must find the changing
floor and collide with bodies and street geometry in between. Units are metres
in the UE world axes (north, east, up), unlike the metre east/north Blender grid.
"""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
os.environ["OPENBLAS_NUM_THREADS"]="1"
import contacts as c
from scipy.spatial import cKDTree
from scipy.ndimage import minimum_filter1d
import numpy as np, json
R=c.R
sv=c.rd(R/'build/basin/Survey/Survey.json')
cameras=sv['cameras']
routes=[np.array(r['waypoints'])[:,:4]*.01 for r in sv['routes']]
guides=cKDTree(np.concatenate([q[:,1:3] for q in routes]))
def knot(i,s):
    r=routes[i-1]
    return np.array([np.interp(s,r[:,0],r[:,j])for j in (1,2,3)])
def loc(i):
    return np.array(cameras[i-1]['p'])/100-[0.,0.,1.682]
def flr(p,top=1.09,depth=1.53):
    r=c.trace(p+[0.,0.,top],p-[0.,0.,depth])
    return p[:,2]+top-r[:,0]*(top+depth), (r[:,0]>=0)&(np.abs(r[:,3])>.604)
def rays(P,radius=31,n=180):
    # A geometry-only search for long corridors through this point. The
    # packaged test does not see the ray results, intermediate heights or cells.
    Y=np.arange(n)*np.pi*2/n
    d=np.column_stack((np.cos(Y),np.sin(Y),Y*0))
    side=np.column_stack((-np.sin(Y),np.cos(Y),Y*0))
    z=np.arange(0,radius,.097)
    m=len(z)
    p=(P+d[:,None,:]*z[None,:,None]).reshape(-1,3)
    forward=np.repeat(d,m,axis=0)
    right=np.repeat(side,m,axis=0)
    floor,ok=flr(p)
    p[:,2]=floor
    for v in [-.235,0.,.235]:
        feet=p+right*v
        if v:
            floor2,q=flr(feet,.289,.377)
            ok&=q&(np.abs(floor2-floor)<.242)
        b=feet+[0.,0.,.299]
        ok&=c.trace(b,b+[0.,0.,1.644])[:,0]<0
        for level in [.314,.88,1.273,1.713]:
            a=feet+[0.,0.,level]
            r=c.trace(a,a+forward*(.24 if level<.35 else .43))
            ok&=r[:,0]<0
    # Dense measurements across the shoulder prevent an isolated ray through
    # pickets from classifying an iron fence or a bollard as a clear gate.
    vsteps=np.arange(-.201,.219,.018)
    ids=np.flatnonzero(ok)
    for v in vsteps:
        if not len(ids):break
        a=p[ids]+right[ids]*v+[0.,0.,1.081]
        hit=c.trace(a,a+forward[ids]*.421)[:,0]>=0
        ok[ids[hit]]=False
        ids=ids[~hit]
    for level in [.471,1.495]:
        a=p+[0.,0.,level]
        ok&=c.trace(a-right*.189,a+right*.189+forward*.18)[:,0]<0
        ok&=c.trace(a+right*.189,a-right*.189+forward*.18)[:,0]<0
    clear=ok.reshape(n,m)
    clear[:,1:]&=np.abs(np.diff(floor.reshape(n,m),axis=1))<.249
    lengths=np.cumprod(clear,axis=1).sum(axis=1)
    last=np.maximum(lengths-6,0)
    at=p.reshape(n,m,3)[np.arange(n),last,:]
    length=z[last]
    away=guides.query(at[:,:2])[0]
    best=np.argmax(length+np.roll(length,n//2)+.12*np.minimum(away,40))
    other=(best+n//2)%n
    return p[0].copy(),at,length,away,best,other
def barrier(C):
    n=720;angles=np.arange(n)*2*np.pi/n
    unit=np.column_stack((np.cos(angles),np.sin(angles),angles*0))
    a=C+[0.,0.,1.]
    hits=c.trace(np.broadcast_to(a,unit.shape),a+unit*7)
    normal=hits[:,1:4]
    good=(hits[:,0]>.286)&(np.abs(hits[:,3])<.02)&(np.abs(np.sum(unit*normal,axis=1))>.9987)
    depth=hits[:,0]*7
    order=np.argsort(np.where(good,depth,100.))
    for i in order[:20]:
        if not good[i]:break
        u=unit[i]
        lateral=np.array([-u[1],u[0],0])
        start=C+(depth[i]-1.83)*u
        z,fit=flr(start[None,:],.36,.52)
        if not fit[0]:continue
        start[2]=z[0]
        tests=np.array([start+v*lateral+[0,0,h] for v in [-.35,0,.35] for h in [.44,.95,1.45]])
        m=c.trace(tests,tests+u*2.81)
        if (m[:,0]>.43).all() and np.ptp(m[:,0])<.045:
            return [start,start+u*2.81]
    return None
def make():
    tiles=c.init()
    tests={}
    catalog={}
    def add(label,ps,speed=275,barrier=False):
        pts=np.array(ps)
        length=np.linalg.norm(np.diff(pts[:,:2],axis=0),axis=1).sum()
        guide=guides.query(pts[:,:2])[0]
        if length<1.:return
        tests[label]=dict(points=pts.round(4).tolist(),velocity=speed,barrier=barrier,metres=round(float(length),2),
            farthest_target_m=round(float(guide.max()),2),nearest_target_m=round(float(guide.min()),2))
    for i in (75,130,131,172,186,197,212,215,221,230,244,248,250,255,262,291,301,310):
        P=loc(i)
        centre,points,length,off,j,k=rays(P)
        m=float(length[j]+length[k])
        catalog[i]=dict(name=cameras[i-1]['name'],eye_foot_delta=round(float(P[2]-centre[2]),2),
            through=round(m,2),guide=round(float(guides.query(P[:2])[0]),2),through_angle=int(j*2))
        print(i,catalog[i],flush=True)
        if m>5:
            # Prefer an L shaped detour with a significant turn where possible.
            j=int(np.argmax(length+.26*np.minimum(off,38)))
            angle=np.abs((np.arange(len(length))-j+90)%180-90)*2.
            alternate=length*(angle>61)*(1.-.39*np.abs(angle-111.)/90.)
            k=int(np.argmax(alternate))
            targets=[points[k],centre,points[j]] if length[k]>2.45 else [centre,points[j]]
            add('Side%03d'%i,targets)
            b=barrier(centre)
            if b:add('Wall%03d'%i,b,184,True)
    # The original sparse trial hit this row of tall iron pickets at
    # north -214.27, east -294.58. Test the barrier independently.
    gate=np.array([[-214.353,-296.40,4.016],[-214.210,-293.27,4.016]])
    gate[:,2],ok=flr(gate,.28,.45)
    if ok[0]:add('Iron244',gate,165,True)
    # Traversing real surveyed steps and railings on foot without guide snapping.
    for r in (1,2,3,5,6,8,9,12,13,14):
        path=routes[r-1]
        delta=np.abs(np.diff(path[:,3]))
        if delta.max()<.096:continue
        center=path[np.argmax(delta),0]
        a=max(0.,center-5.5);b=min(center+6.5,path[-1,0])
        positions=[knot(r,s) for s in np.arange(a,b,.73)]
        add('Steps%02d'%r,positions+positions[-2::-1],159)
    c.lib.th_end()
    output=dict(tiles=len(tiles),catalog=catalog,tests=tests)
    (R/'analysis'/'pedestrian.json').write_text(json.dumps(output,ensure_ascii=False,indent=1),encoding='utf8')
    print('Prepared:',' '.join(tests))
if __name__=='__main__':make()
