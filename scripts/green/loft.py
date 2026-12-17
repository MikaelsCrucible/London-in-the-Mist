import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Local smooth surfaces. No edits to the static survey provider."""
from core import *
class Surface(Module):
    def __init__(self):
        super().__init__();self.spans=[];self.coats=[]
    def coat(self,hexcode):
        # A 12-bit sRGB chip carried in an exactly representable binary16 UV.
        # Reserve the four positive exponents above the room numbers on solids.
        return Chip(self,hexcode)
    def skin(self,p,f,col,shade=0.,smooth=True):
        base=self.face
        self.poly(p,np.array(f,dtype='i'),col,shade)
        if smooth:self.spans.append((self.used-len(p),len(p),base,self.face))
    def block(self):
        b=super().block();pts=b['p'].astype('d')
        for base,n,i,j in self.spans:
            f=b['f'][i:j];p=pts[f]
            norm=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
            norm/=np.maximum(1.e-12,np.linalg.norm(norm,axis=1,keepdims=True))
            q=np.zeros((n,3))
            for k in range(3):
                e=p[:,k-2]-p[:,k];v=p[:,k-1]-p[:,k]
                w=np.arctan2(np.linalg.norm(np.cross(e,v),axis=1),(e*v).sum(1))
                np.add.at(q,f[:,k]-base,norm*w[:,None])
            q/=np.maximum(1.e-12,np.linalg.norm(q,axis=1,keepdims=True))
            b['n'][i:j]=np.rint(q[f-base]*32767).astype('i2')
        if self.coats:
            paint=b.setdefault('fabric',np.zeros(self.used,'f'))
            for i,j,code in self.coats:paint[i:j]=code
        return b
class Chip:
    def __init__(self,m,dye):
        self.m=m
        if len(dye)>3:dye=''.join('%x'%round(t/17) for t in bytes.fromhex(dye.strip('#')))
        a=int(dye,16)
        assert 0<=a<4096
        self.code=(1024+(a%1024))*2**(1+(a//1024))
    def __enter__(self):self.first=self.m.used
    def __exit__(self,*exc):self.m.coats.append((self.first,self.m.used,self.code))
@lru_cache(None)
def strips(rows,cols,closed=True):
    a=np.arange(rows*cols,dtype='i').reshape(rows,cols)
    q=np.roll(a,-1,axis=1)
    if not closed:a=a[:,:-1];q=q[:,:-1]
    f=np.stack([a[:-1],q[:-1],q[1:],a[:-1],q[1:],a[1:]],axis=-1)
    return f.reshape(-1,3)
def weave(m,rows,col,closed=True,flip=False,shade=0.,smooth=True):
    p=np.array(rows);h,w,_=p.shape;f=strips(h,w,closed)
    if flip:f=f[:,::-1]
    if isinstance(m,Surface):m.skin(p.reshape(-1,3),f,col,shade,smooth)
    else:m.poly(p.reshape(-1,3),f,col,shade)
def lathe(m,x,y,rz,col,n=24,stretch=(1,1),offset=0.,smooth=False):
    rings=[[(x+stretch[0]*r*cos(v*tau/n+offset),y+stretch[1]*r*sin(v*tau/n+offset),z)for v in range(n)]for r,z in rz]
    weave(m,rings,col,smooth=smooth)
def thread(m,pts,r,col,n=8,closed=False):
    # Parallel-transport frame along a bent tube. Start and end can have round finials.
    p=np.array(pts,'d')
    v=np.roll(p,-1,0)-np.roll(p,1,0)
    if not closed:v[0]=p[1]-p[0];v[-1]=p[-1]-p[-2]
    v/=np.maximum(1.e-10,np.linalg.norm(v,axis=1,keepdims=True))
    u=np.eye(3)[np.argmin(np.abs(v[0]))];rings=[]
    for j,d in enumerate(v):
        u=u-d*np.dot(d,u);u/=max(1.e-9,np.linalg.norm(u));w=np.cross(d,u)
        size=r[j]if isinstance(r,(list,tuple,np.ndarray))else r
        rings.append([p[j]+size*(u*cos(k*tau/n)+w*sin(k*tau/n))for k in range(n)])
    if closed:rings.append(rings[0])
    weave(m,rings,col)
def loop(m,x,y,z,w,h,r,col,n=24,th=7):
    thread(m,[(x+w*cos(k*tau/n),y,z+h*sin(k*tau/n))for k in range(n)],r,col,th,True)
