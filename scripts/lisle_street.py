"""20 Wardour Street x Lisle Street, W1. Corner public house.
Massing on survey 993781423. Dimensioned ornament and fittings estimated
from August 2025 and 2014 views and 2026 westward street photography.
The tap room is a representative reconstruction within the measured lot.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wardour import *
import whitehall
import corner_house
import terraces as x
import shapely as sh
from infill import triangulate
PILLAR='Aberdeen granite'; REDSTONE='Brick red'; BRICK='Brick red'
PAINT='West End door wine'; WOOD='Burgundy'; IRON='Tarred iron'; PUTTY='Civic cream'
LIGHT='Cill white'; CEMENT='Dressed'
POINTS=[(-2.6328,4.5208),(0.,0.),(1.53364,0.),(9.3726,5.6394),(5.7951,10.629)]
Z=.167
def floor_plane(m,pts,z,material,up=True):
    a=np.asarray(pts);index=triangulate(a)
    m.poly(np.column_stack((a,np.full(len(a),z))),index if up else index[:,::-1],material)
def edge(m,pts,i,z=0.):
    a=np.array(pts[i]);b=np.array(pts[(i+1)%len(pts)])
    d=b-a
    return basis(m,a[0],a[1],z,math.atan2(d[1],d[0])),float(np.linalg.norm(d))
def pen(m,s,x,y,z,r,centre,angle,material,face=1,proportion=.26):
    for a,b in zip(np.linspace(centre+angle*.5,centre-angle*.5,len(s)),s):
        if b==' ':continue
        with basis(m,x+r*cos(a),y,z+r*sin(a),ang=pi/2-a,axis='y'):
            type0(m,b,0.,0.,0.,r*.213,r*proportion,material,face,20,.009)
def coin(m,x,y,z,r,printed=True):
    # Outline, Irish tri-spiral and a set of rays in pierced brass.
    with basis(m,x,y,z,scale=(r,r,r)):
        disc(m,0,0,0,1.,'Old gilt',.09,49)
        m.arc(0,-.022,0,.941,.941,0,2*pi,.019,TEA,49,6)
        disc(m,0,-.013,0,.616,'Black bronze',.054,39)
        m.arc(0,-.023,0,.61,.61,0,2*pi,.024,GILT,37,6)
        for j in range(3):
            a=j*2*pi/3
            for k in range(3):
                pts=[]
                for f in np.linspace(0.,1.,11):
                    rr=.042+f*.522;b=a+1.207*f+.128*k
                    pts.append((cos(b)*rr,-.044,sin(b)*rr))
                relief(m,pts,.019,GILT,6)
        if printed:
            pen(m,"WAXY'S",0.,-.042,0.,.793,pi*.5,1.471,TEA,0)
            pen(m,"LITTLE SISTER",0.,-.042,0.,.796,-pi*.5,3.028,TEA,0,.211)
def projecting_sign(m):
    m.box((4.316,-.205,6.812),(.119,.142,.758),IRON,.008)
    for h in (6.734,7.012):
        m.tube((4.316,-.214,h),(4.316,-1.428,h),.018,IRON,10)
        m.tube((4.316,-1.421,h),(4.316,-1.544,h),.054,IRON,10,.007)
    with basis(m,4.316,-.94,6.103,pi*.5):
        m.arc(0,0,.78,.523,.289,0,pi,.021,IRON,20)
        for s in (-1,1):
            m.tube((s*.281,0,.362),(s*.281,0,.654),.017,IRON,8)
        for a in (0,pi):
            with basis(m,ang=a):
                coin(m,0,-.038,0,.49)
def flower_rows(m,w,j):
    # Continuous boxes at fascia height with hanging pots above the heads.
    v=3.882
    m.box((w*.5,-.226,v),(w-.072,.418,.244),IRON,.017)
    for a in np.linspace(.191,w-.191,max(2,round(w/.602))):
        bouquet(m,a,-.329,v+.215,.54,'Tea rose'if a>w*.4 else 'Ivory',1)
    for a in ([.318,w-.233]if j==0 else ([.109,w-.126] if j==1 else [.327,3.976,6.811,w-.312])):
        basket(m,a,-.516,5.544,.547,'Tea rose')
        if j!=1:
            banner_lamp(m,a,-.351,3.463,'Bell metal',.387)
def pavement_table(m,x,y,rot=0.,width=1.169,depth=.502):
    # Enamel folding chairs and slatted wood tabletops on black X legs.
    with basis(m,x,y,ang=rot):
        for s in (-1,1):
            for t in (-1,1):
                m.tube((s*width*.39,t*.214,0.),(s*width*.39,-t*.203,.69),.021,IRON,8)
        for k in range(5):
            m.box((0,(k-2)*depth*.2,.718),(width,depth*.18,.053),'Old oak',.008)
        for j in range(2):
            with basis(m,(j-.5)*.591,-.44,0,-.035 if j else .041):
                for s in (-1,1):
                    m.tube((s*.194,.228,.006),(s*.194,-.188,.478),.014,IRON,8)
                    m.tube((s*.194,-.221,.006),(s*.194,.173,.452),.014,IRON,8)
                    m.tube((s*.194,-.184,.463),(s*.194,-.277,.937),.016,IRON,8)
                for k in range(4):
                    m.box((0,(k-1.5)*.089,.455),(.433,.083,.023),'West End door green',.005)
                    m.box((0,-.251-k*.008,.721+k*.056),(.431,.033,.044),TEA,.005)
def shopglass(m,l,r,doorway=False):
    mid=(l+r)*.5;w=r-l
    if doorway:
        door(m,mid,-.043,Z,w,2.382,WOOD,BRASS,1,2,2,1,.773,True)
        glass(m,mid,.024,2.789,w,.456)
        grille(m,mid,-.051,2.805,w,.443,8,1,PAINT,.036)
        m.box((mid,-.15,.072),(w+.13,.547,.183),PILLAR,.014)
    else:
        h=.826
        slab(m,l,r,.029,-.211,h,PILLAR,.317,.014)
        m.box((mid,-.081,h+.047),(w+.085,.323,.123),PAINT,.016)
        glass(m,mid,.016,1.979,w,2.142)
        m.frame(mid,-.033,1.964,w,2.164,.074,.153,PAINT,.008)
        aperture=min(w*.248,.762)
        for s in (-1,1):
            a=mid+s*aperture
            m.box((a,-.052,1.993),(.057,.11,2.112),PAINT,.006)
            for k in (1,2):
                u=a+s*(w*.5-aperture)*k/3
                m.box((u,-.041,1.963),(.036,.073,2.107),PAINT,.005)
            for z in (1.622,1.936,2.247,2.551,2.812):
                m.box((mid+s*(w*.5+aperture)*.5,-.045,z),(w*.5-aperture,.086,.043),PAINT,.006)
        m.arc(mid,-.087,1.904,aperture,.721,0,pi,.047,PAINT,30,9)
        m.box((mid,-.064,2.725),(w,.113,.06),PAINT,.006)
        for j in range(-2,3):
            m.box((mid+j*aperture*.334,-.041,2.892),(.038,.061,.327),PAINT,.004)
        type0(m,"waxy's little sister",mid,-.014,1.721,aperture*1.543,.103,PUTTY,6,23,.008)
    m.box((mid,-.051,3.034),(w,.29,.161),PAINT,.018)
    m.box((mid,.11,3.296),(w,.187,.507),'Old oak.001',.011)
def coffee_board(m,u,v,z,span,h,a,style):
    board(m,u,v,z,span,h,'West End door black',IRON,a)
    for side in (-1,1):
        with basis(m,u,v+side*h*.5*sin(a),z+h*.5*cos(a),.0 if side==-1 else pi):
            with basis(m,ang=-a,axis='x'):
                type0(m,"Waxy's",0,-.055,.391,.492,.113,'Vellum',6,16,.013)
                phrase=('IRISH COFFEE','LITTLE SISTER')[style]
                type0(m,phrase,0,-.054,.226,.593,.081,GILT,1,19,.013)
                if not style:
                    m.arc(.128,-.051,.051,.072,.063,-pi*.5,pi*.5,.012,'Vellum',12)
                    profile_poly(m,[(-.124,.139),(.124,.139),(.091,-.073),(-.091,-.073)],-.059,.022,'Old oak.001')
                    m.box((0,-.063,.111),(.253,.022,.062),'Vellum',.009)
                    m.box((0,-.063,-.109),(.036,.017,.071),'Vellum',.008)
                    m.box((0,-.063,-.152),(.201,.019,.021),'Vellum',.006)
                else:coin(m,0,-.073,.0,.142,False)
                type0(m,'WALK IN',0,-.064,-.249,.441,.076,'Vellum',1,18,.011)
                type0(m,'20 WARDOUR ST',0,-.06,-.352,.461,.038,GILT,2,17,.01)
def front(m,w,j):
    gates=[0.,w]if j==0 else [0.,3.962,6.822,w]
    for k,(a,b)in enumerate(zip(gates,gates[1:])):
        shopglass(m,a+.126,b-.126,j==2 and k==1)
        if not(j==2 and k==1):
            cloth(m,(a+b)*.5,-.229,3.208,b-a-.238,1.767,.761,'Red cloth',PAINT,False)
            type0(m,"waxy's little sister",(a+b)*.5,-2.009,2.335,min(1.52,(b-a)*.691),.085,'Civic cream',6,33,.008)
    for a in gates:
        jamb(m,a,-.127,-.077,.317,3.343,.417,PILLAR,'Granite',1)
        m.box((a,-.263,2.827),(.312,.26,.669),PAINT,.053)
        for s in (-1,1):
            m.arc(a+s*.123,-.374,2.944,.173,.222,-.54,3.643,.035,WOOD,16)
        whitehall.lantern(m,a,-.271,2.625)
    m.box((w*.5,-.177,3.508),(w+.091,.39,.815),PAINT,.026)
    mould(m,0,w,-.18,3.106,PAINT,.661)
    for a in gates:
        jamb(m,a,-.354,3.063,.206,.771,.13,PAINT,PAINT,1)
        stone_foil(m,a,-.438,3.522,.071,'Burgundy',5)
    if j==0:
        type0(m,"waxy's little sister",w*.5,-.389,3.487,3.824,.382,GILT,6,21,.033)
        projecting_sign(m)
        pavement_table(m,1.178,-.722)
        pavement_table(m,3.58,-.716)
        coffee_board(m,2.297,-1.822,.006,.753,1.119,.197,0)
    else:
        type0(m,"waxy's little sister",1.97,-.389,3.49,3.13,.322,GILT,6,17,.034)
        coin(m,5.374,-.408,3.47,.267,False)
        type0(m,"waxy's little sister",8.209,-.389,3.49,2.212,.216,GILT,6,19,.027)
        for a in (1.097,2.931,8.321):pavement_table(m,a,-.761)
        coffee_board(m,3.565,-1.936,.054,.742,1.089,.193,1)
    mould(m,-.075,w+.075,-.208,3.86,PAINT,.824)
    flower_rows(m,w,j)
def main_entry(m,w):
    u=w*.5
    # Narrow cut corner, architrave in red, roundel above the public door.
    for a in (0.,w):
        jamb(m,a,-.096,-.116,.325,2.633,.478,PILLAR,'Granite',1)
        m.box((a,-.209,2.667),(.321,.447,.865),PAINT,.036)
        volute(m,a,-.453,2.868,.067,PAINT)
        m.box((a,-.166,3.572),(.272,.534,.611),PAINT,.014)
        for h in (2.218,2.331,2.552):
            m.box((a,-.331,h),(.376,.231,.07),WOOD,.019)
    jamb(m,.209,-.062,.059,.113,2.369,.291,WOOD,PAINT,0)
    jamb(m,w-.209,-.062,.059,.113,2.369,.291,WOOD,PAINT,0)
    # The photographed public leaf is open into the room.
    with basis(m,w-.239,.053,Z,ang=-1.39):
        door(m,-.509,0.,0.,1.024,2.257,PAINT,'Old gilt',1,1,1,-1,.634)
    m.box((u,-.109,.052),(w-.201,.521,.249),'Granite',.017)
    m.box((u,-.304,.124),(w-.265,.073,.065),BRASS,.009)
    m.box((u,-.032,3.11),(w+.08,.293,1.393),WOOD,.02)
    disc(m,u,-.192,2.814,.612,'Walnut',.106)
    for a,r in enumerate([.652,.587,.52]):
        m.arc(u,-.243-a*.027,2.83,r,r,-.131,pi+.131,.041 if a!=2 else .017,PAINT,32,9)
    coin(m,u,-.277,2.825,.242)
    for a in (.208,w-.208):
        m.box((a,-.256,1.381),(.14,.069,.203),DARK,.009)
        type0(m,'OPEN',a,-.296,1.381,.107,.032,'Vellum',1,18,.005)
    m.box((u,-.184,3.712),(w+.173,.469,.323),PAINT,.054)
    for a in (.37,.69,1.087):
        stone_foil(m,a,-.433,3.682,.135,PAINT,6)
    mould(m,-.16,w+.16,-.277,3.82,WOOD,.944)
    flower_rows(m,w,1)
def windows(m,u,y,z,w,h,kind='single'):
    panes=3 if kind=='triple'else 2 if kind=='pair'else 1
    for j in range(panes):
        width=(w-.109*(panes-1))/panes
        centre=u+(j-(panes-1)*.5)*(width+.109)
        gridwindow(m,centre,y,z,width,h,LIGHT,PUTTY,'transom',1,2,.201,.053,head=False,sill=0.)
        grille(m,centre,y-.024,z+h*.333,width-.101,h*.251,3,1,LIGHT,.017)
        m.box((centre,y-.09,z+h*.192),(width+.077,.163,.092),PUTTY,.009)
        for s in (-1,1):
            m.box((centre+s*(width+.068)*.5,y-.043,z),(.089,.204,h+.22),PUTTY,.012)
    for s in (-1,1):
        m.box((u,y-.052,z+s*(h*.5+.096)),(w+.219,.299,.164),PUTTY,.015)
        m.box((u,y-.116,z+s*(h*.5+.166)),(w+.275,.188,.053),'Portland',.007)
def round_head(m,x,z,w,stone):
    lintel_arch(m,x,-.162,z,w,.277,stone,.218,0.,.151,24)
    m.arc(x,-.273,z,w*.531,.335,0,pi,.041,stone,23,10)
    profile_poly(m,[(x-.114,z+.211),(x+.114,z+.211),(x+.178,z+.472),(x-.178,z+.472)],-.306,.171,'Lime')
def victorian(m,w,j):
    small=(j==1)
    top=13.989 if j==0 else 13.954
    # Return cornices around the actual change of angle.
    surface(m,-.043,w+.037,3.763,top,BRICK,.091,.296)
    if j==2:
        surface(m,3.994,6.827,top,14.586,REDSTONE,.114,.363)
    for z,span in [(4.14,.135),(4.99,.129),(5.955,.116),(6.848,.116),(7.531,.133),
                   (8.132,.122),(9.168,.091),(10.095,.094),(10.714,.121),(11.324,.094),(12.238,.108)]:
        m.box((w*.5,-.054,z),(w+.124,.092,span),PUTTY,.005)
    for z,s in [(4.167,.743),(7.217,.884),(10.41,.83),(13.247,1.025),(top,.583)]:
        mould(m,-.109,w+.095,-.066,z,PUTTY if z==top else REDSTONE,s,'Stone sash'if z!=top else PUTTY)
    cols=([.167,1.979,3.483,w-.081]if j==0 else [.073,w-.074]if small else [.14,1.482,3.791,6.924,w-.119])
    for idx,u in enumerate(cols):
        w0=.22 if small else .26
        m.box((u,-.133,9.104),(w0,.239,9.994),BRICK,.011)
        for h in range(9):
            m.box((u,-.137,4.981+h*.921),(w0+.021,.248,.147),PUTTY,.004)
        for z in (4.313,7.203,10.46,13.252):
            m.box((u,-.143,z),(w0+.074,.373,.121),PUTTY,.009)
            m.box((u,-.141,z+.083),(w0+.119,.403,.062),REDSTONE,.007)
        if not small:
            m.band(u,-.123,13.968,.152,.771,REDSTONE,14,.126)
            m.band(u,-.124,14.379,.158,.074,PUTTY,14)
            m.band(u,-.124,14.49,.126,.173,BRICK,16,.046)
            sphere(m,u,-.124,14.615,.077,.077,.079,PUTTY)
    for k,(a,b0)in enumerate(zip(cols,cols[1:])):
        u=(a+b0)*.5;span=b0-a
        for floor,z in enumerate([5.537,8.752,11.903]):
            if j==2 and k==1 and floor==1:
                # Modelling the painted enamel plaque and terracotta frieze.
                m.box((u,-.142,z),(1.632,.177,2.472),REDSTONE,.017)
                m.frame(u,-.243,z+.355,1.478,1.519,.085,.115,'Brick red',.011)
                stone_foil(m,u,-.31,z+.397,.563,'Brick red',8)
                m.box((u,-.209,z-.641),(1.453,.063,.544),DARK,.011)
                m.box((u,-.248,z-.641),(1.418,.038,.522),'Vellum',.007)
                type0(m,'LISLE',u-.203,-.272,z-.546,.832,.165,DARK,1,67,.009)
                type0(m,'STREET',u-.176,-.272,z-.753,.972,.17,DARK,1,49,.009)
                type0(m,'WC2',u+.459,-.272,z-.752,.315,.117,'Post red',1,49,.009)
                continue
            if j==2 and k==1 and floor==2:continue
            if j==1 and floor==2:continue
            if floor==2 and j==2 and k!=2:
                if k!=0:continue
            if j==0 and floor==2 and k==2:continue
            width=min(1.109,span-.481)
            typ='single'
            if j==2 and k>=2 and floor<2:width=span-.541;typ='triple' if k==2 else 'pair'
            ht=(2.01,1.931,1.572)[floor]
            windows(m,u,-.259,z,width,ht,typ)
            if typ=='single' and floor!=1:
                round_head(m,u,z+ht*.5+.176,width+.304,BRICK)
            if typ!='single' and floor==0:
                pediment(m,u,-.285,z+ht*.5+.247,1.12,.342,PUTTY)
                stone_foil(m,u,-.398,z+ht*.5+.316,.132,REDSTONE)
            if floor==1 and (j!=2 or k==2):
                crown(m,u,-.271,z+ht*.5+.211,min(width+ .234,1.741),BRICK,.408,False)
    if j==2:
        for a in (4.748,5.994):
            windows(m,a,-.293,12.217,.821,1.828)
            round_head(m,a,13.321,1.011,PUTTY)
        for a in (4.02,6.768):
            m.box((a,-.205,13.716),(.239,.39,1.521),BRICK,.018)
            m.band(a,-.202,14.558,.162,.152,PUTTY,12,.091)
        mould(m,3.867,6.913,-.104,14.58,BRICK,.816)
    if j==0:
        for a in (1.031,2.731):
            crown(m,a,-.136,13.341,1.847,BRICK,.617)
        m.tube((.159,-.288,3.78),(.159,-.288,13.46),.044,'Tarred iron',12)
        for z in np.arange(4.17,13.27,1.245):m.band(.159,-.288,z,.057,.076,'Tarred iron',12)
def turret(m,w):
    # Curved lead cap over a faceted drum with oval lights.
    x=w*.5; y=.478
    m.band(x,y,12.523,1.006,2.646,REDSTONE,12,1.12)
    m.band(x,y,13.296,1.154,.097,PUTTY,24)
    m.band(x,y,13.428,1.114,.211,'Stone sash',24)
    for a in np.arange(0,2*pi-.01,pi/4):
        with basis(m,x,y,12.448,a):
            m.box((0,-1.06,0),(.882,.122,1.385),PUTTY,.019)
            with basis(m,0,-1.158,0.,scale=(1.,1.,.81)):
                disc(m,0,0,0,.379,'Recess dark',.064,38)
                for radius,depth in ((.432,.077),(.382,.029)):
                    m.arc(0,-.04,0.,radius,radius,0,2*pi,depth,CEMENT,30,10)
                for dx in (-.127,.127):
                    m.box((dx,-.034,0),(.023,.041,.696),LIGHT,.002)
                m.box((0,-.026,0),(.731,.034,.024),LIGHT,.003)
            m.box((.416,-1.071,-.016),(.094,.228,1.514),PUTTY,.019)
            m.band(.421,-1.143,.416,.082,.391,'Lime',12,.053)
    m.band(x,y,13.577,1.204,.143,'Roof lead',32)
    for j in range(12):
        a,b=np.array([j,j+1])*pi/24
        r1,r2=1.184*cos(a),max(.029,1.184*cos(b))
        z1,z2=13.611+.948*sin(a),13.611+.948*sin(b)
        m.band(x,y,(z1+z2)*.5,r1,z2-z1,'Roof lead',48,r2)
        for ang in np.arange(0,2*pi-.04,pi/6):
            u=cos(ang);v=sin(ang)
            m.tube((x+r1*u,y+r1*v,z1),(x+r2*u,y+r2*v,z2),.031,'Nickel',7)
    m.band(x,y,14.613,.153,.113,'Roof lead',16,.113)
    m.band(x,y,14.785,.116,.298,'Nickel',12,.028)
    m.band(x,y,15.447,.024,1.318,'Bronze',9,.014)
    sphere(m,x,y,16.142,.048,.048,.062,'Bell metal')
def interior(m):
    # A single interior. Rear service wall, panelled dado and fireplace.
    floor_plane(m,POINTS,Z,'Old oak.001')
    floor_plane(m,POINTS,3.236,'Walnut',False)
    for ix in (3,4):
        tr,w=edge(m,POINTS,ix)
        with tr:
            m.box((w*.5,-.036,1.62),(w,.142,3.204),'Walnut',.011)
            for a in np.arange(.321,w-.266,.634):
                raised(m,a,.058,.671,.572,.743,'Old oak')
            for z in (.311,1.138,2.922,3.104):m.box((w*.5,.067,z),(w,.142,.114),'Oak',.009)
            for a in np.arange(.757,w-.226,1.519):
                with basis(m,a,.117,1.969,pi):
                    st.framed(m,0.,0.,0.,.773,.596,1)
    with basis(m,3.264,7.823,0,.62715):
        public_bar(m,0,-1.491,4.372,3.119,True,5)
        for i in (-1,0,1):
            drinkwall(m,1.435*i,-.478,1.389,1.131,4)
        for x0 in np.linspace(-1.442,1.42,4):
            m.band(x0,-2.17,Z+.366,.053,.721,IRON,12)
            m.band(x0,-2.17,Z+.069,.222,.126,IRON,19,.103)
            m.band(x0,-2.17,Z+.773,.207,.131,WOOD,21,.24)
    for x0,y0,phi in [(-1.378,4.311,.5),(.235,4.973,.48),(3.587,2.934,.651),(6.739,4.756,-.911),(7.47,6.211,-.674)]:
        with basis(m,x0,y0,Z,phi):table(m,0.,0.,.006,.363,2,'Walnut',False)
        pendant(m,x0,y0,2.454,3.211,.141)
    for a,b in [(1.043,1.714),(1.237,3.376),(4.528,5.146),(5.979,7.127)]:
        chandelier(m,a,b,2.815,3.214,.324)
    # Ceiling mouldings parallel to the two pavement fronts.
    for ix in (0,2):
        tr,w=edge(m,POINTS,ix)
        with tr:
            for d in (.313,.611,.951,1.201):m.box((w*.5,d,3.186),(w-.192,.068,.141),'Old oak',.014)
def waxys(w=1.53364):
    m=Module()
    assert abs(w-1.53364)<.004
    interior(m)
    for ix in (0,1,2):
        tr,span=edge(m,POINTS,ix)
        with tr:
            if ix==1:main_entry(m,span);turret(m,span)
            else:front(m,span,ix)
            victorian(m,span,ix)
    return m
def register(w):
    sides=[80061,80062,80063]
    lights=[(80061,.922,2.272,-1.286,281,6.1),(80061,3.761,2.138,-1.215,226,6.8),
            (80062,.767,2.122,-1.835,203,6.451),(80062,.766,3.39,1.057,117,5.422),
            (80063,2.431,2.433,-2.761,331,8.05),(80063,4.702,2.48,-3.876,437,6.612),
            (80063,7.943,2.471,-1.712,255,5.869),(80063,3.962,3.081,.635,96,5.81),
            (80063,6.832,3.081,.635,96,5.81)]
    for j,v in enumerate(sides):
        assert np.linalg.norm(x.p[v]-(x.p[80062]+x.t[80062]*POINTS[j][0]-x.norm[80062]*POINTS[j][1]))<.004
    corner_house.install(w,'n348867089',sides,80062,waxys,'Wardour Street / Lisle Street',"Waxy's Little Sister | 20 Wardour Street",
        3.771,7.93,[(80062,.767),(80063,5.392)],{80061:.305,80062:.141,80063:.319},[172929929,140999308,23728179,130213498,192948515],
        'Angular public entry, lisle-street door, red blinds, lead cupola, planted fascia, stone terrace and return walls. Main leaf in open position. Taproom and furniture layout estimated.',
        ['https://waxyslittlesister.co.uk/book/','https://camra.org.uk/pubs/waxys-little-sister-london-129173'],'pub','wine enamel and polished granite',
        props=[(80061,1.178,1.243,1.417),(80061,3.58,1.238,1.437),(80061,2.297,.764,1.996),
               (80063,1.097,1.241,1.488),(80063,2.931,1.241,1.495),(80063,8.321,1.222,1.498),(80063,3.565,.741,2.073)],
        lights=lights)
