import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Cut fretwork and signwriter's mouldings. Each contour is in the vertical XZ plane, in metres."""
from exterior import *
from lettering import prism_xz
from mixed_type import cast as foundry
import shapely as sh
BURGUNDY='721d21'
OXBLOOD='571820'
VERDE='18403c'
VANILLA='eed9a4'
RUSSET='9a3025'
TURQUOISE='286462'
def profile(m,outline,y,d,col,tint=None):
    p=sh.Polygon(outline)
    assert p.is_valid and p.area>.000001, ('unclean joinery',p.bounds)
    if tint:
        with m.coat(tint):prism_xz(m,p,y,d,col)
    else:prism_xz(m,p,y,d,col)
def inset(m,points,y,t,b,colour,accent=None):
    # A moulding follows the interior edge and continues over the sawn sides.
    shape=sh.Polygon(points).buffer(-b,quad_segs=3)
    assert isinstance(shape,sh.Polygon)and not shape.is_empty
    outline=np.array(shape.exterior.coords)[:-1]
    profile(m,outline,y,t,colour,accent)
    return outline
def edging(m,points,y,r,mat=GOLD,sides=5):
    thread(m,[(x,y,z)for x,z in points],r,mat,sides,True)
def ogee(a,b,c,d,n=9):
    return [tuple((1.-u)**3*np.array(a)+3*u*(1-u)**2*np.array(b)+3*(1-u)*u**2*np.array(c)+u**3*np.array(d))for u in np.linspace(0,1,n)]
def paths(*paths):
    result=list(paths[0])
    for sub in paths[1:]:
        if np.linalg.norm(np.array(result[-1])-sub[0])<.000001:result.extend(sub[1:])
        else:result.extend(sub)
    return result
def reflect(side):
    spine=side[1:-1] if abs(side[-1][0])<1.e-7 else side[1:]
    return list(side)+[(-x,z) for x,z in spine[::-1]]
def acanthus(m,x,y,z,size,stretch,ang,col,side=1,vein=True):
    # One arched leaf, tapered tip and central fold.
    rot=rotate(ang,'y')
    def point(a,b,c):
        v=rot@[a*size*side,b*size,c*size*stretch]
        return v+[x,y,z]
    grid=[]
    for j in range(5):
        t=j*.25
        height=.105*sin(pi*t)
        half=.025+.233*sin(pi*t)**.74
        off=.139*sin(t*pi*1.36)
        grid.append([point(t,-height*.42,off-half),point(t,-height-.012,off),point(t,-height*.32,off+half)])
    weave(m,grid,col,False,side>0,smooth=False)
    if vein:thread(m,[q[1]for q in grid],size*.024,BRASS,4)
def curl(m,x,y,z,r,side=1,up=1,col=GOLD):
    # A raised logarithmic volute swelling at the end of the stem.
    u=np.linspace(.0,1.,23)
    points=[]
    for t in u:
        a=2.15*pi*t-.16
        rad=.097+.91*(1.-t)**1.57
        points.append((x-side*r*rad*cos(a),y-r*.10*sin(pi*t),z+up*r*rad*sin(a)))
    thread(m,points,list(r*(.046+.057*np.sin(pi*u)+.029*u)),col,5)
    sphere(m,*points[-1],r*.096,r*.077,r*.088,col,7,4)
def bulb(m,x,y,z,r=.017,ring=True,dim=False):
    # Porcelain cap, old brass shoulder, separate opal lens.
    if ring:
        m.tube((x,y+r*.86,z),(x,y+r*.37,z),r*1.26,INK,8,r*1.31)
        m.tube((x,y+r*.37,z),(x,y+r*.2,z),r*1.205,GOLD,8,r*1.13)
    sphere(m,x,y,z,r,r*1.21,r,IV if dim else 'Lamp globe',7,5)
