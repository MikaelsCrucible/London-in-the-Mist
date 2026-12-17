import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Surface detail on the central and northern lattice spans.
The original track deck widens at the west landing. Every bolt group is
anchored to one of its lines rather than to a straight proxy wall."""
from redpins import *
from kit import words
def far(x):return 39.45+.24*max(0.,18.-x)-.044*min(65.,max(0.,x-98.))
def plate(m,x,y,ang,g):
    with basis(m,x,y,.0,ang):
        # Visible end grain of the chord, spreader strap, salt runs.
        m.box((.0,-.267,14.932),(.353,.043,.438),F,.006)
        m.box((.0,-.253,9.659),(.391,.041,.463),L,.004)
        for u in [-.119,.119]:
            for z in [14.782,15.077]:button(m,u,-.285,z,-1,.029,S)
        if g.random()<.45:
            with m.coat(g.choice(['7c4c36','584639','72462c','513d36'])):
                d=g.uniform(.023,.109)
                pierce(m,[(-.087,14.813),(.038,14.813),(.029,14.794),(-.029,14.788),(-.036,14.809-d)],-.296,.009,T)
def lattice(w):
    n=0;g=Random(81517)
    for a,b in [(3.,18.),(18.,98.),(98.,163.),(163.,295.)]:
        count=int((b-a)/2.278)+1
        for side in (0,1):
            m=Surface();u=1 if side else -1
            for j in range(count):
                x=a+(b-a)*j/count
                end=a+(b-a)*(j+1)/count
                y=far(x)if side else LEFT
                target=far(end)if side else LEFT
                if x>291.8:continue
                A=atan2(target-y,end-x)
                if x<207:
                    for i,z in enumerate([9.644,14.944]):
                        rosehead(m,x,y+u*.326,z,A+pi*side,.121 if i else .105,j+i+side);n+=1
                    if j%3==0:rosehead(m,x,y+u*.417,12.431,A+pi*side,.131,j+7)
                    else:
                        plate(m,x,y,A+side*pi,g)
                        rosehead(m,x,y+u*.285,12.526,A+pi*side,.078,j+2)
                    n+=1
                xx=(x+end)*.5;yy=(y+target)*.5
                with basis(m,xx,yy,.0,A+pi*side):
                    m.tube((.0,-.157,12.275),(.0,-.27,12.275),.122,F,12,.113)
                    m.tube((.0,-.271,12.275),(.0,-.294,12.275),.077,L,8,.059)
                    # A subtle return catches sky on the top and bottom rails.
                    length=sqrt((end-x)**2+(target-y)**2)
                    m.box((.0,-.246,15.147),(length-.012,.101,.023),L)
                    m.box((.0,-.247,12.337),(length-.014,.078,.025),R)
                if 22.<x<291.5 and all(abs(x-p)>1.582 for p in [53.31,100.55,147.76,195.02,242.32,289.62]):
                    web(m,x,y,-u,(j%3)==0,9837+j+int(side))
            w.add(J,m)
    w.p.notes.append('North and middle spans. %d riveted heads on tapered track perimeter, with splice plates, chord flanges and web seats.'%n)
def piers(w):
    # Pile centres match the tracked cylinders and respect the actual taper.
    for x in [53.31,100.55,147.76,195.02,242.32]:
        m=Surface()
        if x>162.99:stanchion(m,x)
        else:
            for s in (-1.,1.):
                y=LEFT if s<0 else far(x)
                collar(m,x,y-2.62*s,s)
                with basis(m,x,y,.0,0. if s<0 else pi):
                    for z in (9.162,10.957,11.723,14.463,15.197):
                        m.box((0.,-.117,z),(2.534,1.418,.093),L,.007)
                    for z,h in [(10.386,1.126),(13.076,2.531)]:
                        m.box((.0,-.666,z),(1.781,.042,h),R,shade=.087)
                        for v in [-.921,-.649,-.395,.395,.649,.921]:
                            m.box((v,-.741,z),(.094,.214,h+.063),L,.004)
                            for bx in np.arange(-h*.5+.113,h*.5,.225):button(m,v,-.844,z+bx,-1,.042,F)
                    m.box((.0,-.714,15.346),(2.614,.34,.161),F,.009)
            for s in [-1,1]:
                m.box((x+1.95*s,(LEFT+far(x))*.5,9.086),(.138,far(x)-LEFT+1.357,.17),L)
        w.add(J,m)
def soffits(w):
    # Floor beams appear over the boat. Heights do not encroach on its passage.
    for a,b in [(26.61,52.27),(54.77,99.54),(101.51,146.62),(148.98,193.677),(196.441,241.231),(243.427,288.528)]:
        m=Surface()
        for x in np.arange(a,b,3.881):
            y=(LEFT+far(x))*.5;d=far(x)-LEFT
            m.box((x,y,9.411),(.086,d,.793),R)
            for z in [9.022,9.812]:
                m.box((x,y,z),(.387,d,.061),F,.008)
            for j in range(1,9):
                at=LEFT+j*d/9.
                for u in [-.116,.116]:
                    m.box((x+u,at,9.477),(.193,.051,.643),L)
                    m.box((x+1.7*u,at,9.424),(.031,.191,.715),R)
        for j in range(1,8):
            l=LEFT+(far(a)-LEFT)*j/8.
            r=LEFT+(far(b)-LEFT)*j/8.
            slope=atan2(r-l,b-a)
            with basis(m,(a+b)*.5,(l+r)*.5,.0,slope):
                m.box((.0,.0,9.666),(b-a+1.97,.141,.424),F)
                m.box((.0,.0,9.447),(b-a+1.91,.191,.054),R)
        w.add(J,m)
def build(w):
    lattice(w);piers(w);soffits(w)
    for i,(p,t,a)in enumerate([((27.455,1.139,13.558),(45.,9.441,13.02),76),((82.,-1.016,13.534),(68.541,8.938,13.693),73),((124.,1.041,13.45),(151.781,9.211,12.459),72),((179.118,-.103,13.503),(191.18,9.283,12.427),70),((67.655,1.426,2.561),(54.445,14.129,7.377),74),((166.814,28.365,2.711),(148.771,12.664,7.977),75)]):
        w.cameras.append(J.view(8340+i,p,t,a))
