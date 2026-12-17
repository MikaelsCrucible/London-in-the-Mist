"""Lambeth's timber tea pavilion, open veranda and floating landing.
XY in the local, measured frame of w256618956. Heights in the Thames
level system of the source project. The deck, piles and masts are solids,
not image planes. Plank lengths, tide and counter fittings are estimates.
"""
from pathlib import Path
import sys,math,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from east_wardour import *
from equipment import board
from lisle_street import edge,floor_plane
from infill import triangulate
from quay_patch import ROOT
from craft import pull
L=7.863;D=9.925;LEVEL=6.012;P=2.682
DOCK=2.66
SHORE=5.134
ROOF='Roof lead';NAVY='West End door ink';PAINT='London blue';RAILS='Quayside blue'
COBALT='Royal blue';PINE='Old oak';CEDAR='Old oak.001';PILE='Tarred iron'
CREAM='Vellum';MOSS='Clover';OLD='Quay • Cornish grey'
DATA=json.loads((ROOT/'build/fabric/docks.json').read_text('utf8'))
GANGWAY=DATA['256618957']
SHED=DATA['256618955'][:-1]
WATER=1.22
def prism(m,pts,z0,z1,mat,top=None):
    a=np.asarray(pts)
    if np.sum(a[:,0]*np.roll(a[:,1],-1)-a[:,1]*np.roll(a[:,0],-1))<0:a=a[::-1]
    floor_plane(m,a,z1,top or mat)
    floor_plane(m,a,z0,mat,False)
    for u,v in zip(a,np.roll(a,-1,axis=0)):
        if np.linalg.norm(u-v)<.002:continue
        m.poly([(*u,z0),(*v,z0),(*v,z1),(*u,z1)],np.array([[0,1,2],[0,2,3]]),mat)
def ring(m,u,v,z,a=0.,r=.337):
    # Orange life ring on the pier rail
    with basis(m,u,v,z,a):
        m.box((0.,.079,0),(.361,.071,.684),PAINT,.009)
        m.arc(0.,0.,0.,r,r,0.,2*pi,.063,'Tangerine',34,11)
        m.arc(0.,.008,0.,r+.129,r+.117,0.,2*pi,.009,'Vellum',32,5)
        for j in range(4):
            k=pi*.25+j*pi*.5
            m.arc(0.,0.,0.,r,r,k-.119,k+.119,.069,'Cill white',4,10)
            m.tube((r*sin(k),0.,r*cos(k)),((r+.133)*sin(k),0.,(r+.117)*cos(k)),.011,CREAM,6)
def frame_pair(m,a,b):
    p=np.array(a);d=np.array(b)-p
    return basis(m,p[0],p[1],ang=math.atan2(d[1],d[0])),float(np.linalg.norm(d))
def rail(m,a,b,z,h=.983,mat=RAILS,ornate=True):
    local,w=frame_pair(m,a,b)
    with local:
        num=max(1,round(w/1.484))
        for j in range(num+1):
            x0=w*j/num
            m.band(x0,0,z+h*.5,.034,h,mat,12)
            m.band(x0,0,z+.098,.061,.189,mat,12,.046)
            m.band(x0,0,z+h-.035,.057,.064,mat,12)
        for dh,r in [(h,.043),(h-.21,.023),(.114,.023)]:
            m.tube((0.,0.,z+dh),(w,0.,z+dh),r,mat,11)
        if ornate:
            for j in range(num):
                n=max(1,round(w/num/.312))
                step=w/(n*num);r=step*.39
                for k in range(n):
                    x0=(j*n+k+.5)*step
                    m.arc(x0,0.,z+h-.371,r,.153,0,pi,.0181,mat,12,7)
                    for s in (-1,1):
                        m.band(x0+s*r,0,z+(h-.27)*.5,.017,h-.469,mat,8)
                    m.tube((x0-r,0,z+.314),(x0+r,0,z+.163),.012,mat,6)
        else:m.tube((0.,0.,z+h*.48),(w,0.,z+h*.48),.021,mat,10)
