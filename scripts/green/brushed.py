import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Hand-height details of the public upstream deck. Footings, seams and
luminaires follow the imported poles, washers and slab joints."""
from ironbridge import *
from kit import words
from cocinita import vertical,sign
T='Dressed';D='Black bronze';N='Nickel';P='Steel tubes'
def standard(m,x,y,i):
    with basis(m,x,y,.0):
        for z,r,d,k in [(11.862,.152,.051,'Steel band'),(11.913,.129,.062,P),(12.166,.093,.516,P),(12.412,.101,.061,'Steel band'),(12.539,.079,.054,N),(15.896,.076,.088,P)]:
            m.band(.0,.0,z,r,d,k,18)
        for a in range(6):
            u=pi*a/3
            m.band(.115*cos(u),.115*sin(u),11.916,.014,.052,D,6)
        # Recessed maintenance collar. Deliberately no unverified telephone
        # or maintenance numbers on these poles.
        vertical(m,0.,-.067,12.708,.116,.024,.264,'586460',.012)
        m.band(.0,.0,12.824,.087,.019,N,11)
        m.band(.0,.0,12.59,.087,.021,N,11)
        m.tube((0.,-.065,15.934),(0.,-.337,15.893),.077,P,12)
        # The luminous underside remains visible within a silver pressed cowl.
        with basis(m,.0,-1.668,15.745):
            lathe(m,0.,0.,[(.229,-.024),(.257,-.012),(.25,.031),(.203,.094),(.124,.158),(.041,.167),(.0,.172)],'Dull lead',26,(1.,2.459),smooth=True)
            lathe(m,.0,.0,[(.228,-.032),(.257,-.021),(.258,.002)],P,26,(1.,2.459),smooth=True)
            for s in [-1,1]:
                m.tube((s*.091,.0,.092),(s*.09,.191,.147),.024,P,8)
            m.box((.0,.342,.118),(.117,.697,.087),L,.014)
def clamp(m,x,y,side,grade):
    with basis(m,x,y,0.,0. if side>0 else pi):
        m.band(0.,0.,11.883,.076,.061,'Steel band',10)
        m.band(0.,0.,11.923,.059,.037,N,11,.041)
        for z in [12.95,13.174]:
            m.tube((-.044,0.,z),(.044,0.,z),.054,N,10)
            m.tube((0.,-.049,z),(0.,-.057,z),.016,'Dull lead',9)
        if grade:
            m.box((0.,-.026,12.088),(.103,.051,.123),'Steel band',.011)
            for dz in [-.039,.039]:m.tube((.0,-.058,12.088+dz),(.0,-.069,12.088+dz),.012,N,8)
def drains(m,a,b,side,g):
    y=2.212*side
    with basis(m,.5*(a+b),y,.0):
        m.box((0.,0.,11.846),(b-a-.009,.111,.017),'Steel band',.003)
        for u in [-.034,.034]:m.box((.0,u,11.857),(b-a-.008,.014,.009),N,.002)
        for x in [-.788,.788]:
            for u in [-.042,.042]:m.band(x,u,11.863,.013,.006,D,7)
        for t in range(8):
            m.box(((t-3.5)*.216,.0,11.854),(.155,.026,.011),D,.002)
def build(w):
    for i,x in enumerate(np.linspace(6.23,316.81,15)):
        m=Surface()
        standard(m,x,2.293,i)
        w.add(J,m)
    g=Random(28271)
    for side,length in [(-1,320.59),(1,324.77)]:
        for i,first in enumerate([.0,82.,162.,242.]):
            last=[82.,162.,242.,325.][i]
            m=Surface()
            for j,x in enumerate(np.linspace(.0,length,int(length/1.696)+1)):
                if first<=x<last and not (side==1 and x<4.51):
                    clamp(m,x,2.36*side,side,j%3==1)
            cuts=np.linspace(.1,324.9,181)
            for a,b in zip(cuts,cuts[1:]):
                if first<=a<last and b<length and not(side==1 and a<4.237):
                    drains(m,a,b,side,g)
            w.add(J,m)
    w.p.notes+=['Silver pressed light cowls, socket plates, clamp straps, steel edge channels and fasteners repeat specifically on the bridge structure. No rail added across the lift opening or stair.']
    for i,(p,t,f)in enumerate([((7.874,.363,13.589),(6.211,1.618,15.549),73),((29.804,.391,13.499),(26.811,2.676,12.183),78),((79.549,-.446,13.55),(82.446,-2.74,12.248),77),((317.917,.781,13.437),(315.621,2.213,13.381),81)]):
        w.cameras.append(J.view(8350+i,p,t,f))
