import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Low chains at the Horse Guards parade-facing court, set onto the existing
compacted ground. No obstacles on the long crossing or outside the local survey."""
from ornament import *
from groundplan import sample,centreline,STORE
import shapely as sh
IRON='Tarred iron'
WEAR='Black bronze'
FOOT='Limestone grey'
h=Facing('Guardhouse forecourt',[-435.38,86.9,3.92],.2286)
def drape(x,y):
    b=h.world(x,y,0)
    z=float(sample(b,'height'))
    assert 3.46<z<4.33,(x,y,z)
    r=np.load(STORE/'rising.npy',mmap_mode='r')
    u,v=np.floor((b[:2]+640)*4).astype('i')
    return np.array([x,y,z+max(.0,float(r[v,u]))-h.p[2]])
def post(m,n,x,y,z,ring):
    with basis(m,x,y,z):
        lathe(m,0,0,[(.063,-.082),(.072,.043),(.062,.076),(.057,.102),(.054,.369),(.046,.692),(.049,.721),
            (.054,.733),(.047,.755),(.045,.806),(.046,.855),(.06,.867),(.061,.888),(.05,.899),(.046,.911),(.007,.927)],IRON,16,smooth=True)
        m.band(0,0,.069,.068,.013,WEAR,16)
        m.band(0,0,.788,.046,.013,'Dull lead',15)
        m.band(0,0,.002,.17,.026,FOOT,11)
        for t in [.71,2.24,3.88,5.33]:
            m.band(.103*cos(t),.103*sin(t),.019,.009,.016,IRON,6)
        if ring:loop(m,0,0,.853,.068,.048,.009,WEAR,14,5)
    n.band(x,y,z+.41,.081,.924,'Portland',7)
def chains(m,n,a,b,sag,j):
    # The oval iron links are swept solids. Adjacent links alternate their planes.
    k=b-a;run=float(np.linalg.norm(k[:2]));yaw=atan2(k[1],k[0])
    count=max(4,round(run/.058))
    with basis(m,*a,yaw):
        for i in range(count):
            t=(i+.5)/count
            w=run/count
            slope=(k[2]-4.*sag*(1.-2*t))/run
            z=.829+k[2]*t-4*sag*t*(1-t)
            length=.729*w*sqrt(1.+slope*slope)
            with basis(m,t*run,0,z,-atan2(slope,1.),axis='y'):
                with basis(m,0,0,0,pi*.5*(i%2)+.18*sin(i*.681+j),axis='x'):
                    loop(m,0,0,0,length,.018,.0059,WEAR if i%8==3 else IRON,10,5)
    with basis(n,*a,yaw):
        for i in range(3):
            t=(i+.5)/3
            height=.822+t*k[2]-sag*4*t*(1.-t)
            n.box((run*t,0,height*.5),(run/3+.008,.037,height),'Portland')
def court(w):
    # Front posts on either side of the walk. Returns stop before the original statuary.
    pos=[[(-1.21,-10.42),(-8.09,-10.42),(-8.09,-28.878),(-3.348,-28.878)],
         [(-1.315,6.31),(-8.09,6.31),(-8.09,28.818),(-3.536,28.818)]]
    r=Random(1684)
    for j,outline in enumerate(pos):
        p=[drape(*outline[0])]
        for p0,p1 in zip(outline,outline[1:]):
            d=np.linalg.norm(np.subtract(p0,p1))
            for v in np.linspace(p0,p1,max(1,round(d/2.84))+1)[1:]:
                p.append(drape(*v))
        for k in range(0,len(p)-1,4):
            q=p[k:k+5]
            f=h.child('Guard court iron %d.%d'%(j,k),*q[0])
            m=Surface();n=Module()
            for ii,(pa,pb) in enumerate(zip(q,q[1:])):
                a=pa-q[0];b=pb-q[0]
                gate=sh.LineString([f.world(*a)[:2],f.world(*b)[:2]])
                dist=sh.distance(gate,centreline())
                assert dist>2.512,(dist,pa,pb)
                post(m,n,*a,bool(ii%2))
                chains(m,n,a,b,r.uniform(.223,.327),ii)
            if len(p)<=k+5:post(m,n,*b,True)
            w.add(f,m,n)
        print('court',j,len(p))
def eyes(w):
    for i,(x,y,ex,ey,ez,el,angle)in enumerate([
        (-21.,.3,2.,.772,5.262,1.674,86),(-11.3,-8.671,-3.321,-21.,2.38,1.423,78),
        (-11.64,6.77,-7.89,6.27,.681,1.193,62),(-15.781,21.96,-.933,23.137,3.077,1.66,76)]):
        w.cameras.append(h.view(6710+i,(*drape(x,y)[:2],drape(x,y)[2]+el),(ex,ey,ez),angle))
    for i,(x,y,angle,az) in enumerate([(-492,74.3,77,68),(-462.,81.,90,238),(-525.,64.,82,98),(-486.28,76.01,73,189)]):
        z=sample([x,y],'height')
        f=Facing('Parade Ground',[x,y,z],-radians(az))
        for sky in [1,5,6]:
            w.cameras.append(f.view(6714+i,(0.,0.,1.689 if i<3 else .919),(0.,14. if i<3 else 1.735,.33 if i!=3 else -.01),angle,sky))
def build(w):
    w.p.credit.extend(['https://www.royalparks.org.uk/visit/parks/st-jamess-park/horse-guards-parade','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.504482%2C-0.128569&heading=336'])
    court(w);eyes(w)
    w.p.notes.append('Dark removable chain posts and buff gravel wear studies. Distances adjusted to leave established crossings open. The expanse of the parade ground is deliberate.')
