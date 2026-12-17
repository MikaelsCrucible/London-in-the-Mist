import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Seasonal entrance by the Golden Carousel. Original painted hoardings, an
open passage with room for two pedestrians and a movable ticket / event board."""
from cocinita import *
from kit import shrub,leaf
from math import hypot
GATE=Facing('Between the Bridges • Queens Walk',(177.608,124.217,5.101),-1.86)
COLOURS=('c64231','e8852f','eaba4c','499577','477cb4','985273')
STEEL='Black bronze';BULB='Lamp globe';AD='Dressed'
def arch(m,n):
    half=2.721;height=2.646
    def spline(w,x,s):
        a=x*pi/42
        return ((half-w)*cos(a),s,height+(2.064-w)*sin(a))
    # Painted laminated ribs with a protected inside string of tungsten lamps.
    for i,tone in enumerate(COLOURS):
        u=.086*i
        row=[[spline(dx,x,d)for dx,d in [(u,-.321),(u+.079,-.321),(u+.079,.284),(u,.284)]]for x in range(43)]
        with m.coat(tone):weave(m,row,AD,True,flip=True)
        for s in (-1.,1.):
            vertical(m,(half-u-.0395)*s,-.019,height*.5,.079,.605,height+.008,tone,.005)
    for s in [-1,1]:
        # Individual footing pads, tie rods, foot bolts and the base of the upright.
        x=s*2.468
        m.box((x,-.019,.195),(.631,.834,.416),STEEL,.017)
        m.box((x,-.019,.391),(.664,.827,.046),U,.006)
        m.box((x,-.019,.026),(.792,.965,.068),STEEL,.006)
        for i in [-1,1]:
            for j in [-1,1]:
                m.band(x+.349*i,-.019+j*.429,.073,.025,.039,U,6)
        n.box((x,-.019,1.469),(.589,.684,2.97),STEEL)
        for v in [-.345,.312]:
            m.tube((x+s*.264,v,.401),(x+s*.264,v,2.652),.025,T,9)
        for i in range(10):
            z=.553+.197*i
            m.tube((x,-.311,z),(x,-.38,z),.041,STEEL,8)
            orb(m,x,-.382,z,.037,.041,.037,BULB,8,6)
        m.tube((x,.245,2.197),(x,1.125,.134),.048,E,10)
        n.box((x,.612,.603),(.201,1.,1.213),STEEL)
    for y in [-.358,.307]:
        for u in [0.,.502]:thread(m,[spline(u,i,y)for i in range(43)],.023,T,8)
    for x in range(1,42):
        px,py,pz=spline(.231,x,-.351)
        m.tube((px,py+.046,pz),(px,py-.029,pz),.042,STEEL,8)
        orb(m,px,py-.053,pz,.041,.04,.041,BULB,8,5)
    p=[(-2.746,2.937),(-2.897,3.191),(-2.698,3.784),(-1.817,3.936),(-.813,4.082),(.783,4.082),(1.773,3.936),(2.68,3.784),(2.897,3.191),(2.746,2.937),(1.481,3.044),(.0,3.05),(-1.481,3.044)]
    with m.coat('232031'):pierce(m,p,-.534,.124,AD)
    thread(m,[(x,-.546,z)for x,z in p],.014,T,8,True)
    sign(m,'BETWEEN',0.,-.552,3.746,2.243,.335,'ffe7ad',0)
    sign(m,'THE BRIDGES',0.,-.552,3.304,3.912,.366,'ffeaf1',0)
    for s in [-1,1]:
        with basis(m,s*2.424,-.56,3.414,.0):
            path=[((.187 if j%2 else .092)*sin(j*pi/7),(.187 if j%2 else .092)*cos(j*pi/7))for j in range(14)]
            with m.coat('ffa03b'):pierce(m,path,0.,.027,AD)
    for s in [1,-1]:
        with basis(m,-2.507*s,-.564,0.,s*.064):
            m.box((0.,0.,1.374),(.61,.073,.984),O,.009)
            billet(m,0.,-.039,1.392,.561,.897,'251e40',U)
            sign(m,'OPEN',0.,-.091,1.672,.414,.119,'ffbf54',0)
            for j,line in enumerate(['FOOD','DRINKS','EVENTS']):
                words(m,line,0.,-.091,1.432-.129*j,.382,.058,L,0)
            m.tube((-.178,-.01,.134),(-.178,-.022,.947),.021,Z,8)
            m.tube((.178,-.01,.134),(.178,-.022,.947),.021,Z,8)
    # Timber entrance, raised just a few centimetres on the river paving.
    for i in range(27):
        x=(i-13)*.163
        m.box((x,.831,.026),(.157,3.463,.064),O if i%7 else W,.004,shade=.061+.05*sin(i*2.773))
        for y in [-.821,.783,2.488]:
            m.band(x,y,.06,.009,.005,STEEL,7)
    n.box((0.,.831,.021),(4.4,3.466,.063),W)
def plank(m,l,h,back=True):
    # Distinct uprights with real depth and a framing cap. Leave the gaps dark.
    steps=max(2,round(l/.118))
    m.box((0.,-.004,h/2),(l,.058,h-.038),Z,.005)
    for j in range(steps):
        x=l*((j+.5)/steps-.5)
        m.box((x,-.053,h*.5),(l/steps-.006,.073,h-.056),O if j%5 else W,.006,shade=.039+.067*(.5+.5*cos(j*5.114)))
        if back:m.box((x,.067,h*.5),(l/steps-.007,.053,h-.056),W if j%3 else O,.005,shade=.121)
    for z in [.144,h-.221]:
        m.box((0.,.108,z),(l,.049,.143),O,.005)
        for x in np.linspace(-l*.46,l*.46,max(2,steps//2)):
            m.tube((x,-.094,z),(x,-.104,z),.009,C,7)
    m.box((0.,0.,h-.017),(l+.023,.217,.046),W,.006)
def sun(m,x,y,z,r,body):
    with m.coat(body):
        disk(m,x,y,z,r,r,AD,48)
        for i in range(12):
            a=i*pi/6
            ray=[(x+q*r*cos(a+t),z+q*r*sin(a+t))for q,t in [(1.07,.134),(1.463,.034),(1.082,-.091)]]
            pierce(m,ray,y+.002,.005,AD)
def poster(m,x,y,z,w,h,k):
    # Hand-cut graphic of a fairground, sunrise or the river. The printed
    # panels are built here and do not contain pixels from the street reference.
    r=Random(82432+k)
    bg=['275587','ce522e','2c604e','ba4563','57366b'][k%5]
    with basis(m,x,y,z,0.,scale=(w,w,h)):
        vertical(m,0.,0.,0.,.991,.019,.984,bg,.004)
        if k%3==0:
            sun(m,-.204,-.021,.127,.152,'e9b637')
            with m.coat('eb7b4c'):
                pierce(m,[(.038,-.214),(.189,.079),(.216,.294),(.302,.099),(.421,-.214)],-.022,.005,AD)
            for j in range(7):
                with m.coat(['133657','508696','53ae92'][j%3]):
                    path=[(-.489+i*.978/52,-.156-.045*j+.029*cos(i*.316+.871*j))for i in range(53)]
                    pierce(m,[(-.489,-.484),*path,(.489,-.484)],-.029-j*.0035,.002,AD)
        elif k%3==1:
            sun(m,.157,-.026,-.144,.173,'edac51')
            with m.coat('2b4a6e'):
                for i in range(3):
                    a=.059+.051*i
                    thread(m,[(-.267+a*cos(t),-.034,.14+a*1.42*sin(t))for t in np.linspace(0,tau,39,endpoint=False)],.014,AD,6,True)
            with m.coat('f3dfbe'):
                for i in range(3):
                    z0=.239+i*.086
                    path=[(-.06,z0-.027),(.443,z0+.002),(.443,z0+.039),(-.06,z0+.011)]
                    pierce(m,path,-.031,.004,AD)
            for i in range(8):
                with m.coat('243357'):disk(m,-.418+.047*i,-.023,-.257+r.uniform(-.096,.072),.009,.013,AD,7)
        else:
            with m.coat('eb8248'):
                for j in range(6):
                    a=j*pi/3
                    disk(m,.314*cos(a),-.023,.318*sin(a),.137,.134,AD,23)
            for j in range(6):
                with m.coat(['ffe1b1','424c67'][j%2]):
                    disk(m,.0,-.026-j*.003,.0,.291-j*.046,.289-j*.045,AD,34)
        for u in [-.449,.449]:
            for v in [-.432,.432]:m.tube((u,-.047,v),(u,-.051,v),.006,E,6)
def section(m,n,start,end,h,kind=0):
    a,b=np.array(start),np.array(end);leg=b-a;l=np.linalg.norm(leg)
    k=max(1,round(l/2.279))
    for j in range(k):
        pt=a+leg*((j+.5)/k)
        block=l/k
        ang=atan2(leg[1],leg[0])
        with basis(m,*pt,.0,ang):
            plank(m,block,h)
            if h>1.51:
                poster(m,0.,-.109,h*.502,block-.141,h-.203,kind+j)
            for s in [1.,-1.]:
                x=s*(block*.5-.021)
                m.box((x,-.035,h*.5),(.048,.223,h+.018),Z,.004)
                m.box((x,.078,.099),(.061,.229,.183),E,.005)
            if j%2 or j==0:
                m.band(.0,.173,.095,.26,.181,Z,13)
                m.band(.0,.173,1.982,.043,3.958,STEEL,10)
                m.band(.0,.173,3.932,.059,.139,T,9)
        n.box((*pt,h*.5),(block,.207,h),Z,rot=rotate(ang,'z'))
def build(w):
    m=Surface();c=Module()
    arch(m,c)
    section(m,c,(-11.1,.09),(-2.715,.09),1.17,3)
    section(m,c,(-18.43,1.335),(-11.1,.09),1.571,1)
    section(m,c,(-22.655,8.799),(-18.43,1.335),2.329,2)
    section(m,c,(-23.609,11.072),(-22.655,8.799),2.329,6)
    section(m,c,(2.753,.094),(4.641,.094),1.186,4)
    for j,(x,y)in enumerate([(-3.89,-.277),(-7.,-.353),(-10.24,-.315),(-12.971,-.051),(-16.34,.502)]):
        pots(m,x,y,.009,Random(519+j),W,1.348,True)
        c.band(x,y,.216,.312,.432,W,9)
    w.add(GATE,m,c)
    w.p.credit.extend(MKT)
    for x in [-1.631,1.631]:warm(w.p,GATE,x,-1.018,4.103,(x*.601,-.326,3.144),52,59)
    for j,(eye,at) in enumerate([((0.,-11.115,1.695),(0.,-.21,2.156)),((-2.361,-5.635,1.67),(.034,-.07,2.51)),((-6.27,-5.58,1.63),(-6.032,.02,1.819)),((-18.954,-4.48,1.662),(-18.73,3.992,2.05)),((-21.483,3.538,1.682),(-24.938,11.76,1.917)),((.0,-.118,1.58),(-2.876,4.242,1.531))]):
        for sky in [1,3,5] if j in [0,3]else [1]:w.cameras.append(GATE.view(7340+j,eye,at,79.,sky))
    w.p.notes.append('The summer venue entrance stays near the carousel. It can be crossed on foot. Original independent seasonal art, vivid timber gates and stepped fence, not the venue’s printed artwork.')
