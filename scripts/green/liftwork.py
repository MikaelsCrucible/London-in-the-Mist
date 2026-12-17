import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Three-stop public lift beside the downstream Hungerford bridge.
The car, inner doors and outer landing doors use separate transforms.
Call buttons, door tracks and wire ropes are stationary."""
from twostairs import *
from cocinita import sign,vertical
from moving import MotionPack
CAR=J.child('Golden Jubilee Lift',323.695,44.386,5.113)
FLOORS=[("QUEEN'S WALK",0.,-pi*.5,'G'),('RIVERSIDE TERRACE',3.243,pi*.5,'1'),('JUBILEE BRIDGE',6.725,pi,'2')]
SMOKE='Atrium glass'
TEAL='6e9692'
SILVER='b5bfba'
M='Steel'
def pane(m,l,r,y,b,t,glass=SMOKE):
    m.poly([(l,y,b),(r,y,b),(r,y,t),(l,y,t)],np.array([(0,1,2),(0,2,3)],'i'),glass)
def door(m,cabin):
    # Positive local x is to the visitor's right. The same leaf can slide
    # either way. Clear opening 110 cm. Panels overlap a narrow gasket.
    w=.557;v=-1.111 if cabin else -1.257
    pane(m,-.265,.265,v,.177,2.017)
    for s in [-1,1]:
        m.box((s*.258,v,1.085),(.041,.057,2.17),N,.005)
        m.box((s*.274,v-.002,1.085),(.009,.061,2.161),DARK,.002)
    for z,h in [(.089,.178),(2.066,.167),(.446,.048),(1.091,.027)]:
        m.box((0,v,z),(w-.013,.053,h),STEEL if h<.099 else N,.004)
    for z in (.955,1.576):
        for j in range(5):
            x=(j-2)*.084
            m.tube((x,v-.002,z),(x,v+.002,z),.013,WHITE,8)
    if not cabin:
        for j in range(9):m.box((0,v-.027,.041+.009*j),(.361,.003,.002),IRON)
def registration(m,h,level,code):
    y=-1.362
    # Brushed sills, security edge and two recessed guide channels.
    m.box((0,-1.327,-.045),(1.467,.443,.087),N,.009)
    for a in [-1.269,-1.332,-1.398]:
        m.box((0,a,-.001),(1.295,.009,.005),DARK,.002)
    for side in [-1,1]:
        m.box((side*.617,y,1.108),(.127,.116,2.229),N,.007)
        m.box((side*.555,y-.021,1.094),(.014,.083,2.187),DARK,.003)
    m.box((0,y,2.261),(1.488,.139,.179),STEEL,.008)
    m.box((0,y-.069,2.272),(.596,.016,.128),DARK,.006)
    words(m,'LIFT    '+code,0.,y-.078,2.271,.424,.077,'Canopy light',0)
    for side in [-1,1]:
        m.box((side*.869,y+.032,1.161),(.336,.07,2.323),N,.013)
        for z in [.138,.849,1.609,2.141]:
            m.tube((side*.972,y-.003,z),(side*.972,y-.012,z),.016,IRON,8)
    # Tactile call plate, embossed legend and status ring. Legible at arm's length.
    m.box((.835,y-.014,1.167),(.177,.041,.624),DARK,.017)
    m.box((.835,y-.037,1.163),(.152,.017,.598),N,.007)
    m.box((.835,y-.047,1.344),(.133,.006,.153),DARK,.004)
    words(m,code,.835,y-.052,1.349,.064,.086,'Canopy light',0)
    for rad,d,finish in [(.052,.056,IRON),(.046,.067,'Canopy light'),(.037,.075,N)]:
        m.tube((.835,y-.043,1.042),(.835,y-d,1.042),rad,finish,18)
    for i in [0,1,3,5]:
        m.tube((.829+.014*(i%2),y-.046,.956-.011*(i//2)),(.829+.014*(i%2),y-.049,.956-.011*(i//2)),.0035,N,6)
    for j in range(4):m.box((.835,y-.049,1.163+.013*j),(.074,.004,.004),DARK,.001)
    vertical(m,-.839,y-.014,1.523,.292,.026,.344,'25455a')
    sign(m,code,-.839,y-.028,1.561,.119,.143,'ebead9',0)
    sign(m,'LEVEL',-.839,y-.028,1.421,.187,.043,'dddfd6',0)
    vertical(m,0,y-.001,2.509,1.903,.077,.263,'18415a',.012)
    sign(m,h,0,y-.044,2.522,1.634,.126,'dadfda',0)
    vertical(m,0,y-.048,2.398,1.901,.009,.024,'dea339',.002)
def screen(m,i,select,levels=FLOORS):
    for side in [-1,1]:
        m.box((side*1.338,-1.331,4.953),(.134,.133,9.957),STEEL,.018)
        m.box((side*1.219,-1.309,4.949),(.048,.054,9.884),N,.007)
        with m.coat(TEAL):
            m.box((side*1.336,-1.398,4.966),(.135,.023,9.925),TRIM,.006)
    hems=[.071,1.33,2.761,3.242,4.652,5.994,6.725,8.058,9.553,9.863]
    for j,(b,t)in enumerate(zip(hems,hems[1:])):
        door=i>=0 and j in [i*3,i*3+1]
        for l,r in [(-1.263,-1.041),(1.041,1.263)] if door else [(-1.253,1.253)]:
            pane(m,l,r,-1.337,b+.012,t-.012)
            # Narrow pale vertical spacers are visually distinct from the opening.
            xs=np.linspace(l+.034,r-.034,3 if door else 22)
            for k,x in enumerate(xs):
                if k%3==0:
                    m.box((x,-1.342,.5*(b+t)),(.023,.039,t-b-.02),N,.003)
                else:
                    vertical(m,x,-1.345,.5*(b+t),.018,.021,t-b-.019,TEAL if k%3==1 else '91aea4',.003)
        if not door or j==3*i:
            m.box((0.,-1.344,b),(2.59,.094,.053),N,.006)
        if not door and j%3==2:
            for q in range(5):
                vertical(m,0.,-1.34,b+.075+q*(t-b-.149)/4.,2.583,.085,.054,TEAL,.004)
        for x in [-1.19,1.19]:
            m.tube((x,-1.332,b+.059),(x,-1.378,b+.059),.017,STEEL,7)
    if i>=0:
        h,z,theta,code=levels[i]
        with basis(m,0,0,z):registration(m,h,z,code)
    else:
        for v in [-.934,-.37,.364,.893]:
            m.box((v,-1.248,4.899),(.056,.081,9.786),STEEL,.005)
        for v in [-.658,-.617,-.576,.572,.613,.654]:
            m.tube((v,-1.23,.038),(v,-1.23,9.734),.011,DARK,7)
def cabin(m,express=False):
    m.box((0,0,-.097),(2.286,2.286,.194),N,.021)
    m.box((0,0,.002),(2.179,2.179,.012),IRON,.007)
    for j in range(12):m.box((0,(j-5.5)*.173,.011),(2.017,.008,.006),STEEL,.002)
    m.box((0,0,2.321),(2.293,2.298,.231),STEEL,.029)
    m.box((0,0,2.197),(2.131,2.12,.028),WHITE,.01)
    for a in (-.728,.728):
        m.box((a,0,2.173),(.116,1.536,.021),N,.007)
        m.box((a,0,2.159),(.092,1.483,.016),'Canopy light',.005)
    for k in range(4):
        with basis(m,0,0,0,pi*.5*k):
            m.box((1.076,-1.075,1.126),(.092,.092,2.254),N,.012)
            for side in [-1,1]:
                pane(m,min(.587*side,1.06*side),max(.587*side,1.06*side),-1.061,.097,2.17)
                m.box((side*.579,-1.063,1.097),(.041,.052,2.192),N,.004)
                m.box((side*.804,-1.059,.115),(.454,.071,.215),N,.009)
                m.tube((side*.637,-.952,.914),(side*1.019,-.952,.914),.026,N,10)
                for x in [.69,.971]:m.tube((x*side,-.952,.914),(x*side,-1.066,.914),.016,STEEL,8)
    pane(m,-.603,.603,-1.056,.087,2.17)
    m.box((0.,-1.042,.107),(1.202,.054,.203),N,.008)
    m.tube((-.661,-.949,.914),(.662,-.949,.914),.026,N,12)
    if express:
        with basis(m,0.,0.,0.,pi):
            pane(m,-.601,.601,-1.056,.087,2.17)
            m.box((0.,-1.042,.107),(1.202,.054,.203),N,.008)
            m.tube((-.661,-.949,.914),(.662,-.949,.914),.026,N,12)
    with basis(m,0.,-1.046,0.,pi):
        m.box((.289,-.028,1.384),(.347,.061,.793),N,.029)
        for i,code in enumerate(['G','1','2']):
            if express and i==1:continue
            z=1.133+.166*i
            m.tube((.341,-.039,z),(.341,-.079,z),.053,DARK,16)
            m.tube((.341,-.079,z),(.341,-.086,z),.043,WHITE,16)
            words(m,code,.341,-.087,z,.042,.044,DARK,0)
            words(m,['RIVER','HALL','BRIDGE'][i],.201,-.064,z,.129,.029,DARK,0)
        m.box((.287,-.061,1.64),(.232,.019,.087),DARK,.006)
        words(m,'LIFT',.284,-.072,1.643,.151,.047,'Canopy light',0)
def build(w):
    p=MotionPack('Hoist',REF)
    m=Surface();c=Module()
    for i,(name,z,a,k) in enumerate(FLOORS):
        with basis(m,0,0,0,a):screen(m,i,name)
    screen(m,-1,'rear')
    for z,h,b,fin in [(-.039,.156,2.799,STEEL),(9.87,.148,2.843,STEEL),(10.004,.121,2.883,N),(10.109,.099,2.828,DARK)]:
        m.box((0.,0.,z),(b,b,h),fin,.029)
    for r in range(6):
        m.box((0.,-.849+r*.328,10.167),(2.669,.062,.052),N,.011)
    for x in [-1.266,1.266]:
        for y in [-1.263,1.263]:
            m.band(x,y,10.186,.067,.093,STEEL,12,.051)
    c.box((0.,0.,4.981),(2.812,2.812,10.39),N)
    w.add(CAR,m,c)
    car=Surface();cabin(car);p.define('Three stop car',car)
    p.place('Three stop car',CAR,660,108)
    for j in range(2):
        m=Surface();door(m,j==1)
        t=['Station glass door','Inner glass door'][j]
        p.define(t,m)
        for i,(name,z,a,code) in enumerate(FLOORS):
            h=CAR.child(name,z=0 if j==1 else z,angle=a)
            for k in range(2):
                p.place(t,h.child(name+' leaf',x=(k-.5)*.558),661+6*j+2*i+k,105)
    p.notes+=['Codes 660–672. Door pairs and cabin are independent. Controls and shell remain on the static cell. Lobby doors open only after car arrival.']
    p.write()
    for i,(name,z,a,code) in enumerate(FLOORS):
        h=CAR.child(name,z=z,angle=a)
        w.cameras+=[h.view(7710+i,(.267,-3.763,1.643),(0.,-.851,1.346),73)]
