"""Whitehall between Horse Guards Avenue and Whitehall Place. Edwardian corner drums."""
def owbay(rd,v):
 w=4.709;m=Mesh()
 for j,(z,h,k,t) in enumerate([(-.491,5.432,1.47,2.832),(4.936,4.097,.696,2.531),(9.032,6.224,1.061,3.615),(15.239,4.794,.765,2.786),(20.027,4.639,1.672,1.618)]):
  portal=not j and v==3
  streetbay(m,0,0,z,w,h,2.077 if not portal else 3.274,t if not portal else 4.65,k if not portal else .633,'Paine' if j==0 else 'Victorian','Tarred iron' if portal else 'Stone sash',2,3,rd,'gate' if portal else 'arch' if v==4 and j==3 else 'flat',detail=int(j<3),moulding=2 if j==2 else 1,courses=.437 if j<2 else 0)
  if j in (0,1):
   for s in (-1,1):
    for q in range(3):
     m.box((1.186*s,-.136,z+k+.19+.922*q),(.408,.343,.243),'Jones')
   m.box((0,-.168,z+k+t+.16),(.337,.39,.446),'Jones')
  if j in (2,3) and v>=1:
   for s in [-1,1]:
    for d in (0,.96,1.864):m.box((s*1.205,-.138,z+k+.438+d),(.379,.326,.171),'Jones')
  if j in (1,3):band(m,0,-.177,z+h,w,.729,.934,'Jones','Paine')
 for s in (-1,1):
  if v in (2,3,4):order(m,s*1.868,-.264,9.371,10.31,.427,'Jones',1)
  else:
   blockrow(m,s*2.024,-.066,9.183,.633,19.791,'Paine',.597,.619)
  if v==3:walllamp(m,s*1.891,-.282,3.149,.928)
 for z,h,d in [(0,.551,.665),(4.323,.277,.488),(8.461,.216,.54),(9.381,.277,1.017),(19.312,.252,.613),(20.614,.292,1.186),(23.841,.316,.807),(24.397,.487,1.021)]:
  band(m,0,-.116,z,w,h,d,'Jones','Paine',0)
 for x in grid(-2.136,2.136,11):m.box((x,-.57,20.236),(.177,.342,.273),'Paine')
 if v==4:
  band(m,0,-.101,24.961,w,.399,1.207)
  lintel(m,0,-.418,25.448,w+.171,.959,'Jones',True,.874)
  upperhead(m,0,-.549,25.827,.413)
 return asset(m,'Young • Whitehall '+str(v+1))
def cornercupola(m,p,ang,rd):
 m.reset(p,ang)
 for z,h,r,t,ma in [(-.217,9.114,5.701,5.694,'Paine'),(8.83,11.495,5.391,5.387,'Victorian'),(20.246,4.699,4.98,4.921,'Soane'),(24.685,1.694,4.662,4.141,'Soane'),(26.349,5.687,3.657,3.658,'Paine')]:
  m.cyl((0,0,z+h*.5),r,h,ma,36,t)
 for z,r,h in [(.341,5.861,.521),(4.538,5.77,.286),(8.64,5.864,.272),(8.983,6.209,.444),(9.421,6.182,.376),(19.683,5.679,.488),(20.226,6.244,.656),(20.614,6.115,.273),(23.983,5.532,.411),(24.612,5.687,.522),(25.101,5.21,.246),(26.032,4.591,.339),(31.583,4.41,.677),(32.314,4.573,.574)]:
  m.cyl((0,0,z),r,h,'Jones',36)
  m.hoop((0,0,z+h*.5),r-.042,.087,'Paine',Z,36,5)
 for z in grid(.782,8.469,15):m.hoop((0,0,z),5.682,.049,'Soane',Z,36,5)
 for a in ring(8,pi/8):
  m.reset(p,ang+a)
  for z,sy,h in [(1.151,-5.852,2.976),(5.272,-5.834,2.754),(10.798,-5.554,3.534),(16.198,-5.554,2.763),(21.547,-5.119,1.967)]:
   sash(m,0,sy,z+h*.5,1.894,h,'Parlour' if rd.random()<.57 else rd.choice(['Desk','Window','Office']),'Stone sash',2,4,1)
   if z>9:
    for s in [-1,1]:m.box((s*1.037,sy+.062,z+h*.5),(.171,.393,h+.074),'Jones')
   if z==10.798:lintel(m,0,sy,14.634,2.653,.432,'Paine',True,.396)
   band(m,0,sy+.114,z-.087,2.341,.216,.537,detail=0)
  roman(m,0,-3.637,26.655,2.137,4.463,.264,'Soane','Inky')
  for q in [-1,1]:
   order(m,1.087*q,-3.548,26.469,4.881,.274,'Jones',1,0)
   m.box((1.314*q,-3.583,31.286),(.587,.681,.429),'Jones')
  lintel(m,0,-3.696,31.677,3.521,.619,'Jones',a>pi,1.009)
  decorated_rail(m,0,-4.737,24.986,3.838,1.134,'Paine',0)
 for a in ring(8):
  m.reset(p,ang+a)
  order(m,0,-5.493,9.541,9.979,.478,'Jones',1)
  rosette(m,0,-5.886,21.163,.219,8,'Paine')
 m.reset(p,ang)
 crowncap(m,0,0,32.567,4.242,4.346,'Roof lead',36)
 skyurn(m,0,0,36.701,1.429,'Bronze')