def scallop(m,k):
    # Broad cut-out fascias above the gallopers. The central peak hides the canvas hem.
    side=paths(ogee((0,.57),(.163,.596),(.159,.41),(.319,.394)),
               ogee((.319,.394),(.48,.398),(.446,.504),(.577,.459)),
               ogee((.577,.459),(.72,.41),(.678,.287),(.811,.265),7),
               [(.813,-.255)],ogee((.813,-.255),(.707,-.348),(.589,-.247),(.462,-.294),6),
               ogee((.462,-.294),(.297,-.354),(.385,-.389),(.246,-.328),7),
               ogee((.246,-.328),(.101,-.296),(.095,-.414),(0,-.395),6))
    contour=reflect(side)
    profile(m,contour,.0,.095,WHITE,OXBLOOD)
    edging(m,contour,-.006,.017,BRASS)
    p=inset(m,contour,-.013,.014,.026,WHITE,VANILLA)
    edging(m,p,-.017,.0061,GOLD)
    p=inset(m,contour,-.018,.008,.052,WHITE,RUSSET if k%2 else VERDE)
    edging(m,p,-.026,.0074,GOLD)
    # Canted enamel sign with pinstripes, shaded lettering and a raised keystone.
    with basis(m,.0,-.034,.037):
        q=[(.646*cos(a),.168*sin(a)+.013*cos(2*a))for a in np.arange(44)*tau/44]
        profile(m,q,.0,.027,WHITE,VERDE if k%2 else BURGUNDY)
        edging(m,q,-.005,.015,GOLD)
        p=inset(m,q,-.007,.009,.022,WHITE,VANILLA)
        edging(m,p,-.009,.005,BRASS)
        label=['GOLDEN CAROUSEL','GALLOPERS','PERFECTION','GOLDEN CAROUSEL'][k%4]
        with m.coat('ac6f42'):words(m,label,.003,-.010,.003,1.017,.133,WHITE,0)
        with m.coat('163831'if k%2 else '7a2124'):words(m,label,0.,-.012,.011,1.017,.133,WHITE,0)
    # Pin-lit corners, turned support, pierced cornice and punched garlands.
    for s in [-1,1]:
        for z,x,r,h in [(.299,.48,.102,1),(-.195,.421,.081,-1),(.265,.224,.084,1)]:
            curl(m,x*s,-.042,z,r,s,h)
        for j in range(3):
            acanthus(m,.11*s,-.057,.212,.106+j*.016,.88,(-.993+j*.31)*s,GOLD,s,j==2)
            acanthus(m,.639*s,-.046,-.102,.103+j*.02,.91,(.185+j*.335)*s,GOLD,s,j==1)
        for u in [0,1]:
            a=.198+u*.397
            thread(m,[(s*(a+t*.143),-.051,.18+.028*u+.068*sin(t*pi))for t in np.linspace(0.,1.,9)],.006,IV,5)
        for j in range(4):
            bulb(m,s*(.141+.183*j),-.058,-.198-.047*(j%2),.0135,True,(j*7+k*3+s)%67==0)
        for j in range(3):bulb(m,.718*s,-.061,.14-j*.119,.017)
    # Central flower rosette and the same centreline as the lower pendant.
    for z,r in [(.388,.086),(-.243,.061)]:
        sphere(m,0,-.044,z,r*1.08,.021,r*1.04,GOLD,12,6)
        for j in range(8):
            a=j*pi/4.
            with basis(m,0,-.061,z,a,'y'):
                with m.coat('9f2925'if (k%2==0)==(z>0) else '295348'):
                    sphere(m,r*.559,0,0,r*.419,.012,r*.217,WHITE,7,4)
        bulb(m,0,-.086,z,.0174)
    # Edge of each painted frame only once, since adjacent faces share this post.
    with basis(m,.798,.013,.009):
        lathe(m,0,0,[(.026,-.301),(.051,-.278),(.047,-.228),(.024,-.19),(.036,-.153),(.029,.116),(.048,.14),(.043,.189),(.031,.225),(.054,.287),(.021,.333)],GOLD,12)
        for t in [-.199,-.026,.143]:bulb(m,0,-.046,t,.017)
