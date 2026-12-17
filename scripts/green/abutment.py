import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Station-side red brick and Portland dressings. The pedestrian deck
and the six track clearances belong to the inherited project. A new pair of
abutment ends is set out on the stepped outline of the surveyed river wall."""
from ornament import *
from bazalgette import J,SOURCES,P,C,G,H,R,slat,ledges
from kit import warm,words
from ironbridge import button
from math import exp
FACING=J.child('Hungerford • upstream arch and blind pediment',41.876,7.247,.0)
RETURN=J.child('Hungerford • Thames stair wall',38.784,23.919,.0,-pi*.5)
IRON='Tarred iron'
D='Dull lead'
T='Dressed'
M='Stock'
W='Brick red'
# Individually modelled joints in the upper brickwork facing the bridge.
# Headers in alternating stretches interrupt the long vertical joints.
CLAY=['764136','915843','804331','9e5433','995139','8c4429','854234','98543f','a05841','834e39','784237']
QUES=['Stone','Portland','Limestone grey','Scott granite']
def bond(m,left,right,z0,z1,y,seed=412,roundhead=None):
    g=Random(seed)
    L=.226
    for k,a in enumerate(np.arange(z0,z1,.077)):
        z=a+.038
        if z>z1+.005:continue
        half=roundhead and sqrt(max(.0,roundhead**2-(z-z0+.016)**2))
        low=left if half==None else max(left,-half);hi=right if half==None else min(right,half)
        u=low-.117*(k%2)
        while u<hi-.011:
            length=.114 if g.random()<.092 else L
            l=max(u,low)+.004;r=min(u+length,hi)-.004;u+=length
            if r-l<.019:continue
            d=g.uniform(.0034,.0077)
            p2=y-d
            xz=[(l,a+.005),(r,a+.005),(r,a+.072),(l,a+.072)]
            uv=[(l+.003,a+.008),(r-.003,a+.008),(r-.003,a+.069),(l+.003,a+.069)]
            with m.coat(g.choice(CLAY)):
                weave(m,[[(x,y+.001,z) for x,z in xz],[(x,p2,z) for x,z in uv]],T,smooth=False)
                m.poly([(x,p2,z) for x,z in uv],np.array([[0,1,2],[0,2,3]],'i'),T)
def voussoirs(m,x,y,z,r,s,n,material=None,d=.136):
    for j in range(n):
        l=j*pi/n+.0027;t=(j+1)*pi/n-.0027
        k=material or (H if j%4==2 else P)
        sk=s+(.038 if j==n//2 else .0)
        pierce(m,[(x+a*cos(b),z+a*sin(b))for a,b in [(r,l),(sk,l),(sk,t),(r,t)]],y-.018*(j==n//2),d,k)
def molding(m,x,y,z,width,height,col):
    for side in [-1,1]:
        slat(m,x+side*width*.5,y,z,.076,.166,height,col,.005)
        slat(m,x,y,z+side*height*.5,width+.076,.166,.074,col,.005)
        slat(m,x+side*(width*.5-.051),y+.017,z,.026,.131,height-.092,H,.003)
        slat(m,x,y+.017,z+side*(height*.5-.048),width-.077,.131,.028,H,.003)
def quoins(m,x,y,z,count,rise,dir,wide=.363,seed=23):
    g=Random(seed)
    for k in range(count):
        w=wide if k%2 else wide*.677
        d=.006*g.random();base=z+(k+.5)*rise
        slat(m,x-dir*w*.5,y-d,base,w,.334,rise-.007,g.choice(QUES[:3]),.007)
        if g.random()<.36:
            # Slightly rebated weathered bed edge; intentional return around corner.
            slat(m,x-dir*w*.5,y-.007-d,base-rise*.5+.024,w-.008,.051,.031,H,.003)
def tympanum(m):
    # The two small volutes at the springing are visible in the June 2026
    # pedestrian view. Keep the central inset as a blank brick field.
    z=15.688;r=1.49
    path=[(r*cos(k*pi/50),z+r*sin(k*pi/50))for k in range(51)]
    pierce(m,path,.259,1.073,R)
    bond(m,-1.471,1.471,z,z+1.466,.257,242,1.468)
    slat(m,.0,.124,z+.115,1.923,.235,.093,H,.009)
    voussoirs(m,0.,.157,z+.121,.821,.936,17,H,.163)
    voussoirs(m,0.,.049,z,1.257,1.489,23,H,.376)
    voussoirs(m,0.,.024,z,1.427,1.483,23,R,.154)
    for s in [-1.,1.]:
        a=np.linspace(.0,pi*1.933,30)
        pts=[(s*(1.489+.172+.196*cos(pi+t)*exp(-.31*t)),.071,z+.177*sin(t)*exp(-.18*t))for t in a]
        with basis(m,.0,.0,.092):
            thread(m,pts,np.linspace(.109,.026,len(pts)),H,12)
            disk(m,pts[-1][0],-.013,z,.041,.039,G,13)
    ledges(m,.0,1.281,15.366,[(4.17,-.072,.213,H),(3.929,.028,.182,P),(3.416,.097,.073,R)])
def crown(m):
    # Cornice profiles have a 30–80 mm setback and different drip edges.
    slat(m,.0,.111,13.161,3.865,1.581,4.598,H,.005)
    bond(m,-1.831,1.831,11.032,15.207,.108,287)
    for s in (-1,1):quoins(m,s*1.967,-.014,11.261,14,.244,s,.479)
    molding(m,.0,.015,13.706,2.191,.883,P)
    slat(m,.0,.054,13.71,2.054,.151,.749,H)
    bond(m,-1.026,1.026,13.334,14.083,.052,975)
    ledges(m,.0,1.736,14.657,[(3.954,.016,.057,G),(3.968,-.019,.067,P),(4.052,-.071,.059,H)])
    slat(m,.0,.071,14.914,3.798,.722,.19,M)
    # Projecting cornice; individual returns avoid a single grey stripe on
    # the oblique view from the lift.
    ledges(m,.0,1.723,14.996,[(3.927,-.062,.072,G),(4.006,-.117,.13,H),(4.129,-.166,.069,P),(4.197,-.191,.031,G),
                                  (4.283,-.228,.091,H),(4.379,-.253,.041,P)])
    for z in (11.926,14.597):
        for x in np.linspace(-1.48,1.48,5):
            disk(m,x,.091,z,.027,.027,D,8)
    tympanum(m)
def arch(m):
    # A former opening in the river face. The brick relief is behind the
    # grille and the wall collision remains solid throughout.
    slat(m,.0,-.064,7.627,4.194,2.414,6.316,W)
    for s in [-1,1]:quoins(m,s*2.153,-.278,5.294,11,.379,s,.563,183)
    ledges(m,.0,2.021,4.742,[(4.387,-.269,.429,G),(4.418,-.357,.093,H),(4.286,-.283,.108,H)])
    slat(m,.0,-.13,6.729,1.728,.152,2.366,'Inky',.007)
    path=[(.86*cos(k*pi/44),7.862+.86*sin(k*pi/44))for k in range(45)]
    pierce(m,path,-.13,.159,'Inky')
    for side in [-1,1]:
        slat(m,side*1.392,-.088,7.528,1.072,.209,4.079,W,.007)
        for j in range(7):
            slat(m,side*.991,-.243,5.607+.33*j,.258,.321,.322,P if j%3 else R,.008)
    for j in range(11):
        x=(j-5)*.151
        h=7.793+sqrt(.851**2-x*x)
        m.box((x,-.209,(5.522+h)/2),(.024,.025,h-5.522),IRON,.003)
    for z in [5.681,6.713,7.756]:m.box((0.,-.223,z),(1.894,.057,.049),'Steel band',.003)
    voussoirs(m,.0,-.273,7.855,.863,1.163,15,None,.31)
    for s in [-1,1]:slat(m,s*.985,-.346,7.859,.393,.342,.129,P,.011)
    slat(m,.0,-.322,5.428,2.492,.479,.132,P,.011)
    ledges(m,0.,2.311,9.343,[(4.327,-.206,.113,H),(4.382,-.251,.078,P),(4.53,-.288,.073,H),
        (4.568,-.327,.167,G),(4.437,-.293,.42,P),(4.625,-.426,.082,H),(4.709,-.489,.173,P),
        (4.789,-.551,.051,H),(4.351,-.312,.153,R),(4.18,-.282,.115,P)])
    for i in range(12):
        x=(i-5.5)*.367
        slat(m,x,-.487,9.906,.154,.532,.464,H if i%3==1 else P,.011)
        slat(m,x,-.505,10.117,.19,.551,.082,G,.006)

def pedestal(w,h,promenade):
    m=Surface();n=Module()
    crown(m)
    ledges(m,.0,1.621,10.715,[(4.074,-.016,.144,H),(4.014,-.068,.146,P)])
    if promenade:
        arch(m)
        n.box((.0,.816,7.337),(4.221,2.122,4.393),G)
    else:
        # No guess at ornament over the lower doorway hidden by the
        # downstream kiosk. The tall brick panel caps the matching girder.
        slat(m,.0,.0,7.647,4.028,1.923,4.971,W)
        for s in [-1,1]:quoins(m,s*2.073,-.119,5.287,14,.361,s,.481)
        ledges(m,.0,1.84,9.869,[(4.213,-.088,.284,R),(4.398,-.166,.167,H),(4.182,-.049,.441,P)])
        n.box((.0,.896,7.341),(4.054,1.883,4.858),G)
    w.add(h,m,n)
def duct(m,x,y,z,span,col):
    m.tube((x,y,z),(x+span,y,z),.029,col,10)
    for p in np.arange(x+.48,x+span,1.212):
        m.box((p,y+.041,z),(.057,.103,.196),D,.004)
        for q in [-.078,.078]:button(m,p,y-.013,z+q,-1,.013,IRON)
def jamb(m,x):
    # The gated corner recess is for maintenance. It has no invented shop sign.
    slat(m,x,.059,6.611,2.421,.153,2.847,IRON,.004)
    for s in (-1,1):
        slat(m,x+s*1.133,-.099,6.602,.13,.251,2.923,D,.004)
        slat(m,x+s*.046,-.13,6.577,.069,.147,2.821,'Rail',.007)
        for i in range(8):
            u=x+s*(.127+i*.122)
            slat(m,u,-.039,6.643,.029,.033,2.577,'Tarred iron',.003)
        for z in [5.437,6.692,7.876]:slat(m,x+s*.588,-.064,z,1.044,.064,.059,'Rail',.003)
        m.tube((x+s*.112,-.089,5.531),(x+s*1.05,-.089,7.831),.016,'Steel band',6)
    slat(m,x,-.103,8.087,2.522,.268,.154,'Tarred iron',.006)
    slat(m,x,-.167,6.268,.351,.071,.151,D,.006)
    slat(m,x,-.214,6.265,.074,.061,.193,'Steel band',.004)
    m.box((x-.414,-.081,6.967),(.326,.047,.229),'Ivory',.006)
    words(m,'KEEP CLEAR',x-.414,-.115,6.987,.248,.042,'Black label',1)
    words(m,'ACCESS',x-.414,-.115,6.917,.145,.027,'Black label',1)
def quaywall(w):
    h=RETURN;m=Surface();n=Module()
    # Continue the wall to the last wholly surveyed quoin. Deep brick joints
    # and staggered courses at the south end nearest the white bridge stays.
    slat(m,0.,.136,7.257,32.264,6.472,4.997,W)
    n.box((.0,3.255,7.219),(32.353,6.756,5.199),R)
    for s in [-1.,1.]:
        quoins(m,s*16.147,-.084,5.486,12,.354,s,.739)
        for x in (s*15.253,s*14.623):
            slat(m,x,.026,9.127,1.441,.474,.473,H,.004)
            slat(m,x,-.096,9.289,1.516,.479,.083,R,.004)
    # Masonry continues around the angle toward the arch.
    with basis(m,16.116,1.184,0.,pi/2):
        slat(m,0.,.021,7.377,2.42,.978,4.398,W)
        quoins(m,-1.185,-.042,5.395,12,.347,-1,.562)
        slat(m,.0,-.074,5.28,2.921,.881,.31,R)
    for a,b in [(-15.612,-11.182),(-11.173,-4.336),(-4.321,3.535),(3.567,10.144),(12.842,15.509)]:
        x=(a+b)/2
        m.box((x,.168,7.355),(b-a,.191,4.314),W,.004,shade=.093)
        slat(m,x,.029,5.34,b-a,.352,.456,G,.007)
        slat(m,x,-.033,5.596,b-a,.37,.074,R,.008)
        if b>14:bond(m,a+.018,b-.018,5.633,8.783,.071,89392)
        if a<0.:
            v=np.arange(a+.284,b-.328,1.328)
            for u in v:
                z=6.18
                slat(m,u,.011,z,.39,.17,.224,G,.006)
                for j in range(6):slat(m,u+.051*(j-2.5),.0,z,.024,.065,.137,IRON,.003)
    duct(m,-15.474,-.063,8.553,30.71,'Rail')
    duct(m,-15.461,-.063,8.642,30.69,'Steel band')
    jamb(m,11.5)
    for i,x in enumerate([15.248,4.88,-4.387,-14.791]):
        m.tube((x,-.014,5.198),(x,-.014,9.487),.084,'Rail',14)
        for z in [5.559,6.762,8.176,9.141]:
            m.band(x,-.014,z,.113,.079,'Steel band',12)
            slat(m,x,-.036,z,.301,.183,.082,IRON,.005)
        if i==0:
            slat(m,x-.55,-.269,5.817,.754,.469,1.301,'Dull lead',.011)
            slat(m,x-.55,-.301,5.837,.651,.042,1.076,'Steel band',.006)
            for j in range(5):slat(m,x-.527,-.323,6.049+j*.036,.461,.039,.014,IRON,.002)
    for i,x in enumerate([14.32,8.4,.0,-7.72,-14.086]):
        with basis(m,x,-.146,8.865):
            slat(m,.0,-.209,.0,.244,.388,.123,'Rail',.011)
            slat(m,.0,-.217,-.083,.216,.344,.066,'Canopy light',.009)
        warm(w.p,h,x,-.478,8.713,(x+.082,.063,5.92),672,71,(1.,.833,.687))
    # Close the landward gaps below the edge of the lattice girder. Terminate
    # the short returns into the two original towers, leaving the rails clear.
    for sign in (-1,1):
        with basis(m,sign*16.488,1.148,0.,sign*pi/2):
            slat(m,.0,.012,7.169,2.406,1.31,4.397,W,.004)
            quoins(m,-sign*1.191,-.103,5.373,12,.342,-sign,.483)
            slat(m,.0,-.139,5.283,2.449,.479,.316,R,.007)
            slat(m,.0,-.082,9.222,2.386,.713,.267,H,.006)
            if sign<0:
                bond(m,-1.011,.933,5.537,9.046,-.007,1121)
        n.box((sign*15.851,1.235,7.316),(1.267,2.624,4.57),G)
    # Fix the formerly exposed backing slab and the light leak at the angle.
    slat(m,.0,-.097,9.347,32.778,6.689,.262,H,.013)
    slat(m,.0,-.115,9.619,32.819,6.686,.321,IRON,.007)
    for p1 in np.arange(-15.765,15.78,.69):
        slat(m,p1,-.127,9.614,.065,.113,.334,D,.003)
        for head in [9.495,9.704]:button(m,p1,-.131,head,-1,.013,'Steel band')
    # Drip over the threshold. The pattern of lintels below the bridge comes
    # from the built station, the maintenance fittings are an approximation.
    slat(m,11.5,-.176,8.245,2.738,.398,.146,H,.005)
    for k in range(11):
        slat(m,10.334+.233*k,-.113,8.374,.227,.335,.107,P if k%3 else R,.004)
    slat(m,11.5,-.168,8.451,2.687,.392,.062,R,.007)
    for x in (12.569,10.431):
        for z in [5.775,7.307]:
            slat(m,x,-.125,z,.263,.108,.056,'Rail',.005)
            for k in (-1,0,1):button(m,x+k*.065,-.13,z,-1,.011,D)
    for x in [-12.534,-8.331,-2.905,2.112,7.35,14.033]:
        z=5.68 if x<0 else 8.671
        for i in range(2):
            slat(m,x+i*.37,.036,z,.34,.074,.223,'Brick',.004)
    w.add(h,m,n)
def build(w):
    w.p.credit+=SOURCES[-5:]
    pedestal(w,FACING,True)
    pedestal(w,J.child('Hungerford • downstream brick stop',41.823,41.163,.0,pi),False)
    quaywall(w)
    w.p.notes+=['Reinstated the missing London-side bridge abutment on the wall step. Upstream brick relief, blocked arch, quoin stones, dark coping and scroll ends follow Google Street View June 2026. Underpass hardware, downstream end and return dimensions partly inferred.']
    for i,(p,t,a)in enumerate([
           ((40.012,1.77,13.462),(41.959,7.511,13.538),82),((44.658,.607,13.599),(41.876,7.33,13.768),74),
           ((35.463,1.118,13.533),(41.947,7.52,13.371),73),((41.837,.181,13.582),(41.919,7.51,15.123),64),
           ((39.872,1.817,13.477),(41.883,7.179,8.45),82),((35.967,2.581,6.752),(40.651,8.346,7.889),78),
           ((36.943,2.968,6.693),(38.743,15.653,7.511),81),((32.741,-2.774,6.68),(38.712,9.184,7.491),83),
           ((35.561,11.871,6.694),(39.016,12.39,6.716),79),((34.706,36.929,6.766),(38.156,12.669,7.164),78),
           ((24.625,8.694,6.697),(38.946,10.661,7.996),81),((63.234,-4.989,3.741),(38.761,10.491,9.266),77),
           ((14.504,.665,7.343),(40.421,7.474,7.961),81),((20.662,-8.66,7.381),(41.208,-14.412,6.867),77),
           ((36.624,42.738,6.728),(39.69,36.111,7.222),81),
           ((34.452,12.622,6.717),(38.646,12.414,6.782),66),((31.624,8.3,6.672),(37.66,18.04,7.181),79),
           ((33.343,42.875,6.722),(41.113,39.568,7.491),77),((33.537,13.63,6.714),(39.214,6.711,7.88),76)]):
        for sky in ([1,3] if i in (0,5,8,13,15,16) else [1]):w.cameras.append(J.view(8440+i,p,t,a,sky))
