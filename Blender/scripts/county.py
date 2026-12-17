GC='60   SOUTH BANK/61   County Hall'
material('Dressed','e2dac9',.54)
material('Reveals','888277',.51)
material('Tenancy','775841',.32,.05,.7,'ffd4a5')
def sash(m,x,y,z,w,h,mat='Window',trim='Dressed',bars=2,rows=3,detail=1):
 m.box((x,y+.022,z),(w+.232,.171,h+.254),'Reveals')
 m.box((x,y-.079,z),(w,.063,h),mat)
 for k in [-1,1]:
  m.box((x+k*(w*.5+.048),y-.133,z),(.118,.174,h+.24),trim)
  m.box((x,y-.134,z+k*(h*.5+.052)),(w+.22,.186,.116),trim)
 if detail:
  for i in range(1,bars+1):
   m.box((x+(i/(bars+1)-.5)*w,y-.137,z),(.046,.041,h),trim)
  for i in range(1,rows+1):
   m.box((x,y-.137,z+(i/(rows+1)-.5)*h),(w,.041,.047 if i!=2 else .073),trim)
  m.box((x,y-.201,z-h*.5-.123),(w+.511,.491,.158),trim)
def roman(m,x,y,z,w,h,r=.18,ma='Dressed',glass0='Window'):
 rr=w/2
 zs=z+h-rr
 path=[(x-rr,y,z)]+[(x+cos(a)*rr,y,zs+sin(a)*rr) for a in grid(pi,0,20)]+[(x+rr,y,z)]
 if glass0:m.face(path[::-1],glass0)
 m.path(path,r,ma,8)
 m.box((x,y-.044,zs),(w,.161,.107),ma)
 for a in grid(0,pi,10):
  m.rod((x+cos(a)*(rr+.02),y-.063,zs+sin(a)*(rr+.02)),(x+cos(a)*(rr+.31),y-.063,zs+sin(a)*(rr+.31)),.062,ma,5)
def dormer(m,x,y,z,w,h):
 m.box((x,y+1.01,z),(w+.28,2.22,h+.22),'Verdigris')
 sash(m,x,y-.12,z,w,h,'Window','Patina',2,2,1)
 m.box((x,y+.77,z+h/2+.17),(w+.65,2.27,.196),'Patina')
 pyramid(m,x,y+.56,z+h/2+.21,z+h/2+.65,w+.65,1.83,.16,1.68,'Verdigris')