def wall(m,a,b,z,h,th=.128):
    local,d=frame_pair(m,a,b)
    with local:m.box((d*.5,0.,z+h*.5),(d,th,h),PAINT)
def beam(m,x0,y0,x1,y1,z,w,h,mat='Old oak',bevel=.006):
    d=math.hypot(x1-x0,y1-y0)
    m.box(((x0+x1)*.5,(y0+y1)*.5,z),(d,w,h),mat,bevel,rotate(math.atan2(y1-y0,x1-x0),'z'))
def piles(m):
    for j,y in enumerate((.358,4.784,9.392)):
        w=7.707 if j<2 else 5.479
        m.box((w*.5,y,LEVEL-.441),(w,.381,.461),PINE,.026)
        for u in (.292,2.752,5.083,7.234)[:4 if j<2 else 3]:
            m.band(u,y,2.372,.194,6.617,PILE,12,.217)
            for z in (1.103,1.449,5.117):
                m.band(u,y,z,.237,.161,'Tarnished copper' if z<3 else 'Black bronze',12)
            m.box((u,y,5.331),(.651,.638,.239),'PPC dark',.026)
            m.box((u,y,5.46),(.753,.711,.063),'Steel',.012)
            for s in (-1,1):
                for z in (5.363,5.521):m.tube((u-.262,y+s*.162,z),(u+.273,y+s*.162,z),.033,'Nickel',8)
        for k in range(2):
            u=.253+k*2.405
            m.tube((u,y-.107,1.38),(u+2.43,y-.118,5.162),.123,'Old oak',6)
            m.tube((u+.017,y+.103,5.149),(u+2.412,y+.117,1.431),.124,'Old oak',6)
    for y0,y1 in ((.321,4.856),(4.784,9.392)):
        for x0 in (.292,5.083):
            m.tube((x0-.136,y0,1.248),(x0-.141,y1,5.338),.131,'Old oak.001',6)
            m.tube((x0+.142,y1,1.22),(x0+.142,y0,5.274),.124,'Old oak',6)
    # Service stair from veranda towards the low-water landing
    x0=-.426
    for j in range(2):
        y0=1.848+j*3.739;z0=LEVEL-j*2.176
        for k in range(12):
            y=y0+k*.282;z=z0-.18133*(k+1)
            m.box((x0,y,z-.031),(.983,.292,.072),'Old oak',.009)
            if k%3==1:
                for a in (-1.,1.):m.band(x0+a*.476,y,z+.413,.018,.962,'Rail',8)
        for s in (-1,1):
            for h,r,mat in ((-.154,.083,'Old oak'),(.853,.022,'Rail'),(.467,.019,'Rail')):
                m.tube((x0+s*.483,y0-.151,z0+h-.083),(x0+s*.483,y0+3.233,z0+h-2.26),r,mat,8)
        m.box((x0,y0+3.434,z0-2.227),(1.13,.631,.111),PINE,.013)
        for s in (-1.,1.):m.band(x0+s*.481,y0+3.493,(z0-2.378)*.5,.082,z0-2.241,PILE,9)
def stairs(m,col=False):
    count=5;rise=(LEVEL-SHORE)/count;run=.328
    l=.806;r=4.963;c=(r+l)*.5
    # Nose and tread levels are shared by the physics mesh and visible mesh.
    for k in range(count):
        y=-1.832-run*(count-k-.5);top=SHORE+(k+1)*rise
        m.box((c,y,(top+4.917)*.5),(r-l,run+.002,top-4.917),'Tidal granite',0 if col else .008)
        if col:continue
        m.box((c,y-run*.5,top-.021),(r-l+.006,.032,.041),OLD,.007)
        for off in (.553,.872,1.676,2.743,3.315):
            if int(off*10+k)%3:m.box((l+off,y,top-.003),(.004,.304,.009),'Black bronze')
    for x0,wid in ((.295,1.024),(6.475,3.037)):
        m.box((x0,-1.451,5.478),(wid,.878,1.347),'Tidal granite',.0 if col else .024)
        m.box((x0,-1.561,6.227),(wid+.074,.874,.184),'Dressed',.0 if col else .019)
        if col:continue
        for k in range(2):m.box((x0,-1.902,5.684+k*.231),(wid+.043,.096,.061),OLD,.006)
    m.box((c,-.922,LEVEL-.581),(4.184,1.847,1.162),'Stone',0 if col else .006)
    if col:return
    for u in (.247,5.199):
        m.box((u,-1.627,6.381),(.66,.711,.968),'Tidal granite',.013)
        m.box((u,-1.628,6.924),(.713,.767,.139),'Limestone grey',.017)
        m.tube((u,-1.355,6.641),(u,-.241,6.764),.046,PAINT,9)
