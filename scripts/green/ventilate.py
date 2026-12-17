import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Northumberland Ave return of No.1 Embankment Place. The upper screens and
X grille shadow the cobalt shop doors at the foot of the Golden Jubilee stairs.
The user-facing bays are built independently of both rail tracks and bridge deck."""
from chandlery import *
DEPTH=37.734
JET='303731'
GILT='a78f61'
BLUE='1e4978'
def motor(m,x,y,z):
    # Door cylinder and push plate
    m.box((x,y,z),(.083,.043,.309),'Steel',.007)
    m.tube((x,y-.022,z+.073),(x,y-.113,z+.073),.017,'Nickel',11)
    m.tube((x,y-.113,z+.073),(x-.132,y-.113,z+.073),.017,'Nickel',11)
    m.tube((x,y-.017,z-.063),(x,y-.044,z-.063),.024,'Dull lead',10,.018)
def shutter(m,x,y,w,h,ink):
    with basis(m,x,y,0.):
        vertical(m,0.,.114,h*.5,w,.084,h,'14232a',.005)
        for z in np.arange(.044,h-.041,.13):
            vertical(m,0.,.057,z,w-.065,.039,.129,ink,.008)
            vertical(m,0.,.036,z-.045,w-.069,.011,.013,'263240',.002)
        for a in [-w*.5,w*.5]:vertical(m,a,.0,h*.5,.086,.107,h+.036,'343a3c',.007)
        m.box((.0,-.013,.089),(w-.062,.044,.087),'Steel',.005)
def leaf(m,x,y,width,h,service=False,handle=1):
    with basis(m,x,y,0.):
        if service:
            vertical(m,0.,.056,h*.5,width-.009,.061,h,BLUE,.003)
            for j in range(14):
                z=.352+.042*j
                vertical(m,0.,.02,z,width-.155,.043,.026,'132e47',.004)
            vertical(m,.0,-.003,1.49,.197,.017,.207,'21354a')
            sign(m,'KEEP',.0,-.021,1.532,.136,.037,'e3dbbe')
            sign(m,'CLEAR',.0,-.021,1.457,.165,.037,'e3dbbe')
        else:
            vertical(m,.0,.329,h*.5,width,.067,h,'151b22')
            pane(m,.0,.02,h*.5,width-.006,h-.03,V)
            for a in [-1,1]:
                vertical(m,a*(width*.5-.038),.003,h*.5,.074,.078,h,BLUE)
                vertical(m,.0,-.003,h*.5+(h*.5-.052)*a,width-.023,.091,.102,BLUE)
            vertical(m,.0,-.001,.261,width-.025,.069,.363,'1d4874')
            for i in range(6):disk(m,(i-2.5)*.116,-.033,1.538,.013,.013,'Cill white',10)
        motor(m,handle*(width*.5-.142),-.008,1.019)
        for z in [.18,1.019,h-.267]:
            m.band(-handle*(width*.5-.018),-.027,z,.014,.143,'Steel band',8)
        m.box((0.,-.041,.095),(width-.015,.072,.167),'Steel band',.005)
def vent(m,r,b,rv,h):
    # Lozenge ironwork and small individual louvres, cropped to the actual arch
    # including the narrower upper row. A single flat dark texture would lose the depth.
    def width(z):return r*sqrt(max(.0001,1.-((z-b)/rv)**2))
    with m.coat('303333'):
        pierce(m,[(-r,b-h),(r,b-h)]+[(r*cos(a),b+rv*sin(a)) for a in np.linspace(0.,pi,27)],-.012,.123,T)
    for z in np.arange(b-h+.022,b+rv-.018,.061):
        u=(width(z) if z>b else r)
        with basis(m,.0,-.041,z,.389,'x'):
            m.box((.0,.0,.0),(2*u,.062,.023),'Rail',.002)
    with m.coat('3c4140'):
        sweep(m,r,b,rv,-.104,.074,.186,T,n=35)
        for s in [-1,1]:m.box(((r+.028)*s,-.073,b-h*.5),(.073,.123,h+.034),T,.003)
    n=4;Y=-.085
    def top(x):return b+rv*sqrt(max(0.,1.-(x/r)**2))
    for x in np.linspace(-r,r,n+1):
        m.box((x,Y,(top(x)+b-h)*.5),(.054,.076,top(x)-b+h+.018),'Steel band',.006)
    dz=(rv+h)/4.
    for j in range(4):
        z=b-h+j*dz
        w=width(z) if z>b else r
        m.box((.0,Y,z),(2*w,.113,.067),'Steel band',.003)
        for k in range(n):
            a=-r+k*2*r/n+.027;d=a+2*r/n-.054
            if a<-w+.009:a=-w+.032
            if d>w-.009:d=w-.032
            for s,e in [(a,d),(d,a)]:
                v=width(z+dz-.031) if z+dz-.031>b else r
                if (s-e)*(s-max(-v+.016,min(e,v-.016)))<=.039:continue
                m.tube((s,Y-.008,z+.029),(max(-v+.016,min(e,v-.016)),Y-.008,min(z+dz-.03,top(e)-.014) if abs(e)<v else z+dz-.042),.022,'Steel tubes',7)
def panel(m,pitch,seed):
    # The flat green-grey panels above are set back from the colonnade.
    g=Random(seed*97+125)
    m.box((.0,.164,7.264),(pitch,.238,4.115),F)
    for j in range(2):
        for n in range(3):
            t=g.choice(['3c4040','434544','444846','3f4546'])
            vertical(m,pitch*(n-1)/3,.074,6.395+1.791*j,pitch/3-.017,.156,1.778,t,.009)
    for j in range(3):
        x=pitch*(j-1)/3;d=pitch/3*.5
        with m.coat(JET):
            m.box((x,-.053,5.764),(2*d-.057,.056,.527),T,.003)
        for s in (-1.,1.):
            m.box((x,-.136,5.776+s*.253),(d*2-.029,.067,.047),'Steel band',.004)
            m.box((x+d*s,-.133,5.779),(.046,.073,.561),'Steel band',.005)
            m.tube((x-d+.025,-.119,5.776+s*.243),(x+d-.025,-.114,5.776-s*.243),.022,'Dull lead',6)
    m.box((.0,-.053,5.432),(pitch-.025,.244,.093),'Granite',.006)
    # The signature band of small dark cutouts above the cream parapet
    vertical(m,0.,.012,9.301,pitch,.26,.514,'20282a',.004)
    for j in range(4):
        m.box((pitch*((j+.5)/4-.5),-.092,9.363),(.138,.176,.538),P,.008,shade=.09)
    for z,h in [(9.076,.112),(9.631,.201),(9.777,.072)]:
        m.box((0.,-.132,z),(pitch,.243,h),P,.007,shade=.087)
    m.box((0.,.329,9.819),(pitch+.004,1.422,.089),'Dull lead',.014)
def entry(m,pitch,i):
    rv=1.143;r=pitch*.5-.472
    S=4.063
    vent(m,r,S,rv,1.558)
    spandrel(m,r+.035,S,rv+.017,5.408,-.018,P,.303)
    for side in [-1,1]:
        for k in range(10):
            m.box((side*(r+.18),.131,.27+.538*k),(.302,.273,.534),P,.004,shade=.119+k*.006)
        m.box((side*(r+.304),.048,7.312),(.397,.365,3.674),P,.008,shade=.101)
    m.box((.0,-.099,2.437),(r*2+.146,.21,.142),'Black bronze',.007)
    if i in (5,6):
        leaf(m,-.538,.063,1.067,2.37)
        leaf(m,.538,.063,1.067,2.37,handle=-1)
        for a in [-1,1]:shutter(m,a*(r+1.11)*.5,.1,r-1.121,2.371,'263a49')
        vertical(m,.0,-.068,2.344,2.267,.085,.389,BLUE)
        sign(m,'OCEAN LEISURE',.0,-.117,2.343,1.949,.148,'e7e5d8',3)
        vertical(m,.296,.021,1.275,.311,.029,.23,'e0ddd0')
        sign(m,'CLOSED',.291,.001,1.306,.22,.051,'363e40')
        sign(m,'2023',.291,.001,1.221,.119,.027,'46545a')
    elif i in (0,3):
        leaf(m,.0,.11,1.162,2.377,True)
        for a in [-1,1]:
            shutter(m,a*(r+.605)*.5,.083,r-.622,2.376,'253d4c')
    elif i in (2,7,4):
        for j in range(4):
            x=(j-1.5)*r*.5
            if i==7 and j==2:transfer(m,x,.177,r*.25-.032,2.358,0,824)
            elif i==2 and j==0:transfer(m,x,.166,r*.25-.016,2.356,4,832)
            else:transfer(m,x,.158,r*.25-.011,2.371,([2,7,3,5]if i==4 else [0,1,6,7])[j],944+i*11+j)
        pane(m,.0,.069,1.199,r*2,2.36,V)
        mullions(m,0.,.048,r,2.389,cols=4,paint=BLUE)
    else:
        shutter(m,.0,.09,r*2-.053,2.354,'293d47')
    panel(m,pitch,i)
def cornice(m,pitch):
    m.box((0.,-.047,5.349),(pitch,.336,.09),'Granite',.004)
    m.box((0.,-.052,5.273),(pitch,.298,.053),'Limestone grey',.005)
    m.box((0.,-.052,5.418),(pitch,.262,.051),'Limestone grey',.005)
    m.box((0.,-.049,9.971),(pitch,.518,.242),'Stone',.007,shade=.061)
    m.box((0.,-.074,10.115),(pitch,.63,.112),P,.007,shade=.09)
    m.box((0.,.499,10.213),(pitch,1.846,.108),'Dull lead',.013)
def joints(m,x,seed):
    g=Random(seed)
    for i in range(11):
        m.box((x,-.131,i*.475+.235),(.412,.274,.468),P,.005,shade=g.uniform(.063,.182))
    m.box((x,-.089,5.229),(.465,.417,.099),'Stone',.006)
    for z in [6.357,8.198]:
        m.box((x,-.149,z),(.457,.346,1.843),P,.011,shade=g.uniform(.139,.214))
    for z in [9.249,9.634]:m.box((x,-.14,z),(.47,.472,.389),P,.01,shade=.172)
    m.box((x,-.174,.221),(.444,.316,.457),'Granite',.009,shade=.122)
    for u in range(7):
        # Vertical streaks below the coping
        a=g.uniform(-.194,.194)
        with m.coat(g.choice(['898478','9d988d','98927c'])):
            pierce(m,[(a-.017,9.063),(a+.019,9.063),(a,g.uniform(8.613,8.997))],-.324,.002,T)
def blockout(w):
    m=Surface();n=Module();s=DEPTH/8.
    for j in range(8):
        x=s*(.5+j)
        with basis(m,x,0.,0.):
            entry(m,s,j)
            cornice(m,s)
        if j in (1,5):
            bracket(m,x+s*.5,-.252,3.564)
        if j in(3,7):
            # Folded flagpole and raised letter blade from the marine storefront.
            arm=x+s*.5
            m.tube((arm,-.252,3.718),(arm,-1.461,5.051),.026,'Steel tubes',8)
            m.tube((arm,-.251,3.713),(arm,-.289,3.714),.133,'Steel band',14)
            for d in [-1,1]:
                with basis(m,arm,-.923,3.868,d*pi*.5):
                    vertical(m,.0,-.019,.0,.741,.05,.379,'18305a',.021)
                    sign(m,'OCEAN',.0,-.049,.057,.622,.083,'d9dbd5')
                    sign(m,'LEISURE',.0,-.049,-.081,.508,.061,'d3e1de')
        if j==5:warm(w.p,SOUTH,x+1.932,-1.327,3.024,(x,-.153,.831),166.,81,(1.,.876,.706))
        joints(m,j*s,6332+j)
    joints(m,DEPTH,331)
    m.box((DEPTH*.5,.83,5.029),(DEPTH,.823,10.229),'Rail')
    n.box((DEPTH*.5,.898,5.073),(DEPTH,1.88,10.346),P)
    w.add(SOUTH,m,n)
def build(w):
    blockout(w)
    for i,(p,t,a)in enumerate([((-8.79,-2.12,10.616),(-11.889,8.492,11.173),90),((-12.317,2.978,6.746),(-7.418,8.23,7.639),79),((-22.272,1.829,6.743),(-9.372,8.042,7.747),76),((-3.082,4.962,6.743),(-21.312,8.426,7.611),81),((-27.303,-3.222,6.731),(-21.97,7.841,8.958),77),((-2.092,-4.649,12.15),(-18.932,8.017,10.681),79)]):
        w.cameras.append(J.view(8240+i,p,t,a))
    w.p.notes+=['The blue marine frontage on Northumberland Avenue has screened work lights, operable looking door iron, deep X grilles with angled ventilators, a green-grey panel storey and pierced parapet. Openings are interpreted from street views and are closed to the player.']
