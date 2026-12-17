import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Waterloo pontoon - a double-sided, panel-seamed tensile roof tied back to
the in-place lower stays. All dimensions are measured in the floating landing frame."""
from ornament import *
from ridecheck import DE
from math import hypot
from kit import words
from scipy.interpolate import PchipInterpolator
PIER=DE
WARM='Tension'
RAIL='Nickel'
SAIL='Cill white'
BEAM='Steel tubes'
SHADE='Quayside blue'
WIRE='Dull lead'
GLOW='Pontoon lamp'
RUST='Tarnished copper'
CENTRES=[-25.82,-12.42,.98,14.38]
CUT=2.983
SOURCES=['Queen’s Walk. 51.5036105,-0.1204011 local Street View inspection, September 2018. No imagery or logos imported.',
  'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5036105%2C-0.1204011&heading=260',
  'https://www.thamesclippers.com/plan-your-journey/find-your-pier/london-eye-waterloo-pier',
  'https://commons.wikimedia.org/wiki/File:At_London_2025_557.jpg',
  'https://commons.wikimedia.org/wiki/File:Waterloo_Pier_1.jpg',
  'Original site references Pier0, Pier1, Pier3. Roof heights, seams, lighting and print designs reconstructed independently.']

def skin(u,v,j):
    # Shared transverse crowns on adjacent bays. Lip rises at the attachment
    # point, remains taut in the centre, and rolls down between the flying stays.
    v=np.asarray(v)
    l=6.7;v2=v*v
    s=1. if j%2==0 else -1.
    w=3.672+.284*v2
    p=3.368+.506*u*u+.397*v2+.434*s*v*u
    # Curved, raised corner towards each end of the floating stage.
    if j in (0,3):
        q=np.maximum(.0,v*(1 if j else -1))
        p+=q*q*(.616+.362*u*u)
    gather=(.012*np.sin((u+.036)*47.+(v+2.*j)*6.7)+.014*np.cos(u*68.3-(v+2.*j)*3.64))*np.maximum(0,abs(u)*abs(v))**4
    return np.array([w*u,CENTRES[j]+l*v,p+gather])

def hinge(m,pt,remote,span=.152):
    a=np.array(pt);u=np.array(remote)-a;u=u/np.linalg.norm(u)
    m.tube(a-.047*u,a+span*u,.052,RAIL,12)
    for v in (.0,span*.771):
        m.tube(a+u*(v-.009),a+u*(v+.009),.069,WIRE,10)
    orb(m,*a,.071,.071,.071,SAIL,11,6)

def ligature(m,p,q,r=.014,tint=RAIL,withends=True):
    a=np.array(p);b=np.array(q)
    m.tube(a,b,r,tint,7)
    if withends:
        hinge(m,a,b);hinge(m,b,a)

def shadowline(m,points,r,mat):
    thread(m,np.array(points),r,mat,9)

def membrane(m,i):
    for side in (-1,1):
        cloth=np.array([[skin(u,v,i)+[0,0,.009*side] for u in np.linspace(-1,1,39)]for v in np.linspace(-1,1,57)])
        with m.coat('e0dbcc' if side<0 else 'e2dfd2'):
            weave(m,cloth,WARM,False,flip=side<0,smooth=True)
    # Raised double hems, oxford cloth patches and stainless eyelets.
    for s in (-1,1):
        path=np.array([skin(s,v,i) for v in np.linspace(-1,1,37)])
        shadowline(m,path,.047,SAIL)
        shadowline(m,path+[s*.003,0,-.073],.051,BEAM)
        if i==0 or s>0:
            path=np.array([skin(u,s,i) for u in np.linspace(-1,1,45)])
            shadowline(m,path,.042,SAIL)
            shadowline(m,path-[.0,0,.093],.079,SAIL)
            for u in np.linspace(-.95,.95,9):orb(m,*(skin(u,s,i)-[0.,0.,.142]),.049,.11,.051,RAIL,11,5)
    # Weld seams follow the fabric instead of sliding over it in perspective.
    for u in np.linspace(-.873,.873,7):
        p=[skin(u,v,i)-[.0,0,.014]for v in np.linspace(-.998,.998,51)]
        with m.coat('c7c0af'):shadowline(m,p,.009,WARM)
    for v in (-.834,-.663,-.327,0,.327,.663,.834):
        p=np.array([skin(u,v,i)for u in np.linspace(-1,1,38)])
        shadowline(m,p+[0,0,-.021],.011,WARM)
        if v==0:shadowline(m,p+[0,0,-.083],.043,SAIL)
    for s in [-1.,1.]:
        for t in [-1.,1.]:
            patch=[]
            for r in [.021,.296,.632,.918]:
                patch.append([skin(s*(1.-.308*r*cos(a)),t*(1.-.179*r*sin(a)),i)+[0,0,-.026] for a in np.linspace(0,pi*.5,13)])
            with m.coat('c9c2b3'):weave(m,patch,WARM,False,flip=s*t<0)
            # Couplers sit exactly on the two original tapered uprights.
            tip=np.array([s*3.921,t*6.7+CENTRES[i],3.18+.472*(3.921/3.491)**2+.481+.561*(s*3.921/3.72)*t])
            heel=np.array([s*3.317,CENTRES[i]+t*5.032,.0])
            for b,e,u in [(heel,tip,s),(heel+[0.,0.,1.872],np.array([0.,CENTRES[i]+t*6.7,3.661]),0.)]:
                start=b+(e-b)*((CUT-.026-b[2])/(e[2]-b[2]))
                dest=skin(u,t,i)-[0,0,.089]
                m.tube(start,dest,.074 if u else .064,SAIL,14)
                m.tube(start,start+(dest-start)*.119,.089,RAIL,14)
                hinge(m,dest,start)
                for k in range(2):
                    a=start+(dest-start)*(.11+.043*k)
                    orb(m,*a,.087,.087,.052,BEAM,9,6)
            # Suspension brackets above the original edge sign, no lampholders floating in air.
            y=CENTRES[i]+t*4.311
            anchor=skin(.838*s,t*4.311/6.7,i)
            end=np.array([s*3.012,y,3.096])
            m.tube(anchor,end,.019,RAIL,8)
            if s<0:
                m.tube((s*3.457,y,2.945),end,.041,SAIL,8)
                m.tube((s*3.457,y,2.98),(s*3.457,y,3.345),.034,RAIL,8)
                m.tube((s*3.457,y,3.345),anchor,.024,RAIL,7)
        for t in (-1.,1.):
            y=CENTRES[i]+t*3.239
            m.box((s*3.012,y,3.107),(.111,4.521,.073),BEAM,.009)
            m.box((s*3.012,y,3.066),(.083,4.452,.028),GLOW,.007)
            for z in [y-2.133,y+2.133]:
                m.tube((s*3.012,z,3.116),skin(s*.814,(z-CENTRES[i])/6.7,i),.012,RAIL,7)
    # Cap the existing bilingual fascia. It remains legible from on board.
    y=CENTRES[i]
    m.box((-3.457,y,3.031),(.177,12.941,.122),SHADE,.007)
    for h in (2.585,3.106):m.box((-3.457,y,h),(.202,12.949,.029),RAIL,.004)
    with basis(m,-3.351,y,2.807,pi*.5):
        words(m,['River cruises','London Eye Pier','River Bus','Waterloo'][i],0.,0.,0.,5.63,.247,'Ivory',1)
        for s in (-1,1):
            m.box((s*4.691,.0,.0),(.041,.016,.31),RAIL)
        words(m,['WESTMINSTER','THE THAMES','LONDON EYE','SOUTH BANK'][i],0.,-.003,-.181,3.576,.052,'Ivory',1)

def build(w):
    w.p.credit.extend(SOURCES)
    count=w.isolate(PIER,(-4.112,-32.87,CUT),(4.112,21.341,6.07),'Waterloo tension roof, retain lower uprights',clip={'06d873','b0d9a0'},tiers={'Blocks'})
    assert count==2,count
    for i in range(4):
        m=Surface();membrane(m,i)
        w.add(PIER.child('Waterloo — tension canopy '+str(i)),m,None,'Blocks')
    w.p.notes.append('Only the canopy above 2.983 m is exchanged. Deck geometry, rail hinges and original boat boarding path retained.')
