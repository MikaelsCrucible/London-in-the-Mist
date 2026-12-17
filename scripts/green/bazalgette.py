import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Stone, ironwork and incised relief on the upstream side of Hungerford.
The Historic England grid reference selects this length of wall, instead of
placing two duplicate survey markers on the cycle lane and near a jetty."""
from relief import *
from kit import words
from ironbridge import J
SOURCES=["https://historicengland.org.uk/listing/the-list/list-entry/1357347","https://commons.wikimedia.org/wiki/File:Sir_Joseph_Bazalgette_Memorial.jpg","https://londonpavementgeology.co.uk/wp-content/uploads/2014/10/Embankment.pdf#page=19","https://www.google.com/maps/@51.5064939,-0.1223823,16a,90y,142.07h,86.07t/data=!3m7!1e1!3m5!1sF_4glNJ_dwTN2TuVtmkVNA!2e0","https://www.google.com/maps/@51.5065936,-0.1224021,6a,75y,140.85h,91.7t/data=!3m7!1e1!3m5!1sxeRq_IkWhT4wWzvMLkut0g!2e0","https://www.google.com/maps/@51.5065936,-0.1224021,6a,75y,93.81h,86.35t/data=!3m7!1e1!3m5!1sxeRq_IkWhT4wWzvMLkut0g!2e0","https://www.google.com/maps/@51.5065008,-0.1220657,13a,90y,36h,90t/data=!3m7!1e1!3m5!1sMNkfHhilCGDPXaxvhVomfg!2e0","https://www.google.com/maps/@51.5065008,-0.1220657,13a,90y,40.72h,34.46t/data=!3m7!1e1!3m5!1sMNkfHhilCGDPXaxvhVomfg!2e0","https://www.google.com/maps/@51.5065008,-0.1220657,13a,90y,274.87h,79.74t/data=!3m7!1e1!3m5!1sMNkfHhilCGDPXaxvhVomfg!2e0","https://www.google.com/maps/@51.5062792,-0.1223288,3a,90y,352h,90t/data=!3m7!1e1!3m5!1sCIHM0ogKEICAgICE4sHXmwE!2e10"]
WALL=J.child('Victoria Embankment • Sir Joseph Bazalgette',41.208,-14.412,5.124,-pi/2-.0594)
P='Portland'
C='Sill chalk'
G='Granite'
A='Aberdeen granite'
H='Limestone grey'
R='Stone'
def slat(m,x,y,z,w,d,h,col=P,b=.004):
    m.box((x,y+d/2,z),(w,d,h),col,b)
def ledges(m,x,top,z,items):
    for w,y,h,k in items:
        slat(m,x,y,z+.5*h,w,top-y,h,k,min(.006,h*.185))
        z+=h
def stem(m,s,x,z,y,scale=1.,mat=P):
    # Slim split blades. Rolled edges and a centre fold catch the light.
    for sign in (-1.,1.):
        shape=[]
        for i in range(9):
            t=i/8
            a=.045*t+.084*t**1.5;u=.142*t-.046*t**3
            r=.024*(.04+sin(t*pi))**.79
            shape.append([(x+scale*sign*(a+b*r),y+scale*(abs(b)*.014-.029*t*t),z+scale*(u-b*r*.81))for b in [-1.,-.12,.0,1.]])
        weave(m,shape,mat,closed=False,flip=sign<0)
    with basis(m,x,y+.019,z-.034):
        swept(m,[(.0,.0,.004*scale),(.01*scale,.064*scale,.017*scale),(.0,.142*scale,.006*scale)],mat,8,10)
def ribbon(m,pts,mat=P,rad=.011):
    xz=np.array(pts)
    t=np.linspace(0.,1.,len(pts))
    p=Pchip(t,xz)(np.linspace(0.,1.,4*len(pts)))
    thread(m,p,rad,mat,7)
def plinth(m):
    # Ashlar riser under the carved base and the striated granite wall.
    G0=-.027
    ledges(m,0.,.061,G0,[(1.954,-.248,.146,G),(1.903,-.235,.247,H),(1.936,-.277,.051,P),(1.829,-.222,.033,P)])
    slat(m,.0,-.154,.729,1.78,.186,.556,P,.007)
    for s in (-1,1):
        x=s*.688
        slat(m,x,-.219,.724,.359,.286,.551,P,.009)
        slat(m,x,-.225,.726,.272,.026,.466,H,.003)
        slat(m,x,-.239,.724,.241,.021,.451,P,.004)
        for j in range(3):
            stem(m,s,x,.53+.133*j,-.265,.713,C)
            orb(m,x,-.252,.51+.132*j,.033,.018,.033,P,11,7)
        for i in range(2):
            pts=[(s*(.022+.093*j),-.19-.024*cos(j),.93-.097*i-.082*sin(j*.63))for j in range(6)]
            ribbon(m,pts,P,.013)
            for k in range(5):
                with basis(m,s*(.056+.092*k),-.214,.906-.1*i-.086*sin(k*.631),s*.216,axis='y'):
                    stem(m,s,.0,-.074,.0,.482,C)
        # Volute rising from the foot of the middle floral panel.
        path=[]
        for t in np.linspace(.0,pi*3.2,33):
            r=.005+.0104*t
            path.append((s*(.367-r*cos(t)),-.203,.613+r*sin(t)))
        path+=[(s*.351,-.211,.491),(s*.201,-.202,.531),(s*.124,-.191,.671)]
        thread(m,path,.019,P,7)
    for k in range(8):
        a=k*pi*.25
        with basis(m,0.,-.208,.647,-a,axis='y'):
            orb(m,.0,.0,.059,.027,.017,.065,P,10,7)
    orb(m,0.,-.233,.647,.046,.019,.047,C,14,7)
    ledges(m,0.,.036,.983,[(1.812,-.226,.026,P),(1.849,-.237,.038,H),(1.877,-.272,.032,P),(1.958,-.291,.042,C)])
def pilaster(m,s):
    x=.695*s
    slat(m,x,-.163,1.726,.309,.229,1.18,P,.005)
    slat(m,x,-.194,1.737,.242,.207,.941,P,.005)
    slat(m,x,-.198,1.733,.168,.011,.814,H,.003)
    slat(m,x,-.213,1.734,.153,.019,.791,P,.003)
    ledges(m,x,.022,1.138,[(.349,-.233,.043,P),(.311,-.224,.024,H),(.267,-.227,.043,C),(.238,-.201,.012,P)])
    ledges(m,x,.037,2.143,[(.249,-.218,.024,P),(.251,-.212,.014,H),(.288,-.207,.16,P),(.341,-.238,.033,C)])
    for i in range(4):
        with basis(m,x+.063*(i-1.5),-.218,2.178):
            swept(m,[(0.,.0,.003),(.0,.068,.021),(.007,.117,.031),(-.003,.144,.012)],C,9,13)
            for sign in (-1,1):
                pts=[(sign*(.011+.0044*t*cos(t)),-.022,.021+.005*t*sin(t)) for t in np.linspace(.1,2.11*pi,16)]
                thread(m,pts,.004,P,6)
    for i in range(5):
        z=1.347+i*.142
        stem(m,s,x,z,-.237,.519 if i!=4 else .466,C)
        ribbon(m,[(x+s*.058,-.239,z+.097),(x+s*.019,-.236,z+.126),
               (x-s*.041,-.241,z+.091),(x,-.236,z+.039),(x+s*.049,-.229,z+.018)],C,.006)
    for k in (-1,1):
        ribbon(m,[(x+k*.047,-.227,1.36),(x-k*.031,-.236,1.527),(x+k*.037,-.238,1.65),
            (x-.033*k,-.229,1.82),(x+k*.042,-.238,1.974),(x,-.231,2.07)],P,.005)
def medallion(m):
    # Recess is hollow. The rounded jamb and successive inside slopes leave
    # enough room for the modelled bust. The back is a shadowed stone dish.
    z=1.86
    a=np.arange(80)*tau/80;c=np.cos(a);s=np.sin(a)
    def wheel(radius,y):
        return np.c_[radius*c,np.full(len(a),y),z+radius*s]
    b=np.minimum(.621/np.maximum(.0001,abs(c)),.502/np.maximum(.0001,abs(s)))
    weave(m,[wheel(b,-.124),wheel(.402,-.124)],P,smooth=False)
    for k,row in [(C,[(.402,-.124),(.389,-.168),(.368,-.176)]),
        (P,[(.368,-.176),(.359,-.155),(.349,-.178),(.336,-.176)]),
        (H,[(.336,-.176),(.326,-.139),(.313,-.128),(.311,-.082)]),
        (R,[(.311,-.082),(.294,-.03),(.261,.023),(.178,.04),(.003,.04)])]:
        weave(m,[wheel(*r)for r in row],k)
        if k==C:loop(m,.0,-.167,z,.384,.384,.011,P,69,8)
    with basis(m,.0,-.128,z+.018):sitter(m)
    slat(m,.0,-.192,z-.268,.231,.231,.043,H,.006)
    slat(m,.0,-.194,z-.245,.278,.207,.022,P,.004)
    for sign in [-1.,1.]:
        # Dark copper laurel sweeps from the capitals across the upper corners.
        pts=[(.0,2.266),(.091,2.288),(.208,2.217),(.274,2.196),(.403,2.247),(.471,2.272),(.471,2.167),(.458,2.014),(.476,1.952)]
        ribbon(m,[(x*sign,-.157,z) for x,z in pts],BR,.007)
        for j in range(10):
            x,h=np.array(pts)[j*7//10+1]
            if j>=6:x=.471;h=2.242-.064*(j-6)
            else:x=.032+j*.083;h=2.242+.039*cos(j*pi*.4)
            for k in (-1,1):
                with basis(m,sign*x,-.159,h,(-sign*1.57 if j<6 else pi)+k*.69,axis='y'):
                    with basis(m,.0,-.003,.0):swept(m,[(0.,.0,.002),(.0,.036,.016),(.011,.071,.0009)],BR3 if j%3==0 else BR,8,10,flat=.5)

def cartouche(m):
    # Rolled metal lip and a cut-back end at each side of the cast tablet.
    slat(m,0.,-.129,1.279,1.201,.193,.391,P,.005)
    half=[(.0,1.454),(.197,1.462),(.396,1.479),(.487,1.465),
          (.497,1.414),(.476,1.39),(.465,1.354),(.461,1.321),
          (.493,1.281),(.552,1.195),(.568,1.157),(.343,1.165),(.326,1.136),
          (.115,1.132),(.068,1.099),(.0,1.093)]
    pierce(m,half+[(-x,z)for x,z in half[-2:0:-1]],-.256,.126,BR)
    for s in [-1,1]:
        ribbon(m,[(s*x,-.257,h)for x,h in half[:5]],BR2,.007)
        for top in (True,False):
            v=np.linspace(-1.673,2.312,18)
            for j in [0,1]:
                t=.046-.012*j;z=1.407 if top else 1.193
                thread(m,[(s*(.484+t*cos(p)),-.242-t*sin(p),z+(.014 if top else -.018)*cos(p))for p in v],.016,BR,8)
        orb(m,s*.191,-.144,1.499,.029,.031,.029,BR,10,8)
    # Worn raised edges of the patinated bronze. The aged tablet below is
    # substantially darker than the faces of the letters in diffuse light.
    with m.coat('91816a'):
        words(m,'SIR JOSEPH BAZALGETTE CB',.0,-.264,1.383,.819,.041,'Dressed',3)
        words(m,'ENGINEER OF THE LONDON MAIN DRAINAGE SYSTEM',.0,-.264,1.316,.837,.023,'Dressed',3)
        words(m,'AND OF THIS EMBANKMENT',.0,-.264,1.259,.527,.025,'Dressed',3)
    ribbon(m,[(-.359,-.258,1.177),(-.131,-.267,1.156),(.017,-.257,1.164),(.224,-.268,1.156),(.368,-.258,1.177)],BR2,.006)
def pediment(m):
    ledges(m,0.,.077,2.309,[(1.703,-.207,.026,P),(1.735,-.239,.027,C),
        (1.641,-.159,.162,P),(1.688,-.202,.029,H),(1.733,-.217,.047,P),(1.816,-.24,.03,P),(1.862,-.262,.018,C)])
    for s in (-1.,1.):
        slat(m,s*.693,-.204,2.436,.218,.114,.146,P,.006)
        for z in (2.366,2.513):
            slat(m,s*.693,-.237,z,.249,.132,.031,C)
    words(m,'FLVMINI · VINCVLA · POSVIT',0.,-.167,2.442,1.114,.083,BR,3)
    pierce(m,[(-.834,2.639),(.0,3.073),(.831,2.639)],-.133,.209,P)
    for s in (-1.,1.):
        for step,y,w,d,col in [(0.,-.206,.067,.211,H),(.029,-.236,.028,.231,C),(-.045,-.176,.017,.176,P)]:
            with basis(m,s*.409,y,2.861+step,s*.484,axis='y'):
                slat(m,0.,0.,0.,.957,d,w,col,.003)
        ribbon(m,[(s*x,-.157,z) for x,z in [(.10,2.86),(.18,2.785),(.175,2.731),(.222,2.701),
            (.275,2.774),(.314,2.783),(.358,2.705),(.426,2.664),(.475,2.674),(.461,2.704)]],P,.023)
        for j in range(5):
            a=.24+j*.059
            with basis(m,a*s,-.174,2.65,(-.17*s),axis='y'):
                stem(m,s,0.,0.,0.,.384,C)
    pierce(m,[(-.098,2.891),(.0,2.931),(.094,2.891),(.096,2.754),(.0,2.687),(-.093,2.754)],-.214,.089,C)
    slat(m,.0,-.237,2.792,.212,.06,.068,P)
    for x in [-.071,.0,.071]:orb(m,x,-.246,2.79,.017,.014,.02,C,10,6)
def blocks(m,n):
    # Slightly different bed heights and drill joints between granite courses.
    rng=Random(309117)
    outline=[(-4.383,-2.487,1.783),(-2.487,2.483,3.486),(2.483,4.17,1.745)]
    for i,(a,b,h)in enumerate(outline):
        h0=-.056
        slat(m,(a+b)*.5,.046,h*.5,b-a,.732,h+.116,R,.009)
        n.box(((a+b)/2,.364,h*.5),(b-a,.743,h+.181),G)
        for k,y in enumerate(np.linspace(.0,h-.228,8 if i==1 else 4)[1:]):
            stops=np.r_[a,np.arange(a+(.838 if k%2 else 1.442),b-.224,1.453),b]
            for j,(u,v) in enumerate(zip(stops,stops[1:])):
                ma=[A,G,H,G][(j+5*k)%4]if i!=1 else [H,R,H,H][(k+j*3)%4]
                depth=rng.uniform(.0,.009)+(.096 if i!=1 else .008)
                slat(m,(u+v)*.5,depth,(h0+y)*.5,v-u-.005,.797-depth,y-h0-.004,ma,.005)
            h0=y
        slat(m,(a+b)/2,-.046 if i==1 else .04,h-.103,b-a+.035,.92,.241,H if i==1 else A,.011)
        slat(m,(a+b)/2,-.061 if i==1 else .01,h+.028,b-a+.091,.967,.041,G,.006)
        slat(m,(a+b)/2,-.016 if i==1 else .04,.127,b-a,.84,.286,G,.008)
        if i!=1:
            slat(m,(a+b)/2,.034,1.141,b-a,.897,.097,G,.006)
            slat(m,(a+b)/2,.069,1.363,b-a,.769,.366,A,.004)
    n.box((.0,-.128,1.537),(1.959,.306,3.159),H)
    # Little bronze anchor bosses on either side of the tablet.
    for s in (-1,1):
        for j in [1,2]:
            disk(m,1.443*s,-.012,1.202+j*.477,.027,.027,BR,9)
def build(w):
    m=Surface();n=Module()
    blocks(m,n);plinth(m)
    for s in [-1.,1.]:pilaster(m,s)
    medallion(m);cartouche(m);pediment(m)
    w.p.credit+=SOURCES
    w.p.notes+=['Sir Joseph Bazalgette. Historic England TQ 30417 80275 identifies the bank. Registered on the closest stepped granite panels allowing clearance for the river lamp. The two contradictory survey points are not used. An original relief reconstruction after the memorial, with approximate metal portraits and inscriptions.']
    w.add(WALL,m,n)
    for slot,(eye,aim,l) in enumerate([((.02,-5.925,1.687),(.0,.0,1.574),66),((-3.696,-3.03,1.602),(.0,.0,1.69),79),((.0,-1.331,1.715),(.0,.0,1.832),67),((.02,-1.827,2.02),(.0,.0,2.501),63),((.917,-1.436,1.22),(.0,.0,1.1),63),((5.957,-3.491,1.593),(.0,.0,1.47),76),((-2.456,-8.72,1.71),(.0,.0,1.49),76)]):
        for sky in ([1,3] if slot in [0,1,2] else [1]):
            w.cameras.append(WALL.view(8400+slot,eye,aim,l,sky))
