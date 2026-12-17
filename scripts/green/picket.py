import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Private seasonal seating enclosure, with a public opening through
a white flower arch. All local limits have been taken from the actual path,
trees, existing lamp bases and the cantilevered benches on the river wall."""
from showman import *
from kit import leaf
from math import ceil
LOWX,HIGHX=9.472,18.633
FRONT,BACK=-2.576,3.474
CX=13.886
BOUND=(LOWX,HIGHX,FRONT,BACK)
def fence(m,c,x0,x1,y):
    h=x1-x0;n=round(h/.169)
    for z in [.196,.646]:
        m.box(((x1+x0)/2,y+.034,z),(h,.059,.063),L,.009,shade=.131)
    for j in range(n):
        x=x0+(j+.5)*h/n
        with basis(m,x,y,0.):
            pierce(m,[(-.052,.058),(.052,.058),(.052,.777),(.0,.842),(-.052,.777)],-.022,.047,L)
            for z in [.201,.647]:
                m.tube((0.,-.029,z),(0.,-.021,z),.006,Q,6)
    for x in np.linspace(x0,x1,ceil(h/2.32)+1):
        m.box((x,y+.016,.023),(.273,.478,.041),S,.008)
        m.box((x,y+.054,.45),(.091,.098,.822),L,.007)
        m.box((x,y+.052,.864),(.132,.133,.053),L,.008)
        m.band(x,y+.051,.91,.067,.061,L,8,.021)
    c.box(((x1+x0)/2,y,.417),(h,.122,.851),L)
def grass(m,r):
    a,b,p,q=BOUND
    m.box(((a+b)*.5,(p+q)*.5,.001),(b-a,q-p,.028),'Garden shade')
    # The installation lies over stone. Thin rolled turf, slightly scalloped
    # edges, shallow ramp and separate aluminium nosing by the entrance.
    for i in range(7):
        l=a+(b-a)*i/7;h=a+(b-a)*(i+1)/7
        m.box(((l+h)*.5,(p+q)*.5,.007),(h-l-.002,q-p,.026),'Grass',.004,shade=.118+r.uniform(.0,.074))
    m.box((CX,p,.018),(2.096,.067,.021),Q,.004,rot=rotate(.18,'x'))
    # A sparse weave along the worn path leaves the individual fibres visible.
    for i in range(2106):
        x=r.uniform(a+.052,b-.052);y=r.uniform(p+.04,q-.035)
        inside=abs(x-CX)<.812
        h=r.uniform(.013,.034)*(.71 if inside else 1.)
        for j in range(3):
            t=r.random()*tau
            u=.006*cos(t);v=.006*sin(t)
            path=[(x+u,y+v,.018),(x-u,y-v,.017),(x+.341*h-v,y+.511*h+u,.019+h)]
            m.poly(path,np.array([(0,1,2),(1,0,2)],'i'),r.choice(['Acanthus','Olive','Garden shade','Privet']))
def table(m,c,r,withdrinks):
    # Alternating board tones on the indoor and outside surfaces. The steel
    # supports notch around the bench and give passers by a narrow silhouette.
    for t in [-1,1]:
        for s in [-1,1]:
            a=.691*t
            m.box((a,.391*s,.393),(.079,.069,.887),D,.009,rot=rotate(.543*s,'x'))
            m.box((a,.417*s,.349),(.078,.588,.076),D,.011)
            m.box((a,.623*s,.406),(.061,.054,.101),S,.009)
            m.tube((a,.397*s,.397),(a*.37,.189*s,.731),.024,D,7)
            m.box((a,.606*s,.038),(.154,.141,.045),D,.005)
        m.box((a,.0,.706),(.083,.683,.052),D,.008)
    for y,z,n in [(0.,.768,5),(.611,.466,2),(-.611,.466,2)]:
        for i in range(n):
            u=y+(i-(n-1)*.5)*.126
            m.box((.0,u,z),(1.941,.121,.059),r.choice([OAK,'Teak','Teak']),.008,shade=r.uniform(.047,.144))
            for x in [-.691,.691]:
                for off in [-.033,.033]:m.band(x,u+off,z+.029,.006,.004,Q,6)
        c.box((0.,y,(z+.021)*.5),(1.929,n*.125,z+.02),D)
    if withdrinks:
        m.box((.29,-.016,.802),(.196,.136,.006),'Vellum',.002,rot=rotate(.208,'z'))
        for s in [-1,1]:
            y=.177*s
            m.band(-.266,y,.802,.067,.008,'Vellum',14)
            m.band(-.266,y,.882,.042,.169,LOW,15,.053)
            with m.coat('ab7338' if s==1 else 'd6b765'):m.band(-.266,y,.866,.039,.119,T,13,.042)
            m.tube((-.266,y,.842),(-.322,y+.033,1.013),.004,D,6)
            m.tube((-.24,y,.958),(-.241,y-.004,.958),.047,'Olive',11)
def shades(m,c):
    r=1.744
    m.box((0.,0.,.053),(.543,.565,.085),'Granite',.012)
    c.box((.0,.0,.046),(.54,.56,.09),D)
    m.band(0.,0.,1.486,.043,2.933,OAK,13)
    m.band(0.,0.,2.11,.074,.103,Q,11)
    c.band(0.,0.,1.493,.054,2.987,D,8)
    for i in range(8):
        with basis(m,0.,0.,0.,tau*i/8):
            a=tau/8
            arc=[(1.-(1.-cos(a))*s,sin(a)*s)for s in np.linspace(.0,1.,8)]
            rows=[[(r*u*q,r*v*q,2.841-.539*q-.051*sin(pi*q)-.063*q*sin(j*pi/7))for j,(u,v)in enumerate(arc)]for q in [.018,.337,.737,1.]]
            rows.append([(x,y,z-.097)for x,y,z in rows[-1]])
            with m.coat('232e2c'):
                weave(m,rows,T,False,True)
                weave(m,[[(x,y,z-.006)for x,y,z in each]for each in rows],T,False)
            thread(m,rows[-1],.006,L,5)
            thread(m,[p[0]for p in rows[:-1]],.009,S,6)
            m.tube((.0,.0,2.757),(r,.0,2.289),.017,S,7)
            m.tube((.0,.0,2.098),(.918,.0,2.513),.012,Q,6)
    lathe(m,.0,.0,[(.166,2.796),(.169,2.826),(.044,2.917),(.014,2.973)],S,18)
def arbor(m,c):
    for d in [-1,1]:
        x=CX+d*.981
        c.box((x,FRONT,.991),(.174,.591,2.012),S)
        for y in [-.266,.266]:
            m.box((x,FRONT+y,.989),(.062,.069,1.921),L,.011)
            m.box((x,FRONT+y,.06),(.128,.103,.131),D,.007)
        for j in range(7):
            z=.176+.274*j
            m.tube((x,FRONT-.264,z),(x,FRONT+.267,z),.018,L,6)
            if j<6:
                for s in [-1,1]:m.tube((x,FRONT+.267*s,z),(x,FRONT-.267*s,z+.272),.008,L,6)
    for y in [FRONT-.266,FRONT+.266]:
        thread(m,[(CX+.981*cos(a),y,1.884+.827*sin(a))for a in np.linspace(0.,pi,29)],.039,L,9)
    for t in np.linspace(.029,pi-.029,14):
        x=CX+.981*cos(t);z=1.884+.827*sin(t)
        m.tube((x,FRONT-.27,z),(x,FRONT+.27,z),.021,L,8)
def build(w):
    m=Surface();c=Module();r=Random(95818)
    grass(m,r);arbor(m,c)
    fence(m,c,LOWX,CX-1.043,FRONT);fence(m,c,CX+1.043,HIGHX,FRONT)
    fence(m,c,LOWX,HIGHX,BACK)
    for x,angle in [(LOWX,-pi/2),(HIGHX,pi/2)]:
        with basis(m,x,0.,.0,angle),basis(c,x,0.,.0,angle):
            fence(m,c,-BACK if angle<0 else FRONT,-FRONT if angle<0 else BACK,.0)
    for j,x in enumerate([11.536,16.467]):
        with basis(m,x,.349,.018,-.103 if j else .072),basis(c,x,.349,.018,-.103 if j else .072):
            shades(m,c)
            for y in [-1.764,1.647]:
                with basis(m,.0,y,.0),basis(c,.0,y,.0):
                    table(m,c,r,y<0 or j==0)
    w.add(MINT,m,c)
    w.p.notes+=['White pickets, garden trellis, two anthracite parasols and four open slatted timber tables laid out within the June seating concession.']
    for i,(eye,aim,f)in enumerate([((14.012,-7.052,1.645),(13.991,-1.913,1.502),76),((13.613,2.344,1.667),(12.211,-2.61,1.462),78),((17.866,-4.327,1.644),(11.287,-1.632,1.572),78),((14.076,-1.273,1.637),(20.,-1.125,1.823),76)]):
        w.cameras.append(MINT.view(8020+i,eye,aim,f))
