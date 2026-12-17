"""Joined Gerrard Street / Wardour corner, two cadastral plots.
Ground-level evidence C193155357, C160133508 and C71890908. Balcony
height and mansard sections estimated inside the surveyed envelope.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from east_wardour import *
from lisle_street import floor_plane,edge
import neighbourhoods as n
P=[(0.,0.),(.590089,0.),(4.480182,1.701749),(5.450343,2.084297),(1.577382,9.299061),(-3.776047,6.489541),(-.452394,.105808)]
A=[(-6.726113,12.428627),P[5],(13.672615,15.765985),(10.626025,21.486555)]
SOURCE=[193155357,192948548,160133508,71890908]
BISQUE='Civic cream';PLASTER='Lime';BRIGHT='Cill white';MID='Stone sash';IRON='Tarred iron'
TEAL='West End door green';SERVER='Old oak.001';GOLD='Old gilt'
def wallflower(m,u,z,d):
    for j in range(7):
        a=2*pi*j/7.
        sphere(m,u+d*.651*cos(a),-.228,z+d*.651*sin(a),d*.283,.042,d*.294,PLASTER,8,5)
    sphere(m,u,-.244,z,.048,.064,.048,BRIGHT,10,6)
def cartouche(m,u,z,scale=1.):
    with basis(m,u,0,z,scale=(scale,1.,scale)):
        m.box((0,-.155,.147),(.536,.121,1.433),BISQUE,.026)
        for j,s in enumerate((-.37,.953)):
            m.box((0,-.21,s),(.671,.138,.092),MID,.014)
            m.box((0,-.225,s+.073),(.482,.117,.077),PLASTER,.011)
        m.arc(0,-.261,.427,.264,.379,0,2*pi,.043,MID,24,8)
        m.arc(0,-.273,.425,.222,.334,0,2*pi,.016,BRIGHT,24,7)
        wallflower(m,0,.431,.177)
        for s in (-1.,1.):
            for k in range(3):
                a=.688-k*.472
                m.arc(s*.238,-.237,a,.093,.107,0.,pi*1.637,.028,PLASTER,10,7)
            relief(m,[(s*.331,-.259,-.346),(s*.29,-.256,-.571),(s*.111,-.249,-.658),(0,-.248,-.989)],.026,MID,9)
        wallflower(m,0,-.612,.141)
        m.band(0,-.213,-.914,.041,.362,MID,10,.119)
        sphere(m,0,-.229,-1.107,.067,.049,.06,PLASTER,9,6)
def roundlight(m,u,z,w,fan=True):
    r=w*.49
    h=r*.998
    profile_poly(m,[(u+r*cos(a),z+h*sin(a))for a in np.linspace(0.,pi,26)],-.223,.052,'Recess dark')
    lintel_arch(m,u,-.304,z,w+.131,h+.079,PLASTER,.226,0.,.093,23)
    m.arc(u,-.278,z,r,h,0.,pi,.036,BRIGHT,22,8)
    if fan:
        m.arc(u,-.288,z,.229,.229,.0,pi,.019,BRIGHT,16,7)
        for ang in np.arange(.25*pi,pi-.123,pi*.25):
            m.tube((u+cos(ang)*.221,-.287,z+sin(ang)*.221),(u+r*cos(ang),-.283,z+h*sin(ang)),.022,BRIGHT,8)
    else:
        for k in (-1.,0.,1.):
            d=r*k*.5
            m.box((u+d,-.292,z+(r*r-d*d)**.5*.5),(.026,.044,(r*r-d*d)**.5),BRIGHT,.004)
        m.box((u,-.28,z+.224),(w*.849,.043,.03),BRIGHT,.005)
def parapet(m,l,r,full=True):
    w=r-l;c=(l+r)*.5
    m.box((c,-.389,4.191),(w,.838,.164),MID,.014)
    m.box((c,-.467,4.283),(w+.01,.742,.08),PLASTER,.012)
    n=max(1,round(w/1.489))
    for j in range(n):
        u=c+((j+.5)/n-.5)*w
        for d in (-.099,.099):
            for k in range(4):
                m.box((u+d,-.242-k*.041,3.929+k*.053),(.142,.439+k*.061,.056),BISQUE,.008)
    if not full:return
    ironwork(m,c,-.142,4.322,w,1.033,.626,True)
    count=max(3,round(w/.371))
    for j in range(count+1):
        u=l+w*j/count
        m.band(u,-.77,4.857,.023,.998,IRON,8)
        m.band(u,-.77,5.391,.034,.06,IRON,8,.016)
        if j<count:
            pts=[(u+.5*w/count,-.772,4.519),(u+.81*w/count,-.772,4.748),(u+.5*w/count,-.772,4.928),(u+.19*w/count,-.772,4.748),(u+.5*w/count,-.772,4.519)]
            relief(m,pts,.009,IRON,6)
def upper_storeys(m,w,kind):
    c=w*.5
    slab(m,0,w,-.012,3.673,12.219,BISQUE,.187)
    for z,s in ((3.813,.571),(4.214,.839),(7.549,.733),(7.959,.744),(11.526,.862),(11.982,1.188)):
        mould(m,0,w,-.093,z,BISQUE,s,MID)
    for y,z,d,h in ((-.105,7.818,.101,.401),(-.155,11.718,.182,.367),(-.193,12.122,.24,.193)):
        m.box((c,y,z),(w,d,h),PLASTER,.006)
    n=max(4,round(w/.141))
    for j in range(n):
        m.box((w*(j+.5)/n,-.239,11.827),(.071,.144,.136),MID,.007)
    if kind=='wardour':
        nx=4;span=1.194;places=[.711+j*span for j in range(nx)]
        groups=[(1.336,3.742)]
        cut=w-.137
    else:
        places=[w*(j+.5)/6 for j in range(6)]
        groups=[(w*(j+.5)/3,w*(j+1.5)/3)for j in range(2)]
        cut=w-.16 if kind=='entry' else w
    for j,u in enumerate(places):
        span=.867 if kind=='annex' else .901
        gridwindow(m,u,-.279,5.589,span,2.318,BRIGHT,PLASTER,'sash',2,3,.211,.054,sill=.093,head=False)
        roundlight(m,u,6.75,span)
        if j%2==1 and j<len(places)-1:
            xx=(places[j]+places[j+1])*.5
            m.box((xx,-.161,5.631),(.121,.163,2.355),MID,.018)
            for t in (.0,.068,.124):m.box((xx,-.236,6.718+t),(.161+t,.117,.062),PLASTER,.012)
    for u,v in groups:
        cartouche(m,(u+v)*.5,9.664,.856)
    # Paired glazing above dedicated piers leaves room for the scrolls.
    for center in (places[j]+(places[j+1]-places[j])*.5 for j in range(0,len(places),2)):
        for s in (-1,1):
            u=center+s*.479
            gridwindow(m,u,-.274,9.306,.734,1.647,BRIGHT,PLASTER,'sash',3,3,.211,.029,sill=.077,head=False)
            roundlight(m,u,10.132,.734,False)
            m.box((u,-.218,10.849),(.92,.181,.124),MID,.015)
            for k in range(2):wallflower(m,u+(k-.5)*.342,11.136,.157)
    parapet(m,.088 if kind!='entry'else .0,cut)
    if kind=='entry':
        # Westminster enamel plate, printed in two alphabets and clear of the iron.
        with basis(m,w-.957,-.846,4.891):
            m.box((0,0,0),(1.321,.044,.629),BRIGHT,.011)
            m.frame(0,-.018,0.,1.339,.644,.027,.039,IRON,.003)
            type0(m,'GERRARD',-.176,-.041,.176,.806,.136,BLACK,1,17,.012)
            type0(m,'STREET',-.214,-.042,.018,.721,.127,BLACK,1,19,.012)
            type0(m,'W1',.287,-.042,.028,.204,.138,'Bordeaux',1,21,.012)
            type0(m,'爵祿街',-.292,-.042,-.103,.446,.101,BLACK,8,19,.011)
            type0(m,'CITY OF WESTMINSTER',-.052,-.042,-.231,1.04,.062,'Bordeaux',1,15,.012)
    if kind=='wardour':downpipe(m,w-.087,12.279)
    if kind=='annex':downpipe(m,.09,12.279)
def turret(m):
    u=.078;y=.482
    # Rounded, rusticated corner pier. Raised pre-cast bands continue through
    # the cornice and into a lantern supported by the lead drum.
    m.band(u,y,2.096,.543,4.529,BISQUE,28)
    for a in np.arange(4.187,14.9,.363):
        m.band(u,y,a,.679,.353,BISQUE,28)
        m.band(u,y,a+.163,.687,.023,MID,28)
    for z,r,h in ((.113,.605,.261),(3.725,.695,.132),(4.18,.779,.228),(7.594,.721,.121),(7.953,.693,.132),(11.769,.768,.281),(12.057,.804,.2),(14.577,.731,.153),(15.19,.798,.126)):
        m.band(u,y,z,r,h,PLASTER,32)
    m.band(u,y,15.321,.698,1.643,'Grey grisaille',32)
    for a in np.arange(0,2*pi-.01,pi/6):
        with basis(m,u,y,15.649,a):
            m.band(0,-.708,0.,.081,1.077,PLASTER,13)
            m.band(0,-.712,.487,.083,.14,BISQUE,12,.123)
            m.band(0,-.731,-.481,.117,.137,BISQUE,12,.091)
    m.band(u,y,16.291,.811,.226,BISQUE,32,.913)
    m.band(u,y,16.453,.955,.173,PLASTER,40)
    for j in range(9):
        a,b=np.array([j,j+1])*pi/18
        r1,r2=.928*cos(a),max(.031,.928*cos(b))
        z1,z2=16.524+.942*sin(a),16.524+.942*sin(b)
        m.band(u,y,(z1+z2)*.5,r1,z2-z1,'Roof lead',44,r2)
        for ang in np.arange(0,2*pi-.01,pi/6):
            t=cos(ang);s=sin(ang)
            m.tube((u+r1*t,y+r1*s,z1),(u+r2*t,y+r2*s,z2),.021,'Nickel',8)
    m.band(u,y,17.506,.083,.107,'Dull lead',14,.037)
def lightbox(m,u,z,y,w,h,mat):
    m.box((u,y,z),(w,.163,h),mat,.013)
    m.frame(u,y-.091,z,w+.029,h+.012,.045,.077,TEAL,.005)
    for i in (-1.,1.):
        x0=u+i*w*.292
        m.tube((x0,y-.043,z+h*.5),(x0,y-.387,z+h*.5+.158),.021,IRON,8)
        m.box((x0,y-.406,z+h*.5+.157),(.317,.252,.054),IRON,.007,rotate(-.511,'x'))
        m.box((x0,y-.418,z+h*.5+.118),(.27,.196,.024),'Lamp globe',.004,rotate(-.511,'x'))
def stall(m,l,r,base):
    w=r-l;c=(l+r)*.5
    slab(m,l,r,.022,-.229,base,BISQUE,.153)
    bay(m,c,-.002,base,w,3.162-base,BRIGHT,.099,3,2,.766,False,'Nickel',.064)
    m.box((c,-.099,base-.016),(w+.102,.271,.071),'Dressed',.013)
def wardour_return(m,w):
    f=w-1.046
    slab(m,0,1.029,-.041,-.287,3.908,BISQUE,.227)
    stall(m,.991,f,.665)
    for j in range(2):
        u=.975+(f-.955)*(.25+.5*j)
        m.box((u,.029,1.081),((f-.958)*.496,.026,.658),'Vellum',.006)
        type0(m,('CHINESE RESTAURANT','好年華')[j],u,-.102,1.196,1.211,.143,IRON,2 if not j else 8,17,.011)
        if not j:type0(m,'DIM SUM',u,-.102,.928,.807,.118,IRON,2,25,.011)
        type0(m,("GERRARD'S",'CORNER')[j],u,-.086,1.614,1.313,.147,GOLD,2,33,.021)
    # Right-hand side leaf and geometric frosted surround
    u=w-.521
    door(m,u,.103,.086,1.011,2.28,BRIGHT,'Nickel',1,1,1,1,.233,False,False)
    m.box((u,.132,2.576),(1.043,.1,.451),MID,.011)
    for s in (-1.,1.):
        x0=u+s*.346
        for k in range(3):m.frame(x0,.02,.648+k*.528,.139,.411,.029,.044,BRIGHT,.005)
    m.frame(u,.003,1.294,.512,1.661,.037,.059,BRIGHT,.006)
    m.frame(u,.005,1.883,.365,.312,.033,.054,BRIGHT,.003)
    m.box((u,-.11,.016),(1.041,.517,.149),'Dressed',.011)
    slab(m,.0,w,-.021,2.862,3.914,BISQUE)
    c=w*.5
    lightbox(m,c,3.238,-.355,w-.013,1.103,BRIGHT)
    type0(m,'好年華',w*.229,-.486,3.246,w*.379,.544,GOLDEN,8,26,.064)
    type0(m,"GERRARD'S",w*.705,-.487,3.461,w*.484,.299,GOLD,2,23,.057)
    type0(m,'CORNER',w*.712,-.488,3.045,w*.431,.288,GOLD,2,23,.057)
    st.plant(m,.443,-.417,.027,1.974,.314,'Old oak')
    upper_storeys(m,w,'wardour')
def window_sign(m,l,r):
    c=(r+l)*.5
    lightbox(m,c,3.513,-.272,r-l,.654,BRIGHT)
    type0(m,'CHINESE RESTAURANT',c,-.414,3.51,r-l-.678,.253,GOLD,2,28,.039)
def entry(m,w):
    u=5.927
    slab(m,0,w,-.026,3.128,4.12,BISQUE)
    for j in range(2):stall(m,.078+j*2.122,2.043+j*2.122,.296)
    for x0 in (0.,2.119,4.294,6.957):jamb(m,x0,.022,-.122,.21,3.412,.312,BISQUE,MID,0)
    window_sign(m,0.,4.261)
    slab(m,4.186,4.849,-.036,-.186,3.231,BISQUE,.263)
    slab(m,6.863,w,-.012,-.181,3.186,BISQUE,.353)
    m.box((u,.079,.081),(2.151,.784,.212),'Dressed',.016)
    m.box((u,-.323,.041),(2.018,.41,.16),'Scott granite',.021)
    door(m,u,.204,.182,2.041,2.281,'West End door black',GOLD,1,1,1,-1,.218,True,True)
    type0(m,'DIM SUM',u-.49,-.061,2.007,.791,.179,PAPER,1,18,.018)
    type0(m,'OPEN',u-.477,-.06,1.627,.516,.166,'Post red',1,16,.012)
    lightbox(m,5.756,3.172,-.329,2.921,1.137,BRIGHT)
    type0(m,'好年華',5.013,-.483,3.181,1.268,.504,GOLDEN,8,19,.057)
    for j,subtitle in enumerate(["GERRARD'S","CORNER",'RESTAURANT']):
        type0(m,subtitle,6.386,-.499,3.479-j*.303,1.331,.225,GOLD,2,26,.034)
    cloth(m,u-.024,-.263,2.657,2.348,.577,.178,TEAL,TEAL,True)
    st.plant(m,6.942,-.419,.147,1.451,.191,'Tarred iron')
    with basis(m,4.557,-.566,.123,-.161):
        m.band(0,0,.025,.297,.046,IRON,15)
        m.band(0,0,.509,.027,.961,IRON,10)
        m.box((0,0,1.207),(.798,.104,.758),TEAL,.027)
        m.box((0,-.063,1.21),(.756,.038,.693),'Backlit',.008)
        type0(m,"GERRARD'S CORNER",0,-.096,1.472,.692,.071,DRAGON,2,21,.011)
        # Compact dish legends based on the restaurant's order list, no assumed prices.
        for j,heading in enumerate(['DIM SUM','ROASTS']):
            u=(j-.5)*.368
            type0(m,heading,u,-.096,1.386,.264,.042,TEAL,1,21,.011)
            disc(m,u,-.109,1.258,.104,PLASTER,.018,21)
            disc(m,u,-.121,1.258,.087,('Cafe gold','Old oak.001')[j],.013,17)
            for k in range(7):
                ang=2*pi*k/7
                disc(m,u+.056*cos(ang),-.131,1.258+.056*sin(ang),.022,['Cayenne','Clover','Vellum'][k%3],.014,9)
            for k,label in enumerate([['Steamed Buns','Dumplings','Spare Ribs','Sticky Rice'],['Duck','Crispy Pork','Wonton Soup','Fried Rice']][j]):
                print_line(m,label,u,-.098,1.098-k*.057,.304,.039,IRON,1,16)
        m.box((0.,-.092,1.063),(.005,.014,.412),GOLD)
    upper_storeys(m,w,'entry')
def side(m,w):
    u=1.139
    slab(m,0,w,-.031,3.139,4.131,BISQUE)
    slab(m,0,u-.627,-.04,-.162,3.213,BISQUE)
    slab(m,u+.623,u+1.014,-.04,-.186,3.298,BISQUE)
    jamb(m,u-.651,-.024,.118,.216,3.476,.294,BISQUE)
    jamb(m,u+.655,-.024,.118,.218,3.476,.294,BISQUE)
    m.box((u,.011,.106),(1.448,.733,.374),'Dressed',.022)
    m.box((u,-.33,.109),(1.481,.414,.237),'Scott granite',.014)
    door(m,u,.052,.28,1.226,2.332,'West End door black','Bell metal',1,2,2,1,.339,False,False)
    glass(m,u,.021,2.847,1.188,.376)
    m.box((u,.012,3.103),(1.283,.263,.098),MID,.009)
    type0(m,'25',u,-.173,3.456,.318,.222,IRON,2,21,.018)
    for j in range(2):stall(m,2.134+j*2.306,4.344+j*2.203,.379)
    lightbox(m,(2.048+w)*.5,3.513,-.27,w-2.048,.657,BRIGHT)
    type0(m,"GERRARD'S CORNER",(2.048+w)*.5,-.413,3.512,w-2.734,.263,GOLD,2,27,.04)
    upper_storeys(m,w,'annex')
def parasol(m,x0,y0,z,w,d,angle=.0):
    with basis(m,x0,y0,z,angle):
        m.band(0,0,.047,.334,.093,'Quay • Cornish grey',12,.302)
        m.band(0,0,1.624,.038,3.249,'Alloy',13)
        points=[(-w*.5,-d*.5),(w*.5,-d*.5),(w*.5,d*.5),(-w*.5,d*.5)]
        top=(0.,0.,3.291)
        for j,(x,y) in enumerate(points):
            nx,ny=points[(j+1)%4]
            for k in range(12):
                t=k/12.;f=(k+1)/12.
                def rim(q,h):
                    return (x+(nx-x)*q,y+(ny-y)*q,2.49+h-.074*sin(pi*q)+.009*cos(17.*pi*q))
                a=rim(t,0);b=rim(f,0)
                m.poly([a,b,top],np.array([[0,1,2],[0,2,1]]),'Vellum')
                m.poly([a,rim(t,-.21),rim(f,-.21),b],np.array([[0,1,2],[2,3,0],[0,2,1],[2,0,3]]),'Vellum')
            m.tube((0.,0.,3.243),(x,y,2.464),.015,'Nickel',7)
            m.tube((0.,0.,1.97),(.558*x,.558*y,2.823),.016,'Alloy',7)
            m.tube((0.,0.,3.301),(x,y,2.491),.016,'Stone sash',8)
        m.band(0.,0.,3.308,.075,.114,MID,10,.041)
        for s in (-1,1):
            with basis(m,s*w*.236,0.,-.01,pi*.5):
                table(m,0,0,0.,.362,2,'Old oak',True)
                for k in (-1,1):
                    m.band(k*.538,0.,.477,.184,.034,'Red cloth',17)
                    m.box((k*.75,0.,.735),(.038,.32,.21),'Red cloth',.015)
def enclosure(m,u,y,z,w,h=.924):
    for i in (-1,1):
        x0=u+i*w*.5
        m.band(x0,y,z+.076,.148,.127,IRON,14,.067)
        m.band(x0,y,z+h*.5,.031,h,IRON,13,.028)
        sphere(m,x0,y,z+h,.061,.061,.061,'Nickel',11,6)
    m.box((u,y,z+h*.528),(w-.086,.026,h*.765),TEAL,.009)
    m.box((u,y-.016,z+h*.281),(w-.099,.013,.225),'Cafe gold',.005)
    type0(m,'好年華',u,y-.052,z+h*.697,w*.51,.243,'Vellum',8,22,.018)
    type0(m,"GERRARD'S CORNER",u,y-.042,z+h*.285,w*.837,.148,TEAL,2,28,.013)
def bullseye(m,u,y,z,r,h,second):
    with basis(m,u,y,z,scale=(1.,1.,h/r)):
        disc(m,0.,0.,0.,r,'Dull lead',1.194,40)
        disc(m,0.,-.06,0.,r-.079,'Recess dark',.08,40)
        disc(m,0.,-.078,0.,r-.142,'Blue steel II',.063,39)
        m.arc(0,-.069,0.,r-.045,r-.045,0.,2*pi,.071,MID,32,9)
        m.arc(0,-.123,0.,r-.111,r-.111,0.,2*pi,.045,BRIGHT,32,8)
        if second:
            for s in (-1.,1.):
                m.box((s*(r+.081),.277,0.),(.271,.679,.097),MID,.024)
                m.box((s*(r+.081),.299,-.063),(.239,.663,.086),LEAD,.013)
def shingles(m,length,isfront,offset):
    for u in ([1.068,3.186,5.283]if not isfront else [1.317,5.227,9.071,12.81]):
        if u<length-.388:bullseye(m,u,-.064,12.871,.587,.821,False)
    for u in ([1.873,4.328]if not isfront else [2.187,6.122,10.101]):
        if u<length-.274:bullseye(m,u,.456,15.274,.744,.726,True)
    for z0,z1,d0,d1,c in [(12.17,14.132,0.,.661,6),(14.132,16.867,.661,2.043,9)]:
        ang=math.atan2(z1-z0,d1-d0)
        span=math.hypot(z1-z0,d1-d0)
        with basis(m,0.,d0,z0,ang,'x'):
            for j in range(c):
                l=offset*(d0+(d1-d0)*((j+1)/c))
                width=length-l-.112
                count=max(2,round(width/.314))
                sx=width/count;sy=span/c
                for k in range(count):
                    v=l+.055+sx*k
                    u=v+sx*.5
                    b=sy*j+.014
                    # Plain laid slate with staggered scalloped tips
                    z=.052+.004*(j%2)+.003*sin(1.196*j+1.772*k)
                    pts=[(v+.003,b+.071,z),(u,b-.03,z+.014),(v+sx-.003,b+.071,z),(v+sx-.003,b+sy+.071,z-.014),(v+.003,b+sy+.071,z-.014)]
                    m.poly(pts,np.array([[0,1,2],[2,3,4],[4,0,2]]),'Slate' if (j+k*3)%9 else 'Roof lead')
            m.box((length*.5,span-.021,.029),(length,.079,.079),LEAD,.009)
def mansard(m):
    # Join both roof planes across the chamfer. Rear of 25 is a flat roof.
    e=P[:5]+[A[2],A[3],A[0],P[5],P[6]]
    start=np.array(e)
    dr=np.array([[.512,1.318],[.511,1.309],[-.399,.916],[-.446,.831],[0.,0.],[0.,0.],[0.,0.],[.889,.466],[.888,.455],[.511,1.309]])
    for d0,d1,z0,z1 in [(0,0,11.672,12.167),(0,.661,12.167,14.132),(.661,2.043,14.132,16.867)]:
        line0=np.column_stack((start+d0*dr,np.full(len(e),z0)))
        line1=np.column_stack((start+d1*dr,np.full(len(e),z1)))
        for j in range(len(e)):
            k=(j+1)%len(e)
            m.poly([line0[j],line0[k],line1[k],line1[j]],np.array([[0,1,2],[0,2,3]]),LEAD if z1<12.5 else 'Slate' if not 3<=j<=6 else BISQUE)
            if j in (0,1,2,7,8,9):m.tube(line1[j],line1[k],.063,'Roof lead',9)
    floor_plane(m,line1[:,:2],16.867,LEAD)
    with edge(m,P,1)[0]:shingles(m,5.281,False,.899)
    with edge(m,A,0)[0]:shingles(m,13.827,True,.011)
    # Parapets sit above both party lines.
    with edge(m,A,0)[0]:
        m.box((.163,1.62,14.451),(.326,3.372,4.931),BISQUE,.011)
        m.box((.163,1.683,16.946),(.483,3.603,.144),MID,.009)
        for j in range(3):
            for z,r,h,mat in ((17.091,.212,.237,'Brick red'),(17.307,.144,.311,'Fired tile'),(17.49,.174,.081,'Brick red')):
                m.band(.157,1.912+j*.462,z,r,h,mat,12)
def inside(m):
    floor_plane(m,P,.177,'Old oak')
    floor_plane(m,P,3.399,'Recess',False)
    for j in (3,4):
        tr,w=edge(m,P,j)
        with tr:
            slab(m,0,w,-.012,-.084,3.672,'Old oak')
            for k in range(4):
                x0=w*(k+.5)/4
                m.box((x0,.122,1.03),(w*.24,.223,1.781),SERVER,.061)
                with basis(m,x0,.189,2.303,pi):
                    st.framed(m,0,0,0,.984,1.571,k%3)
    for j,(u,v)in enumerate([(1.553,2.021),(3.439,2.988),(-1.267,4.423),(.366,5.113),(1.838,5.891),(.252,7.58)]):
        tables(m,u,v,.412+.11*j,.406)
        pendant(m,u,v,2.327,3.334,.211,False)
    with basis(m,3.12,4.273,.18,-1.085):
        st.counter(m,'checkout')
    lantern(m,.067,2.243,2.493,.278,'Lantern silk','')
    with edge(m,A,0)[0]:
        m.box((3.326,3.189,.25),(6.588,6.39,.068),'Stone sash',.004)
        m.box((3.326,3.189,3.387),(6.588,6.39,.102),'Recess',.004)
        for u in (.129,1.828,6.544):m.box((u,3.302,1.847),(.116,6.231,3.482),'Old oak.001',.006)
        m.box((3.281,6.119,1.847),(6.473,.118,3.516),'Old oak',.007)
        for j in range(3):
            m.box((1.056,1.669+j*.391,.297+j*.167),(1.516,1.197,.163),'Dressed',.005)
            for k in range(2):
                xx=3.095+2.071*k;yy=1.172+j*1.782
                with basis(m,0,0,.223):
                    tables(m,xx,yy,.767*(k+1),.39)
                pendant(m,xx,yy,2.495,3.32,.221,False)
def gerrard(w):
    m=Module()
    assert abs(w-.590089)<.002
    inside(m)
    with edge(m,P,1)[0]:
        wardour_return(m,5.283)
        parasol(m,2.787,-1.731,-.084,2.782,2.34,.0)
    with edge(m,P,5)[0]:
        entry(m,7.197)
        parasol(m,1.762,-1.846,.09,3.289,2.461)
        enclosure(m,1.714,-3.117,.082,3.323)
    with edge(m,A,0)[0]:
        side(m,6.6314)
        parasol(m,4.725,-1.895,.175,3.457,2.484)
        enclosure(m,4.704,-3.203,.138,3.434)
    # Continuous inner skin and column behind the two enamel friezes.
    for j in (6,0):
        tr,len0=edge(m,P,j)
        with tr:
            slab(m,-.017,len0+.019,.0,-.254,12.061,BISQUE,.311)
            m.box((len0*.5,-.277,3.203),(len0+.024,.147,1.078),BRIGHT,.018)
            for z in (2.68,3.741):m.box((len0*.5,-.329,z),(len0+.026,.061,.052),TEAL,.006)
    mansard(m);turret(m)
    return m
def register(w):
    for j in (0,1,2,3,4,5,6):
        assert np.linalg.norm(x.p[79995+j]-(x.p[79995]+x.t[79995]*P[j][0]-x.norm[79995]*P[j][1]))<.004
    title="好年華 Gerrard's Corner | 30 Wardour Street"
    info=corner_house.install(w,'n13550924185',[79995,79996,79997,80000,80001],79995,gerrard,
        'Wardour Street / Gerrard Street',title,3.426,6.157,[(80000,5.927),(79997,.521)],{79997:.169},SOURCE,
        'Street level front and return, white and gilt frieze, covered entrance, menu, restaurant windows, sash arches, cast ironwork, turret and two slate slopes. Representative inside seating. Adjacent 25 included in the same mesh with its own recorded access.',
        ['https://ratings.food.gov.uk/business/1843277','https://www.ubereats.com/gb/store/gerrards-corner-%E5%A5%BD%E5%B9%B4%E5%8D%8E/FGEzbVdyXYe-D3Ji0ef18g','https://www.monmouthdean.com/files/L7TYkvXA_V-6MW9N/25%20Gerrard%20St%20W1D%206JL-3rd_FINAL.pdf'],'wok','ivory with gold lettering',
        props=[(79996,2.792,2.587,2.661),(79996,.422,.566,.739),(80000,1.731,3.34,3.17),(80000,4.527,.796,.847),
               (80000,6.922,.36,.629),(42805,4.704,3.437,3.239)],
        lights=[(80000,4.646,2.369,-1.242,238,5.028),(80000,1.865,2.385,-1.965,361,5.456),
                (79996,2.199,2.37,-1.423,274,4.963),(79996,2.921,2.375,-4.527,343,5.841),
                (80000,5.644,2.481,.451,89,3.389),(42805,3.048,2.712,-1.522,271,5.197),
                (42805,5.418,2.533,-3.918,386,6.017)])
    z=info['base'];i=42805;length=float(x.L[i]);g=int(x.wing[i])
    assert i not in w.direct
    w.direct.add(i);w.cut.reserve(i,0.,length,z,3.426,6.199,title,True)
    w.cut.bays[i][-1]['wrap']=True
    w.partials[i].append((0.,length));w.sections[i].append((0.,length))
    w.height0[i]=3.426
    w.rooms[g].append(n.rectangle(i,.0,length,6.18))
    w.mirror(i,length*.5,z,length,.217)
    x.stop(i,length*.5,length,z,.236,3.62)
    n.record_door(w,i,1.139,'door_node','office','25',.0,'n9178872568')
    info['fronts'].append(dict(i=i,l=length,o=x.p[i].tolist(),t=x.t[i].tolist(),offset=round(float(x.grade(i,length*.5)-z),4),address='25 Gerrard Street',otherEntrance=[1.139]))
    for wall in list(range(79995,80002))+list(range(42802,42806)):
        w.cut.objects[int(x.w[wall,6])].add(wall)
        w.cut.front_cut[wall]=z+11.885
        x.househeight[wall]=z+11.885-x.ground[wall]
    # No generated wall should rise through the slate slope on the party line.
    for i,span in [(79999,float(x.L[79999])),(42802,6.091),(79998,float(x.L[79998]))]:
        w.partials[i].append((.0,span))
