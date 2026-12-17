import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Landing access. Rigged and bolted girders, intervention at existing bearings only."""
from rigging import *
from kit import rim
from math import ceil
TQ=Facing('Tyburn Quay',[-114.98,154.64,5.156],1.3505)
FR='Black bronze'
def footbridge(w,p,q,width,high,j):
    v=q-p;d=np.linalg.norm(v[:2]);az=atan2(v[1],v[0])
    h=Facing('Pier access link '+str(j),p,az)
    n=max(6,round(np.linalg.norm(v)/3.658));z=v[2]
    m=Surface();dx=width*.5-.077
    for s in (-1,1):
        y=s*dx
        for t in [.286,.478,.624,.817,.949]:
            e=s*(dx-.072)
            if abs(t-.478)<.011 or abs(t-.624)<.016:e-=s*.012
            m.tube((0,e,t),(d,e,t+z),.005,RAIL,6)
        for i in range(n+1):
            x=d*i/n;a=i*z/n
            el=high if i%2 else .046
            with basis(m,x,y,a,0.):
                # Collar, gusset plates and four nut heads on each diagonal intersection.
                m.tube((-.149,0,el),(.149,0,el),.151,BEAM,12)
                m.tube((-.041,-s*.154,el),(-.041,s*.154,el),.101,RAIL,11)
                m.tube((.039,-s*.154,el),(.039,s*.154,el),.089,RAIL,11)
                for x0 in [-.057,.057]:
                    for z0 in [-.049,.049]:
                        m.tube((x0,-s*.149,el+z0),(x0,-s*.17,el+z0),.018,FR,6)
                if i<n and i%2==0:
                    b=s*(dx-.149)
                    m.tube((0,0,high),(0,-.145*s,2.386),.039,BEAM,9)
                    m.band(0,-s*.145,2.389,.116,.059,RAIL,14)
                    m.band(0,-s*.145,2.196,.106,.024,RAIL,14)
                    for x0 in [-.088,.088]:
                        m.tube((x0,-.155*s,2.209),(x0,-.155*s,2.385),.008,RAIL,6)
                if i<n:
                    m.box((0,0,.189),(.142,.121,.048),BEAM,.006)
                    m.tube((0,0,1.107),(0,-.114*s,1.107),.052,RAIL,10)
                    # Quiet white channel with a very narrow slot of warm light.
                    m.tube((0,-s*.141,.176),(d/n,-s*.141,.176+z/n),.026,RAIL,7)
                    m.tube((0,-s*.162,.168),(d/n,-s*.162,.168+z/n),.009,GLOW,7)
        for t in [0.,1.]:
            x=d*t
            with basis(m,x,y,z*t):
                m.box((0.,0.,-.172),(.531,.516,.211),FR,.019)
                m.box((0.,0.,-.066),(.459,.422,.049),RAIL,.016)
                m.tube((.0,-.176,.056),(.0,.176,.056),.19,BEAM,16)
                for k in range(8):
                    a=tau*k/8;u=.136*cos(a);v=.136*sin(a)
                    m.tube((u,-.193,.056+v),(u,.193,.056+v),.024,RAIL,7)
    # End identification plates share a lower edge with the truss. Keep clear of headroom.
    for t in [0.,1.]:
        with basis(m,(d-.049)*t,.0,z*t+high-.159,-pi*.5+t*pi):
            m.box((0.,0.,.0),(width-.19,.086,.343),BEAM,.018)
            m.box((0.,-.062,.0),(width-.241,.041,.296),SHADE,.012)
            words(m,'London Eye Pier' if t==0 else 'Way out',0.,-.089,.002,2.126,.204,'Ivory',1)
            for s in [-1,1]:
                m.box((s*1.276,0.,.136),(.081,.781,.061),BEAM,.008)
                if t==1:m.box((s*1.34,-.087,0.),(.142,.024,.024),'Ivory',.002)
                else:disk(m,s*1.34,-.089,.0,.054,.054,'Ivory',12)
    w.add(h,m,None,'Street')

def stays(w):
    m=Surface()
    # End posts of the pier run through the frame. Narrow fittings tie the canopy back to the dolphin.
    for i,(y,sgn)in enumerate([(-44.264,-1),(34.5,1)]):
        for s in [-1.,1.]:
            x=3.636*s
            if i:
                # North clear of passenger access. Rear stay and a protective sleeve.
                m.tube((x,y,.061),(x+s*.341,y+1.58,7.552),.128,SAIL,14,.069)
                m.band(x,y,.116,.218,.219,BEAM,14)
                for k in range(6):m.band(x+.156*cos(k*tau/6),y+.156*sin(k*tau/6),.239,.021,.039,RAIL,6)
            cap=np.array([x+.341*s*i,y+1.58*i,7.54])
            # A tall raked spar, the cables and the stitched reinforced edge carry different gauges.
            base=np.array([s*3.622,y,.079])
            tip=cap+[2.071*s,.707*sgn,2.677]
            m.tube(base,tip,.161,SAIL,15,.071)
            for a in [.033,.404,.669,.988]:
                u=base+(tip-base)*a
                m.tube(u-(tip-base)*.004,u+(tip-base)*.004,.178-a*.089,BEAM,13)
            ligature(m,tip,skin(s,sgn,i*3),.018)
            ligature(m,cap,skin(.566*s,sgn,i*3),.012)
            ligature(m,tip,([s*.564,-43.859,3.04] if i==0 else [s*3.86,40.14,.113]),.016)
            ligature(m,tip,cap,.024)
            orb(m,*tip,.089,.094,.093,BEAM,11,6)
            m.band(tip[0],tip[1],tip[2]+.146,.048,.113,'Pontoon lamp',10)
            m.band(tip[0],tip[1],tip[2]+.2,.062,.022,BEAM,11)
            if s>0:ligature(m,cap,(-cap[0],cap[1],cap[2]),.023)
    n=Module()
    for s in (-1,1):n.box((3.636*s,34.5,1.227),(.353,.464,2.504),RAIL)
    w.add(PIER.child('Waterloo rigging'),m,n)
def build(w):
    stays(w)
    footbridge(w,np.array([112.863,-91.876,5.224]),PIER.world(4.101,-37.714,.067),3.545,2.532,0)
    footbridge(w,np.array([120.141,-24.742,5.226]),PIER.world(4.064,29.552,.067),3.567,2.557,1)
    w.cameras.extend([TQ.view(7020,(.971,.059,1.981),(23.156,-9.71,1.803),73),TQ.view(7021,(21.837,-2.141,1.597),(34.,-15.,1.463),83),
     TQ.view(7022,(26.78,-12.941,2.677),(11.437,-22.74,1.407),80),TQ.view(7023,(32.362,-19.59,2.642),(15.281,-9.916,1.4),76,3),
     TQ.view(7024,(34.341,-5.072,1.631),(20.212,-26.14,2.169),78)])
