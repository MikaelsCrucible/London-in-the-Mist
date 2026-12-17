import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Player scale in metres. Tailoring is authored in local actor space, +X forward."""
from exterior import *
import pack as pk
from contextlib import contextmanager
from scipy.interpolate import PchipInterpolator
from math import acos,asin,atan,sqrt
# The existing scanned head keeps its photographic UVs at channel 0 and fabric=0.
SHELL,SEAM,THREAD,LINER,KNIT,HORN,LEATHER,WOOL,BUCKLE,GLOVES,SOLE,SKIN,HAIR,STRAND,BROW,LID,IRIS,PUPIL,SCLERA,HIGHLIGHT,MOUTH,NOSTRIL,FRONT,SOLEEDGE,INKSTITCH,SOLELIGHT,UNDERCOLLAR,SOCK=range(2,30)
COAT,LEFT,RIGHT,LEG_L,LEG_R,SHOE_L,SHOE_R,HEAD=range(8)
def arm(s):return LEFT if s>0 else RIGHT
def lower(s):return LEG_L if s>0 else LEG_R
def foot(s):return SHOE_L if s>0 else SHOE_R
def soft(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)
class Suit(Surface):
    def __init__(self):
        super().__init__()
        self.joint=COAT;self.tags=[];self.roles=[]
    @contextmanager
    def rig(self,n):
        old=self.joint;self.joint=n
        try:yield
        finally:self.joint=old
    def poly(self,pts,face,mat,shade=0.,pane=None,smooth=0):
        org=self.used
        super().poly(pts,face,'Clothes • man-in-winter-coat',shade,pane,smooth)
        if self.used>org:
            self.tags.extend([int(mat)]*(self.used-org))
            self.roles.extend([self.joint]*(self.used-org))
    def shapes(self):
        b=self.block()
        assert len(self.tags)==len(b['p'])
        assert len(self.roles)==len(b['p'])
        return b,np.array(self.tags,'i'),np.array(self.roles,'i')
def loft_curve(rows,step=2):
    return PchipInterpolator(np.arange(len(rows)),rows)(np.linspace(0,len(rows)-1,(len(rows)-1)*step+1))
def pearl(m,pt,r,mat,n=12,k=6):
    # Smooth normals matter more than extra straight facets on tiny buttons.
    x,y,z=pt
    weave(m,[[(x+r[0]*cos(a)*cos(t),y+r[1]*sin(a)*cos(t),z+r[2]*sin(t))for a in np.arange(n)*tau/n]for t in np.linspace(-1.539,1.539,k)],mat)
def seam(m,path,r=.0011,mat=THREAD,closed=False,sides=5):
    v=np.array(path)
    if closed and np.linalg.norm(v[0]-v[-1])<1.e-7:v=v[:-1]
    thread(m,v,r,mat,sides,closed)
def line(m,pts,r,mat=THREAD,n=5,k=3):
    thread(m,loft_curve(pts,k),loft_curve(r,k) if isinstance(r,(tuple,list))else r,mat,n)
def ring(m,center,u,v,r,col,n=18,members=5):
    seam(m,[np.array(center)+np.array(u)*cos(a)+np.array(v)*sin(a)for a in np.arange(n)*tau/n],r,col,True,members)
def button(m,pt,norm,r=.0105,mat=HORN):
    d=np.array(norm,'d')
    d/=np.linalg.norm(d)
    u=np.cross(d,np.eye(3)[np.argmin(np.abs(d))]);u/=np.linalg.norm(u)
    v=np.cross(d,u)
    pt=np.asarray(pt)
    m.tube(pt-.003*d,pt+.001*d,r*.58,INKSTITCH,9)
    m.tube(pt,pt+.003*d,r,mat,15,r*.94)
    ring(m,pt+.003*d,u*r*.79,v*r*.79,r*.127,mat,15,5)
    for h in (-1,1):
        a=pt+.00346*d+h*u*r*.197
        m.tube(a-r*v*.27,a+r*v*.27,r*.068,THREAD,5)
        for s in [-1,1]:m.tube(a+v*r*.257*s-.0006*d,a+v*r*.257*s-.00013*d,.0011,SOLE,6)
def drape(m,pts,col,flip=False,close=False,hem=True):
    # Small tailored panels have a dark lining and a rolled lip. No floating single-sided fabric.
    v=np.array(pts)
    weave(m,v,col,close,flip)
    n=np.cross(np.gradient(v,axis=1),np.gradient(v,axis=0))*(-1 if flip else 1)
    n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1.e-12)
    back=v-n*.0031
    weave(m,back,UNDERCOLLAR,close,not flip)
    edges=[(v[0],back[0]),(v[-1],back[-1])]
    if not close:edges.extend([(v[:,0],back[:,0]),(v[:,-1],back[:,-1])])
    for i,(a,b) in enumerate(edges):
        weave(m,[a,b],SEAM,close,(i in (0,3))!=flip)
        if hem:seam(m,a,.00175,SEAM,close)
def stripe(m,axis,lo,hi,width,colour,sub=17):
    a=[axis(u,-width*.5)for u in np.linspace(lo,hi,sub)]
    b=[axis(u, width*.5)for u in np.linspace(lo,hi,sub)]
    weave(m,[a,b],colour,False)
