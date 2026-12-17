import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The timber grill across the short end of the summer court. Street-side only."""
from undercroft import *
def server(m):
    # Stainless pass. Hinges, griddle and counter drawers remain visible from the riverwalk.
    for j in range(4):
        x=-1.373+1.25*j
        m.box((x,.919,1.694),(1.243,.073,1.038),E,.012,shade=.068*j)
        m.box((x-.462,.871,1.641),(.048,.063,.288),Z,.005)
        for z in [1.365,2.025]:
            m.box((x+.525,.864,z),(.174,.043,.079),STEEL,.004)
            fixings(m,x+.525,.839,z,.054,.013)
        m.box((x,.62,1.204),(1.236,.427,.187),Z,.006)
        m.box((x,.693,1.326),(1.233,.594,.061),DARK,.004)
        for v in [-1.,1.]:
            m.tube((x+v*.398,.411,1.214),(x+v*.398,.344,1.214),.043,U,11)
            m.box((x+v*.398,.331,1.214),(.013,.031,.047),Z,.003)
        m.box((x,.629,2.286),(1.241,.765,.233),E,.008)
        for v in np.arange(-.51,.59,.057):
            m.box((x+v,.218,2.283),(.019,.026,.156),C,.002)
    # Bags stacked at the passing counter, ticket printer, cash screen and cold cans.
    r=Random(1284)
    for j in range(7):
        x=-1.973+.178*j;h=r.uniform(.131,.226)
        with m.coat(r.choice(['c69b63','d3b481','d0ac75'])):
            m.box((x,-.838,1.143+h/2),(.177,.124,h),G,.004)
            m.box((x,-.838,1.143+h),(.177,.102,.07),G,.011,rotate(.172,'x'))
        m.box((x,-.906,1.176+h),(.134,.011,.017),OAK)
    for i in [-1.315,.02,1.031]:
        for j in range(7):
            m.box((i+r.uniform(-.009,.011),-1.279,1.146+j*.004),(.194,.179,.004),L,.001)
    drinks(m,-2.627,-1.314,1.142,6)
    drinks(m,-2.589,-1.044,1.142,7,21)
    till(m,1.741,-1.197,1.141,-.029)
    for j in range(3):
        x=2.247+.247*j
        m.box((x,-.974,1.166),(.23,.218,.038),L,.004)
        for z,r,d,tint in [(.048,.089,.044,'c28549'),(.073,.094,.027,'4c261e'),(.091,.085,.019,'db9c27'),(.109,.089,.025,'66773a'),(.135,.091,.038,'c87936')]:
            with m.coat(tint):orb(m,x,-.959,1.153+z,r,r,d,G,12,6)
        for k in range(11):
            a=k*2.414;d=.007+.0046*k
            m.band(x+d*cos(a),-.959+d*sin(a),1.323-.01*(k/8)**2,.0033,.002,L,6)
        m.band(x,-.959,1.348,.002,.134,OAK,6)
def fascia(m,h):
    for x in [-3.686,3.713]:
        card(m,x,-1.346,1.612,.872,1.272,['TRUFFLE','BURGERS','CLASSIC','TRUFFLE','SIDES','DRINKS'],Random(135+x),Z,'Chalkboard',L)
    m.box((0,-1.359,2.48),(3.349,.091,.325),Z,.009)
    sign(m,'TRUFFLE   BURGER',0.,-1.409,2.482,2.886,.183,'ffe3ad',0)
    # Double sided dark sign seen beneath the ribs from the main walk.
    for x in [-3.851,-1.621]:
        m.box((x,-.891,3.063),(.051,.064,.543),DARK,.006)
    m.box((-2.776,-.951,3.208),(2.682,.24,.536),Z,.01)
    for a in [0.,pi]:
        with basis(m,-2.776,-.951,3.208,a):
            letters(m,'BURGERS',0.,-.136,.0,2.445,.327,'ffd490')
            fixings(m,0.,-.135,0.,1.268,.203)
    m.box((-2.991,-2.176,3.238),(.22,2.366,.373),Z,.014)
    for a in [-pi*.5,pi*.5]:
        with basis(m,-2.991,-2.176,3.238,a):letters(m,'BURGERS',0.,-.119,.0,2.063,.245,'ffdb99')
    for y in [-2.926,-1.812]:
        m.band(-2.991,y,3.029,.047,.245,DARK,7)
    for j in range(3):roller(m,-.654+1.361*j,.291,2.752,1.327,1.04)
    for j in range(3):
        x=.391+j*1.389
        m.box((x,-1.021,3.171),(1.372,.117,.583),Z,.006)
        sign(m,['TRUFFLE','CLASSIC','VEGGIE'][j],x,-1.091,3.266,1.101,.181,'ffde97')
        sign(m,'BURGER',x,-1.091,3.042,.953,.146,'f0c684',0)
def build(w):
    h=BURGER;m=Surface();n=Module()
    body(m,n,h);timber(m,h,-3.,3.,0.);marquee(m,h.w);server(m);fascia(m,h)
    w.add(h,dress(m,'fair',rays=25,scale=3.433),n)
    for x in [-2.211,.0,2.211]:
        warm(w.p,h,x,-.639,2.373,(x,-.138,1.381),251,78,(1.,.843,.654))
        warm(w.p,h,x,-1.936,2.69,(x,-1.106,.953),194,79)
    for i,(eye,aim,deg)in enumerate([((-2.361,-8.619,1.67),(-.5,-1.529,1.742),77),((-7.127,-5.776,1.703),(-1.392,-1.427,1.724),77),((.936,-3.354,1.628),(.817,-.61,1.395),77),((-10.637,-8.916,1.671),(.93,-1.227,1.93),72)]):
        for sky in ([1,5] if i==1 else [1]):w.cameras.append(h.view(7540+i,eye,aim,deg,sky))
