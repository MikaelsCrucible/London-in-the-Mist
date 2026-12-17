import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Sculpted canvas. Each gore meets a raised aluminium rib and a diagonal
brace under the crown. Matching cast pedestal, woven seat and foot rail."""
from embankdeck import *
from undercroft import drink
def sail(m,c,u,v,t,angle):
    with basis(m,u,v,.01,angle),basis(c,u,v,.01,angle):
        m.box((0.,0.,.049),(.659,.647,.093),'Granite',.023)
        m.box((0.,0.,.091),(.591,.598,.033),D,.012)
        m.band(0,0,.226,.071,.29,S,14)
        m.band(0,0,1.713,.039,2.78,Q,14)
        c.box((0.,0.,.048),(.65,.64,.095),D)
        c.band(0,0,1.5,.046,2.946,D,10)
        for z,r in [(.293,.081),(1.892,.055),(2.113,.068),(2.965,.082),(3.107,.05)]:
            m.band(0,0,z,r,.044,D,14)
        if not t:
            # Pinned and folded. The loose cloth bows slightly above the tie.
            data=[]
            for a,b,g,q in [(.298,.957,1.,.167),(.261,1.244,1.,.081),(.171,1.712,.52,0.),(.206,2.108,.71,-.076),(.196,2.631,.63,-.137),(.136,2.892,.44,-.174),(.053,3.101,.0,-.171)]:
                r=[]
                for i in range(64):
                    ang=i*tau/64;w=a+.034*g*(cos(8*ang)+.32*cos(16*ang))
                    r.append((w*cos(ang+q),w*sin(ang+q),b+g*(.041*sin(4*ang)-.035*cos(8*ang))))
                data.append(r)
            weave(m,data,'Linen',shade=.126)
            thread(m,data[0],.011,L,5,True)
            m.band(0,0,1.726,.203,.077,'Linen',22)
            for i in range(8):
                t=i*tau/8
                m.tube((.227*cos(t+.156),.227*sin(t+.156),.826),(.159*cos(t),.159*sin(t),1.687),.009,Q,6)
        else:
            r=1.896 if t==1 else 1.658
            for i in range(8):
                with basis(m,0.,0.,0.,tau*i/8):
                    def web(s,j):
                        a=tau/8
                        x=1.-j*(1.-cos(a));y=j*sin(a)
                        z=3.059-.63*s-.078*sin(pi*s)-.118*sin(pi*j)*s
                        return r*x*s,r*y*s,z
                    rows=[[web(s,j)for j in np.linspace(0.,1.,7)]for s in [.023,.446,.767,1.]]
                    rows.append([(x+.011,y,z-.129-.016*sin(.991*j))for j,(x,y,z)in enumerate(rows[-1])])
                    fabric='Linen'if t==1 else 'Marl'
                    weave(m,rows,fabric,False,True,.016+.006*(i%3))
                    weave(m,[[(x,y,z-.01)for x,y,z in seq]for seq in rows],fabric,False,False,.088)
                    thread(m,[r[0]for r in rows[:-1]],.012,L,6)
                    thread(m,rows[-1],.007,L,6)
                    m.tube((.027,0.,2.957),(r,0.,2.412),.014,A,7)
                    m.tube((.028,.0,2.116),(r*.61,.0,2.629),.011,Q,7)
                    m.band(r*.61,0.,2.629,.019,.034,D,9)
            m.band(0,0,3.06,.12,.087,A,16,.062)
            m.band(0,0,3.12,.04,.041,Q,14,.024)
def chair(m,c,x,y,ang):
    with basis(m,x,y,.009,ang),basis(c,x,y,.009,ang):
        for a in [-1,1]:
            for b in [-1,1]:
                m.tube((a*.241,b*.23,.016),(a*.153,b*.156,.448),.011,D,7,.014)
                m.band(a*.241,b*.23,.014,.016,.021,'Grip',7)
        def arc(a,up):
            t=.459*up
            return (.233+t*.075)*cos(a),-.026+(.23+t*.124)*sin(a)+.028*up,.452+t*(.596+.398*sin(a))
        for z in [0.,.267,1.]:
            thread(m,[arc(t,z)for t in np.linspace(-.36,pi+.36,21)],.016 if z else .022,D,8)
        for i,a in enumerate(np.linspace(-.36,pi+.36,21)):
            m.tube(arc(a,0.),arc(a,1.),.012 if i in [0,20]else .006,D,6)
        m.tube((-.218,-.172,.432),(.218,-.172,.432),.016,D,7)
        for j in range(-5,6):
            m.tube((j*.036,-.167,.431),(j*.036,.206-.0034*j*j,.436),.008,D,6)
        m.band(0,0,.46,.214,.036,'Marl',18,.219)
        c.box((.0,.0,.238),(.466,.428,.475),D)
        c.box((.0,.179,.648),(.478,.109,.461),D)
def pedestal(m,c,x,y,ang,high,r):
    with basis(m,x,y,.009,ang),basis(c,x,y,.009,ang):
        ht=1.084 if high else .758
        lathe(m,0.,0.,[(.004,0.),(.282,.0),(.288,.022),(.241,.042),(.085,.079),(.043,.107),(.041,ht-.088),(.115,ht-.062),(.231,ht-.048)],D,17)
        if high:
            thread(m,[(.197*cos(i*tau/18),.197*sin(i*tau/18),.284)for i in range(18)],.0125,Q,7,True)
            for a in range(4):
                with basis(m,0.,0.,0.,a*pi/2):m.tube((0.,0.,.282),(.197,.0,.282),.009,S,6)
        else:
            for sg in [-1,1]:chair(m,c,r.uniform(-.066,.051),sg*r.uniform(.613,.731),r.uniform(-.149,.171)+(0. if sg==1 else pi))
        rad=.361 if high else .404
        m.band(0,0,ht-.029,rad,.038,S,28)
        m.band(0,0,ht-.005,rad-.002,.018,L,28,rad-.011)
        c.band(0,0,ht*.5,rad,ht,D,12)
        if r.random()<.72:
            drink(m,-.138,.077,ht+.004,.041,.132,r.choice(['cdbd8e','ebdbb0','4b7b7c']))
            m.box((.124,.098,ht+.006),(.15,.119,.004),'Vellum',rot=rotate(.31,'z'))
            if not high:
                m.band(.048,-.139,ht+.01,.114,.017,L,19,.126)
                m.band(.048,-.139,ht+.024,.069,.024,'Bistro',13,.066)
def build(w):
    r=Random(1249)
    for j,(x,y,t,a,centers) in enumerate([
        (3.868,-9.95,1,.457,[(1.477,-10.226,1.349,False),(6.153,-9.719,1.539,False),(3.567,-7.733,.223,True),(9.97,-9.812,-.112,False),(.391,-7.528,.27,True)]),
        (33.891,-10.211,0,.367,[(32.222,-9.39,.334,True),(34.147,-8.071,.283,True),(35.432,-11.302,-.446,True)]),
        (54.882,-9.58,2,.244,[(52.967,-10.473,-.087,False),(56.583,-9.168,.214,False),(54.259,-7.841,.413,True)]),
        (71.493,-9.69,1,.159,[(69.523,-10.386,.142,False),(73.512,-10.376,-.104,False),(71.622,-7.688,-.079,True),(65.324,-9.889,.0,True)]),
        (77.334,-10.036,0,-.179,[(75.666,-10.293,-.124,False),(79.222,-10.091,.33,False),(77.879,-7.616,.0,True)])]):
        m=Surface();c=Module()
        sail(m,c,x,y,t,a)
        for u,v,b,high in centers:pedestal(m,c,u,v,b,high,r)
        w.add(RF,m,c)
    for i,(eye,target,f)in enumerate([((74.543,-8.695,1.639),(70.521,-10.947,1.399),72),((6.993,-11.517,1.443),(4.657,-9.686,1.198),75),((32.27,-7.71,1.61),(33.37,-11.,1.08),73)]):
        w.cameras.append(RF.view(7905+i,eye,target,f))
