# London Eye | local X along spindle, positive toward Jubilee Gardens
G='40   LONDON EYE'
GE=G+'/41   Spindle & A frame'; GR=G+'/42   Driven ring';GP=G+'/43   Stabilised capsules';GD=G+'/44   Boarding'
def pod_mesh():
 m=Mesh()
 # Laminated barrel, ellipsoidal ends and reinforced keel
 def radius(x):return 2.03*sqrt(max(.0001,1-(max(abs(x)-1.35,0)/2.92)**2))
 def pt(x,a,d=0):
  r=radius(x)+d
  return V((x,r*cos(a),r*sin(a)))
 xs=[-4.268,-4.22,-4.13,-3.98,-3.76,-3.48,-3.12,-2.72,-2.3,-1.83,-1.35,0]
 xs+=list(-x for x in reversed(xs[:-1]))
 count=64 if stage>=11 else 32
 if stage>=11:xs=sorted(set(xs+[(x+y)*.5 for x,y in chain(xs) if abs(x+y)>2.71]+[4.27,-4.27]))
 for x0,x1 in chain(xs):
  for j in range(count):
   a,b=j*tau/count,(j+1)*tau/count
   mat='Chassis' if sin((a+b)/2)<-.53 else 'Nickel' if sin((a+b)/2)>.94 and abs(x0)<2 else 'Visor' if stage>=10 else 'Laminated'
   m.add([pt(x0,a),pt(x0,b),pt(x1,b),pt(x1,a)],[(0,1,2,3)],mat,True)
 for x in [-4.12,-3.56,-2.66,-1.27,0,1.27,2.66,3.56,4.12]:
  if stage>=11 and abs(x)>3.57:continue
  m.hoop((x,0,0),radius(x),.038 if x else .052,'Inky',X)
  m.hoop((x,0,0),radius(x)+.035,.017,'Nickel',X)
 for a in [0,.86,pi-.86,pi,pi+.24,pi+.56,tau-.56,tau-.24]:
  xx=xs if stage<11 or a in (0,pi) else [x for x in xs if abs(x)<=3.76]
  m.path([pt(x,a,.015) for x in xx],.046 if a in (0,pi) else .032,'Nickel',8)
  m.path([pt(x,a,.045) for x in xx],.013,'Black')
 for k in [-1,1]:
  for off,r,mat in [(0,.119,'Enamel'),(-.1,.057,'Inky'),(.105,.045,'Nickel')]:
   m.hoop((k*1.28+off,0,0),2.123,r,mat,X,48,10)
  for a in ring(32):
   v=V((0,cos(a),sin(a)))
   if stage>=13:
    # Keep the outer running surface continuous. Fasteners sit on the side face.
    at=X*k*1.411+v*2.145
    m.rod(at-X*k*.11,at+X*k*.037,.037,'Cable',6)
    if int(round(a*32/tau))%2==0:
     w=X.cross(v)*.078
     m.path([at-w,at-w+X*k*.046,at+w+X*k*.046,at+w],.011,'Nickel',5)
   else:
    at=X*k*1.28+v*2.242
    m.rod(at-v*.04,at+v*.024,.038,'Cable',6)
    if int(round(a*32/tau))%2==0:
     m.path([at-X*.08,at-X*.08+v*.052,at+X*.08+v*.052,at+X*.08],.011,'Nickel',5)
  for j in range(20):
   m.box(((j-9.5)*.21,k*1.613,-1.235),(.139,.042,.062),'Inky')
  if stage<11:
   m.rod((-3.14,k*1.68,-.26),(3.14,k*1.68,-.26),.037,'Steel')
   for x in [-3,-1.45,0,1.45,3]:m.cyl((x,k*1.68,-.7),.024,.9,'Steel',8)
  else:
   for x,y in [(-2.85,1.586),(-1.37,1.861),(0,1.866),(1.37,1.861),(2.85,1.586)]:
    m.rod((x,k*y,-.139),(x,k*(y-.381),-1.128),.026,'Nickel',7)
   m.path([(k*3.793,y,-1.042) for y in [-.726,.726]],.034,'Nickel')
  m.box((k*3.765,0,-1.056),(.82,1.61,.064),'Chassis')
  m.box((k*3.82,0,-1.02),(.73,1.59,.032),'Nickel')
  for y in (-.74,.74):
   m.path([(k*(1.35+2.92*sqrt(max(.001,1-(y*y+z*z)/4.17))),y,z) for z in grid(-1.1,1.74,12)],.046,'Inky')
 if stage<11:m.box((0,0,-1.146),(6.17,2.92,.105),'Chassis')
 else:
  width=lambda x:min(1.626,sqrt(max(.0001,radius(x)**2-1.171**2)))
  shape=[(x,width(x)) for x in grid(-3.48,3.48,24)]+[(x,-width(x)) for x in grid(3.48,-3.48,24)]
  m.prism(Polygon(shape),-1.178,-1.093,'Chassis','Pod tread')
 for j in [-1,1]:
  m.box((j,0,-.92),(.16,.48,.35),'Steel')
  m.box((0,j*.59,1.857),(3.66,.09,.061),'Pod LED')
 for j in range(-26,27):
  m.box((j*.074,0,-.696),(.067,.74*sqrt(1-(j/29)**2),.082),'Oak')
 for y in (-.183,.183):m.box((0,y,-.772),(3.9,.04,.09),'Nickel')
 return m
