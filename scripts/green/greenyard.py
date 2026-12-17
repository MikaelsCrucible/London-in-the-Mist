import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The Green: breakable visual rhythm from iron hoops, shared curves and split passage."""
from westgate import *
from kit import leaf
from math import hypot
import ironwork
IRON='Tarred iron'
def high(h,x,y):
    return float(sample(h.world(x,y),'height'))-h.p[2]
def curve(m,n,h,points,space=.693,level=.374):
    # The centreline passes through the actual terrain samples. Gaps are in the
    # path input, not cosmetic holes in a continuous blocking volume.
    pts=np.array(points)
    xd=np.r_[.0,np.cumsum(np.linalg.norm(pts[1:]-pts[:-1],axis=1))]
    length=xd[-1];k=round(length/space)
    d=PchipInterpolator(xd,pts,axis=0)(np.linspace(0,length,k+1))
    u=h.p[:2]+d@rotate(h.a,'z')[:2,:2].T
    z=sample(u,'height').astype(float)-h.p[2]
    assert z.min()>-.19 and z.max()<.264
    assert np.all(sample(u)!=1),u[sample(u)==1]
    for j,(a,b)in enumerate(zip(d,d[1:])):
        ang=atan2(*(b-a)[::-1])
        w=hypot(*(b-a));dz=z[j+1]-z[j]
        with basis(m,*a,z[j],ang):
            # 19 mm tube over separate resting shoes.
            r=level-.117
            shapes=[(.0,0,-.059),(.0,0,r)]
            for v in np.linspace(0.,pi,13)[1:]:
                x=w*.5+(w*.5-.007)*-cos(v)
                shapes.append((x,0,r+dz*x/w+.134*sin(v)))
            shapes.append((w,0,dz-.062))
            thread(m,shapes,.0165,IRON,7)
            m.box((0,0,.007),(.067,.086,.089),BASALT,.006)
            m.band(0,0,.082,.028,.055,'Black bronze',8)
            if j in (0,k-1):
                x=0 if j==0 else w
                d0=0 if j==0 else dz
                lathe(m,x,0,[(.058,d0-.076),(.052,d0+.097),(.036,d0+.112),(.034,d0+.36),(.043,d0+.376),(.036,d0+.395),(.007,d0+.431)],IRON,10)
                orb(m,x,0,d0+.435,.048,.048,.048,IRON,10,6)
        with basis(n,*a,z[j],ang):
            n.box((w*.5,0.,level*.5+dz*.5-.071),(w+.021,.083,level+.108),BASALT)
def green(w):
    m=Surface();n=Module();h=ANCHOR
    edges=[
    [(-2.625,-56.32),(-1.481,-48.61),(.866,-34.46)],
    [(1.301,-31.933),(2.342,-25.671),(2.847,-22.631),(3.121,-21.217),(3.651,-20.863),(8.488,-20.825),(16.041,-21.011)],
    [(18.431,-21.068),(29.663,-21.346),(34.11,-21.412),(36.076,-21.744),(38.137,-22.846),(39.59,-24.232),(40.73,-26.192),(41.762,-28.413),(42.11,-30.481)]]
    for line in edges:curve(m,n,h,line)
    w.add(h.child('Dean’s Yard Green - low hoops'),m,n)
    n=Module()
    k,t,x,y=next(q for q in lots()['nodes']if q[0]==385560833)
    x-=1.739;y-=.192
    assert sample([x,y])==5
    q=Facing('Pillar SW1P 33 and SW1P 133',[x,y,float(sample([x,y],'height'))],h.a-.021)
    m=ironwork.mailbox(t.get('post_box:apertures')=='2',t.get('royal_cypher'))
    n.box((0,0,.641),(.971,.64,1.634),BASALT)
    w.add(q,m,n)
    w.p.credit+=['https://www.openstreetmap.org/node/385560833','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.49906%2C-0.1292089&heading=20']
    w.cameras.extend([q.view(6962,(-1.583,-3.19,1.57),(.0,0,1.034),58),q.view(6963,(7.4,-6.681,1.69),(-5.,0,2.663),82)])
def sign(m,n,x,y,z,which):
    # Enamel placards on paired rods. No purported opening hours or schedules.
    w=1.348 if which else 1.233
    with basis(m,x,y,z,-.16 if which else .21):
        for s in (-1,1):
            m.band(.43*s,0,.66,.029,1.481,IRON,10)
            m.band(.43*s,0,.03,.061,.103,BASALT,9)
        m.box((0,0,1.146),(w,.056,.384),IRON,.012)
        m.box((0,-.031,1.146),(w-.036,.014,.348),'Dressed',.006)
        words(m,'THE SANCTUARY' if which else 'DEAN’S YARD',0.,-.046,1.173,w-.121,.102,IRON,1)
        words(m,'WESTMINSTER',0.,-.046,1.046,.711,.047,IRON,1)
        for s in (-1,1):
            for v in (-1,1):orb(m,.461*w*s,-.039,1.146+.144*v,.008,.006,.008,IRON,7,4)
    n.box((x,y,z+.63),(w,.156,1.351),BASALT)
def square(w):
    green(w)
    h=ANCHOR
    m=Surface();n=Module()
    # Leave two generous curb-side passages around the crossing axis.
    for u in [-14.39,-12.29,-10.23,-8.06,-5.919,-3.921,4.64,6.792,8.893,11.091,13.124,15.249,17.442,19.59]:
        v=24.012+.047*(u+4.74)
        x,y=h.world(u,v)[:2]
        if sample([x,y]) not in (4,5,6):continue
        assert sh.distance(centreline(),sh.Point(x,y))>1.733
        z=high(h,u,v)
        with basis(m,u,v,z),basis(n,u,v,z):bollard(m,n)
    for side,u,v in [(1,-10.3,23.129),(0,5.951,-1.09)]:
        z=high(h,u,v)
        assert sample(h.world(u,v))==5
        sign(m,n,u,v,z,side)
    w.add(h.child('Sanctuary boundary'),m,n)
    for i,(eye,to)in enumerate([((30.061,-20.237,1.811),(4.,-20.722,.619)),((-1.112,-30.831,1.587),(6.,-20.711,1.137)),((12.549,-33.42,1.679),(6.447,-6.916,4.146)),((-2.713,-10.816,1.654),(19.014,-18.928,1.384)),((9.,-11.596,1.724),(.764,-6.,3.203)),((13.664,35.654,1.945),(2.044,22.972,1.9)),((-5.04,25.112,1.84),(20.,24.801,2.141))]):
        w.cameras.append(h.view(6964+i,eye,to,74))
    w.p.notes.append('Independent painted surface trim, double-aperture pillar, several separate iron hoop runs with pedestrian cut-throughs, accessible through gate. Private service lane preserved.')
