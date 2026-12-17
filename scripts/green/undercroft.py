import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Shop dimensions from the protected walk width and clearance to the pier.
The north counter faces the riverside terrace, summer stalls form an L to the south.
Set dressing is based on the Southbank Centre galleries, with original graphics."""
from ironbridge import J as HUNGER
from cocinita import *
from kit import mug,glass,board,shrub
from math import ceil,hypot
POP=["https://www.southbankcentre.co.uk/food-and-drink/beany-green/","https://www.southbankcentre.co.uk/food-and-drink/truffle-burger/","https://www.southbankcentre.co.uk/food-and-drink/puzzles-bar/","https://www.southbankcentre.co.uk/food-and-drink/frank/"]
COFFEE=HUNGER.child('Beany Green',325.819,31.41,5.101,pi,6.081)
BURGER=HUNGER.child('Truffle Burger',325.744,27.954,5.10,0.,8.779)
MIX=HUNGER.child('Puzzles Bar',331.618,23.323,5.11,-pi/2,6.840)
DOGS=HUNGER.child('Frank!',331.624,16.826,5.107,-pi/2,6.038)
COLD='Deck light'
STEEL='Steel band';ALU='Steel tubes';DARK='Tarred iron';WO='Old oak';OAK='Teak'
def fairbox(m,x,y,z,w,d,h,chip,b=.003):
    vertical(m,x,y,z,w,d,h,chip,b)
def drink(m,x,y,z,r,h,chip):
    with m.coat(chip):
        m.band(x,y,z+h*.5,r,h,G,11,r*1.14)
        m.band(x,y,z+h+.004,r*1.21,.013,G,13)
    m.band(x,y,z+h+.013,r,.012,L,11)
    m.band(x,y,z+h+.019,r*.931,.005,W,12)
def fixings(m,x,y,z,w,h):
    for s in (-1.,1.):
        for t in (-1.,1.):
            m.tube((x+w*s,y+.008,z+t*h),(x+w*s,y-.012,z+t*h),.012,STEEL,6)
def body(m,n,h,face=WO,raw=.0):
    w=h.w
    m.box((0.,0.,.054),(w-.031,2.392,.217),DARK,.009)
    m.box((0.,0.,.198),(w-.058,2.381,.087),OAK,.004)
    m.box((0.,1.132,1.422),(w-.039,.124,2.621),face,.012)
    m.box((0.,-.001,2.677),(w+.041,2.459,.146),Z,.014)
    for s in [-1.,1.]:
        m.box((s*(w/2-.062),0.,1.374),(.133,2.361,2.662),face,.007)
        m.box((s*(w/2-.044),-.009,2.758),(.12,2.537,.103),STEEL,.005)
        for y in [-1.173,1.175]:
            m.box((s*(w/2-.055),y,1.423),(.133,.103,2.571),Z,.004)
            m.box((s*(w/2-.093),y,.183),(.215,.196,.214),DARK,.007)
    m.box((0.,-.951,.548),(w-.078,.506,1.113),WO,.014)
    m.box((0.,-1.065,1.084),(w-.022,.76,.112),STEEL,.013)
    m.box((0.,-1.465,1.112),(w-.058,.045,.065),U,.005)
    # Interior steel worktop with toe space.
    m.box((0.,.895,.703),(w-.285,.411,.941),L,.003)
    m.box((0.,.799,1.125),(w-.307,.611,.074),STEEL,.011)
    m.box((0.,1.026,1.875),(w-.267,.046,1.42),STEEL,.006)
    for x in np.arange(-w/2+.48,w/2,.631):
        m.box((x,.679,.678),(.612,.062,.829),Z,.002)
        m.box((x,.64,.628),(.587,.031,.697),E,.005)
        m.box((x,.611,.906),(.415,.044,.021),U,.004)
    for y in [-.836,.586]:
        m.box((0,y,2.562),(w-.536,.161,.111),Z,.002)
        m.box((0,y,2.496),(w-.611,.105,.025),COLD,.005)
    n.box((0.,.0,1.353),(w+.045,2.444,2.801),Z)
    n.box((0.,-1.259,.471),(w,.41,1.281),WO)
def roller(m,x,y,z,w,d):
    # Flat extraction fan on an rms bracket and a run of raised galvanized duct.
    with basis(m,x,y,z):
        m.box((0.,.0,.177),(w,d,.32),C,.018)
        m.box((0.,.0,.335),(w+.028,d+.021,.034),E,.006)
        m.box((0.,-d*.5,.178),(w-.079,.022,.226),Z,.006)
        for j in range(5):
            m.box((0.,-d*.5-.018,.089+.044*j),(w-.127,.043,.012),STEEL,.002,rotate(-.421,'x'))
        for v in [-1.,1.]:
            m.box((.387*w*v,0.,.038),(.051,d+.192,.092),Z,.004)
            m.tube((v*w*.42,d*.5,.161),(v*w*.42,d*.5+.24,.164),.022,Z,7)
def till(m,x,y,z,angle=.0):
    with basis(m,x,y,z,angle):
        m.box((0.,0.,.073),(.267,.256,.146),Z,.011)
        m.box((0.,-.128,.088),(.204,.021,.071),D,.002)
        m.band(0.,.0,.231,.033,.185,E,12)
        with basis(m,.0,-.027,.33,-.292,'x'):
            m.box((0.,.0,.0),(.294,.048,.176),DARK,.012)
            m.box((0.,-.026,.0),(.258,.009,.138),'Dark glass',.002)
            for k in range(4):m.box((-.039,-.032,.043-.024*k),(.128-.013*k,.003,.003),STEEL)
            fairbox(m,.086,-.032,-.041,.049,.004,.014,'4d967f',.001)
def drinks(m,x,y,z,n,salt=0):
    r=Random(843+salt)
    for j in range(n):
        u=x+(j-(n-1)/2)*.0794
        a=y+r.uniform(-.02,.02);t=r.choice(['9b231e','29573d','152d43','903a26','cd983a','295738','b9834e'])
        with m.coat(t):
            m.band(u,a,z+.068,.032,.126,G,10)
            m.band(u,a,z+.034,.034,.035,G,10)
        m.band(u,a,z+.137,.0307,.013,U,10)
        m.band(u,a,z+.004,.031,.008,U,10)
        m.tube((u,a,z+.143),(u+.012,a,z+.144),.004,Z,7)
        m.box((u,a-.032,z+.076),(.037,.004,.017),L,.001)
def string(m,lo,hi,y,z,step=.279):
    m.box(((lo+hi)/2,y,z+.061),(hi-lo,.031,.035),Z)
    for k,x in enumerate(np.linspace(lo+.13,hi-.13,ceil((hi-lo)/step))):
        m.band(x,y,z+.023,.022,.071,Z,8)
        m.band(x,y,z-.026,.023,.037,T,8)
        orb(m,x,y,z-.069,.039,.039,.047,'Lamp globe',8,5)
def marquee(m,w,y=-1.139):
    m.box((0.,y-.445,2.849),(w+.151,1.17,.096),WO,.009)
    m.box((0.,y-.987,2.861),(w+.182,.109,.148),OAK,.007)
    m.box((0.,y-.399,2.915),(w+.189,1.29,.045),E,.006)
    for x in np.linspace(-w/2+.159,w/2-.162,int(w/1.234)+1):
        m.box((x,y-.464,2.745),(.083,1.157,.116),OAK,.009)
        m.box((x,y-.343,2.514),(.089,.8,.091),WO,.007,rotate(-.608,'x'))
        fixings(m,x,y-.72,2.711,.021,.041)
    string(m,-w/2,w/2,y-1.001,2.773,.311)
def shaft(m,x,z,y=-.973):
    # Small tap towers with a round face, separate lever and spout.
    m.band(x,y,z+.153,.026,.307,T,10)
    m.band(x,y,z+.013,.061,.027,T,13)
    m.tube((x,y+.031,z+.309),(x,y-.12,z+.309),.043,U,9)
    m.tube((x,y-.136,z+.315),(x,y-.136,z+.198),.018,T,7)
    m.tube((x,y-.053,z+.315),(x,y-.021,z+.466),.012,Z,7)
    m.tube((x,y-.032,z+.382),(x,y-.019,z+.491),.021,OAK,8,.018)
    m.tube((x,y-.131,z+.313),(x,y-.157,z+.313),.064,Z,15)
    m.tube((x,y-.154,z+.313),(x,y-.168,z+.313),.051,L,15)
def letters(m,t,x,y,z,w,h,chip):
    sign(m,t,x+.009,y+.002,z-.011,w,h,'191b18',0)
    sign(m,t,x,y,z,w,h,chip,0)
def timber(m,h,lo,hi,edge,z=1.688):
    # Moving, interleaved stiles, a recessed service reveal and counter skirt.
    w=h.w
    for a,b in [(-w/2,lo),(hi,w/2)]:
        if b-a<.1:continue
        m.box(((a+b)*.5,-1.22,1.511),(b-a,.107,2.341),WO,.009)
    m.box((0.,-1.214,.545),(w,.107,1.083),OAK,.007)
    m.box((0.,-1.214,2.468),(w,.109,.467),WO,.006)
    m.box(((lo+hi)*.5,-1.293,2.303),(hi-lo,.187,.171),OAK,.008)
    for x in np.arange(-w/2+.036,w/2,.259):
        if lo<x<hi:
            m.box((x,-1.298,.562),(.049,.079,.946),WO,.004)
        else:m.box((x,-1.284,1.391),(.059,.069,2.589),WO,.006)
    for s in (-1.,1.):
        for j in range(10):
            m.box((s*(w/2+.023),-1.118+.247*j,1.399),(.066,.053,2.593),WO,.007)
    for x in [lo,hi]:m.box((x,-1.293,1.619),(.083,.157,1.232),WO,.008)
    m.box((0.,-1.306,.093),(w+.079,.093,.163),DARK,.009)
    m.box((0.,-1.491,1.079),(w,.081,.129),OAK,.007)
def build(w):
    w.p.credit.extend(POP)
    w.p.notes.append('Outdoor counters only. The food court is arranged for the 2026 summer season. Menu prices, the events schedule and the temporary graphics are excluded. Behind the hatch is a working area, not a public doorway.')
