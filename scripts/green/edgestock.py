import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Masonry for the two visible approach arches, south side of Hungerford.
Angles in the J frame follow the original viaduct. Every opening is a
blind arch, patterned obscure glazing on the face of the existing garage."""
from ironbridge import J,LEFT,RIGHT
from ornament import *
from kit import pane,leaf
from math import ceil
from riverhall import D,Q,S,L,A,P,T,block
X=353.21;STEP=(460.71-X)/15
SILL=5.382;SKEW=7.517;RISE=1.353;SPAN=2.769
STOCK=['Stock','Stock','Stock','Brick','Stock','Stock']
BRICK=['Brick red','Brick red','Brick','Brick red','Stock']
K='Black bronze';Z='Quay • blackened steel';COPPER='Tarnished copper'
BRASS='Steel band'
IVORY=['dddcd2','c2c7c2','d5d6cc','ccd4d0','c2c5bd','c2c5c9','c9cdcc']
def band(m,a,b,y,z,d,h,paint,bvl=.0,dirt=.0):
    m.box(((a+b)*.5,y,z),(b-a,d,h),paint,bvl,shade=dirt)
def mass(m,l,r,y,z0,z1,tone,g,height=.076,width=.226):
    # Sawtooth bond, recessed pointing, chipped headers and occasional
    # reclaimed darker stretchers. Assign broad tone variation in long sweeps.
    rows=round((z1-z0)/height);height=(z1-z0)/max(1,rows)
    band(m,l,r,y+.068,(z0+z1)*.5,.122,z1-z0,'Stone',.002,.244)
    for j in range(rows):
        a=l;t=z0+(j+.5)*height
        n=0
        while a<r-.012:
            v=(width*.5 if (j%2==1 and not n) else width)
            b=min(a+v,r)
            if b>r-.074:b=r
            if b-a<.013:break
            tilt=g.uniform(-.006,.005)
            dark=max(.007,min(.424,.048+g.uniform(-.058,.103)+.063*sin(a*2.42+t*.481)+.19*max(0.,.69-(t-5.12))))
            k=g.choice(tone)
            h=height-.007
            band(m,a+.004,b-.004,y+.002+tilt,t,.067,h,k,.0035 if g.random()<.293 else .0,dark)
            a=b;n+=1
def brow(m,y,r):
    # Four finely-jointed rings and a cut-stone keystone. Individual brick
    # ends follow the elliptic intrados, with a radial joint left visible.
    def arc(i,gap=.0):
        t=i*pi/51
        return ((SPAN+gap)*cos(t),SKEW+(RISE+gap)*sin(t))
    for tier,(inner,outer,face)in enumerate([(.0,.047,-.038),(.054,.201,-.013),(.207,.411,-.009),(.419,.468,-.036)]):
        for j in range(51):
            fc=[arc(j+.016,inner),arc(j+.985,inner),arc(j+.985,outer),arc(j+.016,outer)]
            k=r.choice(BRICK if tier==1 else STOCK)if tier in [1,2] else 'Stone'
            pierce(m,fc,y+face,.248,k)
    # Close spandrels to the horizontal band with full edge thickness.
    for i in range(63):
        a=i*pi/63;b=(i+1)*pi/63
        r0=SPAN+.462;rz=RISE+.462
        pts=[(r0*cos(t),SKEW+rz*sin(t))for t in (a,b)]
        pts+=[(pts[1][0],9.489),(pts[0][0],9.489)]
        pierce(m,pts,y+.037,.481,'Stock')
    pierce(m,[(-.174,8.847),(.174,8.847),(.251,9.459),(-.251,9.459)],y-.088,.334,P)
    m.box((0.,y-.082,9.248),(.353,.037,.108),'Stone',.016)
    thread(m,[(u,y-.046,v)for u,v in [arc(i,.005)for i in range(52)]],.018,K,6)
    # Two parallel arch sections, supported by radial clips at the quarter points.
    for off in [.019,.119]:
        thread(m,[(u,y+.186,v)for u,v in [arc(i,-off)for i in range(52)]],.034,K,7)
def grille(m,y,r):
    fy=y+.169
    def rise(x):return SKEW+RISE*sqrt(max(.0,1.-(x/SPAN)**2))
    # Frosted panels stepped in at the jambs. The frame at the perimeter
    # has real reveal depth. Backing varies subtly per pane.
    div=np.linspace(-SPAN,SPAN,13)
    for i,(a,b) in enumerate(zip(div,div[1:])):
        x=.5*(a+b)
        for j in range(4):
            z=SILL+.5*(j+j+1)*(SKEW-SILL)/4.
            with m.coat(r.choice(IVORY)):
                m.box((x,fy+.063,z),(b-a-.008,.039,(SKEW-SILL)/4),T)
        with m.coat(r.choice(IVORY)):
            arch=[(a,SKEW-.021),(b,SKEW-.021)]
            for t in np.linspace(b,a,6):arch.append((t,max(SKEW,rise(t))))
            pierce(m,arch,fy+.045,.056,T)
        # Laminated outer face, segmented at every transom.
        pane(m,x,fy+.022,(SILL+SKEW)*.5,b-a-.008,SKEW-SILL,'Balcony glass')
    for j,x in enumerate(div):
        z=rise(x)
        width=.087 if j in [0,6,12]else .051 if j%2==0 else .035
        m.box((x,fy-.004,(z+SILL)*.5),(width,.096,z-SILL+.021),K,.007)
        if j%3==0:
            for k in range(2):
                m.box((x-.006,fy-.067,SILL+.644+k*1.177),(.026,.019,.08),S,.003)
    for z in np.linspace(SILL,SKEW,5):
        band(m,-SPAN-.016,SPAN+.016,fy-.002,z,.097,.049 if z<SKEW else .101,K,.004)
    for z in [SKEW+.53,SKEW+1.033]:
        x=SPAN*sqrt(1.-((z-SKEW)/RISE)**2)
        band(m,-x,x,fy-.004,z,.094,.043,K,.006)
    for sg in [-1,1]:
        band(m,sg*SPAN-.067,sg*SPAN+.067,y+.171,(SKEW+SILL)*.5,.39,SKEW-SILL,K,.013)
        band(m,sg*SPAN-.077,sg*SPAN+.077,y-.017,SKEW,.117,.137,P,.014,.173)
    m.box((.0,y+.058,5.225),(5.757,.533,.296),'Granite',.009,shade=.238)
    m.box((.0,y-.019,5.36),(5.773,.573,.073),'Stone',.012,rot=rotate(.041,'x'))
def stack(m,x,y,r):
    # London-stock pier with a warmer return. The square-necked stones
    # project irregularly at the courses, exactly as they do at the corner.
    mass(m,x-.747,x+.747,y,5.232,7.426,BRICK,r)
    for s in [-1,1]:
        with basis(m,x+s*.728,y+.257,6.416):
            m.box((.0,.0,.0),(.111,.591,2.384),'Brick red',.004)
        for z in [5.399,6.288,7.18]:
            u=x+s*.554
            m.box((u,y-.024,z),(.412,.158,.151),P,.009,shade=r.uniform(.187,.244))
    m.box((x,y+.092,5.196),(1.624,.536,.244),'Stone',.017,shade=.274)
    m.box((x,y+.104,5.317),(1.586,.481,.053),'Granite',.009)
    for z,h,d,b,k in [(7.411,.087,.266,1.499,'Stone'),(7.549,.216,.381,1.662,P),(7.687,.057,.454,1.719,'Stone')]:
        m.box((x,y+.007,z),(b,d,h),k,.009,shade=.148)
    m.box((x,y+.212,8.588),(.762,.421,1.751),'Brick red',.017,shade=.114)
    for k in range(8):
        z=7.823+k*.203
        m.box((x,y-.002,z),(.621,.098,.191),r.choice(BRICK),.009,shade=.029+k*.016)
def cap(m,a,b,y,seed):
    for z,h,s,d,k in [(9.487,.164,-.026,.271,'Stone'),(9.601,.082,-.101,.373,P),(9.798,.281,.0,.381,'Brick'),(10.011,.164,-.073,.448,P),(10.146,.117,-.171,.461,'Stone'),(10.232,.048,-.162,.399,'Roof lead')]:
        band(m,a,b,y+s,z,d,h,k,.008,.139)
    for i in range(19):
        x=a+(b-a)*(i+.5)/19
        m.box((x,y-.135,9.685),(.141,.137,.118),P,.007,shade=.096+sin(.271*i+seed)*.042)
        if i%4==1:m.box((x,y-.237,10.066),(.017,.021,.292),S,.003)
def drain(m,c,x,y):
    m.band(x,y,7.348,.079,4.649,Z,12)
    m.band(x,y,9.427,.087,.303,Z,13,.196)
    m.box((x,y,9.538),(.432,.387,.191),Z,.022)
    for z in [5.371,6.573,7.347,8.713,9.231]:
        m.band(x,y,z,.095,.043,K,14)
        m.box((x,y+.082,z),(.227,.207,.046),Z,.005)
        for sg in [-1,1]:m.tube((x+sg*.101,y-.042,z),(x+sg*.101,y+.061,z),.012,Q,6)
    m.band(x,y,5.201,.128,.304,Z,14,.087)
    c.band(x,y,7.31,.088,4.652,K,8)
