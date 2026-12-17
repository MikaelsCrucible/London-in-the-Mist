import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Hand-drawn metalwork. All figures, ribs and scrolls are constructed as solids."""
from handwork import *
from loft import Surface,thread,loop,lathe,weave
from scipy.interpolate import PchipInterpolator as Pchip

def disk(m,x,y,z,rx,rz,material,n=20):
    p=[(x,y,z)]+[(x+rx*cos(v*tau/n),y,z+rz*sin(v*tau/n))for v in range(n)]
    m.poly(p,np.array([(0,j+1,(j+1)%n+1) for j in range(n)],'i'),material)
def orb(m,x,y,z,rx,ry,rz,material,n=20,k=11):
    a=np.linspace(-pi*.493,pi*.493,k)
    lathe(m,x,y,[(rx*cos(t),z+rz*sin(t)) for t in a],material,n,(1.,ry/rx),smooth=True)
def pierce(m,path,y,d,material):
    """Convex or concave relief in the vertical plane."""
    import shapely as sh
    from shapely.geometry.polygon import orient
    g=sh.Polygon(path)
    assert g.is_valid,path
    for v in sh.get_parts(sh.constrained_delaunay_triangles(g)):
        pts=list(orient(v,1.).exterior.coords)[:3]
        m.poly([(x,y,z)for x,z in pts],np.array([[0,1,2]],'i'),material)
        if d:m.poly([(x,y+d,z)for x,z in pts],np.array([[2,1,0]],'i'),material)
    if d:
        p=np.array(orient(g,1.).exterior.coords)[:-1]
        weave(m,[[(x,s,z) for x,z in p]for s in (y,y+d)],material,flip=True,smooth=False)
def swept(m,knots,material,n=15,k=27,flat=1.,spines=0):
    """Form a tapered body around a smooth centre line in a vertical plane."""
    knots=np.array(knots,'d')
    r=np.r_[0.,np.linalg.norm(np.diff(knots[:,:2],axis=0),axis=1).cumsum()]
    q=Pchip(r,knots,axis=0)
    t=np.linspace(0,r[-1],k)
    c=q(t);d=q(t,1)[:,:2];d/=np.maximum(1.e-9,np.linalg.norm(d,axis=1)[:,None])
    span=np.stack([d[:,1],np.zeros(k),-d[:,0]],axis=1)
    front=np.array([0.,-1.,0.])
    centre=c[:,[0,1,1]].copy();centre[:,1]=0
    a=np.arange(n)*tau/n
    rings=centre[:,None,:]+np.maximum(.00055,c[:,2,None,None])*(span[:,None,:]*np.cos(a)[None,:,None]+front*flat*np.sin(a)[None,:,None])
    weave(m,rings,material,flip=True)
    if spines:
        for j in range(1,n//2+1,max(1,n//spines)):
            thread(m,rings[1:-1,j,:],np.minimum(.006,c[1:-1,2]*.08),'Gold',5)
    return rings

def hippocampus(m,u,y,z,mir=1):
    # A pair of narrow, ridged seahorses, as mounted on the walls above the aquarium.
    # Body runs tail to head so that the dorsal strip follows the outside of the turn.
    with basis(m,u,y,z,ang=0 if mir>0 else pi):
        for h in [.49,1.053,1.584]:
            m.tube((0,-.033*mir,h),(0,.42*mir,h),.024,'Tarnished copper',9)
            m.tube((0,.355*mir,h),(0,.4*mir,h),.054,'Old gilt',13)
        spine=[(.166,.327,.004),(.188,.236,.012),(.174,.108,.025),(.11,.039,.031),(.018,.025,.039),(-.068,.072,.042),(-.109,.197,.045),(-.081,.339,.051),(-.035,.537,.067),(.002,.728,.092),(.022,.916,.147),(-.013,1.068,.18),(-.078,1.197,.146),(-.116,1.369,.088),(-.088,1.487,.092),(.016,1.541,.111),(.113,1.519,.093),(.159,1.47,.062),(.215,1.447,.041),(.321,1.4,.031),(.334,1.381,.042)]
        with m.coat('b28b4f'):rings=swept(m,spine,'New gilt',22,68,.713,11)
        for j in range(9,56,3):
            thread(m,rings[j]*[1,1.013,1],.0051 if j<32 else .0069,'Old gilt',5,True)
        for j in range(18,47,3):
            p=rings[j,11];b=p+[-.029,0,.034]
            m.tube(p,b,.012 if j<30 else .019,'Gilt',6,.002)
        for side in [-1,1]:
            orb(m,.097,side*.062,1.531,.027,.019,.028,'Gilt',12,6)
            orb(m,.101,side*.079,1.534,.01,.006,.011,'Tarnished copper',9,5)
        for j in range(6):
            p=(-.115+j*.031,0,1.499+j*.012)
            m.tube(p,(p[0]-.042,0,p[2]+.13+.027*cos(j)),.031,'New gilt',7,.004)
        pierce(m,[(-.181,1.119),(-.268,1.206),(-.331,1.039),(-.264,.958),(-.145,.951)],-.018,.033,'Old gilt')
        for j in range(6):
            m.tube((-.12,-.021,1.+.02*j),(-.289+.006*j,-.02,.983+j*.039),.006,'Gilt',5)
        m.tube((.305,0,1.409),(.344,0,1.389),.041,'Gilt',11,.043)

def aquatic(m,x,y,z,w,h,seed,title=''):
    """Original mosaic lettering and fish silhouettes. No third-party artwork."""
    r=Random(seed)
    for j in range(12):
        with m.coat(['102d55','0c3a6a','143c70','13436a','1e4a82','1d5180','1a5581','226390','28779c','3993b1','49a7b1','61aeb0'][j]):
            m.box((x,y,z+h*((j+.5)/12-.5)),(w,.013,h/12+.0005),'Enamel')
    for j in range(6):
        u=x+w*r.uniform(-.328,.34);a=z+h*r.uniform(-.352,.032)
        span=w*r.uniform(.041,.141)
        if title and j<1:u=x;a=z-h*.122;span=.26*w
        dye='Civic cream' if j%3==0 else 'Shell' if j%3==1 else 'Marine'
        with basis(m,u,y-.012-j*.002,a,r.uniform(-.25,.2),axis='y'):
            disk(m,0,0,0,span*.747,span*.303,dye,13)
            m.poly([(-span*.467,0.,0.),(-span*.979,0.,span*.359),(-span*.979,0.,-span*.346)],np.array([[0,1,2]],'i'),dye)
            if span>.07:
                disk(m,.377*span,-.002,.063*span,.049*span,.049*span,INK,6)
    for j in range(8):
        u=x+(.345 if j%2==0 else -.366)*w+r.uniform(-.052,.052)*w
        d=r.uniform(.009,.027)*w;loop(m,u,y-.017,z+h*r.uniform(-.343,.293),d,d,.0019,'Dove',10,4)
    if title:
        words(m,title,x,y-.026,z+.267*h,w*.842,min(w*.114,h*.104),IV)
        words(m,'LONDON  AQUARIUM',x,y-.026,z+.162*h,w*.789,min(.065*w,h*.057),IV)

def paving(m,n,width,top,at,steps,tread,mat='Dressed',strip='Tarred iron'):
    # Walk tiles use the same step lips as visible geometry. Keep nosings within riser limits.
    pitch=top/steps
    for j in range(steps):
        z=top-j*pitch
        y=at-tread*(j+.5)
        m.box((0,y,z*.5),(width,tread+.001,z),mat,.006,shade=(j%2)*.016)
        n.box((0,y,(z-.022)*.5),(width,tread+.001,z+.022),'Portland')
        m.box((0,y-tread*.5-.009,z-.033),(width+.016,.034,.062),strip,.004)
        m.box((0,y-tread*.5+.061,z+.001),(width-.018,.046,.004),'Aberdeen granite')
        for u in np.arange(-width*.5+1.1+.17*(j%2),width*.5,1.142):m.box((u,y,z+.002),(.003,tread-.036,.004),'Dull lead')
def handrail(m,x,top,at,n,tread,material='Black bronze'):
    y0=at-.033;y1=at-tread*n+.009
    h=.884
    path=[(x,y0+.361,top+h-.213),(x,y0+.358,top+h-.027),(x,y0+.315,top+h),(x,y0,top+h),(x,y1,h+top/n),(x,y1-.326,h+top/n),(x,y1-.356,h+top/n-.03),(x,y1-.356,h+top/n-.22)]
    thread(m,path,.029,material,12)
    for j in (0,n-1):
        v=y0-tread*(j+.5);b=top*(1-j/n)
        m.band(x,v,b+.418,.024,.923,material,10)
        m.band(x,v,b+.015,.073,.028,'Steel',14)
        for i in range(4):m.band(x+.051*cos(i*pi/2),v+.051*sin(i*pi/2),b+.034,.006,.012,material,6)
