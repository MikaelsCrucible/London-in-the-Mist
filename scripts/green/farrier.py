import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The Thirsty Farrier. Horse-box curve, riveted 8-foot container,
raised lettering, folded awning and removable canvas queue rails."""
from showman import *
from loft import weave
SAGE='71a58c';DARK='254b40';LEAF='52866f';IV='eee8cb';ZEST='e4ce65';TEAL='1e5043'
HW=2.331;HB=1.085
def roofpoint(t):
    s=1 if t>=0 else -1
    a=abs(t)
    return ((HB-.03)*sin(t)*(1.+.086*cos(t)**2),2.13+.721*cos(a)**.763)
def halfend(m,side):
    with basis(m,side*HW,0.,0.,side*pi/2):
        # Pressed aluminium end framed by the bright arch channel.
        panel=[(-HB+.03,.52),(HB-.03,.52)]+[roofpoint(t)for t in np.linspace(pi/2,-pi/2,25)]
        with m.coat(SAGE):pierce(m,panel,-.037,.066,T)
        curve=[roofpoint(t)for t in np.linspace(pi/2,-pi/2,33)]
        with m.coat(IV):pierce(m,curve,-.054,.045,T)
        thread(m,[(x,-.057,z)for x,z in panel],.031,Q,7,True)
        vertical(m,0.,-.068,1.361,1.334,.049,1.604,LEAF,.025)
        for i in range(14):vertical(m,(i-6.5)*.09,-.093,1.344,.062,.014,1.509,SAGE)
        for sg in [-1,1]:
            m.box((sg*.626,-.108,1.341),(.038,.036,1.566),Q,.009)
            for z in [.629,1.992]:hinge(m,sg*.62,-.128,z)
        m.box((.0,-.136,1.059),(1.283,.039,.079),A,.008)
        m.box((-.525,-.151,1.304),(.021,.052,.262),D,.009)
        m.box((0.,-.137,1.677),(.928,.029,.397),D,.018)
        for x in np.linspace(-.399,.399,12):
            m.box((x,-.159,1.672),(.011,.023,.369),Q,.004)
        # Cylindrical vents behind an original bespoke horseshoe.
        shoe(m,.0,-.061,2.459,.52,DARK)
        for x in [-.87,.86]:
            for j in range(7):bolt(m,x,-.039,.708+.207*j,.011)
            m.tube((x,-.033,.634),(x,-.062,.634),.04,'Burgundy',10)
def shoe(m,x,y,z,size,chip):
    with basis(m,x,y,z,scale=(size,size,size)):
        pts=[(-.31*sin(u),0.,-.336*cos(u))for u in np.linspace(-2.203,2.203,24)]
        with m.coat(chip):thread(m,pts,.065,T,8)
        for sg in [-1,1]:
            with m.coat(chip):
                m.box((sg*.248,-.015,.216),(.144,.093,.073),T,.014)
            for j in range(3):
                t=.476*j+.28
                with m.coat(IV):
                    disk(m,sg*.31*sin(t),-.062,-.336*cos(t),.019,.019,T,9)
def body(m):
    for i in [-1,1]:halfend(m,i)
    arc=[roofpoint(t)for t in np.linspace(-pi/2,pi/2,35)]
    # Lining boards below an off-white coach roof. The seams are explicitly
    # welded at the front lip and at the two reinforcement hoops.
    with m.coat(IV):
        mesh=[[(x,y,z)for y,z in arc]for x in [-HW,-1.937,-.761,0.,.871,1.995,HW]]
        weave(m,mesh,T,False,True)
        weave(m,[[(x,y,z-.039)for x,y,z in row]for row in mesh],T,False)
    for x in [-HW,-1.836,-.66,.66,1.836,HW]:
        thread(m,[(x,y,z)for y,z in arc],.013,Q if abs(x)>2. else L,7)
    for x in [-1.091,1.366]:
        m.box((x,.166,2.842),(.427,.391,.057),Q,.016)
        m.band(x,.166,2.919,.143,.163,L,14)
        m.band(x,.166,3.016,.178,.058,A,18,.157)
    for s in [-1,1]:
        with basis(m,.0,.0,.0,pi if s>0 else 0.):
            vertical(m,0.,-HB+.059,.938,4.659,.117,.502,SAGE,.009)
            for j in range(64):
                x=(j-31.5)*.0719
                vertical(m,x,-HB-.002,.936,.047,.023,.467,SAGE,.009)
            for z in [.697,1.136,2.145]:
                m.box((.0,-HB-.018,z),(4.677,.062,.046),Q,.007)
                for x in np.linspace(-2.241,2.241,22):bolt(m,x,-HB-.047,z)
            for sg in [-1,1]:
                x=sg*(HW-.327)
                vertical(m,x,-HB+.024,1.646,.653,.055,1.006,SAGE)
                for i in range(7):
                    vertical(m,x+(i-3)*.077,-HB-.006,1.646,.062,.017,.963,LEAF,.007)
                m.box((sg*(HW-.612),-HB-.017,1.636),(.051,.068,1.039),Q,.007)
            if s>0:
                vertical(m,.0,-HB+.019,1.666,3.522,.071,.992,SAGE)
                for x in np.linspace(-1.623,1.623,32):
                    vertical(m,x,-HB-.013,1.647,.069,.031,.969,SAGE,.007)
                for x in [-.97,.97]:
                    m.box((x,-HB-.079,1.733),(.811,.101,.461),L,.028)
                    m.box((x,-HB-.134,1.733),(.776,.018,.408),D,.008)
                    for t in range(7):m.box((x,-HB-.164,1.568+t*.054),(.722,.074,.019),A,.006)
                shoe(m,.0,-HB-.089,1.686,.741,IV)
                for x in [-1.688,1.688]:
                    m.box((x,-HB-.089,1.497),(.054,.023,1.475),Q,.009)
                    m.box((x,-HB-.113,1.669),(.094,.019,.187),D,.009)
            else:front(m)
def front(m):
    awning(m,-1.778,1.778,-HB-.039,-HB-.897,2.246,SAGE,DARK)
    wetbar(m,1.846,-HB-.068,1.267)
    m.box((.0,-HB-.152,1.274),(3.762,.614,.056),OAK,.016)
    for x in [-.959,1.174]:m.box((x,-HB-.334,1.303),(.756,.187,.02),D,.008)
    for i in range(7):
        u=(i-3)*.506
        m.box((u,-HB-.179,2.157),(.029,.021,.166),Q,.006)
        m.band(u,-HB-.184,2.061,.034,.036,D,9)
        orb(m,u,-HB-.179,2.012,.037,.038,.049,OPAL,8,5)
    for sg in [-1,1]:
        x=sg*2.031
        vertical(m,x,-HB-.055,1.636,.482,.067,.912,NIGHT,.016)
        sign(m,'COCKTAILS',x,-HB-.091,1.962,.416,.043,IV,0)
        for j,txt in enumerate((['PIMMS','APEROL','MOJITO','COLADA'] if sg<0 else ['SPRITZ','G & T','FIZZ','SOFTS'])):
            sign(m,txt,x,-HB-.093,1.836-.146*j,.319,.041,ZEST if j==0 else IV,0)
            vertical(m,x,-HB-.094,1.792-.146*j,.299,.011,.007,SAGE,.0)
    for x in [-1.377,1.377]:
        m.box((x,-.341,2.866),(.041,.048,.541),Q,.006)
        m.tube((x,.061,2.811),(x,-.336,3.188),.016,S,7)
    for j in [0,1]:
        with basis(m,.0,-.371,3.138,pi*j):
            vertical(m,0.,-.024,0.,3.872,.047,.524,DARK,.014)
            vertical(m,0.,-.051,0.,3.766,.023,.451,SAGE,.009)
            sign(m,'C O C K T A I L S',0.,-.068,.012,3.254,.287,IV,0)
    # Narrow secondary front sign. No monitor or plastic vinyl mock-up.
    board(m,.0,-HB-.029,.923,2.063,.308,DARK,'THE THIRSTY FARRIER',IV)
def bottle(m,x,y,z,seed,w=.042):
    c=['21392e','284438','d9c999','487d77','954220','df6331','c8a851','446c62'][seed%8]
    h=.344 if seed%2 else .273
    with m.coat(c):
        lathe(m,x,y,[(.007,z),(w,z+.012),(w,z+h*.572),(w*.861,z+h*.633),(w*.428,z+h*.721),(w*.4,z+h*.971)],T,11,smooth=True)
        m.band(x,y,z+h*.977,w*.46,.019,T,11)
    m.band(x,y,z+.121,w+.002,.106,L if seed%3 else 'Cayenne',11)
    m.band(x,y,z+h,w*.486,.021,Q,11)
    m.band(x,y,z+.111,w+.003,.018,'Gunmetal',11)
def setbar(m):
    m.box((.0,.826,1.671),(3.369,.121,1.099),'Teak',.014)
    for i in range(21):
        m.box(((i-10)*.156,.761,1.681),(.111,.074,1.008),OAK,.004,shade=.101+.092*sin(1.761*i))
    r=Random(7187)
    for i,z in enumerate([1.212,1.676]):
        for x in [-1.361,-.766,.0,.726,1.371]:
            for j in range(-2,3):
                if r.random()<.163:continue
                bottle(m,x+j*.104,.591+r.uniform(-.034,.044),z+.019,j+74+int(113*x+9*z))
        m.box((0.,.588,z),(3.447,.316,.039),Q,.009)
        m.tube((-1.734,.434,z+.086),(1.733,.434,z+.086),.012,Q,7)
        for x in [-1.671,-.336,.336,1.671]:m.band(x,.444,z+.051,.01,.092,Q,7)
        bandlight(m,.0,.577,z+.423,3.379)
    m.box((.0,-.839,.846),(3.299,.42,.731),OAK,.012)
    for j in [-1,1]:
        x=j*1.311
        for k in range(2):
            m.band(x+j*k*.117,-HB-.192,1.389,.046,.169,Q,12,.057)
            m.band(x+j*k*.117,-HB-.192,1.481,.058,.027,Q,13,.046)
        for k in range(4):
            m.band(j*.668-j*.12*k,-HB+.086,1.371,.042,.138,LOW,12,.056)
            with m.coat('ddae4e'):
                m.band(j*.668-j*.12*k,-HB+.086,1.354,.031,.106,T,12,.046)
        for i in range(3):
            fruit=(x+.134*i,-HB-.239,1.361)
            with m.coat(['8ca13d','d7b929','ea983e'][i]):orb(m,*fruit,.042,.041,.046,T,9,6)
    till(m,-.912,-HB-.001,1.304,.194)
    # Motor and junction box on the inside of the hatch.
    m.box((.929,-HB+.116,1.458),(.239,.161,.327),D,.012)
    m.box((.929,-HB+.021,1.541),(.223,.043,.089),S,.006)
    for x in [.856,.916,.977]:bolt(m,x,-HB-.006,1.541,.01)
def canvas(m,c):
    # A short pair of canvas wings on cast feet. The long gap between the
    # panels opens straight on the till.
    for s in [-1,1]:
        with basis(m,1.691*s,-2.839,.007,s*.167),basis(c,1.691*s,-2.839,.007,s*.167):
            for x in [-.81,.81]:
                m.band(x,0.,.024,.161,.048,D,15,.138)
                m.band(x,0.,.541,.033,1.012,D,11)
                m.band(x,0.,.924,.037,.069,Q,11)
                orb(m,x,.0,1.057,.054,.054,.048,D,9,5)
            for z in [.208,.946]:m.tube((-.806,0.,z),(.806,0.,z),.017,Q,7)
            m.box((.0,-.001,.578),(1.526,.023,.724),'Linen',.005)
            for b in [0,1]:
                with basis(m,.0,.0,.0,pi*b):
                    sign(m,'THE THIRSTY',-.171,-.014,.683,.976,.1,DARK,0)
                    sign(m,'FARRIER',-.171,-.014,.491,.842,.16,DARK,0)
                    shoe(m,.501,-.042,.581,.474,DARK)
            c.box((.0,.0,.535),(1.667,.084,1.049),D)
def build(w):
    w.p.credit+=SITES
    w.p.notes.append('Vintage green horsebox, The Thirsty Farrier summer pop-up. Hand-formed aluminium ribs and mint panels, original drinks illustrations, canvas wings and applied lettering.')
    m=Surface();c=Module()
    underbody(m,c,HW,HB,.308,False)
    body(m);setbar(m);canvas(m,c)
    w.add(COCKTAILS,m,c)
    for x in [-.671,.72]:warm(w.p,COCKTAILS,x,-.902,2.286,(x,.391,1.399),118,74,(1.,.844,.696))
    for j,(eye,aim,f)in enumerate([((-3.607,-6.277,1.647),(-.231,-.641,1.674),69),((.0,-2.777,1.668),(-.149,.313,1.711),78),((3.561,-3.401,1.731),(1.019,-.888,1.691),78),((.328,-4.903,1.071),(.289,-1.03,1.476),73),((3.459,1.929,1.707),(1.001,.673,1.418),73)]):
        for sky in ([1,5] if j==0 else [1]):w.cameras.append(COCKTAILS.view(8010+j,eye,aim,f,sky))