def roof(m):
    # Hipped slate roof with the saw-back above the narrower river end.
    eaves=LEVEL+2.382
    edges=[(-.229,-.367),(8.112,-.367),(8.112,5.462),(5.723,5.462),(5.723,10.152),(-.244,10.152)]
    A=(3.912,2.883,eaves+1.584);B=(4.846,2.895,eaves+1.553)
    C=(2.745,3.019,eaves+1.532);E=(2.733,7.336,eaves+1.405)
    for j,(a,b,lo,hi)in enumerate([(0,1,C,B),(1,2,B,B),(2,3,B,B),(3,4,C,E),(4,5,E,E),(5,0,E,C)]):
        v1=np.array([*edges[a],eaves]);v2=np.array([*edges[b],eaves]);la=np.array(lo);lb=np.array(hi)
        if j==2:la=np.array(B);lb=np.array(A)
        if j==3:la=np.array(A)
        if j==0:
            m.poly([v1,v2,lb,la],np.array([[0,1,2],[0,2,3]]),'Slate')
        elif not np.allclose(la,lb):m.poly([v1,v2,lb,la],np.array([[0,1,2],[0,2,3]]),'Slate')
        else:m.poly([v1,v2,la],np.array([[0,1,2]]),'Slate')
        m.tube(v1,la,.062,ROOF,9);m.tube(v2,lb,.068,ROOF,9)
        # Staggered overlapping slates are carried on the true roof slope
        for k in range(14):
            t=k/14.;s=(k+1)/14.
            left=v1*(1.-t)+t*la;right=v2*(1.-t)+t*lb
            left2=v1*(1.-s)+s*la;right2=v2*(1.-s)+s*lb
            num=max(1,round(np.linalg.norm(right-left)/.283))
            for l in range(num):
                def at(a,b,f,z):return a*(1.-f)+b*f+[0,0,z]
                dy=.019+.003*sin(l*13.417+k)
                v=(l+.012)/num;u=(l+.988)/num
                verts=[at(left,right,v,dy),at(left,right,u,dy),at(left2,right2,u,.009),at(left2,right2,v,.009)]
                mt='Clover'if (k+2*l)%11<2 else 'Roof lead' if (l+k)%7==1 else 'Slate'
                if np.linalg.norm(right2-left2)<.01:m.poly(verts[:3],np.array([[0,1,2]]),mt)
                else:m.poly(verts,np.array([[0,1,2],[2,3,0]]),mt)
        beam(m,*edges[a],*edges[b],eaves-.063,.147,.171,PAINT)
        m.tube(v1+[0,0,.017],v2+[0,0,.017],.049,ROOF,11)
    m.poly([A,B,C],np.array([[0,1,2]]),'Slate')
    m.poly([A,C,E],np.array([[0,2,1]]),'Slate')
    for u,v in ((C,A),(B,A),(A,E)):m.tube(u,v,.049,ROOF,9)
    floor_plane(m,edges,eaves-.091,'Old oak',False)
    for j in range(12):
        v=j*.829
        w=7.912 if j<=6 else 5.447
        m.box((w*.5,v,eaves-.174),(w,.111,.171),NAVY,.011)
