import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Royal Festival Hall public threshold, level 2.
Paired automatic doors are actual moving members, registered by centre and
signed travel. The pane band combines changing stripe and dot patterns."""
from riverhall import *
from moving import MotionPack
BAYS=[8.421,37.825,66.921]
MULLION=-1.714
HALF=1.246
def tiles(m,x,y,z,i):
    # White manifestation on the plate glass. Rotate the little tiles to
    # break up long expanses of glazing even without specular reflections.
    with basis(m,x,y,z,(0.,pi*.5,.783,-.783)[i%4],axis='y'):
        for k in range(5):
            m.box(((k-2)*.022,0.,0.),(.011,.0026,.096),L)
def sheet(m,x,y,z,w,h,start=0,full=False):
    pane(m,x,y,z,w,h,CLEAR)
    count=max(1,int(w/.343))
    for k in range(count):
        u=x+((k+.5)/count-.5)*w
        for r in range(2):tiles(m,u,y-.004,.871+r*.657,k+start+r*2)
    if full:
        for s in [-1,1]:
            m.box((x+s*(w*.5-.019),y,z),(.048,.087,h+.038),S,.003)
            m.box((x+s*(w*.5-.023),y-.04,z),(.024,.018,h-.021),D,.002)
    for u in [-1,1]:
        m.box((x,y,z+u*(.5*h-.032)),(w,.121,.077),Q,.008)
        m.box((x,y-.061,z+u*(.5*h-.073)),(w-.012,.007,.009),D)
def sliding(m):
    sheet(m,0,0,1.385,HALF-.01,2.697,2,True)
    m.box((0,.01,2.702),(HALF-.072,.142,.069),D,.006)
    for t in [-1,1]:
        m.box((t*(HALF/2-.004),0.,1.369),(.011,.102,2.433),D,.002)
        for z in [.242,2.484]:
            m.tube((t*.57,-.053,z),(t*.57,.053,z),.008,Q,7)
    for y,a in [(-.004,.0),(.004,pi)]:
        with basis(m,0,y,1.256,a):
            vertical(m,0,0,0,.288,.009,.109,'292c30',.006)
            sign(m,'AUTOMATIC',0,-.006,.014,.244,.032,'e2e5db',0)
            sign(m,'DOOR',0,-.006,-.022,.106,.023,'e2e5db',1)
def entrance(m,c,x,k):
    y=MULLION-.131
    # Stationary sidelights form the pockets into which both leaves slide.
    for s in [-1,1]:
        xx=x+s*1.911
        sheet(m,xx,MULLION,1.426,1.308,2.834,k,True)
        c.box((xx,MULLION,1.421),(1.343,.122,2.841),D)
        m.box((x+s*2.661,MULLION,1.923),(.217,.362,3.849),Q,.012)
        m.box((x+s*2.645,MULLION-.189,.196),(.217,.04,.393),D,.006)
        vertical(m,x+s*2.603,MULLION-.196,1.578,.064,.024,2.063,GOLD)
        vertical(m,x+s*2.492,MULLION-.074,1.36,.117,.014,.308,'212226')
        m.tube((x+s*2.492,MULLION-.09,1.368),(x+s*2.492,MULLION-.1,1.368),.031,'Canopy light',10)
        # Threshold with a heel-safe stainless transition and rubber insert.
        for row in range(2):
            m.box((x,y+(.085+.035*row)*s,.019),(5.261,.018,.013),Q,.002)
    m.box((x,y,.01),(5.217,.252,.018),S,.004)
    for dy in [-.596,.567]:
        m.box((x,y+dy,.019),(2.649,.858,.019),D,.008)
        for j in range(26):
            m.box((x,y+dy+.0314*(j-12.5),.029),(2.627,.011,.007),S,.001)
    # Drive head and 3-D motion sensor on both sides of the moving glass.
    m.box((x,y+.016,2.817),(5.259,.364,.198),D,.016)
    for d in [-1,1]:
        m.box((x,y+d*.184,2.748),(5.249,.026,.033),Q,.006)
        m.box((x,y+d*.213,2.804),(.21,.083,.082),D,.013)
        orb(m,x,y+d*.248,2.785,.064,.029,.036,'Window',11,5)
        m.tube((x+.082,y+d*.245,2.82),(x+.082,y+d*.263,2.82),.008,OPAL,7)
    pane(m,x,MULLION,3.284,5.137,.889,LOW)
    for dx in [-1.283,.0,1.283]:
        m.box((x+dx,MULLION,3.265),(.034,.127,.961),S,.003)
    m.box((x,MULLION,3.701),(5.217,.271,.104),D,.007)
    # Yellow interior returns, seen through the glazing, and real overhead light.
    for s in [-1,1]:
        xx=x+s*2.718
        vertical(m,xx,-1.363,1.909,.243,1.146,3.788,GOLD,.018)
        c.box((xx,-1.363,1.909),(.243,1.146,3.79),P)
    m.box((x,-1.195,3.62),(5.643,1.668,.107),A,.008)
    m.box((x,-1.23,3.558),(4.978,.148,.021),'Interior light',.005)
    warmplace=('WELCOME','SOUTHBANK CENTRE','ROYAL FESTIVAL HALL')[k]
    plaque(m,x,-1.993,3.115,4.889,.399,'242726',warmplace,'eee9da',.43)
    for s in [-1,1]:
        sign(m,'2',x+s*2.314,-2.021,3.118,.136,.166,'e4b136',0)
def section(m,c,a,b,k):
    count=max(1,round((b-a)/1.403))
    for j in range(count):
        u=a+j*(b-a)/count;v=a+(j+1)*(b-a)/count
        pos=.5*(u+v)
        sheet(m,pos,MULLION,1.899,v-u-.021,3.778,j+2*k)
        m.box((u,MULLION,1.927),(.032,.071,3.82),D,.003)
        if j%3==1:m.box((u,MULLION+.078,1.921),(.077,.127,3.862),A,.004)
    c.box(((a+b)*.5,MULLION,1.915),(b-a+.018,.066,3.822),S)
    m.box(((a+b)*.5,MULLION-.079,.049),(b-a,.213,.093),S,.007)
def build(w):
    pg=MotionPack('Glissando',REF)
    moving=Surface();sliding(moving)
    pg.define('Automatic pane',moving)
    m=Surface();c=Module()
    prev=.65
    for k,x in enumerate(BAYS):
        section(m,c,prev,x-2.71,k)
        prev=x+2.71
        entrance(m,c,x,k)
        h=RF.child('Royal Festival Hall / threshold '+str(k+1),x,MULLION-.131,.0)
        for j in [0,1]:
            pg.place('Automatic pane',h.child(h.name+(' west' if j else ' east'),(j-.5)*HALF,0.,.0),680+2*k+j,93,pivot=h.p)
        warm(w.p,h,0.,-.315,3.466,(.0,-.51,.803),272,76,(1.,.882,.733))
    section(m,c,prev,W-.606,3)
    w.add(RF,m,c)
    pg.notes.append('680–685 • Automatic exterior sliders. The initial position and the signed half-width are encoded by the actual placement relative to Pivot.')
    pg.write()
    for i,(eye,target,deg)in enumerate([((37.818,-8.21,1.679),(37.84,-1.422,1.687),75),((41.41,-3.25,1.682),(36.38,-1.11,1.538),77),((62.91,-5.12,1.63),(67.22,-1.614,1.772),78),((7.466,-7.98,1.686),(8.032,-.301,1.848),78),((38.207,2.586,1.684),(37.47,-9.26,1.52),76),((60.514,-5.929,1.684),(21.,-4.927,1.76),76)]):
        for sky in [1,5]if i in [0,4]else [1]:w.cameras.append(RF.view(7810+i,eye,target,deg,sky))
