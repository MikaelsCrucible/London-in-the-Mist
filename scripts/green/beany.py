import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The converted container at the north edge of Hungerford Bridge.
Original geometric paintwork. Canopy arms, ground locks and corner posts left exposed."""
from undercroft import *
import shapely as shp
Y='e4ad35';TEAL='087980';DEEP='135373'
def stripes(m,w):
    # Two diagonals running over the ribs. Trim the stripes to each high and low surface independently.
    for k in range(31):
        left=-.5*w+w*k/31.
        for offset,b,d in [(0.,.13,-1.291),(.13,w/31.-.13,-1.317)]:
            x=left+offset
            for lo,hi in [(0.,2.581)] if x<-1.496 or x>1.506 else [(0.,1.039),(2.244,2.607)]:
                with m.coat(TEAL):
                    m.box((x+b*.5,d+.071,.5*(hi+lo)),(b,.139,hi-lo),G,.002)
                rect=shp.box(x,lo,x+b,hi)
                for s,tint in [(-1.351,'123c71'),(.311,'175774'),(1.982,'073f6f'),(3.651,'1e4a7a'),(5.331,'173e78')]:
                    poly=shp.Polygon([(-4.,s-3.164),(4.,s+3.154),(4.,s+3.823),(-4.,s-2.495)])
                    a=shp.intersection(rect,poly)
                    if a.area<.000022:continue
                    with m.coat(tint):pierce(m,list(a.exterior.coords)[:-1],d-.002,.003,G)
def corners(m,h):
    for s in [-1.,1.]:
        u=h.w*.5*s
        for j in range(11):
            y=-1.111+j*.227
            fairbox(m,u+.034*s,y,1.445,.094,.221,2.353,'126d77')
            fairbox(m,u+.085*s,y-.071,1.445,.051,.077,2.353,'235478')
        for y in [1.186,-1.264]:
            fairbox(m,u,y,1.374,.123,.173,2.593,'214059')
            for z in [.143,2.641]:
                m.box((u,y,z),(.16,.201,.153),C,.014)
                m.tube((u,y-.108,z),(u,y-.118,z),.041,Z,11)
            for z in [.389,1.685,2.411]:
                m.box((u,y-.086,z),(.128,.05,.093),U,.004)
                fixings(m,u,y-.116,z,.041,.016)
    for z in [.217,2.627]:
        fairbox(m,0.,-1.324,z,h.w,.131,.13,'25436c')
    for u in [-1.531,1.604]:
        fairbox(m,u,-1.351,1.756,.094,.156,1.426,'9f3839')
        m.band(u,-1.441,1.821,.022,1.495,U,8)
        for z in [1.277,1.647,2.174,2.445]:m.band(u,-1.441,z,.037,.05,C,8)
def shadecloth(m):
    # Slight scallop on the straight-edge roller, pressure from the support arms.
    pts=[]
    for t in np.linspace(0.,1.,11):
        a=[]
        for k in range(23):
            f=(k-11)*.179
            z=2.733-.416*t-.038*sin(pi*t)*(.7+.26*cos(6.78*f))+.004*sin(23*f)
            a.append((f,-1.321-1.563*t,z))
        pts.append(a)
    with m.coat('aacdda'):weave(m,pts,G,False)
    m.tube((-2.071,-1.379,2.731),(2.071,-1.379,2.731),.071,ALU,11)
    m.tube((-2.031,-2.881,2.314),(2.031,-2.881,2.314),.044,ALU,12)
    for s in [-1.,1.]:
        x=1.828*s
        m.box((x,-1.442,2.496),(.116,.119,.432),E,.007)
        m.tube((x,-1.461,2.454),(x-.359*s,-2.146,2.271),.035,ALU,8)
        m.tube((x-.359*s,-2.146,2.271),(x,-2.865,2.299),.029,ALU,8)
        m.band(x-.359*s,-2.146,2.279,.061,.094,U,10)
        m.tube((s*1.886,-2.882,2.314),(s*2.089,-2.882,2.314),.043,U,11)
def counter(m):
    for k in range(6):shaft(m,-1.232+k*.177,1.139,-.972)
    # Double group espresso machine, hopper and tamper.
    m.box((.952,-.928,1.341),(.789,.508,.393),Z,.038)
    m.box((.956,-.931,1.541),(.812,.524,.056),U,.006)
    m.box((.952,-1.186,1.429),(.706,.034,.129),STEEL,.008)
    for k in range(12):m.box((.967+.047*(k-5.5),-1.204,1.419),(.004,.013,.091),DARK)
    words(m,'ESPRESSO',.968,-1.211,1.317,.446,.041,L,2)
    for k in range(11):
        x=.695+(k%5)*.129;y=-.803-(k//5)*.151
        m.band(x,y,1.608,.048,.074,L,9,.042)
        m.band(x,y,1.648,.046,.009,L,9)
    m.band(1.612,-.78,1.383,.121,.448,Z,12)
    m.band(1.607,-.78,1.757,.102,.292,'Dark glass',11,.192)
    m.band(1.607,-.78,1.907,.201,.038,DARK,11)
    # Paper takeaway cups, till and bakery shelf.
    till(m,.136,-1.181,1.141,-.048)
    for x,count in [(.346,4),(.497,7),(-.293,5)]:
        for k in range(count):m.band(x,-1.098,1.216+k*.023,.044,.141,L,11,.058)
    drinks(m,.188,.651,1.166,12,281)
    for j in range(3):
        z=1.268+.316*j
        m.box((-1.57,.814,z),(1.791,.396,.037),WO,.004)
        for k in range(12):
            x=-2.268+k*.126
            drink(m,x,.818,z+.019,.051,.131,'bd965c'if k%3 else 'f1dab1')
    m.box((-1.382,-1.34,1.173),(.663,.232,.043),U,.009)
    for k in range(7):
        x=-1.639+.0834*k
        with m.coat('c58c4d'):
            orb(m,x,-1.321,1.232,.052,.085,.056,G,7,5)
    v=-1.501
    m.box((-1.406,v,1.274),(.627,.014,.229),V)
    m.box((-1.406,v+.112,1.386),(.627,.223,.013),V)
    for s in [-1.,1.]:m.band(-1.411+s*.311,v,1.277,.008,.22,E,7)
def posters(m):
    r=Random(66012)
    card(m,-2.243,-1.375,1.502,1.009,1.397,['BEANY GREEN','SPECIALTY COFFEE','HOUSE BLEND','BANANA BREAD','COCKTAILS','CRAFT BEER','SOFT DRINKS'],r,Z,'Chalkboard',L)
    card(m,2.308,-1.389,1.629,.877,1.23,['COFFEE','LATTE','LONG BLACK','FLAT WHITE','MOCHA','CAKE'],r,OAK,Z,L)
    for j,(col,dye) in enumerate([('e6ab32','b72736'),('143967','f8d6a3'),('c22b35','f3bf47'),('1c7564','ded7b5')]):
        x=(j-1.5)*.775
        fairbox(m,x,-1.346,.669,.775,.053,.768,col)
        with m.coat(dye):
            if j in (0,3):
                pts=[(x+.314*cos(2*pi*k/14.)*(1. if not k%2 else .49),.677+.314*sin(2*pi*k/14.)*(1. if not k%2 else .49)) for k in range(14)]
                pierce(m,pts,-1.378,.015,G)
            else:
                disk(m,x,-1.379,.672,.305,.305,G,24)
                with m.coat(col):disk(m,x-.067,-1.381,.714,.147,.147,G,18)
    fairbox(m,-2.304,-1.677,.191,.843,.463,.404,'a62122',.022)
    fairbox(m,-2.303,-1.687,.424,.869,.487,.071,'b92622',.011)
    for x in [-2.599,-2.013]:
        m.box((x,-1.925,.371),(.051,.026,.137),DARK,.007)
        m.box((x,-1.946,.403),(.069,.021,.016),STEEL,.004)
def build(w):
    h=COFFEE
    m=Surface();n=Module()
    body(m,n,h,Z);stripes(m,h.w);corners(m,h);shadecloth(m);posters(m);counter(m);roller(m,1.523,.124,2.778,1.297,.673)
    n.box((-2.298,-1.682,.211),(.873,.504,.48),OAK)
    w.add(h,dress(m,'fair',rays=26,scale=3.41),n)
    m=Surface();n=Module();r=Random(6583)
    for i,(x,y,a) in enumerate([(-1.673,-2.521,-.253),(2.289,-2.086,.358)]):
        with basis(m,x,y,.002,a):
            board(m,0.,.0,'HOT COFFEE'if i==0 else 'BEANY GREEN',['FLAT WHITE','LONG BLACK','ESPRESSO','BANANA BREAD']if i==0 else ['BEER','COCKTAILS','COLD DRINKS','TAKEAWAY'],r,col=OAK,w=.653)
        n.box((x,y,.618),(.661,.441,1.312),Z)
    for x,y in [(-3.451,-1.127),(3.375,-1.279),(3.389,-.336)]:
        shrub(m,x,y,.012,.274,r,Z,1.349)
        n.band(x,y,.278,.353,.58,WO,12)
    w.add(h,m,n)
    warm(w.p,h,.0,-1.213,2.566,(.0,-.221,1.556),369,82,(1.,.809,.661))
    warm(w.p,h,-.81,-1.812,2.47,(-.738,-1.405,.846),162,64,(1.,.904,.821))
    for i,(eye,aim,deg) in enumerate([((1.541,-7.828,1.693),(.0,-1.659,1.661),69),((-3.874,-5.518,1.625),(.61,-1.049,1.676),76),((.133,-3.698,1.67),(.171,-1.103,1.485),66),((6.975,-2.992,1.713),(-.431,-1.878,1.333),80)]):
        for sky in [1,5] if i in (0,2)else [1]:w.cameras.append(h.view(7530+i,eye,aim,deg,sky))