def blue_sign(m,u,y,z,w,title):
    m.box((u,y,z),(w,.082,.583),COBALT,.007)
    m.frame(u,y-.043,z,w-.028,.537,.018,.026,WHITE,.002)
    type0(m,title,u,y-.072,z+.074,w*.921,.291,WHITE,6,14,.019)
    type0(m,'Coffee   Cakes   Sandwiches   Panini',u,y-.075,z-.163,w*.884,.071,CREAM,1,18,.017)
def menu_board(m,x,y,z,angle,drinks=False):
    with basis(m,x,y,z,angle):
        board(m,0.,0.,0.,.683,1.187,NAVY,'Alloy',tilt=.269)
        with basis(m,.0,-.157,.601,-.269,'x'):
            type0(m,'COFFEE'if drinks else 'BREAKFAST',0,-.062,.427,.537,.084,'Vellum',1,19,.014)
            for j in range(3):
                z0=.22-.258*j
                mat=('Old oak','Cayenne','Cafe gold')[j]
                disc(m,-.174,-.061,z0,.089,'Vellum',.012,17)
                disc(m,-.174,-.072,z0,.072,mat,.011,16)
                if drinks:m.arc(-.087,-.062,z0,.027,.027,-pi*.5,pi*.5,.007,WHITE,9,6)
                else:
                    for k in range(3):disc(m,-.171+.033*cos(k*2.),-.079,z0+.031*sin(k*2.),.023,('Clover','Vellum','Roast')[k],.012,11)
                title=(('Latte','Cappuccino','Tea')if drinks else('Eggs','Bacon','Sandwich'))[j]
                type0(m,title,.112,-.061,z0+.041,.274,.055,WHITE,2,13,.012)
                for k in range(2):m.box((.094,-.054,z0-.019-.037*k),(.269-.039*k,.012,.013),'Vellum')
def siding(m,a,b,h=2.154,mat=NAVY,window=False):
    local,d=frame_pair(m,a,b)
    with local:
        for z0,hi in ([(.0,.867),(1.921,h)]if window else [(.0,h)]):
            slab(m,0.,d,.013,LEVEL+z0,LEVEL+hi,mat,.096,.004)
            n=max(1,int(round((hi-z0)/.141)))
            for k in range(n):
                hh=(hi-z0)/n
                m.box((d*.5,-.047,LEVEL+z0+hh*(k+.5)),(d,.043,hh-.003),mat,.007,rotate(.076,'x'))
        if window:
            bay(m,d*.5,.017,LEVEL+.811,d,1.116,mat,.038,max(1,int(d/.963)),1,.09,False,'Nickel',.041)
            m.box((d*.5,-.067,LEVEL+.816),(d+.036,.253,.077),PAINT,.009)