def county():
 a=-.1042;p=V((105,-313.5,5.1));g=buildings[1789966][1]
 if stage>=10:
  c0=local(p,a,-9.59,112.455)
  g=g-Point(*c0[:2]).buffer(29.446,quad_segs=48)
 m=Mesh();m.prism(g,2.12,28.24,'Portland','Roof lead')
 m.prism(g.buffer(.31,join_style=2),27.83,28.44,'Dressed','Slate')
 m.finish('Knott • Portland walls & lightwells',GC)
 m=Mesh()
 def at(x,y,z=0):return local(p,a,x,y,z)
 # main wings, two tiers of copper-framed dormers
 for x,y,w,d,z,h in [(10.38,36.3,21,72.8,23,9.6),(9.83,189.89,21.31,72,23,9.6),(40.15,17,74.22,37,23,9),(48.61,215.3,94.93,18.38,23,8.7),(38,83,70,16,23,8),(51,136,64,13.7,23,8)]:
  m.reset(p,a);pyramid(m,x,y,z,z+h,w,d,max(2,w-13),max(1,d-13),'Red tiles')
 for side in [0,1]:
  based=0 if not side else 155.42
  m.reset(p,a)
  for y in [based+11,based+20,based+39,based+61]:
   m.box((4.42,y,31.78),(1.29,3.09,9.88),'Portland')
   for j in range(7):m.box((4.42,y,29+j*1.217),(1.38,3.18,.122),'Reveals')
   m.box((4.42,y,36.78),(1.61,3.347,.262),'Dressed')
   for j in range(-2,3):m.cyl((4.42,y+j*.531,37.12),.146,.646,'Recess')
  m.reset(at(-.79 if side else -.16,based+35.52),a-pi/2)
  for z in [.7,4.52,16.93,20.91,22.68,23.33]:mould(m,0,0,z,71.18,.534,'Dressed')
  for k in range(1,14):
   m.box((0,0,k*.346),(70.49,.146,.02),'Reveals')
  for j,x in enumerate(grid(-32.98,32.98,17)):
   for iz,(z,h,w) in enumerate([(2.72,2.43,1.77),(7.34,3.64,1.88),(12.013,2.54,1.71),(15.562,2.19,1.62),(19.424,1.975,1.69),(21.94,1.404,1.397)]):
    if stage>=10 and (abs(x)>28.771 or (iz==0 and (side and x<-11.526 or not side and abs(x)<4.85))):continue
    sash(m,x,-.083,z,w,h,'Window' if R()>.17 else 'Tenancy')
    if iz==1:
     m.path([(x+1.163*cos(b),-.32,z+1.899+.617*sin(b)) for b in grid(0,pi,10)],.126,'Dressed')
   dormer(m,x,.59,24.78,1.83,1.796)
   if j%2:dormer(m,x,2.2,27.48,1.65,1.62)
  for x in [-30.93,0,30.93]:
   for k in [-1,1]:
    m.box((x+k*.28,-.109,13.91),(.315,.34,17.991),'Dressed')
    m.cyl((x+k*.271,-.236,11.73),.051,23.21,'Bronze',6)
 # main projecting pavilions
 for idx,y in enumerate([5.89,78.11,148.03,219.58]):
  x=-5.179 if idx in [1,2] else -1.32
  m.reset(at(x,y),a-pi/2)
  m.box((0,6,12.793),(12.83,12.26,25.75),'Portland')
  for z in [4.35,18.96,20.44,25.58]:mould(m,0,0,z,12.978,.74,'Dressed')
  for sign in [-1,1]:
   for u in [3.36,5.87]:
    m.box((sign*u,-.234,12.97),(1.013,.59,25.658),'Portland')
    for j in range(43):m.box((sign*u,-.538,.3+j*.581),(1.022,.091,.041),'Reveals')
   for zz in (7.46,12.85,16.62):sash(m,sign*4.542,-.156,zz,1.14,2.23)
  roman(m,0,-.28,0,5.069,4.046,.352,'Dressed','Inky')
  roman(m,0,-.21,6.23,4.617,12.49,.439)
  for x0 in grid(-1.71,1.71,6):m.box((x0,-.311,11.72),(.135,.25,11.044),'Dressed')
  for z in grid(6.87,16.43,12):m.box((0,-.296,z),(4.56,.162,.093),'Dressed')
  roman(m,0,-.221,21.22,4.91,3.1,.381,'Dressed','Reveals')
  pyramid(m,0,9.92,25.729,34.08,13.041,21.4,4.26,8.51,'Red tiles')
  for x0 in [-5.619,5.619]:
   m.cyl((x0,-.28,26.249),.475,1.13,'Dressed',8,.232)
   m.ell((x0,-.28,26.86),(.44,.44,.566),'Portland')
 m.finish('Thames elevation • dormers and pavilion arches',GC)
 m=Mesh()
 # arc determined from the mapped hemicycle
 def arc(b,r):return at(-9.59+r*cos(b),112.455+r*sin(b))
 for b,c in chain(grid(-1.194,1.194,40)):
  b0=arc(b,28.28);c0=arc(c,28.28)
  for z,w,h,ma in [(4.33,2.57,.88,'Dressed'),(18.56,2.77,.8,'Dressed'),(19.76,2.67,.41,'Portland'),(23.38,2.69,.68,'Dressed'),(24.24,2.724,.244,'Dressed')]:
   m.beam(b0+Z*z,c0+Z*z,w,h,ma)
  pts=[arc(u,r)+Z*z for u in [b,c] for r,z in [(26.95,24.25),(33.15,35.72),(41.7,35.72),(47.21,23.24)]]
  for j in range(3):m.face([pts[j],pts[j+1],pts[j+5],pts[j+4]],'Red tiles')
  if b<-1.19 or c>1.19:
   i=0 if b<0 else 4
   m.face(pts[i:i+4],'Red tiles')
 for j,b in enumerate(grid(-1.061,1.061,12)):
  m.reset(arc(b,26.99),a+b-pi/2)
  for z,r,r2,h in [(4.88,.91,.917,.83),(5.53,.846,.76,.49),(11.523,.716,.594,11.701),(17.35,.811,.799,.401),(17.85,.842,1.02,.669)]:
   m.cyl((0,0,z),r,h,'Dressed',20,r2)
  for u in ring(22 if stage>=10 else 14):m.rod(unit(u)*.708+Z*5.86,unit(u)*.594+Z*17,.031,'Portland',5)
  m.box((0,0,18.26),(2.13,2.11,.359),'Portland')
  m.hoop((0,-.28,21.52),.962,.151,'Dressed',Y,24)
  m.ell((0,-.26,21.52),(.77,.27,.77),'Reveals')
  if not j%2:m.cyl((0,0,27.763),.067,7.75,'Nickel')
 for b in grid(-.98,.98,11):
  m.reset(arc(b,28.529 if stage>=10 else 28.24),a+b-pi/2)
  for z in ([7.74,12.74,16.35] if stage>=10 else [2.6,7.74,12.74,16.35]):sash(m,0,-.09 if stage>=10 else -.416,z,2.42,2.79,'Window','Dressed',3)
 m.reset(at(22.719,112.45),a)
 for z,h,r,r2 in [] if stage>=13 else [(34,6,4.06,4.06),(37,1.23,4.42,3.07),(40,5.79,2.601,2.43),(43,.62,2.98,2.691),(44,1.453,2.499,1.744),(45.823,2.61,1.538,1.4),(47.48,1.28,1.984,.487),(49,.3,.81,.449),(50,2,.174,.083)]:
  m.cyl((0,0,z),r,h,'Patina',8,r2,s=False,phase=pi/8)
 for u in ([] if stage>=13 else ring(8)):
  m.cyl(unit(u)*2.461+Z*40,.236,5.3,'Verdigris',8)
  m.box(unit(u)*2.49+Z*40,(.217,1.135,3.71),'Inky',u+pi/8)
 m.reset()
 for a0,a1 in ([] if stage>=10 else chain(grid(-1.06,1.06,12))):
  p0,p1=arc(a0,26.3),arc(a1,26.3)
  m.reset((p0+p1)/2,angle(p0-p1))
  w=(p0-p1).length
  m.box((0,.61,2.1),(w+.12,1.24,4.15),'Portland')
  m.box((0,-.092,1.74),(w-.46,.18,3.421),'Window')
  for x0 in grid(-w*.428,w*.428,4):
   m.box((x0,-.21,1.725),(.087,.185,3.45),'Bronze')
  m.box((0,-.28,3.09),(w-.37,.16,.09),'Gilt')
  m.box((0,-.263,3.77),(w+.192,.314,.65),'Teal')
  m.box((0,-.344,3.476),(w+.187,.31,.062),'Gilt')
  m.box((-w*.5,-.083,2.027),(.39,.724,4.139),'Dressed')
 m.finish('Council chamber • Ionic crescent & lantern',GC)
 m=Mesh()
 for poly in polys(g):
  for i0,loop in enumerate([orient(poly).exterior,*orient(poly).interiors]):
   pts=list(LineString(loop).simplify(2.71).coords)
   for p1,p2 in chain(pts):
    u=vec(p2)-vec(p1);n=int(u.length/3.72)
    if n<1:continue
    if stage>=10:
     c=((vec(p1)+vec(p2))*.5-p);lx=c.dot(unit(a));ly=c.dot(unit(a+pi/2))
     if i0==0 and lx<25 and 1.6<ly<221.037:continue
    elif n<2 or (loop==orient(poly).exterior and u.y<0 and abs(u.y)>abs(u.x) and p1[0]<141):continue
    m.reset(pz(p1,5.1),angle(u))
    for z in (4.52,17.1,22.88):mould(m,u.length/2,0,z,u.length,.446,'Portland')
    for j in range(n):
     x=(j+.5)*u.length/n
     for z in (2.551,7.522,11.902,15.615,19.422):
      sash(m,x,-.091,z,1.789,2.719,'Window' if R()>.16 else 'Tenancy','Dressed',1,2,1)
 m.finish('Hotel • Belvedere Road & courts',GC)
 for y,text in [(-.6,'SEA LIFE'),(147.9,'LONDON  MARRIOTT'),(78.2,'COUNTY  HALL')]:
  label(text,at(-5.961 if y>0 else -2.34,y if y>0 else 5.88,4.83),.633,'Gilt',GC,rot=(pi/2,0,a-pi/2))
county()
log('County Hall • three courts')

