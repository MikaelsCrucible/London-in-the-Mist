import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""White mop-head flowers woven through the arched trellis.
Sepals in open and half-open positions, small terminal shoots and a
moss-dark centre under each spray. No opaque image cards on the flowers."""
from picket import *
def cross(m,p,s,axis,r):
    # Build clusters on an outward-facing spherical cap. The centre is
    # darker than the petals so white heads remain legible on overcast days.
    u=np.array([cos(axis),sin(axis),0.])
    v=np.array([-sin(axis),cos(axis),0.])
    up=np.array([0.,0.,1.])
    for j in range(21):
        t=j*2.39997;R=.18+.76*sqrt(j/21.)
        a=cos(t)*R;b=sin(t)*R;q=sqrt(1.-R*R)
        norm=v*a+up*b+u*q
        origin=p+s*(v*a+up*b+u*q*.68)
        basisA=v*q-u*a;basisA/=np.linalg.norm(basisA)
        basisB=np.cross(norm,basisA)
        eye=origin+norm*.003
        radius=r.uniform(.218,.383)*s
        col=['Ivory','Ivory','Ivory','Vellum','Linen'][r.randrange(5)]
        for k in range(4):
            roll=t+k*pi/2
            d=basisA*cos(roll)+basisB*sin(roll)
            d1=basisB*cos(roll)-basisA*sin(roll)
            tip=origin+radius*.942*d
            pts=[eye,tip+radius*d1*.542,tip+radius*(.333*d+.172*norm),tip-radius*d1*.542]
            ix=np.array([[0,1,2],[0,2,3],[0,2,1],[0,3,2]],'i')
            m.poly(pts,ix,col,.048 if k%2 else .112)
def frond(m,p,radius,quantity,azimuth,r):
    for j in range(quantity):
        b=azimuth+2.39996*j
        d=r.uniform(.068,.173)
        end=p+radius*r.uniform(.411,1.)*np.array([cos(b),sin(b),r.uniform(-1.,1.)])
        m.tube(p,end,.0047,'Ground • bark',4,.0021)
        for a in range(4):
            z=r.uniform(-.048,.119);t=b+1.463*a
            vec=np.array([d*cos(t),d*sin(t),z])
            side=np.array([-sin(t)*.31*d,cos(t)*.31*d,r.uniform(-.019,.023)])
            start=(p+end)*.5 if a<=1 else end
            leaf(m,start,vec,side,r.choice(['Garden shade','Olive','Privet','Acanthus']),.014)
        if j in [0,3,7]:
            t=azimuth+r.uniform(-.642,.711)
            tip=end+np.array([.085*cos(t),.085*sin(t),r.uniform(.024,.096)])
            m.tube(end,tip,.0028,'Privet',4,.0017)
            cross(m,tip,r.uniform(.068,.139),t,r)
def bloom(m,c,x,y,s,r):
    with basis(m,x,y,.0),basis(c,x,y,.0):
        m.band(0.,0.,.196,.19,.392,'Teak',19,.251)
        for z,R in [(.063,.206),(.358,.254),(.406,.262)]:
            m.band(.0,.0,z,R,.029,D,19)
        c.band(0.,0.,.263,.26,.526,D,10)
        m.band(0.,0.,.412,.249,.017,'Dirt',19)
        for j in range(7):
            t=j*2.39997;a=.183*r.random()
            p=np.array([a*cos(t),a*sin(t),r.uniform(.542,.726)])
            m.tube((0.,.0,.402),p,.011,'Privet',6,.007)
            frond(m,p,.171,10,-pi*.5+s*.331,r)
def build(w):
    m=Surface();c=Module();r=Random(81509)
    for s in [-1,1]:
        x=CX+s*1.243
        bloom(m,c,x,FRONT-.42,s,r)
        for j in range(6):
            z=.687+j*.201
            frond(m,np.array([CX+s*.982,FRONT-.238+.033*sin(j*.77),z]),.128,6,-pi*.61,r)
    for j in range(23):
        t=j*pi/22
        p=np.array([CX+.988*cos(t),FRONT-.189+.127*sin(t*9.25),1.887+.852*sin(t)])
        frond(m,p,.229,9,-pi*.5+.817*cos(t),r)
    for j in range(8):
        a=r.uniform(.18,2.979)
        x=CX+cos(a)*1.024;y=FRONT-.294;z=1.882+.774*sin(a)
        pp=np.array([(x+.03*sin(t*6.37),y-.066*t,z-.38*t+.016*cos(3.664*t))for t in np.linspace(.0,1.,12)])
        thread(m,pp,.004,'Privet',4)
        for i,p in enumerate(pp):
            leaf(m,p,((.053 if i%2 else -.039),-.036,-.019),(.018,.022,.008),'Olive',.011)
    w.add(MINT,m,c)
    for j,(eye,aim,f)in enumerate([((15.634,-4.771,1.639),(14.866,-2.911,1.948),66),((13.889,-.586,1.637),(14.377,-2.638,1.821),73)]):
        w.cameras.append(MINT.view(8025+j,eye,aim,f))