def kiosk(m):
    z=LEVEL
    with basis(m,0,0,z):
        # Serving aperture below the nameboard and separate, measured entry
        slab(m,.997,2.053,.055,.012,2.241,NAVY,.147)
        slab(m,3.319,6.896,.226,.0,.919,PAINT,.209)
        for k in range(23):m.box((3.417+k*.154,.113,.452),(.149,.067,.85),CEDAR,.009)
        m.box((5.098,.139,.963),(3.631,.623,.091),PINE,.016)
        for k in range(4):
            with basis(m,3.637+.381*k,.091,1.01,ang=.135*k):st.enamel(m,0,0,0,.056,'Bone china',False)
        st.espresso(m,5.937,.177,1.01)
        m.box((4.987,.181,2.003),(3.611,.253,.366),NAVY,.007)
        for j in range(4):
            m.box((3.784+j*.844,.023,2.034),(.76,.042,.304),BLACK,.011)
            type0(m,['COFFEE','SANDWICHES','PANINI','DRINKS'][j],3.783+j*.844,-.016,2.027,.657,.086,CREAM,1,13,.017)
        for j,x0 in enumerate((1.028,2.034,3.335,6.883)):
            jamb(m,x0,.126,.0,.112,2.244,.19,PAINT,PAINT,0)
        u=P
        m.box((u,.157,2.193),(1.313,.235,.156),NAVY,.009)
        # Open inward leaf and unobstructed entry between both jambs
        with basis(m,u-.555,.198,.0,1.423):
            door(m,.558,.0,.018,1.114,2.102,PAINT,BRASS,1,1,1,1,.363,False,True)
        m.box((u,.111,.019),(1.211,.491,.038),OLD,.008)
        m.box((u,.688,.014),(1.035,.74,.026),'Black rubber',.006)
        m.box((5.121,1.631,.512),(3.366,.493,1.024),'Old oak',.017)
        for j in range(3):
            h=1.103+.39*j
            m.box((5.121,1.599,h),(3.272,.42,.044),CEDAR,.007)
            for k in range(12):
                x0=3.691+.253*k
                if j<2:
                    for a in range(4):m.band(x0,1.51,h+.052+a*.023,.074,.034,WHITE,13,.093)
                else:m.band(x0,1.533,h+.109,.084,.187,['Civic cream','Bordeaux','Tea rose','Verde'][k%4],12)
        for j in range(3):
            for u in (2.054,3.746):
                tables(m,u,3.379+1.909*j,.888 if u<3. else 1.029,.338)
            pendant(m,2.855,3.417+j*1.92,1.771,2.194,.151,False)
        for j in range(4):
            m.band(1.313+j*1.814,.612,2.142,.135,.047,'Lamp globe',13)
    # Weatherboarding along each return. Sections follow the kink at the rear.
    siding(m,(.988,9.783),(.988,.037),window=True)
    for a,b,win in [((6.874,.024),(6.874,4.986),True),((6.874,4.986),(5.361,4.986),False),
                    ((5.361,4.986),(5.334,9.776),False),((5.334,9.776),(.991,9.776),True)]:
        siding(m,a,b,window=win)
    # Dark blue uprights, drip rails and sockets
    for u,v in [(.138,v) for v in (.051,2.811,5.273,7.467,9.816)]+[(7.7,.068),(7.7,2.652),(7.7,5.054),(5.324,5.084),(5.319,9.794)]:
        m.band(u,v,z+1.151,.057,2.311,PAINT,12)
        m.band(u,v,z+.101,.091,.194,NAVY,12,.081)
        m.band(u,v,z+2.167,.075,.143,PAINT,12,.129)
        m.tube((u,v,z+1.762),(u,v+(.517 if v<4 else -.517),z+2.241),.026,NAVY,9)
    # Large roof board facing Albert Embankment, projecting blue name panels
    u=3.276
    for x0 in (u-1.334,u+1.334):
        m.tube((x0,-.218,z+2.234),(x0,-.218,z+3.316),.029,BLACK,8)
        m.tube((x0,-.23,z+3.25),(x0,1.088,z+2.916),.025,BLACK,9)
    m.box((u,-.357,z+2.951),(3.549,.113,.838),BLACK,.016)
    m.frame(u,-.427,z+2.95,3.531,.798,.032,.032,SILVER,.004)
    type0(m,'LAMBETH PIER',u-.249,-.466,z+3.076,2.694,.306,CREAM,2,25,.023)
    type0(m,'THAMES CRUISES',u-.214,-.469,z+2.735,1.917,.123,CREAM,2,27,.018)
    disc(m,u+1.397,-.476,z+2.957,.253,'Vellum',.021)
    disc(m,u+1.397,-.481,z+2.957,.199,PAINT,.019)
    for a in (-1,1):banner_lamp(m,u+1.202*a,-.381,z+3.381,BLACK,.35)
    with basis(m,-.256,1.613,z+2.533,-pi*.5):blue_sign(m,0,0,0,2.361,'Riverside Cafe')
    with basis(m,8.115,1.811,z+2.577,pi*.5):blue_sign(m,0,0,0,2.206,'Riverside Cafe')
    type0(m,'COFFEE    SANDWICHES    COLD DRINKS    CAPPUCCINO    TEA',3.834,-.473,z+2.313,7.821,.09,WHITE,1,32,.013)
    with basis(m,-.351,5.028,z+2.312,-pi*.5):
        type0(m,'RIVERSIDE  CAFE    COFFEE    SANDWICHES    HOT FOOD    COLD DRINKS',0,-.026,0,9.752,.107,WHITE,1,34,.013)
    menu_board(m,4.173,-1.285,z,.093)
    menu_board(m,1.156,-3.907,SHORE,.294,True)
    with basis(m,5.939,-3.247,SHORE,1.226):
        table(m,0,0,0,.301,2,'Nickel',True)
    with basis(m,7.384,-3.223,SHORE,1.137):
        table(m,0,0,0,.31,2,'Nickel',True)