def frieze(m):
    # Sixteen curved shoulder boards at the edge of the canopy. Cut from a common master.
    lathe(m,0,0,[(3.923,3.094),(4.101,3.105),(4.105,3.884),(4.089,4.002)],TEAK,96)
    for z,r in [(3.053,4.083),(3.238,4.181),(3.311,4.163),(3.906,4.146)]:
        lathe(m,0,0,[(r-.118,z-.031),(r-.015,z-.024),(r,z),(r-.009,z+.019),(r-.114,z+.028)],GOLD,96)
    for j in range(16):
        with basis(m,0,0,0,j*pi/8):
            with basis(m,0,-4.134,3.594):scallop(m,j)
            with m.coat(OXBLOOD):
                m.box((0,-4.107,3.143),(1.638,.132,.179),WHITE,.013)
            m.box((0,-4.18,3.139),(1.575,.024,.101),INK,.004)
            for z in [3.089,3.195]:m.box((0,-4.195,z),(1.61,.024,.013),GOLD,.004)
            for j2 in range(14):
                x=(j2-6.5)*.112
                bulb(m,x,-4.205,3.143,.0177,True,(j*14+j2)%111==13)
                if j2!=13:
                    sphere(m,x+.056,-4.202,3.138,.014,.008,.024,GOLD,6,4)
            for s in [-1,1]:
                thread(m,[(.135*s,-.151,3.959),(.926*s,-3.676,3.183)],.016,BRASS,7)
                sphere(m,.797*s,-4.156,3.136,.031,.042,.093,GOLD,8,6)
def deck(m):
    m.band(0,0,.213,3.949,.415,TEAK,96)
    m.band(0,0,.449,3.926,.072,INK,96)
    # Parallel mitred floor boards laid across the disc. They read from the path at eye height.
    for j in range(-26,27):
        y=j*.142
        top=y+.0699;bottom=y-.0699
        a=asin(bottom/3.842);b=asin(top/3.842)
        right=[(3.84*cos(t),3.84*sin(t))for t in np.linspace(a,b,4)]
        with basis(m,0,0,.504,-pi*.5,'x'):
            # local XZ -> horizontal XY. Front is upward.
            profile(m,right+[(-x,v)for x,v in right[::-1]],0.,.027,OAK)
        n=max(0,int(np.sqrt(3.84**2-y**2)))
        for ix in range(-n,n+1):
            x=ix*1.791+.73*(j%2)
            if x*x+y*y<3.689**2:
                m.box((x,y,.5044),(.002,.139,.0009),INK)
                for u in [-.018,.018]:m.band(x+u,y,.505,.0037,.002,BRASS,6)
    for z,r in [(.111,4.162),(.286,4.04),(.479,3.946)]:
        lathe(m,0,0,[(r-.179,z-.099),(r,z-.096),(r+.011,z-.059),(r,z-.008),(r-.072,z-.001),(r-.169,z)],TEAK,128)
        lathe(m,0,0,[(r-.002,z-.043),(r+.014,z-.032),(r+.014,z-.013),(r+.01,z+.001),(r-.031,z+.004)],BRASS,128)
        for rr in [r-.045,r-.069]:
            thread(m,[(rr*cos(a),rr*sin(a),z)for a in np.arange(96)*tau/96],.0042,INK,5,True)
    for j in range(48):
        with basis(m,0,0,0,j*tau/48):
            for r,z,h in [(4.056,.155,.091),(3.973,.335,.126)]:
                with m.coat(BURGUNDY if r>4. else OXBLOOD):
                    m.box((0,-r,z),(.521,.066,h),WHITE,.005)
                m.tube((-.246,-r-.038,z),(-.246,-r-.04,z),.009,GOLD,8)
            # Narrow applied leaf sprays on the riser rather than blocks of primary colour.
            for s in [-1,1]:
                acanthus(m,.031*s,-4.011,.337,.121,.797,-.068*s,GOLD,s,False)
                curl(m,.177*s,-4.011,.341,.051,-s,1,BRASS)
            sphere(m,0,-4.015,.338,.031,.019,.037,GOLD,8,5)
            with m.coat(VERDE):sphere(m,0,-4.029,.338,.02,.008,.024,WHITE,7,4)
            for u in [0,.18,-.18]:m.tube((u,-4.093,.157),(u,-4.098,.157),.009,BRASS,8)
