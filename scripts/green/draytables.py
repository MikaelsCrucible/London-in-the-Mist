import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Separate street fixtures for the under-bridge food court.
Small damages, bar stools, picnic drink cups and ticket stubs use the same local scale."""
from undercroft import *
YEL='ecae3d';OR='dc772e'
PAL=['213e3b','563d62','2c655b','11262b']
def basket(m,x,y,z,a,r):
    with basis(m,x,y,z,a):
        m.box((0.,0.,.003),(.244,.144,.005),L,.002)
        for s in [-1,1]:
            m.box((0.,s*.073,.022),(.246,.004,.046),L,.001,rotate(-s*.237,'x'))
            m.box((s*.122,.0,.022),(.004,.149,.046),L,.001,rotate(s*.217,'y'))
        for j in range(23):
            t=r.random();u=r.uniform(.0,2.*pi)
            with m.coat(r.choice(['e3a345','cc8a43','d6a153','e0a632'])):
                m.box((r.uniform(-.068,.068),r.uniform(-.033,.033),.015+.0026*j),(.076+.036*t,.01,.011),G,.001,rotate(u,'z')@rotate(.35*sin(u),'y'))
        m.band(-.084,.042,.029,.028,.055,L,10,.034)
        m.band(-.084,.042,.056,.031,.004,'Cayenne',9)
def meal(m,x,y,z,r):
    with basis(m,x,y,z,r.uniform(-.382,.263)):
        basket(m,-.086,.017,.0,.13,r)
        drink(m,.116,.038,0.,.054,.162,r.choice(['995536','dd9b4b','e78331','cabc7e']))
        m.tube((.122,.04,.133),(.132,.027,.225),.005,WO,7)
        for j in range(3):m.box((.109,-.09,.002+.002*j),(.121,.081,.002),L,rot=rotate(r.uniform(-.135,.077),'z'))
        for k in range(5):
            m.band(r.uniform(-.16,.034),-.112+r.uniform(-.021,.051),.003,.003,.003,OAK,6)
def furniture(m,n,r,i):
    dye=OR if i in (0,3,6) else YEL
    l=1.914;d=.516
    m.box((0.,0.,.738),(l+.034,d+.024,.065),DARK,.011)
    fairbox(m,.0,.0,.777,l,d,.032,dye,.009)
    for x in [-.812,.812]:
        m.box((x,.0,.088),(.074,1.386,.059),Z,.007)
        m.box((x,.0,.698),(.061,d,.052),Z,.004)
        for s in [-1,1]:
            m.box((x,s*.196,.388),(.059,.056,.64),Z,.004)
            m.box((x,s*.587,.254),(.066,.064,.391),Z,.004)
            m.box((x,s*.398,.284),(.039,.471,.049),Z,.004,rotate(s*.516,'x'))
            m.box((x,s*.604,.042),(.074,.123,.104),DARK,.004)
            m.band(x,.185*s,.796,.009,.008,STEEL,7)
    for s in [-1.,1.]:
        m.box((0.,s*.591,.453),(l+.017,.239,.065),Z,.007)
        for k in [-1.,1.]:
            m.box((0.,s*.591+k*.063,.491),(l,.119,.029),DARK,.008,shade=r.uniform(.01,.14))
        for x in [-.814,.814]:
            for k in [-1,1]:
                m.band(x,s*.591+k*.063,.507,.009,.006,STEEL,7)
    for k in range(4):
        x=r.uniform(-.79,.7);s=1 if k%2 else -1
        fairbox(m,x,s*.254,.793,r.uniform(.013,.062),.002,.003,'ba803b',.0)
    if i in (0,2,5):meal(m,r.uniform(-.458,-.046),-.018,.795,r)
    if i in (0,1,4,5):
        drink(m,r.uniform(.313,.693),-.022,.794,.053,.183,'db8932')
    n.box((0.,.0,.386),(l,1.329,.805),Z)
def barrel(m,n,r,i):
    m.band(0.,0.,.507,.307,1.014,DARK,21,.307)
    for z in [.069,.344,.711,.958]:
        m.band(0.,0.,z,.329,.035,Z,22)
        m.band(0.,0.,z+.017,.323,.009,E,22)
    m.band(0.,0.,1.042,.472,.071,Z,29)
    m.band(0.,0.,1.077,.453,.012,DARK,31)
    for k in range(9):
        a=2*pi*k/9.
        with basis(m,0,0,0,a):
            with m.coat([YEL,'d27354','72b797'][k%3]):
                if k%2:thread(m,[(u,-.31,.533+.043*sin(52*u+1.3))for u in np.linspace(-.081,.081,12)],.017,G,6)
                else:pierce(m,[(-.053,.618),(.016,.618),(-.011,.563),(.068,.563),(-.013,.464),(.009,.522),(-.066,.522)],-.316,.017,G)
    if i in (0,3):meal(m,.039,.02,1.086,r)
    n.band(0.,.0,.539,.41,1.112,WO,11)
def build(w):
    r=Random(44309)
    seats=[(323.591,13.08,.069),(323.434,16.055,.024),(323.371,19.072,-.059),(323.58,22.236,-.023),(327.345,14.268,1.601),(326.79,20.891,1.582)]
    for i,(x,y,a) in enumerate(seats+[(326.251,17.419,0.),(321.875,11.861,.243),(327.244,23.591,-.214),(323.323,24.533,.418)]):
        h=HUNGER.child('Summer table '+str(i+1),x,y,5.115,a)
        m=Surface();n=Module()
        if i>=len(seats):barrel(m,n,r,i-len(seats))
        else:furniture(m,n,r,i)
        w.add(h,dress(m,'fair',rays=17,scale=2.4),n)
    m=Surface();n=Module()
    for x,y in [(322.131,25.981),(329.57,24.971),(329.675,19.872),(330.871,13.212)]:
        shrub(m,x,y,5.107,.297,r,WO,1.513)
        n.band(x,y,5.394,.311,.633,Z,10)
    w.add(HUNGER,m,n)
    h=HUNGER.child('Riverside lights over benches',.0,.0,5.114)
    m=Surface();n=Module()
    rows=[]
    for x,y in [(321.71,10.504),(321.79,18.116),(321.813,24.617)]:
        m.band(x,y,.071,.249,.145,Z,12,.193)
        m.box((x,y,1.622),(.128,.136,3.297),WO,.007)
        for z in [.166,.264,2.951,3.185]:
            m.box((x,y,z),(.151,.156,.053),Z,.004)
        n.box((x,y,1.413),(.237,.231,3.119),WO)
        rows.append((x,y,3.088))
    from courtlights import bulbs
    for k,p in enumerate(rows):
        bulbs(m,p,(329.666,p[1]+(.625 if k==0 else -.651),2.815),.247)
        if k:bulbs(m,rows[k-1],p,.284)
    w.add(h,m,n)
    # Task lighting from actual lamp rows. Keep the floor with a gentle warm
    # edge and cold ambient spill instead of changing global exposure.
    for x,y in [(324.067,10.973),(325.728,17.785),(325.496,24.226)]:
        warm(w.p,h,x,y,2.616,(x+.098,y+.21,.731),283,88,(1.,.828,.654))
    for i,(eye,aim)in enumerate([((319.,4.81,6.762),(327.,22.,6.777)),((320.933,9.924,6.671),(324.5,28.09,6.893)),((320.662,33.,6.732),(324.692,17.,6.551)),((324.93,14.724,6.72),(323.584,13.1,5.943)),((325.361,23.139,6.746),(331.409,18.737,6.746))]):
        for sky in ([1,5]if i in [0,3] else [1]):w.cameras.append(HUNGER.view(7560+i,eye,aim,78.,sky))
