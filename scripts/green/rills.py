import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Dry plaza: two staggered runs of water and a short row perpendicular to
the river. Original nozzle layout and timing, small holes allow walking
through when the water drops. The spiral current is driven by the material.
No plant equipment protrudes above the low stainless drain covers."""
from embankdeck import *
from moving import MotionPack
from math import floor
SPLASH='https://www.southbankcentre.co.uk/whats-on/jeppe-heins-appearing-rooms/'
WIDTH=1.226
def jets(m,x,y,k,r):
    # Jet breaks up gradually towards the top. Separate filaments, curved
    # against a south-westerly breeze, thin out toward the fall.
    for arm in range(3):
        twist=r.uniform(.1,tau);zb=r.uniform(.797,1.072) if arm else r.uniform(.921,1.047)
        pts=[]
        count=14 if not arm else 11
        for j in range(count+1):
            t=j/count;z=t*zb
            spin=twist+5.371*t
            radius=(.015+.008*t+.041*t**3)*(.82+.39*r.random())
            d=(.005+.021*t+.14*t**3)*(0.139 if not arm else 1.)
            x0=x+cos(spin)*d+.094*t**2
            y0=y+sin(spin)*d-.048*t**3
            if arm:radius*=.433
            pts.append([(x0+cos(k*tau/6)*radius*max(.161,1.-.928*(t**6)),y0+sin(k*tau/6)*radius*max(.213,1.-.864*(t**5)),z) for k in range(6)])
        weave(m,pts,'Foam',smooth=True)
    # Top and sides carry fine droplets. Lower spray lands in a narrow splash
    # band either side of the recessed nozzles.
    for i in range(141):
        if i<79:
            t=r.uniform(.69,1.091) if i>=46 else r.uniform(.08,1.03)
            d=r.uniform(.046,.378)*sqrt(t)
            sz=r.uniform(.0016,.0081)*(1.+t*.117)
            stretch=.71+(1.039-t)*1.216
        else:
            t=.014+.146*r.random()**2
            d=r.uniform(.089,.46)
            sz=r.uniform(.002,.006)
            stretch=r.uniform(.6,1.246)
        a=r.uniform(0.,tau)
        xx=x+cos(a)*d+.106*t**2;yy=y+sin(a)*d-.06*t**2
        p=[(xx+sz*cos(u*tau/4+a),yy+sz*sin(u*tau/4+a),t)for u in range(4)]+[(xx,yy,t+stretch*sz),(xx,yy,t-stretch*sz)]
        f=[(u,(u+1)%4,4)for u in range(4)]+[((u+1)%4,u,5)for u in range(4)]
        m.skin(p,np.array(f,'i'),'Foam')
def bank(i):
    m=Surface();r=Random(810+i)
    for j in range(6):
        jets(m,(j-2.5)*WIDTH/6.,.0,j,r)
    b=m.block()
    b['fabric']=np.full(len(b['p']),144.,'f')
    return b
def spouts(m):
    m.box((0.,0.,.021),(WIDTH-.009,.204,.013),D)
    for u in [-.094,-.045,.045,.094]:
        m.box((.0,u,.028),(WIDTH-.007,.009,.012),Q)
    for i in range(6):
        x=(i-2.5)*WIDTH/6.
        m.band(x,0.,.029,.051,.017,Q,13)
        m.band(x,0.,.037,.034,.008,D,12)
        m.band(x,0.,.041,.02,.007,S,12)
        for j in [-1,1]:
            m.band(x+.091,j*.068,.029,.007,.011,S,6)
            for k in range(11):
                m.box((x+(k-5)*.017,j*.07,.029),(.007,.042,.006),S)
def build(w):
    w.p.credit+=[SPLASH,REF[1]]
    w.p.notes.append('A summer fountain on the upper terrace. Individual slots, water meshes and timing are designed for this map, inspired by the shifting walls of water. Level stays open to traffic.')
    m=Surface();r=Random(1441)
    a,b,p,q=JET
    for j in range(9):
        for i in range(12):
            dx=(b-a)/12;dy=(q-p)/9
            m.box((a+(i+.5)*dx,p+(j+.5)*dy,.011),(dx-.004,dy-.005,.014),'Granite',.002,shade=.24+r.random()*.076)
    for y in [p,q]:
        run(m,a,b,y,.014,.076,.016,D)
        for dy in [-.029,.029]:run(m,a,b,y+dy,.019,.009,.017,Q)
        for i in range(257):m.box((a+(i+.5)*(b-a)/257.,y,.018),(.011,.069,.011),S)
    # The wet surface remains after a stream stops. Give wet graphite stone a
    # soft broken reflection and an intermittent expanding halo around jets.
    film=Surface()
    film.poly([(a,p,.019),(b,p,.019),(b,q,.019),(a,q,.019)],np.array([(0,1,2),(0,2,3)],'i'),'Foam')
    bfilm=film.block();bfilm['fabric']=np.full(4,147.,'f')
    RF.add(w.p,bfilm,shadow=False)
    live=MotionPack('Drops',[SPLASH,REF[1]])
    for i in range(3):live.define('Jet array '+str(i),bank(i))
    # Two offset lengths, a corner and a free-standing short return.
    places=[(23.561+WIDTH*k,-7.746,0.)for k in range(5)]
    places+=[(28.511-WIDTH*k,-10.803,pi)for k in range(5)]
    places+=[(22.776,-9.761+WIDTH*k,pi/2)for k in range(2)]
    places+=[(29.326,-8.81-WIDTH*k,-pi/2)for k in range(2)]
    for i,(x,y,a)in enumerate(places):
        with basis(m,x,y,0.,a):spouts(m)
        live.place('Jet array '+str(i%3),RF.child('Riverside fountain '+str(i+1),x,y,.037,a),700+i,112)
    live.notes+=['700 to 713. Pressure and water flow phased separately. Original pattern for an open play surface.']
    live.write()
    w.add(RF,m)
    for j,(eye,aim,f)in enumerate([((20.161,-10.51,1.634),(24.,-9.571,1.036),75),((31.267,-12.693,1.557),(24.441,-8.113,1.025),73),((25.394,-8.963,1.347),(27.823,-11.071,1.17),78),((19.479,-8.965,1.621),(43.47,-8.471,1.45),78),((22.731,-11.546,.341),(24.043,-9.67,.675),67),((33.939,-20.62,7.496),(27.545,-9.787,.271),74)]):
        for sky in [1,3,5] if j==0 else [1]:
            w.cameras.append(RF.view(7920+j,eye,aim,f,sky))