def spindle(m,y,cap,z):
    # Turned plinth bolted into the roundabout; the barley twist runs the full length above the saddle.
    m.band(.11,y,(.491+cap)*.5,.0189,cap-.491,BRASS,12)
    for a in np.arange(4)*pi/2:
        x=.111+.059*cos(a);v=y+.059*sin(a)
        m.band(x,v,.521,.009,.014,INK,6)
    for e in [0,1]:
        with basis(m,.11,y,cap if e else .505,pi*e,'x'):
            lathe(m,0,0,[(.066,.0),(.077,.008),(.073,.018),(.053,.023),(.043,.037),(.031,.086),(.036,.097),(.029,.105),(.023,.121),(.022,.199),(.027,.212),(.021,.222)],GOLD,14)
            for w,r in [(.023,.056),(.096,.035),(.206,.027)]:m.band(0,0,w,r,.009,INK,14)
    for a in [0,pi]:
        for za,zb in [(.725,z+.54),(z+1.014,cap-.214)]:
            if zb-za>.056:
                thread(m,[(.11+.019*cos(v*42+a),y+.019*sin(v*42+a),v) for v in np.linspace(za,zb,1+int((zb-za)*69))],.0049,GOLD,5)
def centre(m):
    # Fluted organ case, warm-metal mirror borders and raised corner appliqués.
    for j in range(12):
        with basis(m,0,0,0,j*tau/12):
            with m.coat(VERDE if j%2 else BURGUNDY):
                m.box((0,-1.006,1.846),(.52,.094,2.648),WHITE,.012)
            rim(m,0,-1.058,1.867,.478,2.192,.031,.044,GOLD)
            with m.coat(VANILLA):half(m,0,-1.066,2.685,.398,.238,WHITE)
            pane(m,0,-1.075,1.839,.391,1.503,'Balcony glass')
            with m.coat('293b36' if j%2 else '3e2520'):
                m.box((0,-1.061,1.853),(.391,.009,1.502),WHITE)
            for s in [-1,1]:
                for z in [1.122,2.618]:
                    curl(m,s*.112,-1.108,z,.047,s,-1 if z>2. else 1,GOLD)
                    acanthus(m,s*.065,-1.101,z,.081,.96,s*(-.941 if z<2. else .941),GOLD,s)
            loop(m,0,-1.098,1.89,.168,.629,.013,GOLD,37,7)
            loop(m,0,-1.104,1.89,.148,.555,.005,BRASS,29,6)
            for z in [.857,2.846]:
                sphere(m,0,-1.089,z,.088,.04,.104,GOLD,11,7)
                for s in [-1,1]:
                    curl(m,.118*s,-1.087,z,.054,-s)
                bulb(m,0,-1.125,z,.038)
            with basis(m,.254,-1.089,0):
                lathe(m,0,0,[(.031,.651),(.047,.704),(.031,.784),(.018,1.047),(.026,2.57),(.046,2.669),(.022,2.811),(.041,2.926),(.026,3.01)],BRASS,12)
                for z in np.linspace(.841,2.739,13):bulb(m,0,-.038,z,.014,False)
            for i in range(2):
                m.tube((.12*(-1)**i,-1.095,3.994),(.36*(-1)**i,-3.685,3.234),.034,GOLD,7)
from math import asin