def gangway(m,col=False):
    start=9.838;end=29.941;hi=LEVEL;lo=DOCK
    delta=end-start;rise=lo-hi;d=math.hypot(delta,rise)
    rx=math.atan2(rise,delta)
    with basis(m,1.124,start,hi,rx,'x'):
        m.box((0.,d*.5,-.096),(1.854,d+.106,.192),PAINT,0. if col else .014)
        if col:
            for s in (-1,1):m.box((.897*s,d*.5,.503),(.138,d,1.137),PAINT)
            return
        n=math.ceil(d/.187)
        for j in range(n):
            m.box((0.,d*(j+.5)/n,.011),(1.69,d/n-.003,.024),CEDAR if j%7 else PINE,.004)
        for s in (-1.,1.):
            u=.881*s
            for z0,th in ((-.072,.192),(.139,.064),(.863,.058),(1.051,.079)):
                m.box((u,d*.5,z0),(.112,d,th),PAINT,.011)
            for j in range(15):
                y=d*j/14.;ny=d*(j+1)/14.
                m.box((u,y,.533),(.096,.108,1.19),PAINT,.009)
                if j==14:break
                for k in (-1,1):
                    m.tube((u+k*.021,y,.539+k*.493),(u+k*.021,ny,.539-k*.493),.046,RAILS,7)
                for off in (.104,.884):
                    m.box((u,y,off),(.109,.141,.172),NAVY,.011)
                    m.tube((u-.073,y,off),(u+.071,y,off),.023,'Steel',7)
                for h in (.348,.516,.688):m.tube((u,y,h),(u,ny,h),.009,OLD,7)
    for v,z in ((start,LEVEL),(end,DOCK)):
        for u in (.266,2.015):
            disc(m,u,v-.189,z+.023,.139,RAILS,.253)
            m.box((u,v,z-.046),(.247,.547,.196),RAILS,.022)
def berth(m,col=False):
    poly=GANGWAY[11:21]+GANGWAY[:1]
    prism(m,poly,.287,DOCK,'PPC dark','Walkway')
    if col:
        prism(m,SHED,DOCK,DOCK+3.24,PAINT)
        # Continuous edge barrier and a gap at the actual foot of the gangway
        for j in range(len(poly)-1):wall(m,poly[j],poly[j+1],DOCK,1.241)
        return
    for j in range(len(poly)-1):
        a,b=poly[j],poly[j+1]
        beam(m,*a,*b,DOCK-.118,.122,.247,OLD)
        if j!=4:rail(m,a,b,DOCK,1.064,WHITE,False)
        else:
            tr,length=frame_pair(m,a,b)
            with tr:
                for k in range(13):
                    u=(k+.49)*length/13
                    m.box((u,-.072,1.696),(.361,.324,1.542),'Rubber',.036)
                    m.arc(u,-.294,1.791,.397,.396,0.,2*pi,.092,'Black rubber',24,10)
                    m.tube((u-.317,-.125,DOCK),(u,-.225,2.23),.012,'Alloy',7)
                    m.tube((u+.334,-.125,DOCK),(u,-.225,2.23),.012,'Alloy',7)
                    if k%2:m.band(u,.067,2.838,.14,.383,'Rail',14,.089)
    for u in (-13.677,14.658):
        for v in (32.756,35.402):
            m.band(u,v,2.182,.178,6.701,'Old oak',11)
            m.band(u,v,4.687,.184,.084,'Steel',11)
            m.band(u,v,5.329,.194,.449,'Tidal granite',11)
    prism(m,SHED,DOCK,DOCK+2.699,NAVY)
    prism(m,SHED,DOCK+2.663,DOCK+2.788,OLD,'Slate')
    for j in range(len(SHED)):
        tr,w=edge(m,SHED,j)
        with tr:
            for k in np.arange(.158,2.69,.152):
                m.box((w*.5,-.021,DOCK+k),(w,.059,.141),'Quayside blue',.009)
            if w>3.:
                n=max(2,round(w/1.328))
                for k in range(n):
                    u=(k+.5)*w/n
                    gridwindow(m,u,-.156,DOCK+1.481,w/n-.317,1.186,WHITE,'Ivory','transom',2,2,.129,.042,sill=.043,head=False)
            m.box((w*.5,-.044,DOCK+2.674),(w+.144,.182,.128),NAVY,.011)
    with basis(m,-7.451,35.514,DOCK+2.514,pi):
        m.box((0,0,.0),(6.732,.116,.544),'Vellum',.008)
        type0(m,'THAMES CRUISES',0,-.091,0.,5.751,.341,NAVY,2,36,.029)
