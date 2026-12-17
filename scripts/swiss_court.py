"""The W, Wardour Street, Lisle Street, Leicester Street and Swiss Court.
Surveyed footprint and main portal, EA surface heights and dated public
facade photographs. Curtain edge radii, interior divisions and fittings
are estimates. Glass, steel fixings and rooms are separate real geometry.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wardour import *
from lisle_street import floor_plane
from craft import TRI,glass
from equipment import pendant,table,drinkwall
import neighbourhoods as n,terraces as x
import streets
from address_book import load
import shapely as sh
P=np.array([(0.,0.),(56.1833154,0.),(59.6446442,3.76799138),(58.9007266,27.9072299),(56.0353909,29.6980057),(-1.82881057,24.7300065),(-3.47799691,22.0908237),(-1.81879459,2.25365894)])
V=np.roll(P,-1,axis=0)-P
L=np.linalg.norm(V,axis=1)
T=V/L[:,None]
N=np.c_[-T[:,1],T[:,0]]
NICK='Nickel';INK='Black bronze'; GRAY='Mullion';SILVER='Alloy';DARK='PPC dark'
VEIL='Fritted veil';LEMON='Sunflower gloss';ROSE='Dichroic rose';GARNET='Ruby glass'
COLOURS=['Fire engine red','Azure candy','Green candy',LEMON,'Roast','TPT orange']
EAVES=27.984
LIP=4.789
def place(m,j,u=0.,v=0.,z=0.):
    a=P[j]+T[j]*u+N[j]*v
    return basis(m,*a,z,math.atan2(T[j,1],T[j,0]))
def joint(j,depth=.0):
    k=(j+2)%8
    distance,back=np.linalg.solve(np.column_stack([T[j],T[k]]),P[k]+N[k]*depth-P[j]-N[j]*depth)
    # A circle tangent to the adjacent site lines and the chamfer midpoint.
    meet=P[j]+T[j]*distance+N[j]*depth
    delta=math.acos(np.clip(T[j]@T[k],-.999,.999))
    r0=max(2.447,(L[(j+1)%8]*.5)*cos(delta*.5)/max(.161,1.-cos(delta*.5))*sin(delta*.5))
    radius=max(.431,r0-depth)
    d=radius*math.tan(delta*.5)
    pivot=meet-T[j]*d+N[j]*radius
    return distance-d,d-back,pivot,radius,math.atan2(-N[j,1],-N[j,0]),delta
def ring(depth=0.,target=.627):
    starts={};ends={};bend={}
    for j in range(0,8,2):
        right,left,c,r,alpha,sweep=joint(j,depth);ends[j]=right;starts[(j+2)%8]=left
        angles=np.linspace(alpha,alpha+sweep,max(5,1+round(sweep*r/target)))
        bend[j]=c+r*np.column_stack((np.cos(angles),np.sin(angles)))
    for j in range(0,8,2):
        yield j,starts[j],ends[j],bend[j]
def outline(depth):
    return np.vstack([a[3] for a in ring(depth)])
def wall(m,j,h,z,d,material):
    m.box((j*.5,0.,z),(j+.006,d,h),material)
def facing(m,a,b,z=0.):
    d=b-a
    return basis(m,*a,z,math.atan2(d[1],d[0])),float(np.linalg.norm(d))
def curtain(m,span,j,a,turn=False):
    # Separate spider bolts on each sheet. The white ceramic pattern is
    # in the transmissive shader and is continuous through the reflections.
    count=max(1,round(span/1.622))
    h=(EAVES-LIP)/7.;wide=span/count
    rand=Random(int(j*8110+a*46.71))
    for i in range(count):
        x0=wide*(i+.5)
        m.box((x0+wide*.5,.001,(EAVES+LIP)*.5),(.013,.026,EAVES-LIP),'Frit')
        if not turn and i%2==0:
            m.box((x0+wide*.5,.227,(LIP+EAVES)*.5),(.043,.189,EAVES-LIP),NICK)
        for f in range(7):
            z=LIP+h*(.5+f)
            glass(m,x0,.0,z,wide-.002,h-.004,VEIL)
            m.box((x0,.014,z-h*.5),(wide,.029,.015),GRAY)
            if turn and int(a)%2:continue
            for x1 in [x0-wide*.5+.071,x0+wide*.5-.071]:
                for z1 in (z-h*.5+.19,z+h*.5-.19):
                    m.tube((x1,-.011,z1),(x1,.041,z1),.026,NICK,6)
            if rand.random()>(.79 if turn else .665) and not (j==6 and f<1):
                # Narrow vertical light diffusers, different luminous lengths.
                ln=rand.uniform(1.38,2.694)
                m.box((x0,.177,z),(.116,.099,ln+.074),SILVER)
                m.box((x0,.114,z),(.071,.026,ln),'Warm diffuser')
    m.box((span*.5,.189,EAVES-.062),(span+.018,.416,.127),SILVER)
    m.box((span*.5,.241,LIP+.025),(span+.005,.521,.091),NICK)
def rooms(m,d,j,offset,corner=False):
    count=max(1,round(d/3.455))
    pitch=d/count
    h=(EAVES-.19-LIP)/7.
    for level in range(7):
        z=LIP+level*h
        m.box((d*.5,.228,z+.052),(d+.018,.52,.265),'Concrete')
        for b in range(count):
            x0=(b+.5)*pitch
            w=pitch*(.923 if level==0 or corner else .643)
            bh=h-(.279 if level==0 else .551)
            seed=int((level+1)*193+(j+2)*191+(offset+b)*79)
            if pitch-w>.026:
                for s in (-1,1):
                    m.box((x0+s*(w+pitch)*.25,.097,z+h*.5),((pitch-w)*.5+.006,.231,h+.012),'Pearl white')
            m.box((x0,.042,z+h*.5),(w,.163,h),'Reveals',shade=.43)
            ctr=z+h*.5+.061
            m.frame(x0,-.056,ctr,w+.025,bh+.048,.058,.128,SILVER)
            verts=np.array([[x0-w*.5,-.063,ctr-bh*.5],[x0+w*.5,-.063,ctr-bh*.5],[x0+w*.5,-.063,ctr+bh*.5],[x0-w*.5,-.063,ctr+bh*.5]])
            m.poly(verts,TRI,'Window' if (seed%9) else 'Lit',pane=(seed%87)+1)
            m.box((x0+.16*w,-.098,ctr),(.069,.113,bh),GRAY)
            if w>=1.25:
                m.box((x0,-.097,ctr+.281*bh),(w,.152,.056),GRAY)
                for s in (-1,1):
                    m.box((x0+s*w*.425,-.111,ctr),(w*.134,.085,bh),'Curtain')
def building(m):
    for j,l,r,arc in ring():
        with place(m,j,l):curtain(m,r-l,j,l)
        for k,(a,b)in enumerate(zip(arc,arc[1:])):
            tr,d=facing(m,a,b)
            with tr:curtain(m,d,j+1,k,True)
    for depth in (.843,):
        for j,l,r,arc in ring(depth,1.93):
            with place(m,j,l,depth):rooms(m,r-l,j,0)
            for k,(a,b)in enumerate(zip(arc,arc[1:])):
                tr,d=facing(m,a,b)
                with tr:rooms(m,d,j+1,k,True)
    # Stepped roof, parapet and set-back upper two levels measured using
    # the DSM break at 48.4m and plant at 54.2m AOD.
    floor_plane(m,outline(.013),EAVES-.067,'Roof lead')
    floor_plane(m,outline(.031),LIP+.083,'Blackout',False)
    for level,z in enumerate((27.88,30.618)):
        bounds=outline(3.417+level*.716)
        for a,b in zip(bounds,np.roll(bounds,-1,axis=0)):
            tr,d=facing(m,a,b)
            with tr:
                m.box((d*.5,.084,1.397+z),(d+.03,.186,2.841),'Inky')
                k=max(1,round(d/1.508))
                for q in range(k):
                    m.box((d*(q+.5)/k,-.037,z+1.359),(.032,.097,2.699),NICK)
                    if d/k>1.123 and np.linalg.norm(a-b)>2.1:
                        m.box((d*(q+.5)/k,-.039,z+1.461),(d/k*.884,.097,2.192),'Dark glass')
                m.box((d*.5,-.082,z+2.74),(d+.08,.231,.127),'Zinc')
        floor_plane(m,bounds,z+2.78,'Zinc')
    for x0 in (15.,28.,36.,48.):
        m.box((x0,13.,33.829),(5.22,6.471,.956),'Roof lead')
        for k in range(3):
            m.band(x0,10.95+2.142*k,34.366,.891,.098,'Vent',28)
            m.band(x0,10.95+2.142*k,34.417,.756,.069,'Black bronze',26)
BAND=.383
def fitted(m,centre,size,material,margin=.108):
    # Vertical extrusion of an interior rectangle clipped by the actual
    # ground-floor curtain in plan. Eliminate narrow edges before tessellating.
    corners=(outline(BAND+margin)-m.t[:2])@m.xform[:2,:2]
    x0,y0,z0=centre;dx,dy,dz=np.asarray(size)*.5
    cell=sh.Polygon(corners).intersection(sh.box(x0-dx,y0-dy,x0+dx,y0+dy)).simplify(.0002)
    if cell.is_empty:return
    ps=np.asarray(cell.exterior.coords)[:-1]
    if not sh.is_ccw(cell.exterior):ps=ps[::-1]
    floor_plane(m,ps,z0+dz,material)
    floor_plane(m,ps,z0-dz,material,False)
    for a,b in zip(ps,np.roll(ps,-1,axis=0)):
        m.poly([(*a,z0-dz),(*b,z0-dz),(*b,z0+dz),(*a,z0+dz)],TRI,material)
def plinth(m,width,bottom=-.522,candy=False,corner=False,offset=0.):
    # Streamlined shopfront glazing returned continuously around each corner.
    k=max(1,round(width/1.741))
    pitch=width/k
    for i in range(k):
        x0=(i+.5)*pitch
        z,h=(bottom+4.263)*.5,4.263-bottom
        glass(m,x0,.013,z,pitch-.004,h)
        m.box((x0+pitch*.5,.049,z),(.031 if corner else .057,.141,h),DARK,.004)
        if not corner:
            m.box((x0+pitch*.5,.202,z),(.019,.183,h),'Frit')
        if candy:
            mat=(LEMON,'Poppy','TPT orange','Sunflower gloss','Azure candy','Green candy')[(offset+i//3)%6]
            m.box((x0,.093,3.82),(pitch+.004,.111,.818),mat)
            if (offset+i)%4!=0:
                for q in (-1,1):
                    xc=x0+q*pitch*.239
                    shade=COLOURS[(i+q+offset)%6]
                    disc(m,xc,.026,3.824,min(pitch*.214,.309),shade,.042,22)
                    if not corner:
                        type0(m,'m',xc,.016,3.819,.253,.195,BONE,1,0,.012)
    m.box((width*.5,.148,(bottom-1.018)*.5),(width+.008,.332,1.018+bottom),DARK)
    m.box((width*.5,.013,bottom+.106),(width+.027,.069,.162),NICK)
    m.box((width*.5,.077,4.48),(width+.029,.371,.551),DARK)
    m.box((width*.5,.116,4.73),(width+.017,1.135,.068),DARK)
    for k in range(5):
        m.box((width*.5,-.392+.091*k,4.642),(width+.04,.043,.144),'Tarred iron')
    if candy:
        m.box((width*.5,.05,3.34),(width+.019,.081,.051),DARK)
        m.box((width*.5,.193,.731),(width,.065,.045),NICK)
    if width>=1.73:
        for col in np.linspace(1.64,width-.962,max(1,round(width/5.79))):
            m.band(col,1.316,2.121,.339,5.183,'Pearl white' if candy else GRAY,24)
            m.band(col,1.316,.137,.355,2.021,LEMON if candy else NICK,24)
def hotel_mark(m,x0,y,z,sz,mat,lit=False):
    # Tangible polished metal letter sculpture and circular LED studs.
    with basis(m,x0,y,z,scale=(sz,sz,sz)):
        pts=[(-.719,.452),(-.326,-.441),(.0,.261),(.326,-.441),(.719,.452)]
        from lettering import prism_xz
        poly=sh.LineString(pts).buffer(.105,cap_style=2,join_style=2)
        prism_xz(m,poly,.0,.171,mat)
        if lit:
            for a,b in zip(pts[:-1],pts[1:]):
                e=np.subtract(b,a);v=np.array([e[1],-e[0]])/np.linalg.norm(e)
                for t in np.arange(.039,.988,.063):
                    for off in (-.058,0.,.058):
                        px,pz=np.add(a,e*t)+v*off
                        disc(m,px,-.044,pz,.021,ROSE,.051,8)
def slide(m,u,z,w,h,trim='Nickel',double=1):
    k=double*2
    pitch=w/k
    m.frame(u,.042,z+h*.5,w+.092,h+.082,.074,.167,trim,.007)
    m.box((u,.179,z+.034),(w+.093,.754,.074),NICK,.007)
    for i in range(k):
        x1=u-w*.5+pitch*(i+.5)
        m.frame(x1,.069,z+h*.5,pitch-.013,h,.049,.109,trim,.003)
        glass(m,x1,.048,z+h*.5,pitch-.046,h-.052)
        pull=x1+(-1)**i*(pitch*.5-.13)
        m.tube((pull,-.051,z+.411),(pull,-.051,z+1.954),.019,NICK,14)
        for height in (.484,1.861):
            m.tube((pull,-.051,z+height),(pull,.069,z+height),.019,NICK,11)
        for pos in np.linspace(x1-.35*pitch,x1+.35*pitch,5):disc(m,pos,.032,z+1.491,.023,'Ivory lacquer',.021,10)
def hotel_entry(m,uc):
    # Portal itself from node 13550888582. The inset portal and internal
    # fittings are estimated from the architect's ground level views.
    with basis(m,uc,0.,.075):
        m.box((0.,2.34,.006),(9.02,6.10,.062),'Aberdeen granite',.007)
        m.box((0.,-.023,4.338),(9.65,.933,.631),INK,.021)
        m.box((0.,-.428,4.243),(9.68,.134,.071),SILVER,.009)
        for dir in (-1,1):
            m.box((dir*3.251,.128,1.999),(2.922,.239,4.132),INK)
            for s in range(9):
                x0=dir*(1.958+.312*s)
                m.box((x0,.001,2.018),(.307,.041,4.087),NICK if s%4 else GRAY)
                if dir>0:
                    for j in range(18):
                        disc(m,x0,.0,.176+j*.213,.056,'Black bronze',.031,10)
        slide(m,0.,0.,3.502,3.03,NICK)
        glass(m,0.,0.,3.571,3.47,.964)
        type0(m,'W   L O N D O N',0.,-.061,3.566,2.482,.234,'White tube',0,46,.024)
        hotel_mark(m,3.211,-.459,1.332,1.686,SILVER,True)
        for x0 in (-3.74,-1.492,1.496,3.749):m.band(x0,-.469,.051,.111,.036,'White tube',21)
        for k in range(9):
            m.box((0.,1.498+k*.572,3.567),(5.467,.069,.098),SILVER)
            m.box((0.,1.464+k*.572,3.526),(3.681,.072,.053),'White tube')
        for x0 in (-2.364,2.364):
            m.box((x0,3.526,1.781),(.179,6.654,3.612),DARK)
            for k in range(8):
                m.box((x0*.939,.745+k*.729,1.756),(.053,.677,3.544),GRAY,.019)
                m.box((x0*.921,.467+k*.729,1.825),(.032,.017,2.83),ROSE)
        m.box((0.,6.708,1.76),(5.13,.344,3.817),INK)
        hotel_mark(m,0.,6.511,1.931,1.108,ROSE)
def restaurant(m,uc):
    with basis(m,uc,.0,.461):
        slide(m,0.,.0,2.142,2.926,DARK)
        glass(m,.0,.076,3.506,2.147,1.186)
        m.box((0.,-.116,3.5),(5.946,.194,.866),INK,.023)
        type0(m,'BURGER & LOBSTER',0.,-.246,3.532,5.707,.461,GARNET,0,27,.029)
        for s in (-1,1):
            m.box((s*1.61,-.091,1.576),(.713,.084,.932),INK,.016)
            m.frame(s*1.61,-.151,1.576,.664,.882,.037,.035,BRASS,.007)
            type0(m,'MENU',s*1.61,-.181,1.861,.423,.092,BONE,0,21,.006)
            for k,q in enumerate(('BURGERS','LOBSTER','ROLLS','COCKTAILS')):type0(m,q,s*1.61,-.171,1.664-k*.121,.52,.054,'Vellum',0,16,.006)
def dining(m):
    # A curved counter at the corner, contrasting ribbed oak below the windows.
    with place(m,0,0.,BAND,.452):
        fitted(m,(9.283,5.979,-.066),(23.621,12.083,.147),'Bar tiles')
        fitted(m,(10.502,9.87,1.944),(21.376,.41,4.059),'Burgundy',1.338)
        fitted(m,(19.801,4.561,1.869),(.251,9.167,4.24),INK)
        for k in range(3):
            x0=1.848+5.752*k
            drinkwall(m,x0,8.932,4.94,1.26,4)
            m.box((x0,7.717,.571),(5.741,.921,1.139),'Oak')
            m.box((x0,7.693,1.168),(5.748,1.066,.078),'Black bronze',.024)
            for q in np.arange(x0-2.819,x0+2.86,.143):
                m.box((q,7.23,.601),(.054,.112,1.083),BRASS)
            for q in np.linspace(x0-2.284,x0+2.284,4):
                pendant(m,q,7.824,2.387,4.235,.176)
                m.band(q,6.861,.439,.057,.858,INK,10)
                m.band(q,6.861,.85,.224,.12,'Oxblood',16)
        for row,y0 in enumerate((1.692,4.863)):
            for j,x0 in enumerate((.572,7.555,10.221,13.176,16.476)):
                x1=x0+(.79 if row else 0.)
                with basis(m,x1,y0,ang=pi*.5):
                    table(m,0.,0.,.004,.466,2,'Walnut',True)
                pendant(m,x1,y0,2.016,4.209,.221)
        for x0 in (2.196,4.566,6.909,9.259,11.641,14.177,16.632):
            m.box((x0,5.246,3.94),(.687,9.276,.208),'Walnut',.033)
            m.box((x0,5.246,3.839),(.057,9.221,.048),'Kerb LED')
    with place(m,6,.0,BAND,.689):
        # North return on Lisle Street is mostly reflective at street level.
        fitted(m,(10.,3.87,.0),(20.07,7.641,.121),'Dark glass')
        for x0 in (2.624,6.417,10.822,14.372):
            with basis(m,x0,2.15,ang=-pi*.25):
                table(m,0.,0.,.002,.438,2,'Walnut')
            pendant(m,x0,2.149,2.322,4.083,.181)
        for k in range(11):
            m.box((10.18,4.921,1.069+k*.058),(18.089,.108,.039),'Walnut')
def store_entrance(m,u):
    with basis(m,u,.0,-.251):
        slide(m,0.,0.,4.739,2.944,DARK,2)
        m.box((.0,.093,3.994),(5.85,.191,1.962),LEMON,.014)
        for side in (-1,1):
            m.box((side*2.497,-.174,1.504),(.212,.831,3.069),LEMON,.016)
            m.box((side*2.309,-.092,1.512),(.172,.286,3.064),DARK,.018)
        m.box((.0,-.188,3.052),(5.218,.813,.198),LEMON,.011)
        m.box((.0,-.173,4.09),(3.917,.515,1.607),LEMON,.024)
        type0(m,"m&m's",0.,-.432,4.113,2.696,.898,'Bone china',1,-18,.021)
        type0(m,"m&m's",0.,-.473,4.113,2.575,.811,'Roast',1,-18,.049)
def candy_bars(m,x0,y0,z,span):
    with basis(m,x0,y0,z):
        m.box((0.,.279,1.636),(span,.432,3.294),LEMON)
        m.box((0.,-.076,.551),(span,.377,1.126),'Fire engine red')
        k=max(3,round(span/.301));pitch=span/k
        for i in range(k):
            u=(i+.5-k*.5)*pitch
            shade=COLOURS[(i//2)%6]
            m.band(u,-.084,1.971,pitch*.411,1.632,shade,16)
            m.band(u,-.087,1.235,pitch*.466,.109,NICK,15)
            m.band(u,-.087,2.836,pitch*.469,.137,NICK,16)
            m.box((u,-.237,1.131),(.124,.179,.087),INK,.013)
            for j in range(5):
                disc(m,u+(-1)**j*.037,-.208,1.484+.248*j,.041,BONE,.035,7)
        m.box((0.,-.109,2.117),(span+.016,.319,.226),LEMON,.013)
        type0(m,'PICK   &   MIX',0.,-.283,2.12,span*.811,.149,'Roast',0,19,.016)
def sweets(m):
    # Retroilluminated yellow bullnose, independent glazed shop returns
    # and the colour-coded dispenser walls visible in public shop views.
    with place(m,2,0.,BAND,-.252):
        fitted(m,(12.137,8.533,-.056),(32.551,17.213,.127),'Cill white')
        fitted(m,(12.122,7.961,4.784),(30.998,15.919,.114),DARK)
        fitted(m,(12.282,15.717,1.997),(24.151,.221,4.283),'Ivory lacquer')
        for i in range(4):candy_bars(m,2.179+6.332*i,15.36,.0,5.861)
        from confectioners import store
        store(m)
        for row in (0,1,2):
            for j in range(4):
                if (row,j) not in ((1,0),(2,0),(1,1),(2,2)):continue
                x0=2.26+6.157*j;y0=2.775+row*4.527
                mat=COLOURS[(j+2*row)%6]
                # Curved double-sided shop display islands.
                m.band(x0,y0,.56,.829,1.129,mat,22)
                for k in range(3):
                    z=1.094+.37*k
                    r=.928-.207*k
                    m.band(x0,y0,z,r,.053,'Ivory lacquer',22)
                    m.band(x0,y0,z+.154,r*.862,.257,mat,22)
                    for i in range(12):
                        a=i*2*pi/12.
                        m.box((x0+r*.82*cos(a),y0+r*.82*sin(a),z+.147),(.139,.179,.266),COLOURS[(j+k+i//3)%6],.004)
                sphere(m,x0,y0,2.186,.357,.308,.331,mat,18,9)
                type0(m,'m',x0,y0-.306,2.191,.372,.213,'Pearl white',1,0,.009)
        for x0 in (2.542,8.39,14.471,20.513):
            for y0 in (3.382,10.516):
                if x0>14. and y0<5.:continue
                with basis(m,x0,y0,3.842,ang=pi*.5,axis='x'):
                    for k in range(2):
                        r=1.166+k*.512
                        m.arc(0.,.01,0.,r,r,.0,2*pi,.041,'White tube',24,7)
                        m.arc(0.,.1,0.,r,r,.0,2*pi,.073,DARK,24,7)
                for s in (-1,1):m.band(x0+s*1.146,y0,4.37,.011,1.01,NICK,6)
        for x0 in np.arange(.762,24.,1.169):
            m.box((x0,7.981,4.626),(.036,14.81,.046),'White tube')
        for x0 in (6.841,18.23):
            m.band(x0,5.154,2.348,.494,4.794,'Cill white',28)
            m.band(x0,5.154,.896,.534,1.802,LEMON,28)
    for j,u in ((0,34.976),(4,10.64)):
        with place(m,j,u,.528,-.076):
            fitted(m,(.0,5.336,0.),(9.372,9.822,.147),'Vellum')
            candy_bars(m,.0,4.403,0.,5.672)
def service(m,l,r):
    w=r-l
    with place(m,4,l,BAND):
        m.box((w*.5,.208,2.07),(w,.41,5.11),INK)
        for k,u in enumerate(np.linspace(.0,w,1+round(w/.753))):
            m.box((u,-.018,2.211),(.029,.071,4.683),GRAY)
        for u in (3.677,w-3.812):
            m.frame(u,-.09,1.627,2.739,2.969,.138,.231,NICK)
            for i in (-1,1):
                m.box((u+i*.666,-.113,1.617),(1.287,.076,2.836),GRAY,.008)
                for k in range(16):m.box((u+i*.666,-.16,.872+k*.098),(1.07,.039,.053),DARK)
            m.box((u,-.247,3.254),(1.003,.126,.048),'Kerb LED')
        for k in range(8):
            m.box((w*.5,-.081,3.677+k*.117),(w,.159,.057),GRAY)
        m.box((w*.5,-.128,4.681),(w+.017,.804,.196),INK)
def ends(m,j,l,r):
    def bay(a,b,z=-.43,sweet=False):
        if b-a<.09:return
        with place(m,j,a,BAND):plinth(m,b-a,z,sweet,False,int(a))
    if j==0:
        bay(l,3.061,.34);bay(5.203,20.843,.183)
        with place(m,0,0.,BAND):
            restaurant(m,4.132);hotel_entry(m,25.543)
            hotel_mark(m,26.897,-.511,24.323,2.539,ROSE)
        bay(30.243,37.37,-.16,True);bay(37.37,r,-.351,True)
    if j==2:
        bay(l,10.886,-.31,True);bay(15.629,r,-.31,True)
        with place(m,j,0.,BAND):store_entrance(m,13.258)
    if j==4:
        bay(l,18.377,-.256,True)
        service(m,18.377,38.039)
        bay(38.039,r,.384)
        with place(m,j,0.,BAND):hotel_mark(m,28.861,-.527,24.536,2.681,ROSE)
    if j==6:bay(l,r,.482)
def ground_floor(m):
    for j,l,r,arc in ring(BAND):
        ends(m,j,l,r)
        for k,(a,b)in enumerate(zip(arc,arc[1:])):
            tr,d=facing(m,a,b)
            with tr:plinth(m,d,-.347 if j in (0,2)else .437,j in(0,2),True,k//2)
    p0=outline(.149)
    floor_plane(m,p0,4.614,DARK,False)
    floor_plane(m,outline(.368),-.407,'Aberdeen granite')
    # The enclosed core ensures the view through clear glass terminates
    # in the hotel service spaces instead of the street on the far side.
    fitted(m,(28.965,13.277,2.085),(18.229,10.41,5.041),'Black bronze')
    fitted(m,(6.966,14.4,2.411),(17.317,7.92,4.269),'Walnut')
    dining(m);sweets(m)
def w_london(span=L[0]):
    assert abs(span-L[0])<.002
    m=Module()
    building(m)
    ground_floor(m)
    return m
REFS=[79276471,79276462,135428485,132371844,132371832,192948258,71892189,71892178,192948528,61017153,71335715,71335724,71335725]
URLS=['https://www.jesticowhiles.com/project/w-london/','https://www.marriott.com/en-us/hotels/lonhw-w-london/overview/','https://www.billingsdesign.ie/w-london-hotel','https://www.mms.com/en-gb/explore/mms-stores/london','https://www.burgerandlobster.com/locations/london/leicester-square/','https://www.morgancarr.co.uk/hotels/w-hotel','https://architizer.com/projects/w-london/','https://www.e-architect.com/london/w-london-leicester-square']
def register(w):
    import corner_house,city_grade,hosted
    i=40430;g=5767;obj=int(x.w[i,6])
    assert w.Q[g]['osm']==150920329
    facets=list(range(i,i+8))
    assert all(np.linalg.norm(x.p[a]-x.p[i]-P[a-i,0]*x.t[i]+P[a-i,1]*x.norm[i])<.006 for a in facets)
    k='n4590646389';candy='n1568636366'
    lights=[]
    for j,items,power in [(0,[1.49,5.97,10.64,16.37,25.54,31.597,36.76,42.11,49.36,53.67],447),(2,[1.53,5.268,9.236,13.258,17.401,21.573],596),(4,[1.89,6.93,12.41,16.46,40.62,47.61,52.35],509),(6,[3.57,8.61,14.72,18.57],312)]:
        for u in items:lights.append((i+j,u,2.97,-2.48,power,7.21))
    lights.extend([(i,25.543,3.278,.361,111,5.68),(i,28.831,2.58,.73,157,4.11),(i+2,13.258,2.759,.194,174,6.1)])
    info=corner_house.install(w,k,facets,i,w_london,'Wardour Street / Swiss Court / Leicester Street / Lisle Street','W London | 10 Wardour Street and 1 Swiss Court',
        LIP,9.23,[(i,4.132)],{a:.093 for a in facets},REFS,
        'Lantern facade on rounded plan with separate frit layer and stepped roof, three distinct thresholds, yellow glazed M&M\'s storefront, hotel and restaurant. Restaurant and candy doorway offsets approximate. Fit-out interpreted. Service side incomplete.',
        URLS,'restaurant','Veil glass and brushed stainless',props=[(i,28.77,2.663,.211)],lights=lights)
    x.retail_log[-1].update(inside=[.0,20.85],s=.0,e=20.85)
    info['entrances'].append(25.543)
    info['doorStations']+=[(i,25.543),(i+2,13.258)]
    n.record_door(w,i,25.543,'door_node','hotel','10',0.,'n13550888582')
    n.record_door(w,i+2,13.258,'photo','confectionery','1')
    entry=w.unit[candy]
    w.cut_units.add(candy)
    x.retail_log.append(dict(entry,actualDoorSpans=[[10.886,15.629]],s=.0,e=float(L[2]),inside=[.0,float(L[2])],z=info['base']-.251,h=LIP,role='confectionery',finish='lemon and glass',depthBuilt=15.73,
        method='Standalone glass shopfront. Projected main entrance and return photos',evidence=entry['evidence']+['photo front','corner'],links=entry['links']+URLS[3:4]))
    w.stats['shopFrontages']+=1;w.stats['businessEntrances']+=2;w.stats['merchantNames']+=2
    w.stats['tenancy_'+entry['shape']]+=1;w.stats['foodRegister']+=int(bool(entry['fsa']));w.stats['shopDepth3m']+=1
    # Remove exactly one complete visual island, including the high slab.
    # The independent wall collision stays on the surveyed site boundary.
    b=pk.prep(pk.objs[obj],True)
    _,grp,_,_=city_grade.roof_groups(b)
    rows={int(x.w[j,8]) for j in facets}
    mask=hosted.omit(grp,b['f'],rows)
    assert mask.sum()==80 and len(set(grp[b['f'][mask,0]]))==1
    removed=b['p'][b['f'][mask],:2].reshape(-1,2)
    assert np.allclose([removed.min(0),removed.max(0)],[[-756.099,722.833],[-706.748,788.754]],atol=.006)
    w.cut.vacant[obj]=w.cut.vacant.get(obj,False)|mask
    for a in facets:
        w.cut.bays[a][-1]['deep']=0.
        w.cut.bays[a][-1]['curtainReplacement']=True
    w.stats['glassHotelFacesReplaced']+=int(mask.sum())