def young():
 group=WH+'/59k   Old War Office';rd=Random(78616);m=Mesh()
 variants=[owbay(rd,j) for j in range(5)]
 corners=[(ow(4.369,4.617),OWA-3*pi/4,5.08),(ow(3.074,69.496),OWA+2.363,5.121),(ow(92.136,5.842),OWA-.522,5.171),(ow(137.898,88.361),OWA+.994,4.886)]
 def decide(p,a,w,n,k):
  u,v=(p-OWP).dot(unit(OWA)),(p-OWP).dot(unit(OWA+pi/2))
  if k:return (lambda j:rd.randrange(2)),n
  if any((p-q).length<5.65 for q,b,r in corners):return None,0
  if 31<u<62 and v<1:return (lambda j:3 if j==3 else 4 if j in [0,6] else 2),7
  if u<.08 and v>28 and v<43:return (lambda j:3 if j==1 else 2),3
  if u<1.4 and 9<v<62:return (lambda j:2 if 21<v<48 else 4 if j==1 else 1),3
  return (lambda j:1 if j%7 else 4),n
 envelope(78616,group,'Victorian',24.421,variants,4.709,rd,decide,5,corners)
 for p,a,r in corners:cornercupola(m,p,a,rd)
 m.reset(OWP,OWA)
 m.box((72.453,41.039,28.795),(18.116,77.201,7.583),'Slate')
 for z in [26.619,30.737,32.616]:band(m,72.453,41.039,z,18.424,.751,77.491,'Soane','Paine',0)
 for x in [64.146,80.733]:
  for y in grid(4.447,78.389,22):m.box((x,y,28.364),(2.133,.583,6.331),'Paine')
 for x,y,w,d,a in [(15.66,33.431,17.771,58.47,0),(42.312,6.847,36.665,9.45,0),(116.654,48.028,74.042,14.124,1.047),(60.318,70.25,107.215,15.77,.145)]:
  m.reset(ow(x,y),OWA+a);pyramid(m,0,0,24.464,26.941,w,d,w*.802,d*.612,'Slate')
 m.reset(ow(46.741,-2.676),OWA)
 m.box((0,1.661,25.639),(20.342,6.122,2.698),'Soane')
 for x in [-7.021,-3.937,3.937,7.021]:
  order(m,x,-.929,9.371,10.339,.573,'Jones',1)
  for z,h in [(4.811,9.572),(24.147,1.317)]:m.box((x,-.28,z),(1.423,1.446,h),'Paine')
  band(m,x,-.551,9.296,1.687,.681,2.479)
  if abs(x)>6:stonefigure(m,x,-.73,24.724,1.917)
 lintel(m,0,-1.481,20.813,16.581,3.241,'Jones',False,1.47)
 upperhead(m,0,-1.548,22.149,.796)
 for s in [-1,1]:
  stonefigure(m,s*1.737,-1.697,20.813,1.544)
  # entry canopy above pavement
  fineiron(m,s*8.818,-2.233,-.051,10.981,1.117)
 m.box((0,-1.468,4.978),(7.685,3.92,.291),'Black bronze')
 m.box((0,-1.411,4.843),(7.491,3.689,.098),'Interior light')
 labelfront('T H E     O W O',ow(46.741,-2.676),OWA,0,-3.445,4.996,.186,'Gilt',group)
 for x in [-3.614,3.614]:
  m.cyl((x,-3.166,2.375),.078,4.929,'Bronze',10)
 m.finish('Whitehall Place • four domed drums and portico',group)
 awash('Whitehall Place • south dome',ow(4.998,-4.29,2.788),ow(4.14,1.42,23.415),7,4.719,1731)
young()