def pier(col=False):
    m=Module()
    pts=[(.0,-1.519),(L,-1.619),(L,5.232),(5.454,5.23),(5.449,D),(-.015,D)]
    prism(m,pts,LEVEL-.348,LEVEL,'Old oak','Stone')
    stairs(m,col);gangway(m,col);berth(m,col)
    runs=[((.086,-1.346),(.086,9.823)),((2.048,9.82),(5.362,9.82)),((5.365,9.824),(5.368,5.138)),
          ((5.354,5.146),(7.763,5.144)),((7.76,5.15),(7.76,-1.463)),((5.066,-1.37),(7.761,-1.399))]
    for a,b in runs:
        if col:wall(m,a,b,LEVEL,1.113)
        else:rail(m,a,b,LEVEL,1.049)
    if col:
        for a,b in [((.984,9.782),(.984,.031)),((.984,.027),(2.138,.026)),((3.253,.074),(6.882,.068)),
                    ((6.888,.034),(6.888,4.968)),((6.888,4.975),(5.253,4.975)),((5.253,4.975),(5.253,9.813)),
                    ((5.253,9.813),(.984,9.813)),((2.153,.08),(2.334,1.286))]:
            wall(m,a,b,LEVEL,2.37)
        for j in range(3):
            for u in (2.054,3.746):m.box((u,3.379+j*1.909,LEVEL+.474),(.918,.941,.97),NAVY)
        for x0,y0,z,w,d,h in [(4.193,-1.299,LEVEL,.672,.495,1.116),(1.149,-3.898,SHORE,.695,.552,1.161),
                         (5.943,-3.244,SHORE,.816,1.43,.89),(7.411,-3.233,SHORE,.813,1.456,.931),
                         (4.957,1.061,LEVEL,3.363,1.759,1.093),(.226,-1.602,LEVEL,.671,.701,1.02),
                         (5.214,-1.673,LEVEL,.66,.712,.963)]:
            m.box((x0,y0,z+h*.5),(w,d,h),NAVY)
    else:
        piles(m)
        roof(m);kiosk(m)
        ring(m,.041,-.181,LEVEL+.536,-pi*.5)
        for i in range(len(pts)):
            tr,w=edge(m,pts,i)
            with tr:
                m.box((w*.5,.012,LEVEL-.108),(w+.026,.117,.314),'Old oak',.011)
                m.box((w*.5,.017,LEVEL-.325),(w,.132,.091),'Tarnished copper',.009)
        for j in range(52):
            v=-1.447+.219*j
            span=L-.017 if v<5.159 else 5.431
            m.box((span*.5,v,LEVEL-.007),(span,.215,.036),'Old oak.001'if j%5 else 'Old oak',.004)
    return m
