"""Moored reception and service pontoon below Victoria Embankment.
w186177889 and w1256346289 in the same local frame as the UE street audit.
The operator's plan has a west bar, open Cormorant Deck and an east dining
wing. The precise tidal state, movable furnishings and event layout vary.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lambeth_pier import *
from equipment import table,pendant
QUAY=DATA['186177889'][:-1]
BASE=3.211
MOOR=2.661
JACK='Tarnished copper'
ZINC='Dull lead'
LITE='Limestone grey'
SHADE='PPC dark'
METAL='Black bronze'
OAK='Old oak.001'
TUB='Quay • Cornish grey'
LIGHT='Lamp globe'
SAGE='West End door sage'
W=49.519;B=7.136
def link(m,start,end,top0,top1,width,nav):
    tr,d=frame_pair(m,start,end)
    with tr:
        rise=top1-top0
        ang=-math.atan2(rise,d);h=math.hypot(d,rise)
        with basis(m,0.,0.,top0,ang,'y'):
            m.box((h*.5,0.,-.093),(h+.047,width,.19),TUB)
            if nav:
                for s in (-1,1):m.box((h*.5,s*(width*.5-.046),.531),(h,.132,1.14),METAL)
                return
            for side in (-1,1):
                off=side*(width*.5-.093)
                m.box((h*.5,off,.096),(h,.142,.197),METAL,.01)
                for k in range(6):
                    z0=.25+k*.135
                    m.box((h*.5,off,z0),(h,.012,.012),SILVER,.002)
                m.box((h*.5,off,1.054),(h,.096,.089),OAK,.022)
                m.box((h*.5,off,.968),(h,.062,.033),SILVER,.008)
                for u in np.linspace(.026,h-.024,max(3,round(h/1.21)+1)):
                    m.box((u,off,.539),(.054,.092,1.049),SILVER,.006)
            count=max(2,round(h/.187))
            for k in range(count):
                m.box(((k+.5)*h/count,.0,.006),(h/count-.004,width-.033,.016),'Limestone grey',.003)
            for u in (.092,h-.092):
                m.box((u,0.,.014),(.102,width-.156,.031),JACK,.005)
def wires(m,a,b,z,nav=False,fine=False):
    local,d=frame_pair(m,a,b)
    with local:
        if nav:
            m.box((d*.5,0.,z+.54),(d,.116,1.133),METAL);return
        m.box((d*.5,0.,z+1.084),(d+.054,.081,.064),CEDAR,.014)
        m.tube((0.,0.,z+.991),(d,0.,z+.991),.018,'Nickel',8)
        for j in range(6):
            h=z+.104+j*.15
            m.tube((0.,0.,h),(d,0.,h),.0056,SILVER,6)
        count=max(1,round(d/1.63))
        for u in np.linspace(.0,d,count+1):
            m.box((u,0.,z+.543),(.044,.067,1.091),SILVER,.006)
            m.box((u,0.,z+.091),(.079,.104,.192),METAL,.006)
        if fine:
            count=max(1,round(d/.147))
            for j in range(count):
                u=d*(j+.5)/count
                m.tube((u-.056,0.,z+.094),(u+.056,0.,z+.953),.0049,SILVER,5)
def canopy(m):
    # Visible soffit and rhythm of the roof struts
    z=BASE
    m.box((24.74,3.82,z+3.773),(50.782,9.389,.409),ZINC,.046)
    m.box((24.74,3.938,z+3.964),(50.629,9.151,.211),'Verde',.023)
    m.box((24.74,3.8,z+3.526),(50.681,9.182,.104),'Old oak',.021)
    for k in range(43):
        m.box((24.74,-.611+k*.211,z+3.467),(50.631,.176,.048),OAK if k%4 else PINE,.009)
    for v in (-.823,8.461):
        m.box((24.741,v,z+3.869),(50.636,.124,.456),JACK,.013)
        m.box((24.748,v,z+4.106),(50.747,.211,.062),ZINC,.009)
        m.box((24.741,v,z+3.593),(50.879,.146,.091),METAL,.012)
    for u in (-.601,50.084):
        m.box((u,3.802,z+3.895),(.156,9.344,.418),JACK,.013)
        m.box((u,3.812,z+4.114),(.211,9.449,.089),ZINC,.009)
    for j in range(18):
        u=.293+j*2.88
        m.box((u,3.872,z+3.378),(.181,9.014,.232),OAK,.012)
        for s in (-1,1):
            v=3.554+s*2.702
            m.box((u,v,z+1.664),(.194,.211,3.354),OAK,.017)
            m.box((u,v,z+.134),(.243,.264,.276),JACK,.011)
            m.box((u,v,z+2.974),(.264,.32,.264),METAL,.015)
            # Radial fork to both sides of the wide oak canopy.
            for d in (.0,pi):
                with basis(m,u,v,z+2.409,d):
                    m.box((0.,.841,.44),(.136,1.953,.157),PINE,.018,rotate(.488,'x'))
            m.band(u,v+.298*s,z+3.246,.084,.097,LIGHT,12)
    # Low sedum canopy. Each rosette sits on its own mat inside the coping.
    for j in range(91):
        for k in range(17):
            u=.023+j*.549+.092*sin(k*4.174);v=-.404+.529*k+.052*cos(j*.92)
            mat=['Clover','Verde','West End door sage','Clover','Verde','Clover','Verde'][(k*13+int(39*sin(j*.21))+j*j)%7]
            sphere(m,u,v,z+4.064,.366,.343,.071+.047*cos(k*2.761+j*.847)*sin(k*.571),mat,6,3)
    for u in (16.821,29.069):
        m.box((u,1.361,z+4.479),(.547,.971,1.176),METAL,.033)
        m.box((u,1.366,z+5.092),(.681,1.103,.134),'Black bronze',.019)
        m.box((u,1.366,z+4.961),(.681,1.103,.049),ZINC,.009)
def curtain(m,a,b,nav=False,solid=False,leaf=-1):
    tr,d=frame_pair(m,a,b)
    with tr:
        z=BASE
        if nav:
            m.box((d*.5,0.,z+1.646),(d,.159,3.386),SHADE)
            return
        count=max(1,round(d/1.461))
        if solid:
            m.box((d*.5,0.,z+1.637),(d,.149,3.323),SHADE,.009)
            n=max(2,round(d/.179))
            for j in range(n):
                m.box(((j+.5)*d/n,-.094,z+1.621),(d/n-.009,.043,3.237),SHADE if j%3 else 'Black bronze',.005)
        for j in range(count+1):
            u=d*j/count
            m.box((u,0.,z+1.676),(.073,.192,3.361),METAL,.008)
            m.box((u,-.101,z+1.643),(.046,.041,3.283),JACK,.007)
            if j>0 and not solid:
                span=d/count;center=u-span*.5
                if leaf==j:
                    door(m,center,-.02,z+.049,span,2.616,METAL,BRASS,1,1,1,-1,.146,False,True)
                    glass(m,center,.012,z+2.949,span-.06,.538)
                else:glass(m,center,.012,z+1.613,span-.061,3.177)
        for h in (.087,3.196):
            m.box((d*.5,.0,z+h),(d,.192,.148),METAL,.013)
def lounge(m,u,v,rot,nav):
    with basis(m,u,v,BASE,rot):
        if nav:
            m.box((0,.024,.491),(2.143,1.115,.987),'Dressed');return
        m.box((0,.025,.176),(2.149,1.048,.301),OAK,.074)
        for s in (-1,1):
            m.box((s*.497,.0,.381),(.974,.962,.231),'Vellum',.095)
            m.box((s*.493,.393,.703),(.962,.269,.623),'Ivory lacquer',.104,rotate(-.166,'x'))
            m.box((s*1.013,.007,.521),(.191,1.052,.679),SAGE,.074)
            m.box((s*.716,.165,.641),(.331,.201,.416),SAGE if s>0 else 'Tea rose',.055,rotate(.511*s,'y'))
def dining(m,nav):
    z=BASE
    # East wing, pale featured table / left of the river-facing entry
    for u in (5.396,12.731):
        if nav:
            m.box((u,3.766,z+.481),(5.309,2.867,.971),CEDAR);continue
        m.box((u,3.793,z+.826),(5.671,1.279,.083),'Vellum',.027)
        for q in (-2.149,2.15):
            for d in (-.478,.478):
                m.box((u+q,3.782+d,z+.394),(.079,.091,.788),METAL,.009)
        for k in range(7):
            x0=u+(k-3)*.748
            if not k%2:
                pendant(m,x0,3.79,z+2.144,z+3.412,.214,False)
                st.plant(m,x0,3.811,z+.872,.412,.101,'Old gilt',True)
            for s in (-1,1):
                d=3.793+s*.411
                m.band(x0,d,z+.876,.12,.019,'Bone china',15,.136)
                m.box((x0+.145,d,z+.888),(.048,.166,.034),'Vellum',.006)
                m.band(x0-.119,d-.114,z+.948,.038,.151,'Old gilt',12,.05)
                y0=3.793+s*.891
                for s1 in (-1,1):
                    for s2 in (-1,1):m.band(x0+s1*.18,y0+s2*.17,z+.221,.021,.447,PINE,8)
                m.box((x0,y0,z+.458),(.465,.478,.072),SAGE,.021)
                m.box((x0,y0+s*.219,z+.693),(.464,.063,.474),SAGE,.026)
    if nav:
        m.box((40.653,2.41,z+.594),(12.516,1.284,1.187),PINE)
    else:
        # Brass and oak west bar
        m.box((40.653,2.43,z+.531),(12.51,1.25,1.063),OAK,.021)
        m.box((40.653,2.436,z+1.124),(12.748,1.397,.131),TUB,.023)
        for j in range(66):
            u=34.614+j*.185
            m.box((u,3.073,z+.526),(.152,.073,1.053),CEDAR,.013)
        for j in range(12):
            u=35.119+j*.997
            m.band(u,3.639,z+.368,.042,.759,METAL,12)
            m.band(u,3.639,z+.027,.237,.051,'Old gilt',16)
            m.band(u,3.639,z+.771,.221,.103,SHADE,18)
            pendant(m,u,2.649,z+2.346,z+3.411,.167,False)
            for k in range(4):
                st.decanter(m,u+(k-2)*.171,2.298,z+1.191,.089,.248+.133*abs(cos(j+k)),.11*k,['English green','Old oak.001','Claret glass'][k%3],CREAM,GILT)
        with basis(m,z=BASE-.058):
            for j in range(3):
                tables(m,34.918+j*4.616,5.334,.212*j,.471)
    for u,s in ((16.419,-1.),(29.672,1.)):
        m.box((u,2.667,z+1.729),(.843,2.737,3.411),METAL,.023)
        if not nav:
            m.box((u-s*.408,2.687,z+.693),(.098,2.126,1.077),'Recess dark',.014)
            m.box((u-s*.491,2.687,z+.274),(.415,2.299,.126),TUB,.029)
        lounge(m,u-s*2.134,1.855,-s*.49,nav)
        lounge(m,u-s*2.289,5.038,pi+s*.462,nav)
        if not nav:
            m.band(u-s*2.784,3.381,z+.192,.372,.384,OAK,16,.419)
            m.band(u-s*2.784,3.381,z+.42,.561,.081,TUB,26)
            st.plant(m,u-s*3.34,6.32,z,1.391,.291,'Black bronze',True)
def reception(nav=False):
    m=Module()
    # Exclude the outer mooring quay and separate the gangways so the
    # collision surface can follow their gradient without hidden steps.
    poly=QUAY[2:5]+QUAY[19:25]
    prism(m,poly,.289,BASE,'PPC dark','Limestone grey')
    # Narrow west arm and the fixed hinge at the embankment
    prism(m,[(49.124,-.785),(56.031,-.659),(55.755,3.569),(49.037,3.226)],.314,BASE,'PPC dark',TUB)
    link(m,(53.439,-3.948),(53.117,1.117),5.156,BASE,2.974,nav)
    link(m,(23.097,10.596),(23.056,17.822),BASE,MOOR,3.047,nav)
    for a,b in [((49.064,-.712),(51.727,-.593)),((55.074,-.712),(55.898,-.683)),
        ((55.893,-.677),(55.638,3.506)),((55.638,3.506),(50.123,3.153)),
        ((50.138,3.153),(49.87,10.569)),((49.87,10.569),(24.647,10.592)),
        ((21.443,10.593),(6.176,10.555)),((6.176,10.555),(6.215,8.587)),
        ((6.215,8.587),(-.369,8.541)),((-.369,8.541),(-.549,-.553)),((-.549,-.553),(49.029,-.717))]:
        wires(m,a,b,BASE,nav,True)
    for x1,x2,x3,right in [(.328,16.528,15.731,False),(29.493,49.164,30.361,True)]:
        curtain(m,(x1,1.219),(x2,1.219),nav,True)
        curtain(m,(x2,1.219),(x2,7.073),nav,False,2 if not right else -1)
        curtain(m,(x2,7.073),(x1,7.073),nav,False,4)
        curtain(m,(x1,7.073),(x1,1.219),nav,False,2 if right else -1)
    dining(m,nav)
    if not nav:
        canopy(m)
        for u in (.613,6.042,19.627,39.692,48.471):
            ring(m,u,8.396 if u<6.1 else 10.534,BASE+.681,pi,.29)
        for u in (.969,16.92,28.739,47.982):
            for v in (-.177,7.825):
                m.band(u,v,BASE-.701,.343,1.513,SHADE,13)
                m.band(u,v,BASE+.139,.229,.472,JACK,13,.197)
                m.band(u,v,BASE+.39,.241,.064,OAK,13)
        # Source-plan concrete deck, perimeter brass and paired projecting lamps.
        for u in np.arange(6.4,49.9,.309):
            if 21.61<u<24.66:continue
            m.box((u,8.904,BASE+.004),(.305,3.416,.019),TUB,.003)
        for x0 in (51.654,55.115):
            m.box((x0,-3.642,5.929),(.25,.454,1.636),SHADE,.019)
            m.box((x0,-3.644,6.744),(.31,.481,.061),JACK,.011)
            m.box((x0,-3.872,6.311),(.186,.059,.176),LIGHT,.009)
        m.box((50.372,-3.656,5.899),(2.278,.242,1.619),METAL,.019)
        type0(m,'WOODS QUAY',50.337,-3.829,6.074,1.916,.218,'Old gilt',2,23,.021)
        type0(m,'VICTORIA EMBANKMENT',50.347,-3.831,5.701,1.866,.101,'Dressed',1,29,.015)
        for s in (.0,1.):
            m.box((50.381,-3.794,5.463+.913*s),(1.984,.045,.022),BRASS,.004)
        with basis(m,25.831,7.429,BASE+3.778,pi):
            m.box((0.,-1.103,.061),(6.294,.124,.473),METAL,.013)
            type0(m,'WOODS QUAY',0.,-1.181,.061,4.251,.294,'Old gilt',2,38,.019)
    else:
        m.box((50.336,-3.646,5.857),(2.511,.338,1.72),METAL)
        for x0 in (51.654,55.115):
            m.box((x0,-3.642,5.929),(.29,.454,1.69),SHADE)
    return m
def mooring(nav=False):
    m=Module()
    poly=QUAY[5:19]
    prism(m,poly,.307,MOOR,'PPC dark','Quay • Cornish grey')
    count=len(poly)
    for k in range(count):
        a=poly[k];b=poly[(k+1)%count]
        if k==count-1:continue
        wires(m,a,b,MOOR,nav)
        if nav:continue
        tr,d=frame_pair(m,a,b)
        with tr:
            m.box((d*.5,0.,MOOR-.15),(d,.156,.274),METAL,.012)
            for u in np.arange(1.367,d-1.,2.247):
                m.box((u,-.046,MOOR-.849),(.317,.33,1.488),'Black rubber',.051)
                for dz in (.463,1.315):
                    m.tube((u,-.246,MOOR-dz),(u,-.277,MOOR-dz),.044,SILVER,8)
            if d>7.:
                for u in np.arange(2.671,d-1.36,8.073):
                    m.band(u,.287,MOOR+.177,.122,.351,METAL,12,.093)
                    m.band(u,.287,MOOR+.384,.158,.09,METAL,13)
                    m.box((u,.287,MOOR+.016),(.397,.411,.038),SILVER,.007)
                    m.box((u,-.025,MOOR+.984),(.301,.123,.084),LIGHT,.015)
    if not nav:
        for k in (7.458,19.969,37.081,66.307,91.903,112.732,139.217):
            v=21.161+.1418*(k-4.16)
            m.band(k,v,MOOR-.399,.238,4.163,METAL,16)
            m.band(k,v,MOOR+1.664,.257,.193,JACK,16,.056)
        # Brass edging at the gangway
        m.box((23.139,17.41,MOOR+.01),(3.44,.332,.031),JACK,.009,rotate(.14,'z'))
    return m
