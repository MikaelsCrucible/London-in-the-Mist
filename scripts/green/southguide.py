import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Slender dark and ochre pedestrian marker, next to the 39-tread bridge.
The schematic on the printed face comes from game routes and our own shore drawing."""
from bridgefoot import *
from groundplan import routes
from cocinita import sign,vertical
import shapely as sh
BOARD=H.child('South Bank pedestrian map',-.587,1.671,-.009,-pi*.5)
INK='Dressed'
def chart(m,y,cx,cz,width,height):
    def xz(x,z):return [cx+(x-42.)*width/975.,cz+(z-38.)*height/1096.]
    def patch(poly,chip,offset):
        with m.coat(chip):pierce(m,[xz(*t)for t in poly],y-offset,.0014,INK)
    vertical(m,cx,y+.007,cz,width,.014,height,'ddd8be',.002)
    patch([(-177,-501),(32,-501),(48,-211),(69,-85),(98,-20),(117,72),(217,296),(285,570),(-13,570),(-83,397),(-185,131),(-227,-31)],'70b4ce',.002)
    patch([(119,-45),(172,-66),(229,77),(179,124)],'9fc275',.002)
    patch([(-399,-103),(-281,-126),(-299,-211),(-403,-212)],'8faa6f',.002)
    patch([(-242,-54),(-173,-42),(-107,177),(-159,193)],'84b977',.002)
    patch([(-351,-291),(-261,-301),(-248,-241),(-339,-237)],'87ab72',.002)
    # Streets and bridge approaches as a simplified local graph.
    screen=sh.box(-428.,-481.,521.,561.)
    for i,r in enumerate(routes()):
        path=sh.intersection(sh.simplify(sh.LineString(r[:,:2]),4.2),screen)
        for seg in sh.get_parts(path):
            u=sh.get_coordinates(seg)
            if len(u)<2:continue
            for j in range(1,len(u)):
                a,b=u[j-1],u[j]
                if np.linalg.norm(b-a)<3.:continue
                def at(v,h):return (xz(*v)[0],y-h,xz(*v)[1])
                m.tube(at(a,.005),at(b,.005),.0023,'Ivory',5)
    for x,z in [(-349.,-318.),(-94.,358.),(289.,53.)]:
        u,v=xz(x,z)
        with m.coat('236aaa'):disk(m,u,y-.009,v,.009,.009,INK,11)
    for text,x,z,w in [('Westminster',-289,-207,.121),('South Bank',306,221,.11),('Waterloo',319,17,.097),('London Eye',222,-104,.107),('Thames',-39,22,.073),('Strand',-151,431,.072)]:
        u,v=xz(x,z);sign(m,text,u,y-.011,v,w,.0148,'302f30')
    u,v=xz(176.,153.)
    with m.coat('c24525'):
        disk(m,u,y-.012,v,.014,.014,INK,19)
        pierce(m,[(u,v-.027),(u+.012,v-.004),(u-.012,v-.004)],y-.011,.001,INK)
    disk(m,u,y-.014,v,.005,.005,'Ivory',10)
    sign(m,'N',cx+width*.372,y-.011,cz+height*.416,.019,.026,'302f30',0)
    with m.coat('303435'):pierce(m,[(cx+.358*width,cz+.377*height),(cx+.39*width,cz+.377*height),(cx+.372*width,cz+.399*height)],y-.011,.001,INK)
def arrows(m,x,y,z,s=1):
    m.tube((x-.025*s,y,z),(x+.029*s,y,z),.0029,'Ivory',7)
    with m.coat('e7ddc7'):pierce(m,[(x+.034*s,z),(x+.011*s,z+.016),(x+.011*s,z-.016)],y-.002,.004,INK)
def front(m,back=False):
    y=-.097
    vertical(m,0.,y,2.559,.681,.019,.194,'d59d19')
    sign(m,'SOUTH BANK',-.063,y-.012,2.575,.451,.063,'27282a',0)
    sign(m,'Jubilee Gardens',-.035,y-.018,2.365,.501,.061,'efe5ca')
    vertical(m,0.,y-.011,2.286,.595,.006,.008,'dab141')
    for i,(name,travel)in enumerate([('Embankment',-1),('Charing Cross',-1),('Waterloo',1),('London Eye',1)]):
        z=2.21-.078*i
        arrows(m,.263*travel,y-.014,z,travel*(-1 if back else 1))
        sign(m,name,0.,y-.017,z,.369,.042,'e9e1cf')
    sign(m,'5 MINUTES  /  WALK',-.089,y-.013,1.856,.401,.021,'e5b13b',0)
    chart(m,y-.017,0.,1.436,.573,.731)
    vertical(m,0.,y-.011,1.029,.57,.006,.011,'d39122')
    sign(m,'SOUTH BANK  /  WATERLOO',-.017,y-.018,.963,.46,.027,'e4ac37',0)
    for i in range(8):
        for s in [-1,1]:
            w=.164+.049*sin(6.731*i+3*s)
            m.box((s*.133,y-.012,.886-.027*i),(w,.003,.006),S)
    with m.coat('d3a12e'):disk(m,-.217,y-.016,.541,.034,.034,INK,16)
    sign(m,'YOU ARE HERE',.033,y-.016,.542,.334,.031,'ece3d1',0)
def build(w):
    m=Surface();n=Module()
    m.box((0.,0.,1.331),(.719,.187,2.661),B,.021)
    for x in [-.342,.342]:m.box((x,0.,1.322),(.027,.227,2.665),B,.007)
    for z in [.084,2.664]:m.box((0.,0.,z),(.746,.234,.039),F,.006)
    m.box((0.,0.,.069),(.728,.232,.138),F,.017)
    for j in range(2):
        with basis(m,0.,0.,0.,j*pi):front(m,bool(j))
    n.box((0.,0.,1.337),(.711,.201,2.674),B)
    w.add(BOARD,m,n)
    for i,(p,q)in enumerate([((-.658,-3.387,1.649),(.619,.0,1.434)),((.037,-1.21,1.637),(-.042,0.,1.718))]):
        w.cameras.append(BOARD.view(7360+i,p,q,63.))
    w.p.notes.append('Entrance marker with a small original route chart and points of interest. No screenshot or third-party map raster used.')
