"""Swiss Court, Westminster. Freestanding Glockenspiel near Wardour Street.
Node 2158543566. Smith of Derby overall dimensions, bell and figure counts.
Two working dials and falling drum, interpolated details from dated views.
The Alpine carvings and small heraldic patterns are interpretations.
"""
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wardour import Module,rotate,sphere,basis,pi,cos,sin,np,type0,disc,relief
from lettering import prism_xz
from craft import TRI
import shapely as sh
import paifang,streets,pack as pk,terraces as x,levels as lv
from address_book import A,load
REF='https://www.smithofderby.com/projects/swiss-glockenspiel/'
PHOTOS=[196865143,192948486,192948266,192812696,148898265,157777866]
IRON='PPC dark';METAL='Gunmetal';DARK='Black bronze';STEEL='Nickel';GILT='Bell metal';WRITE='Bone china';RED='Fire engine red';WHITE='Cill white'
H=9.321;DIAM=1.826;BASE=4.391;RADIUS=1.479
def turn(m,x0,y,z,shape,mat,k=24):
    # Lathe ordered in r,z from the exterior skirt to the upper shoulder.
    r=np.asarray(shape);g=np.arange(k)*(2*pi/k)
    p=np.empty((len(r),k,3))
    p[:,:,0]=x0+r[:,0,None]*np.cos(g);p[:,:,1]=y+r[:,0,None]*np.sin(g)
    p[:,:,2]=z+r[:,1,None];idx=np.arange((len(r)-1)*k).reshape(-1,k)
    b=np.roll(idx,-1,axis=1)
    q=np.stack((idx,b,b+k,idx+k),-1).reshape(-1,4)
    m.poly(p.reshape(-1,3),q[:,TRI].reshape(-1,3),mat)
def bell(m,bx,by,cap,r):
    # Hollow sound bow with a raised lip and an independent clapper.
    z=cap-r*1.976
    with basis(m,bx,by,z,scale=(r,r,r)):
        profile=[(.929,.062),(.961,-.064),(1.026,-.096),(1.059,-.022),(1.006,.03),(.989,.118),(.88,.27),
                 (.76,.58),(.647,1.198),(.611,1.453),(.584,1.591),(.513,1.641),(.381,1.682),(.166,1.696)]
        turn(m,0.,.0,.0,profile,'Bronze',33)
        turn(m,0.,.0,.0,[(.152,1.533),(.47,1.442),(.553,1.153),(.639,.643),(.746,.311),(.929,.062)],DARK,24)
        for z1,r1 in ((.033,1.019),(.194,.945),(.234,.913),(.351,.856),(1.341,.633),(1.419,.629),(1.513,.618)):
            m.band(0.,.0,z1,r1,.031,GILT,33,r1-.012)
        m.band(0.,0.,1.778,.147,.39,METAL,11)
        m.band(0.,0.,1.961,.243,.116,DARK,12)
        m.band(.0,.0,.75,.044,1.52,DARK,9)
        sphere(m,0.,.0,.031,.136,.136,.156,IRON,11,7)
        for a in np.arange(9)*pi*2/9:
            with basis(m,ang=a):m.box((.0,-.636,1.214),(.093,.021,.11),GILT,.013)
def ringer(m,angle,kind):
    with basis(m,1.104*sin(angle),-1.104*cos(angle),5.974,angle):
        person(m,0.,0.,0.,.921,kind)
        m.tube((.089,.001,.473),(.252,-.151,.659),.019,METAL,7)
        m.tube((.212,-.118,.657),(.294,-.184,.657),.042,'Bronze',11)
def face(m):
    y=-.951
    m.box((0.,-.932,H),(1.634,.052,1.694),WHITE,.012)
    disc(m,0.,y-.026,H,.761,'Opal',.032,68)
    m.arc(0.,y-.046,H,.754,.754,0.,2*pi,.006,STEEL,64,7)
    for k in range(60):
        a=k*pi/30;major=k%5==0
        d=.139 if major else .057
        m.box(((.737-d*.5)*sin(a),y-.063,H+(.737-d*.5)*cos(a)),(.051 if major else .021,.025,d),DARK,.001,rotate(a,'y'))
    disc(m,0.,y-.074,H,.063,IRON,.066,21)
def cross(m,y,z,span,mat):
    s=span/3.414
    m.box((.0,y,z),(span,.012,s),mat)
    m.box((.0,y-.002,z),(s,.013,span),mat)