def wheel():
 if stage>=13:
  run('rim13');return
 base=ob('EYE • survey spindle axis',None,GE,EYE,EA)
 base['rim_diameter_m']=120.;base['height_m']=135.;base['period_s']=1800
 rotor=ob('Rotor | 30 minutes per turn',None,GR,parent=base)
 tween(rotor,'rotation_euler',[(1,(0,0,0)),(43201,(tau,0,0))])
 m=Mesh()
 # hub rotating bearing race and stepped hollow shaft
 for x,h,r,r2,mat in [(-8.7,.58,1.16,1.16,'Steel'),(-8.12,.48,1.67,2.11,'Ivory'),(-7.64,.63,2.11,2.37,'Enamel'),(-7.01,1.11,2.37,2.34,'Enamel'),(-5.9,12.3,2.34,2.56,'Enamel'),(6.4,.77,2.56,2.59,'Chassis'),(7.17,.68,2.59,2.4,'Ivory'),(7.85,8.45,2.4,1.32,'Enamel')]:
  m.rod((x,0,0),(x+h,0,0),r,mat,48,r2)
 for x in [-8.46,-7.04,-6.31,-5.9,-4.85,-4.1,3.97,5.4,6.54,7.25,8.35,10.65,12.72]:
  rad=1.56 if x<-8 else 2.19 if x>8 else 2.58
  m.rod((x-.065,0,0),(x+.065,0,0),rad,'Steel',48)
  m.hoop((x,0,0),rad,.064,'Nickel',X,48,8)
  for a in ring(32):
   v=V((0,cos(a),sin(a)))*(rad-.135)
   m.rod(v+X*(x-.13),v+X*(x+.09),.067,'Bronze',6)
 for a in ring(16):
  v=V((0,cos(a),sin(a)));m.rod(v*2.32-X*5.83,v*2.58+X*6.4,.071,'Ivory')
 m.finish('Spindle | 25 m • bearing shells',GE,parent=base)
 m=Mesh()
 for sign in (-1,1):
  foot=V((30.42,sign*14.72,-68.61));top=V((12.49,sign*.73,-.12))
  m.rod(foot,top,1.28,'Enamel',32,1.58)
  m.ell(foot,(1.55,1.6,1.49),'Ivory',20)
  m.rod(foot-Y*2.12,foot+Y*2.12,.62,'Cable',24)
  for a in [.012,.036,.24,.47,.72,.938,.964]:
   m.rod(foot.lerp(top,a),foot.lerp(top,a+.0025),1.36+.28*a,'Ivory',32)
  m.box((foot.x,foot.y,-69.83),(4.43,5.24,2.82),'Stone')
  for x in [-1,1]:
   m.box(foot+Y*x*1.84,(2.38,.31,2.6),'Chassis')
  for j in range(4):
   end=V((58.6+.43*j,sign*(5.46+j*.36),-69.71));start=V((14.71,sign*(.54+j*.19),-.44))
   m.rod(end,start,.074,'Cable',8)
   for q,h in [(end,start),(start,end)]:
    m.rod(q,q.lerp(h,.036),.164,'Nickel',10,.095)
  m.box((59,sign*6,-69.58),(5.6,4.2,1.18),'Slate')
 m.box((12.33,0,-3.43),(8.62,6.8,.32),'Chassis')
 for s in [-1,1]:
  for x in grid(8.1,16.6,10):m.cyl((x,s*3.32,-2.77),.037,1.14,'Steel')
  for z in [-2.25,-2.77]:m.rod((8.1,s*3.32,z),(16.6,s*3.32,z),.035,'Nickel')
 m.finish('Inclined A frame | backstay bundles',GE,parent=base)
 m=Mesh();radius=62.77
 def rim(a,r,x):return V((x,r*sin(a),r*cos(a)))
 for x,r,t,mat in [(-1.28,59.8,.2,'Enamel'),(1.28,59.8,.2,'Enamel'),(0,56.93,.27,'Enamel'),(-1.48,59.95,.05,'Chassis'),(1.48,59.95,.05,'Chassis'),(0,56.56,.08,'Cable'),(-.26,57.22,.037,'Steel'),(.26,57.22,.037,'Steel')]:
  m.hoop((0,0,0),r,t,mat,X,512,10)
 for i,a in enumerate(ring(160)):
  b=a+tau/160;c=(a+b)/2
  m.rod(rim(a,59.8,-1.28),rim(a,59.8,1.28),.087,'Enamel')
  m.rod(rim(a,59.8,(-1)**i*1.28),rim(b,59.8,(-1)**(i+1)*1.28),.078,'Ivory')
  for sign in (-1,1):
   for at in (a,b):m.rod(rim(at,59.8,sign*1.28),rim(c,56.93,0),.097,'Enamel',8)
   m.rod(rim(a,59.8,sign*1.28),rim(a,59.8,sign*1.48),.166,'Nickel',12)
  for val in grid(a,b,7)[:-1]:m.rod(rim(val,57.22,-.26),rim(val,57.22,.26),.016,'Steel',5)
  if not i%5:
   for sign in (-1,1):
    for da in [-.012,.012]:
     m.rod(rim(a+da,59.8,sign*1.28),rim(a,60.65,sign*1.28),.118,'Enamel')
    m.rod(rim(a,60.3,sign*1.28),rim(a,60.59,sign*1.28),.178,'Chassis',12)
    m.rod(rim(a,59.8,sign*1.64),rim(b,59.8,sign*1.64),.041,'Pod LED')
 m.finish('Ø120 m | triangular steel lattice & ladder',GR,parent=rotor)
 m=Mesh()
 for a in ring(32):
  for s in (-1,1):
   v=rim(a,2.27,s*5.43)
   w=rim(a,56.86,0)
   m.rod(v,w,.035,'Cable',8)
   m.rod(v,v.lerp(w,.033),.166,'Chassis',12,.068)
   m.rod(w,w.lerp(v,.028),.105,'Nickel',8,.052)
   m.rod(v-X*.31,v+X*.31,.217,'Steel',12)
   if int(round(a*32/tau))%4==0:
    m.rod(rim(a+.13*s,2.4,-s*4.67),rim(a+.36*s,59.7,s*1.28),.042,'Cable')
 m.finish('64 × 70 mm | preloaded wire and rotation stays',GR,parent=rotor)
 pod=pod_mesh()
 for i,a in enumerate(ring(32)):
  p=rim(a,radius,0)
  if i==0:
   proto=pod.finish('Capsule 01',GP,p,parent=rotor);o=proto
   o.asset_mark()
  else:o=clone(proto,GP,p,parent=rotor);o.name='Capsule %02d'%(i+1 if i<12 else i+2)
  tween(o,'rotation_euler',[(1,(0,0,0)),(43201,(-tau,0,0))])
 if stage>=10:return
 # Footings over the foreshore
 m=Mesh()
 for y in grid(-29,29,8):
  for x in (-7,4,11):
   m.cyl((x,y,-73.4),.74,13.1,'Damp',16)
   m.cyl((x,y,-68.5),.78,2.5,'Chassis')
   m.rod((x,y,-68.1),(x+3.8,y,-67.72),.22,'Steel')
 m.box((4.4,0,-68.65),(27.2,61,2.87),'Stone')
 m.box((3.4,0,-67.02),(25.6,62,.52),'Chassis')
 m.box((7.24,0,-65.05),(6.1,44,1.56),'Steel')
 m.box((7.24,0,-64.21),(6.7,44,.13),'Pavement')
 for sign in (-1,1):
  m.box((0,sign*18.3,-65.09),(7.35,5.14,3.45),'Red')
  for x in (-1.28,1.28):
   m.rod((x-.53,sign*18.3,-64.12),(x+.53,sign*18.3,-64.12),1.06,'Rail',24)
  for j in range(16):
   y=sign*(22+j*.55);m.box((7.2,y,-64.28-j*.18),(6.55,.57,.27),'Steel')
  for x in [-8.8,15.98]:
   for j in grid(0,30,17):m.cyl((x,j*sign,-66.22),.044,1.14,'Steel')
   for z in (-65.67,-66.04,-66.4):m.rod((x,0,z),(x,sign*30,z),.034,'Nickel')
 for j in range(30):
  m.box((10.46+j*.356,0,-64.34-j*.195),(.36,10.3,.28),'Stone')
 for j in range(6):
  x=21.6+j*1.12
  for y in grid(-10,10,6):m.cyl((x,y,-69.51),.042,1.1,'Nickel')
  m.rod((x,-10,-69.02),(x,10,-69.02),.042,'Nickel')
 m.finish('Lambeth plinth | boarding & queue',GD,parent=base)
if stage>=11:material('Pod tread','687078',.533,.236)
if stage>=10:glass('Visor','738681',.185 if stage>=11 else .243)
wheel()
log('London Eye • capsule rig')

