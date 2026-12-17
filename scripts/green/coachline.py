import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Street traffic. Metres, +X forward, original wheelbase and original motion skeleton.
Station lofts use a separate bonnet, roof arc, belt crease and recessed glass."""
from coachwork import Surface,weave,thread,lathe,loop,sphere,basis,roundpath,rotate,pi,tau,sin,cos,sh,np,PchipInterpolator,STEEL,JET,INK
from tyres import wheel,sleeve
from math import atan2,sqrt
from contextlib import contextmanager
RUB='Rubber';NI='Nickel';TY='Blackout';HIDE='Leather hide';GR='Gunmetal';GL='Canopy panes';LED='Headlight';TAIL='Tail light';TURN='Signal'
BLACK='TX'
# Axle centres and radius from parent-local data in the 14 Hz vehicle tracks.
sizes={'car':(-1.469,1.426,.346,.848),'hackney':(-1.462,1.44,.341,.838),'bus':(-3.352,2.666,.504,1.111)}
DARK='Black';FAB='Wool seat';GOLD='Yellow poles'
def curve(points,count=2):
    return PchipInterpolator(np.arange(len(points)),np.array(points),axis=0)(np.linspace(0.,len(points)-1,(len(points)-1)*count+1))
def wire(m,points,r,col=RUB,n=6,sub=3):
    thread(m,curve(points,sub),r,col,n)
def ribbon(m,p1,p2,c,flip=False):
    weave(m,[p1,p2],c,False,flip)
def endface(m,x,s):
    return basis(m,x,0.,0.,s*pi/2)
def punch(m,x,y,z,w,h,c,bar=.009,depth=.037):
    for s in [-1,1]:
        m.box((x,y,z+s*(h-bar)*.5),(w,depth,bar),c,min(.003,.232*bar))
        m.box((x+s*(w-bar)*.5,y,z),(bar,depth,h-1.79*bar),c,min(.003,.232*bar))
def seal(m,pts,y,z,r,c,n=6):
    thread(m,[(x,y,z+v)for x,v in pts],r,c,n,True)
def plate(m,x,y,z,rear=False,w=.539):
    m.box((x,y,z),(w+.044,.027,.16),RUB,.011)
    m.box((x,y-.017,z),(w+.011,.017,.126),NI,.004)
    m.box((x,y-.028,z),(w,.008,.119),'Plate' if rear else 'Ivory',.003)
    m.box((x-w*.472,y-.034,z),(.025,.005,.109),'Cab blue',.001)
    for s in (-1,1):
        m.tube((x+s*w*.457,y-.028,z),(x+s*w*.457,y-.038,z),.0052,NI,7)
def wheelset(m,kind):
    rear,front,r,width=sizes[kind]
    m.tube((0,-width,0),(0,width,0),r*.131,RUB,12)
    for s in [-1,1]:
        with basis(m,0.,s*width,0.,pi if s>0 else 0.):
            wheel(m,0.,0.,0.,r,False,kind=='car',9 if kind=='car' else (12 if kind=='bus' else 10))
            with basis(m,0,0,0,scale=(r/.343,)*3):
                sleeve(m,0,0,0,[(-.12,.285),(-.124,.293),(-.119,.303)],RUB,40)
                if kind=='car':
                    for j in range(9):
                        a=j*tau/9.
                        with basis(m,0,0,0,a,'y'):
                            for h in (-1,1):
                                m.tube((.084,-.145,0.),(.213,-.123,h*.049),.0091,NI,7,.014)
                elif kind=='hackney':
                    sleeve(m,0,0,0,[(-.128,.213),(-.133,.204),(-.129,.194)],NI,32)
                else:
                    m.tube((0.,-.124,0.),(0.,-.155,0.),.104,GR,24,.109)
                    for a in np.arange(10)*tau/10:
                        m.tube((.124*cos(a),-.127,.124*sin(a)),(.124*cos(a),-.142,.124*sin(a)),.0175,NI,6)
                for i in range(35):
                    with basis(m,0,0,0,tau*i/35,'y'):
                        for side in [1,-1]:
                            m.box((.337,side*.043,0),(.012,.063,.005),RUB,.001,rot=rotate(.414*side,'x'))
                # Valve and recessed rim, dark tread with no painted white ring.
                m.tube((.133,-.125,.145),(.137,-.151,.153),.0061,RUB,8)
def seat(m,x,y,z,w,c=HIDE,h=.61):
    m.box((x,y,z-.103),(.311,w*.7,.235),TY,.033)
    m.box((x,y,z),(.473,w,.11),c,.047)
    m.box((x-.184,y,z+h*.494),(.107,w,h),c,.042,rot=rotate(-.095,'y'))
    for s in (-1,1):
        m.box((x-.126,y+s*w*.419,z+h*.483),(.138,w*.192,h*.913),c,.042,rot=rotate(-.096,'y'))
        m.box((x+.012,y+s*w*.442,z+.037),(.445,w*.132,.097),c,.031)
        m.band(x-.218,y+s*.069,z+h+.036,.009,.123,NI,7)
    m.box((x-.212,y,z+h+.114),(.117,w*.68,.148),c,.045)
def cockpit(m,x,y,z,r=.184):
    # Wheel axis tilts toward driver. A raised hood over the instruments keeps the dash visually separate.
    m.box((x+.178,y,z+.023),(.171,r*2.24,.174),RUB,.049)
    m.tube((x+.17,y,z-.059),(x,y,z),.039,TY,12)
    with basis(m,x,y,z,-pi*.5):
        with basis(m,0,0,0,-.312,'x'):
            loop(m,0,0,0,r,r,.015,RUB,32,7)
            for a in [.169,pi-.169,pi*1.5]:
                m.tube((0,0,0),(r*cos(a),.0,r*sin(a)),.027,TY,8,.016)
            m.box((0,-.018,.0),(.148,.062,.106),TY,.026)
            m.tube((0.,-.049,0.),(0.,-.054,0.),.026,NI,12)
def mirror(m,x,y,z,s,c):
    # Housing with rubber stalk and a separate silvered insert.
    m.tube((x,y,z),(x-.029,y+.139*s,z+.059),.032,RUB,9,.027)
    yc=y+.182*s
    sphere(m,x-.008,yc,z+.092,.087,.136,.071,c,14,8)
    sphere(m,x-.064,yc,z+.092,.039,.125,.064,RUB,14,7)
    sphere(m,x-.076,yc,z+.093,.035,.112,.055,NI,14,7)
    m.box((x+.061,yc,z+.077),(.017,.167,.016),'Ivory',.005)
def glasspatch(m,pts,func,side=1,bead=.018,fillet=.065,sill=False):
    # Barycentric fan over a gently curved inset. Narrow double seal follows the corner radius.
    pts=roundpath(pts,fillet,n=5)
    centre=np.mean(pts,axis=0)
    if not sh.is_ccw(sh.Polygon(pts).exterior):pts=pts[::-1]
    p=[func(u,v,0.)for u,v in pts];p.append(func(*centre,0.))
    n=len(p)-1;f=np.array([[n,i,(i+1)%n]for i in range(n)],'i')
    m.skin(p,f if side<0 else f[:,::-1],GL)
    thread(m,[func(u,v,.003)for u,v in pts],bead,RUB,7,True)
    thread(m,[func(u,v,.016)for u,v in pts],bead*.314,NI if sill else TY,6,True)
def wipers(m,func,r=.0058):
    for s in [-1,1]:
        pts=[func(s*.486,.026,.019),func(s*.486,.055,.026),func(s*.42,.129,.026),func(s*.224,.145,.033)]
        wire(m,pts,r,RUB,6,2)
        m.tube(pts[0],pts[1],2.26*r,TY,9)
        wire(m,[func(s*.017,.124,.021),func(s*.19,.13,.024),func(s*.457,.124,.024),func(s*.756,.107,.021)],r*1.047,TY)
def rails(m,kind,body):
    rear,front,r,width=sizes[kind];car=kind=='car';bus=kind=='bus'
    for x in (rear,front):
        r0=r+(.089 if bus else .044)
        for s in [-1,1]:
            y=sidewidth(kind,x)
            a=np.linspace(-.43,pi+.43,37)
            row=lambda d,l:[(x+(r0+l)*cos(u),s*(y+d),r+(r0+l)*sin(u))for u in a]
            weave(m,[row(d,a0)for d,a0 in [(-.253,.0),(-.069,.0),(-.016,.0),(.0,.003)]],RUB,False,s>0)
            weave(m,[row(d,a0)for d,a0 in [(-.021,.0),(.002,.0),(.012,.011),(.014,.029),(.0,.048),(-.018,.062)]],body,False,s>0)
            thread(m,row(.003,.006),.0063,TY,7)
            m.tube((x,s*(y-.249),r),(x,s*(y-.217),r),r0*.987,TY,26)
def sidewidth(kind,x):
    if kind=='bus':return 1.293
    if kind=='hackney':return .957+.018*np.exp(-((x-1.502)/.542)**2)+.014*np.exp(-((x+1.57)/.483)**2)
    return .936+.026*np.exp(-((x-1.392)/.532)**2)+.035*np.exp(-((x+1.524)/.578)**2)