def shield(m,w,h,y,z,top,bottom='',stripe=False):
    pts=[(-w*.5,z+h*.5),(-w*.5,z-h*.104),(-w*.446,z-h*.296),(-w*.318,z-h*.428),(.0,z-h*.543),
         (w*.318,z-h*.428),(w*.446,z-h*.296),(w*.5,z-h*.104),(w*.5,z+h*.5)]
    prism_xz(m,sh.Polygon(pts),y,.022,bottom or top)
    if bottom:
        dx=w*.283 if stripe else 0.
        prism_xz(m,sh.Polygon([(-w*.501,z+h*.501),(w*.501,z+h*.501),(w*.501,z-dx),(-w*.501,z+dx)]),y-.004,.008,top)
def end_panels(m,k):
    m.box((.0,-.925,H),(1.482,.058,1.59),WHITE,.006)
    if k:
        shield(m,.782,.844,-.976,H+.122,RED)
        cross(m,-.986,H+.16,.539,WRITE)
        label='SWITZERLAND'
    else:
        shield(m,.484,.573,-.991,H+.086,'Traffic blue',LEMON,True)
        for s in (-1,1):
            m.tube((s*.47,-.983,H-.126),(s*.369,-.983,H+.314),.052,'Old gilt',9,.08)
            sphere(m,s*.394,-.983,H+.321,.103,.023,.104,'Bronze')
            for j in range(4):m.tube((s*.491,-.987,H+.068),(s*(.50+j*.037),-.987,H+.342-j*.09),.012,GILT,7)
        m.box((0.,-.994,H+.398),(.49,.052,.129),'Old gilt',.006)
        for i in range(-2,3):m.box((i*.109,-.997,H+.493),(.056,.062,.081),M0,.004)
        label='WESTMINSTER'
    type0(m,label,0.,-.995,H-.481,1.129,.118,DARK,0,26,.011)
LEMON='Sunflower gloss';M0='Old gilt'
def hand(k):
    # Local +Z is twelve o'clock. The origin coincides with the clock shaft.
    m=Module()
    if k<3:
        h=.505 if k==1 else .693;w=.074 if k==1 else .041
        m.box((0.,0.,(h-.156)*.5),(w,.027,h+.156),DARK,.003)
        disc(m,0.,-.018,.0,.047,DARK,.037,15)
    else:
        m.box((.0,.0,.207),(.016,.017,.938),RED,.003)
        disc(m,0.,-.016,.0,.033,RED,.031,17)
        disc(m,0.,-.02,.607,.061,RED,.027,24)
    return m
def person(m,x0,y,z,s,k):
    outfit=[RED,'Vellum','Traffic blue',I0,B0][k%5];cloth='Skin 1'
    with basis(m,x0,y,z,scale=(s,s,s)):
        for d in (-1,1):
            m.box((d*.064,-.023,.027),(.089,.131,.054),DARK,.015)
            m.tube((d*.067,.0,.058),(d*.061,.003,.389),.038,'Navy moquette' if k%2 else 'Black bronze',9,.056)
        if k%2:m.band(0,0,.258,.178,.376,'Marl',14,.103)
        sphere(m,0.,0.,.55,.143,.096,.22,outfit,13,9)
        m.band(0.,0.,.443,.104,.055,'Roast',13,.113)
        m.band(0.,0.,.747,.044,.087,cloth,10)
        sphere(m,.0,.0,.839,.092,.081,.126,cloth,12,8)
        m.band(0.,0.,.908,.098,.099,'Roast',14,.059)
        m.band(.0,.0,.898,.136,.027,RED if k%3==0 else I0,16)
        m.band(.0,.0,.948,.072,.083,'Roast',12,.052)
        for d in (-1,1):
            a=(d*.141,.0,.674);b=(d*.179,-.036,.529);c=(d*.113,-.143,.448)
            m.tube(a,b,.043,WRITE,8,.051);m.tube(b,c,.038,cloth,9,.027)
            sphere(m,*c,.038,.033,.038,cloth)
            sphere(m,d*.037,-.076,.855,.009,.009,.011,DARK,6,4)
        m.tube((.0,-.071,.845),(.0,-.099,.801),.018,cloth,7)
        if k%2:
            m.box((0.,-.123,.429),(.207,.145,.121),'Old oak',.017)
            m.arc(0.,-.139,.496,.086,.092,0.,pi,.012,'Old oak',11,6)
