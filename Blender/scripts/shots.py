"""Metric camera book • local British National Grid with AOD heights.
A shot is a trajectory in XYZ + optical axis + physical lens. No image-plane motion.
Film time is at 24 frames/s. The separate 10 s Whitehall pass starts on frame 1.
"""
from math import sin,cos,tau,pi,atan2,hypot
import numpy as np
import levels
FILM='Film • After the rain'
STREET='Walk • Parliament Street'
# first, last, world, chapter
CHAPTERS=[
 (1,144,1,'17A.2    /    Looking upstream'),
 (145,264,1,'The near rim'),
 (265,408,1,'Across to County Hall'),
 (409,552,1,"From the Queen’s Walk"),
 (553,696,1,'The middle arch'),
 (697,804,3,'Anston stone'),
 (805,912,3,'The quarter dial'),
 (913,1032,3,'Parliament Street'),
 (1033,1152,4,'Charing Cross'),
 (1153,1272,4,'Late boat'),
 (1273,1440,4,'148    /    Camberwell Green'),
 (1441,1584,5,'The river after dark')]
FPS=24
def lerp(a,b,t):return a+(b-a)*t
def mix(p,q,t):return tuple(lerp(a,b,t) for a,b in zip(p,q))
def rel(o,a,x,y,z):
 return (o[0]+x*cos(a)-y*sin(a),o[1]+x*sin(a)+y*cos(a),z)
def wp(x,y,k=1.806):return rel((-37.,-338.32),-.0184,x,y,10.57-1.82*(x/124.5)**2+k)
def jp(x,y,k=1.7):return rel((-107.8,305.52),-.43465,x,y,11.82+k)
def ep(x,y,k):return rel((102.31,-56.93),-.102,x,y,75.18+k)
def street(x,y,z):
 u,v,h=rel((-320.593,-209.934),-1.598,x,y,5.12+z)
 return (u,v,h+levels.ground(u,v))
def framepose(p,q,lens,shift=0.,roll=0.):
 dx,dy,dz=tuple(b-a for a,b in zip(p,q))
 return (tuple(p),atan2(dy,dx),atan2(dz,hypot(dx,dy)),lens,shift,roll)
def human(f):
 # Filtered gait on a gimbal. Film cameras remain level with the architectural horizon.
 a=f/24*tau*.919
 return .0128*sin(a)+.003*sin(2*a+.331),.0089*cos(2*a)+.0043*sin(a*.491)
def quarter(p0,p1,p2,p3,t):
 return tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3))
def pub(f):
 # Walk south on Parliament St, take the left at Derby Gate and look back at the steps.
 t=(f-1)/239
 pts=[(-7.146,-2.988,10.4,4.1),(-5.632,-2.782,20.8,6.1),(-4.091,-2.591,24.3,6.6),(-2.591,-2.446,30.7,5.9),(-1.112,-2.354,39.9,3.1),(.364,-2.371,56.4,1.3),(1.812,-2.414,81.3,3.2),(3.248,-2.169,109.3,6.8),(4.422,-1.303,136.1,8.4),(4.934,.046,163.3,7.1),(5.094,1.524,191.2,4.9),(5.116,2.988,215.6,4.4),(5.074,4.49,230.6,5.3),(5.071,5.954,237.5,5.9)]
 s=t*11;i=min(10,max(0,int(s)))
 x,y,b,pitch=quarter(*pts[i:i+4],s-i)
 dx,dz=human(f)
 yaw=b*pi/180-1.598
 return (street(x-dx*sin(b*pi/180),y+dx*cos(b*pi/180),1.711+dz),yaw,pitch*pi/180,21.5,.037,.00038*sin(f*.236))
def pose(n,f):
 a,b,w,_=CHAPTERS[n-1]
 t=(f-a)/(b-a)
 e=t*t*(3-2*t);u=.75*t+.25*e
 dx,dz=human(f)
 if n==1:
  p=jp(69.82863193+8.206*e,-2.22228784-23.317*(.224*t+.776*e),1.70+5.275*e+1.423*u)
  return framepose(p,mix((-14.78,-361,51.62),(6.13,-311,49.877),u),23.1+.818*e,.041)
 if n==2:
  # Track a levelling pod, not a rotating local point on the shell.
  theta=12*tau/32-(f-1)*tau/43200
  h,k=62.77*sin(theta),62.77*cos(theta)
  p=ep(-11.216-3.663*sin(pi*.83*u),h-10.334+19.818*u,k-1.941+5.165*u)
  return framepose(p,ep(-1.961,h+1.414-2.835*u,k+.683),28.25,.012)
 if n==3:
  p=wp(-74.28+8.641*t,11.628+.132*sin(pi*t)+dx,1.805+dz)
  return framepose(p,mix((116,-132,30.176),(109.224,-139.79,30.9),u),29.5+.362*e,.074)
 if n==4:
  y=-152.56-4.418*t;x=107.42+.11*(y+154.92)+dx
  return framepose((x,y,6.822+dz),mix((-177,-405,21.41),(-211,-395,21.02),e),34.5,.053)
 if n==5:
  p=(-38.84+4.291*t,-296.12-71.42*t,2.467-.334*sin(pi*t)+.048*sin(t*pi*4))
  return framepose(p,mix((-44,-529,18.767),(-198,-645,27.604),e),23.7,.029,.0019*sin(2*pi*t))
 if n==6:
  p=mix((-26,-559,13.41),(-37.3,-507,20.42),u)
  return framepose(p,mix((-200,-465,34.31),(-209,-436,32.87),u),29,.065)
 if n==7:
  p=mix((-279.12,-404.3,54.33),(-250.93,-423.061,67.49),u)
  return framepose(p,(-229.61,-359.71,61.48),66,.021)
 if n==8:
  p=(-363.726+.721*t+dx,-31.26-7.527*t)
  return framepose((*p,6.832+levels.ground(*p)+dz),mix((-328,-245,14.3),(-341,-313,16.12),u),36,.077)
 if n==9:
  p=jp(185.708+39.982*u,65.306+13.317*u,21.668+12.431*u)
  return framepose(p,jp(149.419+43.351*t,28.438,4.751),39,.018)
 if n==10:
  p=mix((-29.27,-243.314,5.735),(-32.01,-292.158,3.196),u)
  return framepose(p,mix((-1.73,-335.619,5.999),(1.662,-329.231,5.762),u),35.5,.035)
 if n==11:
  p=wp(34.627-9.031*t,10.188+dx+.024*sin(pi*t),1.804+dz)
  return framepose(p,wp(-187.451,9.463-5.96*e,22.6),30,.048)
 if n==12:
  p=mix((-96.16,198.04,42.763),(-64.4,164.312,72.413),u)
  return framepose(p,mix((24.13,-260.433,41.315),(19,-232.7,32.18),e),21.73,.011)
 raise IndexError(n)
def sequence():
 for n,(a,b,w,name) in enumerate(CHAPTERS,1):
  for f in range(a,b+1):yield n,f,pose(n,f)
 for f in range(1,241):yield 13,f,pub(f)

