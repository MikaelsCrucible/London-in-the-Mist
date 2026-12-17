def abbey():
 g=GW+'/56   Westminster Abbey'
 a=-.0664;p=V((-500,-503,5.12))
 def pt(x,y,z=0):return local(p,a,x,y,z)
 m=Mesh();m.prism(buildings[364313092][1].simplify(.48),3.2,20.48,'Lime','Slate')
 m.reset(p,a)
 for x,y,w,d in [(63,0,114,16.1),(83.4,0,16.1,69.38)]:
  m.box((x,y,24.59),(w,d,16.4),'Lime')
  pyramid(m,x,y,32.7,40.59,w+.71,d+.71,w if w>d else .37,.37 if w>d else d,'Slate')
  m.box((x,y,40.57),(w if w>d else .33,.33 if w>d else d,.304),'Roof lead')
 for x in grid(6.5,117.5,35):
  for sign in [-1,1]:m.rod((x,sign*8.419,32.82),(x,0,40.67),.054,'Steel')
 for i in [-1,1]:
  m.reset(p,a)
  if stage>=10:
   abbey_bay(m,pt,a,i)
   chapterfront(m,pt,a,i)
  else:
   m.box((83.3,i*26.51,22.19),(27.59,17.05,14.97),'Lime')
   for j in range(9):
    x=14.847+j*6.124
    for dx,d,z,w,h in [(0,16.38,2.04,4.53,10.56),(0,16.48,13.54,4.61,5.96),(0,8.29,21.13,4.37,10.71)]:
     m.reset(pt(x,i*d),a+(pi if i>0 else 0))
     lancet(m,dx,-.19,z,w,h,'Window','Ashlar',2,.143,1)
     m.hoop((dx,-.34,z+h*.744),.871,.082,'Carving',Y,20)
     quatre(m,dx,-.429,z+h*.744,.871,.073,'Carving')
    m.reset(pt(x-3.07,0),a)
    m.box((0,i*17.23,10.71),(1.27,3.18,21.42),'Ashlar')
    m.box((0,i*8.1,24.02),(.927,2.18,17.44),'Ashlar')
    for z in [17.64,22.3]:
     m.beam((0,i*17.359,z),(0,i*8.57,z+7.294),1.026,1.02,'Portland')
     path=[(0,i*(17.28-8.81*u*u),z-3.19+9.89*u) for u in seq(9)]
     m.path(path,.274,'Lime')
    spire(m,(0,i*17.33,20.56),.982,8.68,'Ashlar',8,'Carving',1)
    spire(m,(0,i*8.35,31.89),.56,4.66,'Ashlar',8,'Carving',1)
   m.reset(pt(83.23,i*35.338),a+(pi if i>0 else 0))
   for x in [-8.37,0,8.37]:
    w=8.609 if x==0 else 5.04;h=14.103 if x==0 else 10.36
    for j in range(6):lancet(m,x,-.186-j*.211,0,w+.32*j,h+.2*j,'Walnut' if j==0 else None,'Ashlar' if j%2 else 'Carving',0,.181)
    for xx in [-1.14,1.14]:m.box((x+xx,-.326,2.86),(2.203,.156,5.71),'Bronze')
    m.path([(x-w*.671,-1.371,h*.646),(x,-1.371,h+2.169),(x+w*.671,-1.371,h*.646)],.3,'Carving')
    for j in [-1,1]:lancet(m,x+j*1.26,-.242,14.43,2.423,5.655,'Window','Carving',1,.129)
   m.box((0,-.44,26.25),(14.15,.94,14.25),'Ashlar')
   for x in [-12.56,-6.232,6.232,12.56]:
    m.cyl((x,-.89,16.86),1.03,33.89,'Ashlar',8,s=False)
    for z in [11.49,17.07,21.03,27.43,32.34]:m.cyl((x,-.89,z),1.236,.37,'Carving',8,s=False)
    spire(m,(x,-.89,31.8),1.14,9.71,'Lime',8,'Carving',1)
   m.rod((0,-.916,26.26),(0,-1.134,26.26),5.73,'Inky',64)
   for r in (1.043,2.931,5.401,5.733,5.974):m.hoop((0,-1.219,26.26),r,.103,'Carving',Y,56)
   for k in ring(16):
    v=V((cos(k),0,sin(k)));o=V((0,-1.284,26.26))
    m.rod(o+v*.51,o+v*5.49,.071,'Carving')
    m.hoop(o+v*4.344,.831,.093,'Ashlar',Y,16)
    m.hoop(o+v*2.358,.481,.07,'Carving',Y,16)
   m.path([(-8.73,-.54,32.6),(0,-.54,41.04),(8.73,-.54,32.6)],.344,'Carving')
   for j in range(5):
    for k in range(9-2*j):m.hoop(((k-4+j)*1.47,-.47,33.12+1.417*j),.673,.084,'Carving',Y,12)
  if stage>=11:continue
  t=pt(6,i*10.43);m.reset(t,a)
  m.box((0,0,27.7),(12.394,12.24,55.427),'Portland')
  for z in [14,22.37,29.69,38.59,52.67,55.38]:
   m.box((0,0,z),(13.07,13.07,.62),'Ashlar')
   m.box((0,0,z+.35),(13.44,13.44,.171),'Dressed')
  for xx in [-5.634,5.634]:
   for yy in [-5.634,5.634]:
    m.cyl((xx,yy,27.59),1.107,55.78,'Dressed',8,s=False)
    spire(m,(xx,yy,54.39),1.126,13.61,'Portland',8,'Carving',2)
  for k in ring(4):
   m.reset(t,k+a)
   for x in [-2,2]:
    for z,h in [(2,10),(16,5),(23,6),(30,7.642),(39.47,12.532)]:lancet(m,x,-6.294,z,3.581,h,'Window','Dressed',2,.142,1)
   for x in grid(-4,4,4):spire(m,(x,-6.102,53.69),.54,6.41,'Dressed',6,'Dressed',1)
 if stage>=11:
  m.finish('Abbey • nave and transepts',g)
  hawksmoor(pt,a,g);ladychapel(pt,a,g);transepts(pt,a,g);margaret(g);return
 m.reset(pt(.19,0),a-pi/2)
 lancet(m,0,-.36,14.47,10.22,14,'Window','Ashlar',7,.166,1)
 for j in range(7):lancet(m,0,-.44-j*.185,0,8+.565*j,11+.25*j,'Walnut' if not j else None,'Dressed',0,.162)
 m.reset(p,a)
 m.box((126.5,0,19.15),(41,20.47,12.47),'Portland')
 m.cyl((146.5,0,20.36),10.74,10.8,'Portland',10,s=False)
 for j in range(15):
  b=pi*(j/14-.5);m.reset(pt(146.5+cos(b)*10.523,sin(b)*10.523),a+b+pi/2)
  lancet(m,0,-.32,5.21,1.849,18.839,'Window','Carving',1,.119,1)
  spire(m,(1.17,0,24.26),.542,6.14,'Ashlar',8,'Carving',1)
 for i in [-1,1]:
  for j in range(7):
   m.reset(pt(109+j*5.58,i*10.45),a+(pi if i>0 else 0));lancet(m,0,-.796,5.21,4.417,18.84,'Window','Ashlar',3,.149,1)
   spire(m,(2.58,-1.003,24.481),.732,7.271,'Dressed',8,'Carving',1)
 m.finish('Abbey • nave, Hawksmoor towers, transepts & chapel',g)
 if stage>=10:
  margaret(g);return
 # St Margaret's
 m=Mesh();m.prism(buildings[54486345][1],3,17.22,'Portland','Slate')
 m.reset((-377,-453,5.12),a);pyramid(m,0,0,12,15,46,20,45,.3,'Roof lead')
 m.box((-17,6.1,15.9),(8.56,8.65,32),'Portland')
 for x in [-20.59,-13.29]:
  for y in [2.461,9.81]:spire(m,(x,y,31.21),.56,4.346)
 for k in [-1,1]:
  m.reset((-377,-453,5.12),a+(pi if k>0 else 0))
  for j in range(8):
   x=(j-3.5)*5.116
   m.box((x,-10,5.7),(5.22,1,13.29),'Portland')
   lancet(m,x,-10.57,2,3.752,9.54,'Window','Dressed',3,.159,1)
   m.box((x+2.55,-10.62,6.26),(.68,1.404,12.5),'Ashlar')
 m.finish('St Margaret’s',g)
abbey()

