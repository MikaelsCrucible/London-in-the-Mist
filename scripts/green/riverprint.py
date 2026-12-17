import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Rhythm of stainless poster cases, individual graphic woodcuts, service maps
and the curved timber seats on the landing. All prints drawn here from primitives."""
from rigging import *
from kit import pane,rim
INK='Marine'
BOND='Vellum'
CHROME='Nickel'
REVEAL='Black bronze'
JET='Tarred iron'
PALE='Dressed'
WOOD='Teak'

def rect(m,x,z,w,h,d,ink):
    with m.coat(ink):pane(m,x,-d,z,w,h,BOND)
def poly(m,s,d,ink):
    with m.coat(ink):pierce(m,s,-d,0.,BOND)
def circle(m,x,z,r,d,ink):
    with m.coat(ink):disk(m,x,-d,z,r,r,BOND,31)
def ray(m,a,b,r,d,ink):
    x,y=np.array(a);v,w=np.array(b)
    t=math.hypot(v-x,w-y)
    n=(w-y)*r/t;l=(x-v)*r/t
    poly(m,[(x+n,y+l),(v+n,w+l),(v-n,w-l),(x-n,y-l)],d,ink)
import math
def skyline(m,pal,variant):
    a,b,c,d,e=pal
    z=-.147
    r=Random(91+variant*13)
    circle(m,(-.159 if variant%2 else .153),.121,.117,.004,b)
    # Three layers of masonry in silhouette, then the water and the hero object.
    for j in range(22):
        h=r.uniform(.044,.178);x=(j-10.5)*.027
        rect(m,x,z+h*.5,.0274,h,.006,c)
        if not j%3:poly(m,[(x-.013,z+h),(x,z+h+r.uniform(.011,.066)),(x+.013,z+h)],.0061,c)
    rect(m,0.,-.231,.594,.194,.007,d)
    for j in range(9):
        w=r.uniform(.039,.153);x=r.uniform(-.144,.152)
        rect(m,x,-.163-.018*j,w,.004,.008,c)
    if variant==0:
        # Elizabeth Tower and clock.
        x=-.086
        rect(m,x,.009,.084,.363,.009,e)
        for s in [-1.,1.]:
            rect(m,x+s*.048,.019,.009,.341,.01,e)
            rect(m,x+s*.044,.211,.006,.078,.01,e)
            rect(m,x+s*.041,-.109,.006,.121,.011,b)
        rect(m,x,.092,.103,.103,.012,e)
        circle(m,x,.098,.042,.013,b)
        ray(m,(x,.098),(x-.014,.115),.003,.014,e)
        ray(m,(x,.098),(x+.03,.101),.003,.014,e)
        for j in range(12):
            s=j*tau/12;u=sin(s);v=cos(s)
            ray(m,(x+u*.031,.098+v*.031),(x+u*.037,.098+v*.037),.001,.014,e)
        poly(m,[(x-.051,.18),(x,.319),(x+.051,.18)],.011,e)
        for j in range(4):rect(m,x,.191+.024*j,.085-.016*j,.005,.012,b)
        for x in np.linspace(.021,.258,9):
            rect(m,x,-.104,.032,.123,.009,e)
            rect(m,x,-.11,.009,.078,.01,b)
            rect(m,x,-.036,.01,.054,.009,e)
    elif variant==1:
        # The wheel as fine white spokes over the south bank.
        x=.017;z=.057;r=.205
        for j in range(32):
            t=tau*j/32.;a=tau*(j+1)/32.
            p=(x+r*cos(t),z+r*sin(t))
            ray(m,(x,z),p,.00089,.009,b)
            ray(m,p,(x+r*cos(a),z+r*sin(a)),.004,.01,b)
            circle(m,x+(r+.012)*cos(t),z+(r+.012)*sin(t),.011,.011,e)
        for t in [-.169,.051]:ray(m,(t,-.197),(x,z),.007,.011,e)
        circle(m,x,z,.017,.012,e)
    elif variant==2:
        poly(m,[(-.251,-.094),(.263,-.094),(.187,-.201),(-.186,-.201)],.01,e)
        rect(m,-.017,-.062,.371,.067,.011,b)
        rect(m,.016,.009,.231,.073,.012,b)
        for n in range(8):
            rect(m,-.168+n*.042,-.056,.031,.031,.012,e)
            if n<5:rect(m,-.068+n*.042,.012,.03,.031,.013,e)
        ray(m,(-.084,.05),(-.084,.227),.004,.013,e)
        poly(m,[(-.084,.216),(.017,.185),(-.084,.166)],.014,b)
        rect(m,0,-.138,.42,.016,.012,b)
    else:
        # A night train and two white cable fans crossing the river.
        for s in [-1,1]:
            x=.139*s
            for j in range(13):
                ray(m,(x,.195),(x+.021*(j-6),-.101),.0015,.009,b)
            ray(m,(x+.03*s,-.16),(x,.233),.007,.01,e)
            rect(m,x,-.166,.044,.092,.011,e)
        rect(m,0.,-.12,.594,.044,.011,e)
        for i in range(5):
            rect(m,-.191+.088*i,-.079,.084,.038,.012,b)
            for j in range(3):rect(m,-.219+.088*i+.024*j,-.077,.016,.011,.013,e)
def route(m):
    rect(m,0.,.0,.594,.668,.002,'eee5ce')
    with m.coat('bfd5ba'):
        for x,z,w,h in [(-.173,.11,.168,.051),(.152,.024,.19,.107),(.116,-.242,.201,.058)]:
            pane(m,x,-.003,z,w,h,BOND)
    pts=[(-.274,-.212),(-.186,-.102),(-.169,.104),(-.07,.172),(.047,.184),(.144,.084),(.183,-.087),(.271,-.117)]
    for k,(a,b)in enumerate(zip(pts,pts[1:])):
        ray(m,a,b,.026,.004+.00013*k,'67bbd2')
        circle(m,*a,.026,.0042+.00013*k,'67bbd2')
    names=[('Westminster',-.165,-.178),('London Eye',-.006,-.047),('Embankment',-.16,.238),('Bankside',.08,.247),('London Bridge',.048,.076),('Tower',.101,-.151)]
    for k,(title,x,z)in enumerate(names):
        px,pz=pts[[0,1,2,4,5,6][k]]
        circle(m,px,pz,.017,.006,'142743')
        circle(m,px,pz,.011,.007,'f4f1e9')
        if k==1:
            ray(m,(px+.01,pz+.013),(x-.02,z-.017),.003,.008,'c63b26')
            circle(m,px,pz,.008,.009,'c63b26')
        words(m,title,x,-.01,z,.174,.028,INK,1)
    rect(m,.0,-.257,.561,.005,.005,'5a7986')
    words(m,'LONDON  /  RIVER BUS',.0,-.01,-.29,.469,.022,INK,1)
def frameprint(m,k):
    for z,w,h,d,r,tint in [(.0,.698,1.107,.057,.014,CHROME),(.0,.659,1.067,.027,.009,JET),(.0,.636,1.041,.011,.006,BOND)]:
        m.box((0,d*.5+.002+(.015 if tint==CHROME else .007 if tint==JET else .0),z),(w,d,h),tint,r)
    for s in (-1.,1.):
        for j in [-.453,.453]:
            orb(m,s*.327,.0,j,.006,.004,.006,CHROME,8,5)
        m.box((s*.312,-.001,0),(.005,.007,1.017),REVEAL)
        m.box((0,-.001,s*.509),(.62,.006,.007),REVEAL)
    rect(m,0,.414,.594,.162,.001,['12355a','245550','a43526','192a49','194273'][k])
    words(m,['Westminster','London Eye','River cruises','South Bank','River Bus'][k],0.,-.008,.418,.52,.069,'Ivory',1)
    if k<4:
        pal=[('ee9955','ffe3a0','bc5743','e98341','29324b'),('81bcbb','fff3d2','51928b','317a83','1b444d'),('e99861','ffedc6','bd5b4b','498988','282e53'),('27325a','ffde9f','4b5790','2b4770','102340')][k]
        rect(m,0,0,.594,.668,.002,pal[0])
        skyline(m,pal,k)
    else:route(m)
    words(m,['PARLIAMENT SQUARE','WATERLOO','THE THAMES','HUNGERFORD BRIDGE','RIVER SERVICES'][k],0.,-.008,-.381,.534,.042,INK,1)
    words(m,'L O N D O N',0.,-.008,-.448,.284,.022,INK,1)
    m.box((0,-.011,.515),(.658,.049,.021),RAIL,.005)
    m.box((.0,-.024,.5),(.584,.012,.011),GLOW,.002)
    # Optical highlight of the gasket and cover, separated from the paper.
    for v in (-1,1):m.box((v*.308,-.015,0.),(.007,.011,.97),CHROME,.002)
def seats(m,y,i):
    # Wrap existing plain seat slabs with individual dressed slats and fixing plates.
    for s in [-1,1]:
        with basis(m,.937,y+s*1.016,.0,-pi*.5):
            for j in range(6):
                col=['806042','785237','835c40','976745','86653e','856142'][(j+i)%6]
                v=-.255+.102*j;z=.506+.014*((j-2)/3.)**2
                with m.coat(col):m.box((0,v,z),(1.906,.093,.041),WOOD,.008)
                for x in (-.684,.684):m.band(x,v,z+.022,.006,.004,CHROME,8)
            for q in range(4):
                z=.599+q*.124
                with m.coat(['725136','816144','885b3b','845b41'][q]):m.box((0,.176,z),(1.898,.046,.116),WOOD,.008)
                for x in (-.684,.684):disk(m,x,.151,z,.007,.007,CHROME,9)
            for x in (-.926,.926):
                m.box((x,-.033,.235),(.09,.503,.453),SAIL,.019)
                m.box((x,-.033,.045),(.108,.531,.073),CHROME,.011)
                for v in (-.216,.162):m.band(x,v,.084,.015,.012,REVEAL,7)
                shadowline(m,[(x,-.203,.521),(x,-.21,.689),(x,-.152,.759),(x,.144,.788)],.021,CHROME)
            m.box((0,-.293,.35),(1.783,.034,.142),SAIL,.009)
            m.box((0,-.301,.441),(1.852,.019,.035),REVEAL,.004)
            m.box((0,-.29,.186),(1.811,.022,.177),SAIL,.009)
            m.box((0,-.296,.07),(1.77,.028,.063),JET,.005)
            for q in range(8):
                m.box((.641+.025*q,-.316,.331),(.011,.015,.083),JET,.003)
def build(w):
    for i,c in enumerate([-21.526,-10.474,1.522,10.917]):
        m=Surface();seats(m,c,i)
        for s in (-1,1):
            y=c+s*2.089
            with basis(m,1.17,y,1.711,-pi*.5):
                frameprint(m,((0,2),(1,4),(4,3),(2,1))[i][int(s>0)])
                for z in [-.377,.377]:m.box((0,.124,z),(.671,.167,.043),CHROME,.006)
        with basis(m,1.252,c,2.059,-pi*.5):
            m.box((0,.051,0),(2.761,.078,.487),RAIL,.017)
            m.box((0,.0,0),(2.719,.028,.451),SHADE,.011)
            words(m,['Westminster','River cruises','London Eye','Waterloo'][i],0.,-.021,.052,2.165,.219,'Ivory',1)
            words(m,['WESTBOUND','THE THAMES','RIVER BUS','SOUTH BANK'][i],0.,-.023,-.14,1.324,.061,'Ivory',1)
        w.add(PIER.child('Waterloo Pier — waiting shelter '+str(i+1)),m)
    w.p.notes.append('Eight stainless-framed print cases. Four original drawings, one diagrammatic orientation map without service predictions. Slatted seating retains the primary seat dimensions.')
