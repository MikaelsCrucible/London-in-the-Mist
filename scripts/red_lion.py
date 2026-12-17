"""48 Parliament Street / Derby Gate. Additive close-range details.
Position and bay pitch come from the surveyed pub in derby.py.
Appearance observed on 26 August 2025. Floral species and small fittings
are interpretative. Original data remains intact on disk."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_add import Package
from film_grade import attach
from craft import *
from planters import hanging,parapet
ORIGIN=np.array([-320.593,-209.934,5.12])
ANGLE=-1.598
CREDIT=['https://historicengland.org.uk/listing/the-list/list-entry/1226437',
        'https://www.redlionwestminster.co.uk/gallery',
        'https://commons.wikimedia.org/wiki/File:Red_Lion,_Westminster_2025-08-26.jpg',
        'Ewan Munro 26 Aug 2025 CC BY-SA 4.0. Observation for colour and composition, no photo textures.',
        'Source derby.py redlion() 48 Parliament Street and observed return at Derby Gate.']
def shield(m,x,y,z,f=.99):
    # Original low-relief heraldic lion silhouette, backed by a fluted mirror.
    with basis(m,x,y,z,scale=(f,f,f)):
        def piece(points,off=-.004,depth=.025,mat='Parade'):
            profile_poly(m,points,off,depth,mat)
        piece([(-.22,.23),(-.32,.256),(-.285,.347),(-.184,.418),(-.115,.396),(-.036,.45),(.044,.379),(.114,.361),(.096,.315),(.202,.226),(.153,.224),(.179,.166),(.092,.196),(.113,.098),(-.016,.034),(-.093,-.094),(-.036,-.199),(-.184,-.215),(-.225,-.087),(-.139,.017),(-.212,.106),(-.157,.205)])
        for a in (0,.201):
            with basis(m,-.014,0.,a*.18,a,'y'):
                piece([(-.068,.112),(-.27,.092-a*.615),(-.377,.177-a*.635),(-.362,.101-a*.635),(-.399,.118-a*.635),(-.372,.028-a*.635),(-.206,.009-a*.665),(-.062,.046)])
        piece([(-.093,-.12),(.079,-.173),(.129,-.314),(.074,-.38),(.079,-.367),(-.019,-.389),(-.037,-.354),(.026,-.32),(-.025,-.223),(-.174,-.222)])
        piece([(-.13,-.17),(-.22,-.31),(-.34,-.347),(-.397,-.411),(-.219,-.406),(-.055,-.227)])
        for i in range(6):
            x0=-.154+i*.039
            relief(m,[(x0,-.009,.333),(x0+.04,-.019,.246),(x0+.025,-.018,.194),(x0+.072,-.018,.147)],.0067,'Garnet',6)
        relief(m,[(-.074,-.015,-.12),(.185,-.015,-.046),(.259,-.015,.123),(.242,-.014,.27),(.318,-.014,.353),(.372,-.014,.266),(.298,-.016,.146),(.327,-.014,.042)],.022,'Parade',9)
        piece([(.325,.114),(.371,.189),(.4,.029),(.299,-.015)],-.01)
        m.tube((-.178,-.025,.323),(-.178,-.005,.323),.018,'Old gilt',9)
        m.tube((-.286,-.021,.304),(-.286,.01,.304),.017,'Black',9)
def sign(m):
    with basis(m,2.543,-.04,0.,-pi*.5):
        for z in (5.936,6.51):
            m.box((0.,0,z),(.137,.198,.451),'Black bronze',.024)
            for s in (-1,1):m.tube((.057,.059,z+.153*s),(.109,.059,z+.153*s),.018,'Old gilt',9)
        m.box((.847,0,6.454),(1.858,.093,.104),'Wrought',.014)
        m.tube((0.,0.,5.743),(.717,0.,6.454),.035,'Wrought',12)
        for i in range(3):m.arc(.185+.145*i,.001,6.187+.079*i,.116-.027*i,.132-.036*i,.0,2*pi,.013,'Wrought',21,7)
        m.box((1.079,0,5.646),(1.027,.122,1.317),'Black bronze',.027)
        for side in (0,pi):
            with basis(m,1.079,0.,5.646,side):
                m.frame(0.,-.067,0.,1.036,1.364,.069,.128,'By the glass',.013)
                m.frame(0.,-.119,0.,.964,1.269,.016,.029,'Old gilt',.004)
                m.box((0.,-.066,.03),(.871,.025,.968),'Nickel',.017)
                shield(m,.0,-.109,.012,1.021)
                cast(m,'THE RED LION',0.,-.125,-.527,.854,.104,'Old gilt',2,105,.019,1)
                cast(m,'FULLER’S',0.,-.122,.549,.804,.107,'Old gilt',2,125,.019,1)
        for i in (-1,1):m.band(1.079+i*.335,0.,6.351,.017,.345,'Old gilt',10)
        m.band(1.079,0.,6.546,.047,.166,'Old gilt',10)
def stained(m,x,w):
    for t in (-1,1):
        # A leaded lozenge in each lower light above the sill.
        center=x+t*w*.246
        v=.486*w
        m.box((center,-.073,1.244),(v,.019,.338),'Dove',.003,shade=.339)
        pts=[(center-v*.467,-.094,1.244),(center,-.094,1.406),(center+v*.467,-.094,1.244),(center,-.094,1.082),(center-v*.467,-.094,1.244)]
        relief(m,pts,.0185,'By the glass',8)
        m.frame(center,-.093,1.244,v,.383,.022,.044,'By the glass',.004)
        for s in [-1,1]:
            m.tube((center,-.102,1.244),(center+v*.451*s,-.102,1.244),.0032,'Nickel',6)
    for r in range(3):
        i=x+(r-1)*w/3.
        for t in range(11):
            a=t*pi*2/11
            m.tube((i+w*.064*sin(a),-.054,1.829+w*.064*cos(a)),(i+w*.064*sin(a),-.042,1.829+w*.064*cos(a)),.0038,'Gilt',6)
def lantern(m,x,y,z,l):
    with basis(m,x,y,z,scale=(l,l,l)):
        for k,d in [(0.,.117),(.051,.138),(.423,.204),(.451,.24),(.485,.217),(.504,.182)]:
            m.band(.0,.0,k,d,.031,'Old gilt',8)
        m.band(.0,.0,.583,.19,.148,'Black bronze',8,.061)
        m.band(.0,.0,.691,.039,.143,'Old gilt',9,.009)
        m.band(.0,.0,.214,.059,.259,'Interior light',9,.079)
        for i in range(8):
            a=2.*pi*i/8
            x,y=sin(a),cos(a)
            m.tube((x*.122,y*.122,.042),(x*.205,y*.205,.446),.011,'Old gilt',7)
            b=a+pi/4
            pts=[(.122*cos(t),.122*sin(t),.042)for t in [a,b]]+[(.202*cos(t),.202*sin(t),.436)for t in [b,a]]
            m.poly(pts,TRI,'Crown glass')
        relief(m,[(0.,.52,.27),(0.,.374,.176),(0.,.24,-.043),(0.,0.,-.102),(0.,0.,.015)],.027,'Black bronze',9)
def front(m,r,j):
    w=5.682 if j==0 else 18.804
    u=w/(3 if j==0 else 7)
    if j==0:sign(m)
    if j:
        # Lettered black fascia, cream bed mould, leaf-gold fillets. The
        # historic text on the old mesh is retained behind this fitted board.
        m.box((0,-.404,3.722),(w-.014,.174,.709),'Black bronze',.009)
        for dz in (-.292,.292):
            m.box((0,-.502,3.728+dz),(w-.015,.056,.031),'Old gilt',.005)
        for x,text,w0 in [(-6.69,'THE  RED  LION',4.88),(.655,'FULLER  SMITH  &  TURNER',8.189),(7.064,'THE  RED  LION',3.941)]:
            cast(m,text,x,-.509,3.713,w0,.313,'Old gilt',2,119,.024)
    m.box((0.,-.28,4.206),(w+.032,.731,.253),'Paine',.043)
    m.box((0.,-.28,4.108),(w+.056,.703,.067),'Cill white',.014)
    for k in range(7 if j else 3):
        x=(k-(3 if j else 1))*u
        door=(j==0 and k==2)or(j and k in(0,5))
        if not door:stained(m,x,u-.229)
        if not door and (not j or k in [1,2,3,4,6]):
            hanging(m,r,x-.341 if j else x-.227,2.335,k%3,-.777,.794)
        # Cast-iron pilasters with narrow brass caps. Glints remain dynamic.
        xx=x-.5*u
        for z,h,dep,ma in [(1.511,2.743,.181,'Black bronze'),(.199,.347,.236,'By the glass'),(.411,.059,.21,'Old gilt'),(2.898,.166,.242,'Cast'),(3.013,.035,.253,'Old gilt')]:
            m.box((xx,-.238,z),(.18 if h>1. else .238,dep,h),ma,.008)
        if j and k not in [0,6]:lantern(m,xx,-.627,2.791,.862)
        if not door:
            for x0 in np.linspace(x-u*.356,x+u*.356,3):
                m.band(x0,.55,2.569,.004,.894,'Old gilt',8)
                m.band(x0,.55,2.096,.032,.125,'Interior light',12,.046)
                m.band(x0,.55,2.166,.059,.037,'Old gilt',11)
    parapet(m,r,-w*.5+.116,w*.5-.098,-.399,4.476)
    if j:
        for x in (-5.421,.0):
            # Two flagstaffs on the stone string. Folded cloth catches both
            # sides of the sky. Geometry is limited to the cornice projection.
            pennant(m,x)
def pennant(m,x):
    m.tube((x,-.188,4.341),(x,-1.508,6.264),.027,'Paine',11,.019)
    m.band(x,-1.508,6.288,.036,.11,'Old gilt',10,.018)
    # Union bunting is cut into the actual woven stripes.
    from shapely import box,LineString,union_all
    g=box(0.,0.,1.,1.)
    a=[LineString([(0.,0.),(1.,1.)]),LineString([(1.,0.),(0.,1.)])]
    b=[LineString([(0.,.50),(1.,.50)]),LineString([(.5,0.),(.5,1.)])]
    # Interlock the colours edge to edge. Layered flags looked solid blue
    # from the reverse side and flickered when seen from the street.
    white=union_all([c.buffer(.097)for c in a]+[b[0].buffer(.163),b[1].buffer(.085)])
    red=union_all([c.buffer(.036)for c in a]+[b[0].buffer(.10),b[1].buffer(.052)])
    for ma,shape,dy in [('Jack blue',g.difference(white),0.),('Vellum',white.difference(red),0.),('Jack red',red,0.)]:
        h=shape.intersection(g)
        for j in range(14):
            parts=sh.get_parts(sh.constrained_delaunay_triangles(h.intersection(box(j/14.,0.,(j+1)/14.,1.))))
            if not len(parts):continue
            st=sh.get_coordinates(parts).reshape(-1,4,2)[:,:3].reshape(-1,2)
            u,v=st.T
            xx=x+u*1.089
            yy=-1.381+v*.444-u*.361-.05*np.sin(12*u)-dy
            zz=6.113-v*.682-.734*u*u-.09*np.sin(5*u)
            f=np.arange(len(xx)).reshape(-1,3)
            m.poly(np.stack((xx,yy,zz),1),np.concatenate((f,f[:,::-1])),ma)
def build():
    out=Package('Lion',CREDIT)
    r=np.random.default_rng(1226437)
    for side in range(2):
        m=Module()
        with basis(m,2.823*side,9.394*side,0.,pi*.5*side):
            front(m,r,side)
        attach(out,m,ORIGIN,ANGLE,'Derby Gate' if side else '48 Parliament Street','Street',False)
    out.notes.append('Late-summer flower rail, pendants, double-sided sign and diamond leads. Small surfaces and typography inferred from observation.')
    out.save()
if __name__=='__main__':build()
