# Metric modelling tools. Each batch is one editable mesh with material slots.
import bpy,sys,os,random,time,pickle,math,collections,re,json
from pathlib import Path
from math import pi,tau,cos,sin,tan,atan2,hypot,sqrt,radians,degrees,exp,floor,ceil
from mathutils import Vector as V, Matrix as M,Euler
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
os.chdir(ROOT)
sys.path.append(str(ROOT/'tools/py/Lib/site-packages'))
import shapely as sh, mapbox_earcut as ear
from shapely.geometry import box as rect, Polygon,Point,LineString
from shapely.geometry.polygon import orient
t0=time.time()
def log(*a):print('STUDIO %6.1fs'%(time.time()-t0),*a,flush=True)
def run(script):exec(compile(Path('scripts',script+'.py').read_text(encoding='utf8'),script+'.py','exec'),globals())
def param(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
stage=int(param('--stage','3'))
random.seed(879)
R=random.random;U=random.uniform;choose=random.choice
bpy.ops.wm.read_factory_settings(use_empty=True)
B=bpy.data;S=bpy.context.scene;S.name='THAMES  |  Westminster'
S.unit_settings.system='METRIC';S.unit_settings.scale_length=1.0
S.render.fps=24;S.frame_end=1584
S['Grid']='EPSG:27700 • E 530500 + X / N 180000 + Y / elevation AOD'
S['Survey']='© OpenStreetMap contributors • openstreetmap.org/copyright | Environment Agency 2022 • OGL v3'
bpy.context.preferences.filepaths.save_version=0
geo=pickle.load(open('build/city.bin','rb'))
buildings={i:(t,g,v) for i,t,g,v in geo['buildings']}
river=geo['river']
def polys(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':yield g
 elif hasattr(g,'geoms'):
  for f in g.geoms:yield from polys(f)
def lines(g):
 if g.geom_type in ('LinearRing','LineString'):yield g
 elif hasattr(g,'geoms'):
  for f in g.geoms:yield from lines(f)
def clamp(x,a=0,b=1):return min(max(x,a),b)
def lerp(a,b,t):return a+(b-a)*t
def vec(q):return V(q).to_3d()
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
def pz(p,z=0):return V((p[0],p[1],z))
def angle(v):return atan2(v[1],v[0])
def unit(a):return V((cos(a),sin(a),0))
def ring(n,phase=0):return [tau*j/n+phase for j in range(n)]
def seq(n):return (j/n for j in range(n+1))
def chain(q):return zip(q,q[1:])
def grid(a,b,n):return [lerp(a,b,j/n) for j in range(n+1)]
def centre(g):return vec(g.centroid.coords[0])
def rgb(h):
 if not isinstance(h,str):return tuple(h)
 return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))
C={};mats={}
def col(k):
 if not isinstance(k,str):return k
 if k in C:return C[k]
 c=B.collections.new(k.split('/')[-1]);C[k]=c
 (col(k.rsplit('/',1)[0]) if '/' in k else S.collection).children.link(c)
 return c
def ob(name,data,group,pos=None,ang=0,parent=None):
 o=B.objects.new(name,data);col(group).objects.link(o)
 if parent:o.parent=parent
 if pos is not None:o.location=vec(pos)
 if ang:o.rotation_euler.z=ang
 if data==None:o.empty_display_type='PLAIN_AXES';o.empty_display_size=.5
 return o
def clone(o,group,p,ang=0,scale=1,parent=None):
 a=ob(o.name,o.data,group,p,ang,parent)
 a.scale=(scale,)*3 if type(scale) in (int,float) else scale
 return a
def tween(o,path,keys,linear=True):
 for f,v in keys:
  setattr(o,path,v);o.keyframe_insert(path,frame=f)
 if linear:
  for c in o.animation_data.action.fcurves:
   if c.data_path==path:
    for k in c.keyframe_points:k.interpolation='LINEAR'
 return o