I0='Tarred iron';B0='Blue steel'
def cow(m,x0,y0,z,ang,k):
    with basis(m,x0,y0,z,ang,scale=(.796,.796,.796)):
        mark=['Roast','Old oak','Pearl white','Vellum'][k%4]
        sphere(m,0.,0.,.373,.312,.145,.149,mark,15,10)
        for a in (-1,1):
            for d in (-1,1):
                m.tube((a*.219,d*.093,.346),(a*.211,d*.107,.034),.047,mark,8,.026)
                m.box((a*.223,d*.109,.013),(.066,.057,.038),DARK,.007)
            m.tube((.367,a*.058,.527),(.339,a*.126,.607),.021,WRITE,8,.006)
            sphere(m,.433,a*.079,.479,.013,.009,.013,I0,8,5)
        m.tube((.169,.0,.377),(.33,.0,.487),.132,mark,12,.072)
        sphere(m,.386,.0,.473,.117,.088,.088,mark)
        sphere(m,.481,.0,.432,.064,.081,.064,'Tea rose')
        m.band(.321,.0,.341,.044,.079,GILT,10,.021)
def parade():
    m=Module()
    m.band(0.,0.,.0,1.221,.041,DARK,48)
    for i in range(11):
        a=i*2*pi/11
        with basis(m,1.074*sin(a),-1.074*cos(a),.029,a):
            if i in (0,2,4,7,9):person(m,0.,0.,0.,.706,i)
            else:cow(m,0.,0.,.0,.0,i)
    return m
def body():
    m=Module();x0=.596
    m.box((.0,.0,4.022),(x0,x0,8.479),IRON,.016)
    for i in range(4):
        with basis(m,ang=i*pi*.5):
            m.box((0.,-.309,1.226),(.291,.014,.42),'Bronze',.004)
            m.frame(0.,-.322,1.232,.276,.408,.013,.012,GILT,.002)
            m.box((0.,-.302,1.732),(.241,.017,.139),IRON)
            shield(m,.077,.081,-.327,1.738,RED)
            cross(m,-.339,1.741,.051,WRITE)
            type0(m,'SWISS COURT',0.,-.331,1.341,.237,.024,WRITE,0,24,.006)
            type0(m,'GLOCKENSPIEL',0.,-.331,1.249,.238,.026,WRITE,0,33,.006)
            type0(m,'WESTMINSTER',0.,-.331,1.118,.214,.021,WRITE,0,24,.004)
    m.band(.0,.0,5.463,.79,1.047,'Blue steel',39)
    m.band(.0,.0,5.871,1.537,.19,METAL,68)
    m.band(.0,.0,5.768,1.497,.032,DARK,68)
    m.band(.0,.0,5.849,1.468,.048,STEEL,66)
    for j in range(4):
        ringer(m,pi*.25+j*pi*.5,j)
    n=0
    for i in range(4):
        with basis(m,ang=i*pi*.5):
            for z0,cols in [(7.789,[(.739,.251),(1.277,.209)]),(7.057,[(.678,.187),(1.109,.174)]),(6.459,[(.556,.121),(.858,.118),(1.142,.127)])]:
                m.box((.0,-(cols[-1][0]+.273)*.5,z0),(.102,cols[-1][0]-.172,.119),IRON,.009)
                for k,(dist,sz) in enumerate(cols):
                    if i==3 and len(cols)==3 and k==2:continue
                    bell(m,.0,-dist,z0-.068,sz)
                    m.band(.0,-dist,z0+.079,.034,.071,STEEL,8)
                    n+=1
    assert n==27
    m.box((.0,.0,H-.056),(DIAM,DIAM,2.034),METAL,.021)
    m.box((.0,.0,H+.987),(1.989,1.989,.081),DARK,.006)
    m.box((.0,.0,H+1.053),(2.056,2.056,.089),IRON,.009)
    for i in (0,1):
        with basis(m,ang=i*pi):face(m)
        with basis(m,ang=i*pi+pi*.5):end_panels(m,i)
    return m
