import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""South Bank / eastern Golden Jubilee landing.
One passage to the upper music hall terrace, the other to the Queen's Walk.
Surveyed stair counts (AccessAble). The last 2.6m shift accommodates the
authored bridge axis and the eight existing steps to the riverside cafés."""
from ornament import *
from kit import words
from ironbridge import J
def bridgeflight():
    a=J.world(324.923,48.27,11.841); b=np.array([216.709,211.253,5.147])
    return Facing("Old bridge stair",b,np.arctan2(*((a-b)[1::-1]))),np.linalg.norm((a-b)[:2]),6.694,2.061
def lowerflight():
    a=HALL.world(90.802,-22.358,8.353);b=HALL.world(93.714,-33.347,5.128)
    return Facing("Old ascending stair",b,np.arctan2(*((a-b)[1::-1]))),np.linalg.norm((a-b)[:2]),3.225,3.671
def covers(c,l,r,w):
    u,v,z=c.transpose(2,0,1);e=z-u*(r/l)
    return ((u>-.133)&(u<l+.133)&(abs(v)<w)&(e>-.711)&(e<1.157)).all(1)

REF=['https://www.accessable.co.uk/london-south-bank/london-south-bank-streets-public-spaces-and-parks/access-guides/the-queen-s-walk-between-golden-jubilee-bridges-and-waterloo-bridge',
     'https://www.accessable.co.uk/london-south-bank/london-south-bank-conference-and-events/access-guides/southbank-centre-festival-riverside-southbank-square-and-riverside-terrace',
     'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5056719%2C-0.1182524&heading=27&pitch=10',
     'https://www.openstreetmap.org/way/4337023',
     'https://www.openstreetmap.org/way/4338128',
     'https://www.openstreetmap.org/node/8009659444']
def unweave(w):
    # Both original stair meshes were intersecting above the towpath, along
    # with a separate collision shell. Only complete component faces are
    # removed, never a general cut through the shared river or terrace.
    todo={'61b30c':[bridgeflight()],'5e82e4':[lowerflight()],'567dde':[bridgeflight(),lowerflight()]}
    L=[319.,42.,3.4];U=[337.,56.,14.0]
    for rec in w.q.touching(J,L,U):
        mid=rec[4][2:8]
        if mid not in todo:continue
        for h,l,r,b in todo.pop(mid):
            def only(c,d,a,l=l,r=r,b=b):return covers(c,l,r,b)
            w.c.cut(rec,h,[-.185,-b-.03,-1.02],[l+.185,b+.03,r+1.38],h.name,only=only)
        if mid in ('61b30c','567dde'):
            # Open the two ends of the landing, leaving every deck surface intact.
            w.c.cut(rec,J,[321.573,45.392,11.853],[325.01,46.127,13.337],'Lift landing')
            w.c.cut(rec,J,[321.453,50.393,11.853],[325.01,50.997,13.337],'North stair return')
    assert not todo
STEEL='Steel tubes';PALE='Light grey';DARK='Black bronze';N='Nickel'
GLASS='Balcony glass';TRIM='Dressed';WHITE='Ivory';IRON='Steel band'
Z=11.838
# Local X descends from the deck. The 24-step arm terminates on the level 2 terrace.
MAIN=J.child('Queen’s Walk • 3 flights of fourteen',323.671,52.37,Z,angle=pi/2+.1592)
SIDE=J.child('Riverside Terrace • 2 flights of twelve',326.86,50.593,Z,angle=.141)
DECK=J.child('Downstream Southern Landing')
RUNS=[(MAIN,3,14,.308,1.432,5.123,3.689),(SIDE,2,12,.306,1.369,8.36,3.901)]
def leg(m,n,x,y,top,bottom,rr,k):
    h=top-bottom
    if h<.12:return
    # Limestone foot and cast aluminium throat, with a slightly tapered shaft.
    m.band(x,y,top-h/2,rr,h,STEEL,24,rr*.935)
    n.band(x,y,top-h/2,rr,h,STEEL,12)
    for z,r,d,c in [(bottom+.172,rr+.11,.353,'Granite'),(bottom+.378,rr+.078,.068,IRON),(bottom+.425,rr+.078,.017,N),(top-.077,rr+.11,.136,IRON),(top-.192,rr+.023,.029,DARK)]:
        m.band(x,y,z,r,d,c,22)
    for j in range(k):
        t=tau*j/k
        m.band(x+(rr+.043)*cos(t),y+(rr+.043)*sin(t),bottom+.449,.019,.029,N,6)
def flight(h,s,n,g,l,base,width):
    r=(Z-base)/(s*n)
    for i in range(s):
        x=i*(n*g+l);span=n*g
        yield i,x,x+span,-i*n*r,-(i+1)*n*r
def glazing(m,nav,x0,x1,z0,z1,w,flat=False):
    # Side-view sloping laminate panels. Top edges catch a desaturated green.
    L=x1-x0;sl=(z1-z0)/L;rate=max(1,round(L/1.101))
    level=lambda x:z0+(x-x0)*sl
    for side in [-1,1]:
        y=w*.5*side
        for k in range(rate):
            a=x0+k*L/rate;b=x0+(k+1)*L/rate
            low=a+.012;high=b-.012
            pts=[(x,y,level(x)+z) for x,z in [(low,-.261),(high,-.261),(high,.995),(low,.995)]]
            ix=np.array([(0,1,2),(0,2,3)],'i')
            m.poly(pts,ix if side<0 else ix[:,::-1],GLASS)
            with m.coat('649795'):
                for u,v in [(0,3),(1,2),(2,3)]:m.tube(pts[u],pts[v],.009,TRIM,7)
            for xx in [a+.104,b-.104]:
                for ofs in [-.14,.703]:
                    t=level(xx)+ofs
                    m.tube((xx,y-side*.126,t),(xx,y+side*.024,t),.028,STEEL,8)
                    m.tube((xx,y-side*.006,t),(xx,y+side*.006,t),.051,DARK,11)
                    m.tube((xx,y+side*.007,t),(xx,y+side*.026,t),.041,N,12,.026)
                    m.tube((xx,y+side*.026,t),(xx,y+side*.029,t),.009,DARK,7)
            for j in range(1,8):
                u=a+(b-a)*j/8
                m.tube((u,y-side*.003,level(u)+.512),(u,y+side*.003,level(u)+.512),.009,WHITE,6)
            m.tube((a,y-side*.109,level(a)-.254),(a,y-side*.109,level(a)+.981),.037,STEEL,11)
            m.tube((a,y-side*.097,level(a)+.76),(a,y-side*.209,level(a)+.886),.021,N,8)
            nav.box(((a+b)*.5,y-side*.09,level((a+b)*.5)+.407),(b-a+.01,.142,1.31),DARK)
        for d,t in [(-.36,.044),(-.238,.036),(.994,.027)]:
            m.tube((x0,y,z0+d),(x1,y,z1+d),t,N,11)
        # Bent structural stringer with deep outer web and an inset dark reveal.
        for off,z,depth,c in [(-.082,-.229,.368,PALE),(-.025,-.214,.109,STEEL)]:
            at=y+off*side
            with basis(m,(x0+x1)*.5,at,(z0+z1)*.5+z,-atan2(z1-z0,L),axis='y'):
                m.box((0,0,0),(sqrt(L**2+(z1-z0)**2)+.033,.123,depth),c,.014)
def anti(m,x,d,z,w):
    m.box((x,0,z),(d,w-.192,.007),WHITE,.002,shade=.071)
    for dt in [-.017,0.,.017]:
        m.box((x+dt,0,z+.0035),(.006,w-.212,.004),DARK,.001)
def mat(m,x,z,w,after=1):
    for k in range(8):
        u=x+after*(.091+.083*k)
        a=(w-.281)/8.
        for j in range(8):
            v=(j-3.5)*a
            with m.coat(('b5a18d','b69c87','ae937d')[(k//4+j)%3]):
                m.box((u,v,z+.002),(.081,a-.005,.009),TRIM,.002)
                m.box((u,v,z+.011),(.044,a-.026,.017),TRIM,.006)
def run(w,profile):
    h,s,n,g,l,base,width=profile
    riser=(Z-base)/(s*n)
    m=Surface();c=Module();rungs=list(flight(*profile))
    for i,x0,x1,z0,z1 in rungs:
        for k in range(n):
            x=x0+(k+.5)*g;z=z0-(k+1)*riser
            # Satin granular decking, with exposed steel channels on the soffit.
            m.box((x,0,z-.036),(g-.002,width-.133,.072),'Steel',.006,shade=.04)
            m.box((x,0,z-.0065),(g-.006,width-.229,.012),'Pavement',.003,shade=.091)
            m.box((x-g*.5+.023,0,z+riser*.33),(.035,width-.165,riser*.646),IRON,.005)
            m.box((x+.111,0,z-.105),(.03,width-.195,.061),STEEL,.004)
            anti(m,x+g*.5-.047,.065,z+.003,width)
            for sign in [-1,1]:
                b=sign*(width*.5-.213)
                for y in [-.088,-.055,-.022]:
                    m.box((x+y,b,z+.002),(.008,.091,.006),DARK,.001)
                m.band(x+.095,b,z+.004,.012,.005,N,7)
                if k in (0,n-1):
                    m.box((x+.015,sign*(width*.5-.286),z+.005),(.111,.233,.011),'Signal',.004)
            c.box((x,0,z-.097),(g+.001,width-.083,.194),'Stone')
        glazing(m,c,x0,x1,z0,z1,width)
        for v in [-.627,.627]:
            with basis(m,(x0+x1)*.5,v,(z0+z1)*.5-.317,-atan2(z1-z0,x1-x0),axis='y'):
                for dz,dw,thick in [(0,.099,.319),(-.169,.276,.049),(.147,.238,.037)]:
                    m.box((0.,0.,dz),(sqrt((x1-x0)**2+(z1-z0)**2)+.191,dw,thick),'Cladding',.009)
        if i!=s-1:
            mid=x1+l*.5
            m.box((mid,0,z1-.199),(l,width-.089,.357),'Cladding',.017)
            m.box((mid,0,z1-.028),(l,width-.167,.057),'Pavement',.005)
            c.box((mid,0,z1-.19),(l+.003,width-.093,.38),'Stone')
            for k in range(1,5):
                m.box((x1+l*k/5,0,z1),(.008,width-.193,.005),DARK,.001)
            glazing(m,c,x1,x1+l,z1,z1,width,True)
            for sign in [-1,1]:
                for dx in [-.531,.531]:
                    m.box((mid+dx,sign*(.5*width-.167),z1+.363),(.103,.122,.168),DARK,.013)
                    m.box((mid+dx,sign*(.5*width-.229),z1+.387),(.087,.015,.067),'Canopy light',.005)
            if h is MAIN:
                m.box((mid,0,z1-.459),(.463,width-.264,.243),'Cladding',.023)
                leg(m,c,mid,0.,z1-.52,5.084-Z,.227,9)
            else:
                m.box((mid,0,z1-.428),(.423,width-.253,.224),'Cladding',.021)
                leg(m,c,mid,.851,z1-.49,5.088-Z,.224,8)
    length=rungs[-1][2];end=base-Z
    for rect in [-1,1]:
        for offset,rad in [(.927,.033),(.687,.023)]:
            v=rect*(width*.5-.226)
            cable=[(-.337,v,offset-.179),(-.337,v,offset-.05),(-.301,v,offset),(-.196,v,offset)]
            for i,a,b,t,u in rungs:
                cable+=[(a,v,t+offset),(b,v,u+offset)]
            cable+=[(length+.306,v,end+offset),(length+.34,v,end+offset-.04),(length+.34,v,end+offset-.185)]
            thread(m,cable,rad,N,13)
            for i in [0,-1]:orb(m,*cable[i],rad,rad,rad,DARK,9,5)
        for x,t in [(-.239,0),(length+.241,end)]:
            m.tube((x,v,t),(x,v,t+.924),.031,N,11)
            m.band(x,v,t+.017,.068,.035,IRON,12,.053)
    mat(m,.014,.001,width,-1)
    mat(m,length,base-Z+.002,width,1)
    w.add(h,m,c)
    print(h.name,'steps',n*s,'length',round(length,3),'rise',round(riser,4),'toe',J.local(h.world(length,0,end)).round(4))
def guard(m,n,a,b,z,height=1.131):
    d=np.array(b)-a;L=np.linalg.norm(d)
    if L<.085:return
    u=atan2(d[1],d[0])
    with basis(m,*a,z,u),basis(n,*a,z,u):
        for j in range(7):
            m.tube((0,0,.173+.117*j),(L,0,.173+.117*j),.009,STEEL,6)
        m.tube((0,0,height),(L,0,height),.037,N,12)
        for x in np.linspace(0,L,1+max(1,round(L/1.19))):
            m.tube((x,0,-.039),(x,0,height),.037,N,10)
            m.band(x,0,.027,.079,.058,STEEL,14,.063)
            for z0 in [.167,height-.127]:
                m.band(x,0,z0,.044,.024,DARK,10)
        n.box((L*.5,0,height*.498),(L,.092,height),'Steel')
def slab(m,n,lo,hi,z,d=.533):
    x,y=(np.array(lo)+hi)*.5
    w,h=np.array(hi)-lo
    m.box((x,y,z-d*.5-.038),(w,h,d-.076),'Cladding',.014)
    m.box((x,y,z-.045),(w,h,.09),'Pavement',.005)
    n.box((x,y,z-d*.5),(w+.003,h+.003,d),'Stone')
def chamfer(m,n,ring,z):
    # End the deck exactly at the nosing line for the full width. The
    # two stair axes are oblique to the bridge and meet at separate angles.
    triangles=np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7]]+[[i,(i+1)%4,(i+1)%4+4]for i in range(4)]+[[i,(i+1)%4+4,i+4]for i in range(4)],'i')
    xy=np.array(ring)
    assert sh.Polygon(ring).is_valid and sh.Polygon(ring).exterior.is_ccw
    for target,u,v,mat in [(m,-.533,-.084,'Cladding'),(m,-.084,.0,'Pavement'),(n,-.533,.0,'Stone')]:
        target.poly([(x,y,z+dz)for dz in (u,v)for x,y in ring],triangles,mat)
def cheek(m,n):
    # Continuous, non-overlapping 4-sided cells. Bridge end at y=50.60.
    X=lambda y:326.86-np.tan(.141)*(y-50.593)
    Y=lambda x:52.37+np.tan(.1592)*(x-323.671)
    end=52.676
    slab(m,n,(324.993,45.81),(326.444,50.607),Z)
    slab(m,n,(321.38,50.607),(326.444,51.852),Z)
    chamfer(m,n,[(321.38,51.852),(325.55,51.852),(325.55,Y(325.55)),(321.38,Y(321.38))],Z)
    slab(m,n,(325.55,51.852),(326.444,end),Z)
    slab(m,n,(326.444,45.81),(X(48.573),48.573),Z)
    chamfer(m,n,[(326.444,48.573),(X(48.573),48.573),(X(end),end),(326.444,end)],Z)
    for y in np.arange(46.18,52.6,.628):
        x1=X(max(48.573,y))-.013
        m.box(((325.013+x1)/2,y,Z+.001),(x1-325.013,.006,.004),'Reveals')
    for x in np.arange(321.62,324.93,.61):
        m.box((x,(50.622+Y(x))*.5,Z+.001),(.006,Y(x)-50.663,.004),'Reveals')
def landing(w):
    m=Surface();n=Module()
    # Cap the open end and the gap where each sloped flight meets the deck.
    cheek(m,n)
    for a,b in [((321.48,50.57),(321.48,52.011)),((321.48,52.011),(321.899,52.077)),((325.483,52.561),(326.546,52.559)),((327.006,45.916),(327.05,48.674)),((325.085,45.916),(327.006,45.916))]:
        guard(m,n,a,b,Z)
    # The bridge steel bears on a reinforced crosshead in front of the lift.
    m.box((324.68,49.518,11.137),(4.078,.773,.439),'Cladding',.024)
    leg(m,n,325.824,49.561,11.116,5.1,.389,12)
    leg(m,n,322.978,49.561,11.116,5.1,.389,12)
    for x in [323.49,325.287]:
        m.tube((x,49.556,11.024),(322.965 if x<324 else 325.847,49.556,10.352),.089,'Cladding',10)
    # Overhead link from the lift at Riverside Terrace level. The old top now meets
    # the accessible deck instead of an impossible 6.7 metre descent through it.
    slab(m,n,(325.009,42.963),(336.744,47.724),8.356,.362)
    slab(m,n,(332.886,47.705),(337.162,53.667),8.353,.376)
    for a,b in [((325.197,43.046),(336.662,43.046)),((325.172,47.623),(332.934,47.623)),((325.195,45.783),(325.195,47.623)),((332.974,47.63),(332.974,49.52)),((332.974,49.52),(335.169,49.849)),((335.367,53.47),(339.934,54.413)),((336.651,43.052),(336.651,45.614)),((325.184,43.048),(325.184,43.347))]:
        guard(m,n,a,b,8.365)
    for x in [327.55,332.327,335.438]:
        leg(m,n,x,44.151,8.036,5.093,.239,8)
        m.box((x,45.309,7.91),(.312,4.656,.243),'Cladding',.014)
        m.box((x,46.689,7.786),(.223,.897,.056),'Canopy light',.014)
    for a,b,z in [(326.291,44.172,8.356),(329.247,44.172,8.356),(332.321,44.172,8.356),(335.142,44.172,8.356)]:
        m.box((a,b+1.17,z+.002),(.029,4.631,.006),'Reveals')
    w.add(DECK,m,n)
def views(w):
    for i,(eye,at,fov)in enumerate([((316.441,72.684,6.811),(323.786,57.105,10.314),74),((321.108,70.41,6.719),(323.774,56.354,10.952),68),((317.715,52.33,6.767),(324.121,45.474,9.001),78),((331.175,60.179,6.941),(325.125,48.171,9.269),74),((323.536,51.35,13.489),(321.575,67.67,5.837),79),((324.202,49.631,13.494),(337.102,51.927,9.22),77),((339.37,51.825,10.029),(326.047,51.247,12.519),80),((335.47,46.824,10.013),(325.782,44.555,10.041),75),((317.27,43.447,6.756),(323.513,44.604,8.064),64),((321.69,44.431,6.662),(323.911,44.35,6.38),72)]):
        for sky in ([1,3,5] if i in (0,2,8)else[1]):
            w.cameras.append(J.view(7700+i,eye,at,fov,sky))
def build(w):
    w.p.credit+=REF
    w.p.notes+=['The access survey describes two distinct descents. Queen’s Walk 3 × 14, terrace 2 × 12. The original bridge centre was offset from OSM. The adapted landings join that deck without moving the river walkway.']
    unweave(w)
    for profile in RUNS:run(w,profile)
    landing(w);views(w)
if __name__=='__main__':
    w=Repair('Landings')
    build(w)
    if 'car'in sys.argv:
        import liftwork
        liftwork.build(w)
    w.save('FlightDeck')
