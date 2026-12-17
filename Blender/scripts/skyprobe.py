"""Project selected highlights in plate 11 back into the radiance panorama for W4."""
import bpy,sys,numpy as np
from math import sin,cos,tau,atan2,hypot,pi
from pathlib import Path
from mathutils import Vector,Euler
ROOT=Path(__file__).resolve().parents[1]
def wp(x,y,z):
 a=-.0184
 return Vector((-37.+x*cos(a)-y*sin(a),-338.32+x*sin(a)+y*cos(a),10.57-1.82*(x/124.5)**2+z))
start=wp(68,10,1.811)
view=(wp(-170,5,22)-start).to_track_quat('-Z','Y')
im=bpy.data.images.load(str(ROOT/'assets'/'kloppenheim_07_puresky_hdri.hdr'))
w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a)
a=a.reshape(h,w,4)[:,:,:3].mean(axis=-1);M=Euler((0.,0.,1.98)).to_matrix()
print('ENV',w,h,'peak',a.max(),'50-95-99-99.9-99.99-99.999',np.percentile(a[h//2:],[50,95,99,99.9,99.99,99.999]),flush=True)
for x,y in [(1587,282),(1592,222),(1642,411),(1336,228)]:
 p=M@(view@Vector(((x/3840.-.5)*36,((1080-y)/3840.+.035)*36,-34)))
 u=int((.5-atan2(p.y,p.x)/tau)*w);v=int((.5+atan2(p.z,p.xy.length)/pi)*h)
 z=a[v-5:v+6,u-5:u+6]
 print('SAMPLE',x,y,u,v,'sky',round(float(a[v,u]),4),'peak',round(float(z.max()),4),'centre',np.unravel_index(z.argmax(),z.shape),'median',round(float(np.median(z)),4),flush=True)