def sleeve():
    m=Module()
    # Coaxial shutter hides the Alpine procession away from performance.
    for r,z,h,mat in [(RADIUS,.496,.903,WRITE),(RADIUS,.0,.084,IRON),(RADIUS,.987,.125,RED),(RADIUS,1.244,.407,RED)]:
        turn(m,0.,0.,.0,[(r-.01,z-h*.5),(r,z-h*.5+.008),(r,z+h*.5-.008),(r-.01,z+h*.5)],mat,88)
    m.band(0.,0.,-.039,1.441,.104,IRON,76)
    for i in range(10):
        a=i*.2*pi
        m.band(1.071*cos(a),1.071*sin(a),-.093,.058,.031,'White tube',10)
    cols=('Traffic blue',RED,'Pine glass','West End door black',LEMON,LEMON,'Paifang blue','West End door black',LEMON,WHITE,RED,'Traffic blue',LEMON,
        RED,'PPC dark','Green candy',RED,'Paifang ultramarine','Green candy','West End door black','Traffic blue',RED,LEMON,'Green candy','Paifang jade',RED)
    for k in range(26):
        a=(k%13+1)*pi/14+(k//13)*pi
        with basis(m,ang=a):
            y=-RADIUS-.013
            shield(m,.237,.265,y,.493,cols[k],('Ivory lacquer','Fire engine red','Traffic blue',LEMON,WHITE)[(k+1)%5],k%4==0)
            if k in (1,10,13,17,20):cross(m,y-.017,.532,.103,WHITE)
            elif k%3:
                disc(m,.0,y-.024,.556,.024,'Black bronze',.031,9)
                m.box((.0,y-.019,.506),(.054,.023,.057),DARK)
    for d in (0.,pi):
        with basis(m,ang=d):
            shield(m,.444,.526,-1.488,.496,RED)
            cross(m,-1.5,.495,.337,WRITE)
    return m
def mount(w):
    public=load(A/'public_realm.json')['node']
    rec=next(v for v in public if v[0]==2158543566)
    assert rec[1].get('name')=='Swiss Glockenspiel'
    anchor=np.array(rec[2:],dtype='d')
    base=float(lv.grade(anchor)+5.162)
    tangent=x.t[40432]
    yaw=math.atan2(tangent[1],tangent[0])-pi*.5
    code='n2158543566'
    pose=paifang.world(anchor,base,yaw)[None]
    raw=body().block()
    paifang.component('Swiss Court • Glockenspiel',raw,pose,'Blocks',code)
    obstacle=Module();obstacle.box((0.,0.,1.654),(.632,.632,3.853),METAL)
    paifang.obstacles(obstacle.block(),pose,'Clock base','n2158543566')
    population=pk.read(pk.root/'Survey/Population.json')
    motion=pk.read(pk.root/'dynamic.json')
    previous=len(population['instances'])
    def add(part,label,mesh,transform,limit=174.):
        mid=pk.binary(mesh.block(),'Proto',False,False)
        if mid not in motion['meshes']:motion['meshes'].append(mid)
        at=pk.placements(transform[None])[0].tolist()
        population['instances'].append(dict(id=mid,name='Swiss Court • '+label,family='bells',role='swiss',
            at=at,pivot=[0.,0.,0.],track=-1,distance=limit,part=part))
    for sign in (-1,1):
        for k,name in enumerate(['hour','minute','second'],1):
            point=anchor-tangent*sign*(1.046+.036*(k-1))
            add(k,name,hand(k),paifang.world(point,base+H,yaw+(pi if sign<0 else 0.)))
    add(4,'Alpine procession',parade(),paifang.world(anchor,base+5.037,yaw),113.)
    add(5,'Canton drum',sleeve(),paifang.world(anchor,base+BASE,yaw),218.)
    pk.write(pk.root/'Survey/Population.json',population)
    pk.write(pk.root/'dynamic.json',motion)
    for k in PHOTOS:
        src=load(streets.SOURCE/('C%d.json'%k))
        w.photos.append(dict(site='Swiss Court Glockenspiel',i=40432,label='C'+str(k),author=src['author'],date=src['date'],
                     url=src['link'],license=src['license'],licenseURL=src['licenseURL']))
    pk.write(pk.root/'musical_clock.json',dict(source=REF,id=code,photos=PHOTOS,where=pose[0,:3].tolist(),bearing=yaw,
         sourceCount=dict(bells=27,dials=2,ringers=4,parade=11),height=float(raw['p'][:,2].max()),
         local='Weekday animation, starts 16:59:42. No original musical score or sculptural artwork reproduced.',
         interpretation='Clock and bells by elevation. Heraldry and figures are decorative interpretations.'),True)
    w.stats['clockInstances']+=len(population['instances'])-previous
    x.fixture(40432,9.37,base+3.977,11.53,'Swiss Court • bell light',98,5.49,False,True)