class Mesh:
 def __init__(self):
  self.v=[];self.f=[];self.mi=[];self.slots={};self.smooth=[];self.reset()
 def reset(self,p=(0,0,0),a=0):
  self.p=vec(p);self.u=unit(a);self.w=Z.cross(self.u);self.active=bool(self.p.length or a);return self
 def at(self,p):
  return self.p+self.u*p[0]+self.w*p[1]+Z*p[2] if self.active else V(p)
 def add(self,pts,fs,m,s=False):
  j=len(self.v)
  if self.active:
   x,y,z=self.p;c,d,_=self.u;self.v.extend((x+c*a-d*b,y+d*a+c*b,z+e) for a,b,e in pts)
  else:self.v.extend(pts)
  pos=len(self.f)
  self.f.extend(tuple(i+j for i in f) for f in fs)
  n=len(self.f)-pos;self.mi.extend([self.slots.setdefault(m,len(self.slots))]*n)
  if s:self.smooth.extend(range(pos,pos+n))
 def face(self,q,m):self.add(q,[range(len(q))],m)
 def box(self,p,size,m,a=0):
  x,y,z=p;u,w,h=(t*.5 for t in size)
  if a:
   c,d=cos(a),sin(a);vs=[(x+c*i-d*j,y+d*i+c*j,z+k) for k in (-h,h) for i,j in ((-u,-w),(u,-w),(u,w),(-u,w))]
  else:vs=[(x-u,y-w,z+k) if idx==0 else (x+u,y-w,z+k) if idx==1 else (x+u,y+w,z+k) if idx==2 else (x-u,y+w,z+k) for k in (-h,h) for idx in range(4)]
  self.add(vs,cube,m)
 def rod(self,a,b,r,m,n=8,r2=None,s=True,caps=True,phase=0):
  a,b=V(a),V(b);axis=(b-a).normalized()
  if axis.length<.01:return
  u=axis.cross(Z if abs(axis.z)<.94 else Y).normalized();w=axis.cross(u)
  rad=[u*cos(t)+w*sin(t) for t in ring(n,phase)]
  if r2==None:r2=r
  pts=[a+q*r for q in rad]+[b+q*r2 for q in rad]
  self.add(pts,side(n),m,s)
  if caps:
   j=len(self.v)-2*n;self.f.extend((tuple(range(j+n-1,j-1,-1)),tuple(range(j+n,j+2*n))))
   self.mi.extend([self.slots[m]]*2)
 def cyl(self,p,r,h,m,n=12,r2=None,**kw):
  self.rod(V(p)-Z*(h/2),V(p)+Z*(h/2),r,m,n,r2,**kw)
 def path(self,pts,r,m,n=6,s=True):
  if len(pts)<2:return
  q=list(map(V,pts));u=None;vs=[];fs=[]
  for j,p in enumerate(q):
   t=(q[min(len(q)-1,j+1)]-q[max(0,j-1)]).normalized()
   if u is None or abs(t.dot(u))>.97:u=t.cross(Z if abs(t.z)<.94 else Y).normalized()
   w=t.cross(u).normalized();u=w.cross(t)
   vs.extend(p+(u*cos(a)+w*sin(a))*r for a in ring(n))
   if j:fs.extend(tuple(i+n*(j-1) for i in f) for f in side(n))
  self.add(vs,fs,m,s)
 def hoop(self,p,r,t,m,axis=Z,n=32,k=6):
  w=V(axis).normalized();u=w.cross(Z if abs(w.z)<.94 else Y).normalized();v=w.cross(u)
  pts=[V(p)+r*(u*cos(a)+v*sin(a)) for a in ring(n)]
  self.path(pts+[pts[0]],t,m,k)
 def beam(self,a,b,w,h,m):
  a,b=V(a),V(b);d=(b-a).normalized();cross=d.cross(Z if abs(d.z)<.9999 else Y).normalized()
  e=d.cross(cross)*(h/2);f=cross*(w/2)
  self.add([q+offset for q in (a,b) for offset in (-e-f,-e+f,e+f,e-f)],cube,m)
 def ell(self,p,s,m,n=12,k=7):
  pts=[(p[0]+s[0]*cos(t)*cos(a),p[1]+s[1]*cos(t)*sin(a),p[2]+s[2]*sin(t)) for t in grid(-1.569,1.569,k) for a in ring(n)]
  self.add(pts,[tuple(i+j*n for i in f) for j in range(k) for f in side(n)],m,True)
 def prism(self,g,lo,hi,m,roof=None,step=None):
  for poly in polys(g):
   poly=orient(poly)
   if poly.area<.0001:continue
   v=[];ends=[];walls=[]
   for loop in [poly.exterior,*poly.interiors]:
    j=len(v);v.extend(list(loop.coords)[:-1]);k=len(v);ends.append(k)
    walls.extend((i,i+1 if i<k-1 else j) for i in range(j,k))
   if len(v)<3:continue
   idx=ear.triangulate_float64(np.asarray(v,dtype='d'),np.asarray(ends,dtype='uint32')).reshape(-1,3).tolist()
   top=[(x,y,hi(x,y) if callable(hi) else hi) for x,y in v]
   if lo is not None:
    bot=[(x,y,lo(x,y) if callable(lo) else lo) for x,y in v];n=len(v)
    self.add(bot+top,[(a,b,b+n,a+n) for a,b in walls]+[(c,b,a) for a,b,c in idx],m)
    j=len(self.v)-n
    self.f.extend((a+j,b+j,c+j) for a,b,c in idx)
    self.mi.extend([self.slots.setdefault(roof or m,len(self.slots))]*len(idx))
   else:self.add(top,idx,roof or m)
 def finish(self,name,group,pos=None,ang=0,parent=None,bev=0):
  if not self.f:return None
  me=B.meshes.new(name)
  me.from_pydata(self.v,[],self.f)
  for key in self.slots:me.materials.append(mats[key] if isinstance(key,str) else key)
  me.polygons.foreach_set('material_index',np.array(self.mi,dtype='i'))
  if self.smooth:
   sm=np.zeros(len(self.f),dtype=bool);sm[self.smooth]=True;me.polygons.foreach_set('use_smooth',sm)
  me.update()
  a=ob(name,me,group,pos,ang,parent)
  if bev:
   b=a.modifiers.new('Machined bevel','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE';b.harden_normals=True
  return a
cube=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
from functools import lru_cache
@lru_cache(None)
def side(n):return [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
def label(txt,loc,size,mat,group,name=None,rot=(pi/2,0,0),align='CENTER',depth=.002,parent=None):
 c=B.curves.new(name or txt[:30],'FONT');c.body=txt;c.size=size;c.align_x=align;c.align_y='CENTER';c.extrude=depth;c.resolution_u=4;c.materials.append(mats[mat])
 o=ob(c.name,c,group,loc,parent=parent);o.rotation_euler=rot;return o
def camera(name,loc,target,lens=36,shift=0,group='00   VIEWFINDER'):
 d=B.cameras.new(name);o=ob(name,d,group,loc);d.lens=lens;d.clip_start=.06;d.clip_end=32000 if stage>=11 else 9000;d.shift_y=shift;d.display_size=.5
 o.rotation_euler=(vec(target)-vec(loc)).to_track_quat('-Z','Y').to_euler()
 return o
def light(name,kind,pos,power,color,group='01   ATMOSPHERE'):
 d=B.lights.new(name,kind);d.color=rgb(color);d.energy=power;return ob(name,d,group,pos)
log('Loaded',len(buildings),'OSM shells')

