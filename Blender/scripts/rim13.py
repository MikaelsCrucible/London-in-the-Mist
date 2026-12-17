"""Observation wheel based on the National LIDAR Programme cross-section, 2018 + 2020.
Dimensions represent visual reconstructions. The truss centreline/published diameter and
the capsule orbit are different. All positions in the moving assemblies are relative to the spindle.
"""
def wheel_13():
 base=ob('EYE • survey spindle axis',None,GE,EYE,EA)
 base['rim_diameter_m']=120.;base['height_m']=135.;base['period_s']=1800
 base['orbit_m']=65.405
 base['Cross section']='TQ3075 • 2018 & 2020 combined. 64 sectors • 64 radial spokes • 16 torque stays.'
 base['Survey fit']='x 102.332 · y -57.310 · AOD 73.600, grid yaw -0.1023 rad. Published overall diameter refers to the wheel.'
 rotor=ob('Rotor | 30 minutes per turn',None,GR,parent=base)
 tween(rotor,'rotation_euler',[(1,(0,0,0)),(43201,(tau,0,0))])
 def p(t,r,x=0):return V((x,r*sin(t),r*cos(t)))
 def axial(m,x,x2,r,r2,ma='Enamel',n=48):
  m.rod((x,0,0),(x2,0,0),r,ma,n,r2)
 m=Mesh()
 # Stepped, fixed spindle. Only the exposed lands are visible through the rotating shell.
 for x,xx,r,rr,ma in [(-7.04,-6.873,.821,.836,'Chassis'),(-6.873,-6.46,.836,.897,'Steel'),(-6.46,-5.989,.952,1.127,'Enamel'),(-5.989,-5.841,1.226,1.226,'Nickel'),(-5.841,5.006,1.216,1.457,'Steel'),(5.006,5.47,1.517,1.646,'Chassis'),(5.47,7.266,1.571,1.466,'Ivory'),(7.266,13.931,1.36,.948,'Enamel'),(13.931,16.842,.954,.731,'Ivory'),(16.842,17.96,.711,.533,'Steel')]:
  axial(m,x,xx,r,rr,ma)
 for x,rad in [(-6.882,.856),(-6.626,.926),(-6.46,.978),(-6.141,1.044),(5.456,1.669),(5.585,1.63),(7.132,1.536),(9.493,1.287),(11.646,1.173),(13.92,1.031),(14.472,.967),(16.885,.774)]:
  axial(m,x-.043,x+.044,rad,rad,'Ivory')
  m.hoop((x,0,0),rad,.027,'Nickel',X,64)
  for a in ring(32):
   at=p(a,rad-.062,x)
   m.rod(at-X*.071,at+X*.069,.035,'Steel',6)
 # Access ring, instrument frame, access ladder and landing at the nose.
 for s in [-1,1]:
  m.rod((-6.986,s*.325,-.457),(-6.986,s*.325,2.319),.044,'Ivory')
  for j in [0,1,2,3]:m.rod((-6.99,s*.32,j*.526-.426),(-6.32,s*.32,j*.34-.426),.043,'Ivory')
 for k in range(10):
  m.rod((-7.001,-.342,-.281+k*.269),(-7.001,.342,-.281+k*.269),.032,'Enamel',8)
  if k in (4,7,9):
   m.path([(-6.913-.512*cos(t),.487*sin(t),-.281+k*.269) for t in grid(-pi/2,pi/2,10)],.022,'Steel')
 for yy in (-.33,0,.33):
  m.rod((-7.398,yy,.783),(-7.398,yy,2.23),.023,'Ivory')
 m.rod((-6.962,.324,1.633),(-6.962,.324,3.52),.044,'Steel')
 m.cyl((-6.96,.324,3.577),.105,.148,'Pod LED',12)
 for k in range(24):
  a=k*tau/24;at=p(a,.71,-7.112)
  m.rod(at,at+X*.12,.053,'Steel',6)
 m.finish('25 m | fixed spindle • nose ladder & instrument rack',GE,parent=base)

 # Rotating bearing drum. The cable nodes and exposed flanges follow the rim.
 m=Mesh()
 axial(m,-5.288,4.92,1.899,2.061)
 for k in range(16):
  a=k*tau/16
  m.rod(p(a,1.902,-5.12),p(a,2.062,4.84),.037,'Ivory',7)
 for x,ra in [(-5.67,1.938),(-5.445,2.068),(-5.14,2.026),(-4.82,1.966),(-3.165,1.967),(-1.732,2.01),(.003,2.025),(1.363,2.047),(2.961,2.069),(4.322,2.146),(4.694,2.213),(4.912,2.142)]:
  axial(m,x-.05,x+.05,ra,ra,'Ivory')
  m.hoop((x-.041,0,0),ra,.019,'Steel',X,64,6)
  if x in (-5.67,-5.445,4.694,4.912):
   for a in ring(48):
    u=p(a,ra-.123,x)
    m.rod(u-.097*X,u+.083*X,.054,'Nickel',6)
 for sign,xx in [(-1,-5.34),(1,4.654)]:
  axial(m,xx-.12,xx+.12,2.137,2.137,'Enamel')
  for a in ring(32,.5*tau/64):
   d=p(a,1);b=p(a+pi*.5,1);at=p(a,2.11,xx)
   m.rod(at-d*.283,at+d*.279,.161,'Ivory',10,.118)
   for s in [-1,1]:m.beam(at+b*(s*.13)-d*.243,at+b*(s*.125)+d*.263,.116,.06,'Enamel')
   m.rod(at-b*.245,at+b*.245,.087,'Nickel',10)
   m.rod(at-b*.263,at-b*.217,.101,'Steel',6)
 m.finish('Drum • rotating bearing races & socket pairs',GR,parent=rotor)

 # Main support tubes and their foundation knuckles, measured in the vertical plane through the rim.
 m=Mesh()
 for sign in (-1,1):
  foot=V((35.949,sign*11.705,6.24-EYE.z));top=V((6.744,sign*.926,-4.174))
  delta=(top-foot).normalized();u=delta.cross(X).normalized();v=delta.cross(u).normalized()
  m.rod(foot,top,1.347,'Enamel',32,1.515)
  m.ell(foot,(1.448,1.505,1.426),'Ivory',24,12)
  m.rod(foot-Y*2.089,foot+Y*2.089,.653,'Cable',32)
  for f in [.016,.05,.214,.392,.568,.742,.932,.96]:
   cen=foot.lerp(top,f);rad=1.347+.168*f
   m.rod(cen-delta*.101,cen+delta*.099,rad+.046,'Ivory',32)
   for h in [-.09,.095]:m.hoop(cen+delta*h,rad+.042,.012,'Steel',delta,48,5)
   for a in ring(28):
    at=cen+(u*cos(a)+v*sin(a))*(rad+.022)
    m.rod(at-.131*delta,at+.131*delta,.036,'Ivory',6)
  # Transition out of the angled leg before the last metres at the fixed journal.
  m.rod(top, (6.773,sign*.673,-.655),1.497,'Enamel',24,1.238)
  m.rod((6.744,sign*.748,-2.17),(6.737,sign*.747,-2.009),1.439,'Ivory',24)
  m.rod((6.711,sign*1.33,-2.849),(8.171,sign*.61,-.852),.438,'Ivory',16,.57)
  for df in range(14):
   w=df*2*pi/14
   a0=top+V((1.455*cos(w),1.455*sin(w),.17))
   m.rod(a0,a0+Z*.17,.045,'Steel',6)
  # Bolted shoes are modelled as separate forms with the smaller greased axle exposed.
  m.box(foot-Z*1.869,(4.383,5.107,1.963),'Stone')
  for s in [-1,1]:
   at=foot+Y*s*1.813
   m.box(at-Z*.472,(2.49,.511,2.201),'Chassis')
   m.box(at-Z*1.006,(2.819,1.145,.189),'Nickel')
   for inset,r in [(.272,.776),(.347,.601),(.42,.391),(.456,.195)]:m.rod(at+Y*s*(inset-.091),at+Y*s*inset,r,'Steel' if r<.4 else 'Ivory',24)
   for a in ring(16):
    pos=at+(X*cos(a)+Z*sin(a))*.661
    m.rod(pos+Y*s*.26,pos+Y*s*.314,.044,'Nickel',6)
   for dx in grid(-1.231,1.231,6):
    b=at+X*dx+Y*s*.429-Z*.957
    m.rod(b,b+Z*.118,.074,'Steel',6)
    m.rod(b+Z*.111,b+Z*.137,.044,'Nickel',10)
  # Cable anchors are estimates from the high view. A narrow guard sits on the marble landings.
  end0=V((46.235,sign*5.623,5.373-EYE.z))
  m.box(end0-Z*.431,(3.21,3.348,1.218),'Stone')
  m.box(end0+Z*.238,(2.846,2.934,.178),'Slate')
  for j in range(4):
   q=end0+V(((j-1.5)*.443,sign*(j-1.5)*.47,.236))
   h=V((15.411+j*.465,sign*(.43+j*.097),-.36));w=(h-q).normalized()
   m.rod(q,h,.068,'Cable',8)
   for v1,v2 in [(h,q),(q,h)]:m.rod(v1,v1.lerp(v2,.041),.157,'Nickel',10,.092)
   for dst,rad,ma in [(.91,.214,'Steel'),(1.05,.175,'Ivory'),(2.31,.155,'Nickel'),(2.501,.12,'Cable')]:
    m.rod(q+w*dst,q+w*(dst+.114),rad,ma,12)
   m.rod(q+w*.661-X*.167,q+w*.661+X*.167,.095,'Nickel',10)
  for a in ring(40):
   at=end0+V((2.044*cos(a),2.679*sin(a),.158))
   m.rod(at,at+Z*1.001,.039,'Ivory')
  for k in [.07,.96]:
   m.path([end0+V((2.044*cos(t),2.679*sin(t),.157+k)) for t in grid(0,tau,64)],.067,'Ivory')
  m.box((11.22,sign*2.231,-3.263),(11.274,1.186,.223),'Chassis')
  for x in grid(5.622,16.809,15):
   m.cyl((x,sign*2.793,-2.677),.037,1.121,'Steel')
   m.box((x,sign*2.232,-3.483),(.099,1.157,.218),'Enamel')
   m.cyl((x,sign*2.353,-3.644),.067,.098,'Pod LED',10)
  for h in [-2.193,-2.636,-2.976]:m.rod((5.62,sign*2.79,h),(16.801,sign*2.79,h),.036,'Nickel')
  for x in grid(6.496,16.732,5):m.rod((x,sign*2.431,-3.321),(x,sign*.72,-.331),.081,'Chassis')
 for x in [8.661,12.131,16.287]:m.box((x,0,-3.411),(.218,5.563,.26),'Rail')
 m.finish('A frame | welded sections • pivot bearings & backstays',GE,parent=base)

 # Each polygon sector has two spaced longitudinal tubes, a staggered inner chord and a trussed face.
 m=Mesh()
 inside=54.947;outside=61.822;span=3.423;step=tau/64;track=61.052
 for j,a in enumerate(ring(64)):
  b=a+step;c=a+.5*step
  L=p(c,inside);H=p(c+step,inside)
  m.rod(L,H,.241,'Enamel',16)
  for sign in [-1,1]:
   at=p(a,outside,sign*span);to=p(b,outside,sign*span)
   m.rod(at,to,.222,'Enamel',16)
   for knot in (at,to):
    m.rod(knot,L,.147,'Enamel',12)
    m.rod(knot.lerp(L,.021),knot.lerp(L,.031),.172,'Ivory',12)
    m.rod(knot.lerp(L,.946),knot.lerp(L,.963),.167,'Ivory',12)
   # Cantilevered flat friction tracks, continuous around the outer sides.
   flange=p(a,track,sign*4.268)
   m.rod(at,flange,.149,'Enamel',10)
   m.rod(L.lerp(at,.536),flange,.089,'Ivory',8)
   m.rod(flange,flange+sign*X*.159,.197,'Steel',12,.163)
   m.rod(at-p(a+pi/2,.166),at+p(a+pi/2,.166),.262,'Ivory',16)
   for phase in [0.,.333,.667]:
    t=a+step*phase
    m.rod(p(t,61.07,sign*3.212),p(t,track,sign*4.281),.084,'Enamel')
    m.rod(p(t,61.07,sign*3.212),p(t,61.721,sign*3.365),.068,'Ivory')
   if not j%2:
    m.rod(p(a,62.123,sign*3.425),p(b,62.123,sign*3.425),.047,'Pod LED',8)
   for x in [.236,.377]:
    w=p(c,inside-.134,sign*x)
    m.rod(w-p(c,.217),w+p(c,.152),.059,'Ivory',7)
    m.rod(w,w-X*sign*.187,.082,'Nickel')
  m.rod(p(a,outside,-span),p(a,outside,span),.147,'Ivory',12)
  # Crossing diagonal tubes on the outward-facing plane. These span a full chord.
  for sign in (-1,1):
   m.rod(p(a,outside+sign*.094,sign*span),p(b,outside+sign*.094,-sign*span),.084,'Enamel',10)
  # Cable runs, clamps and transverse rungs on the narrow service ladder.
  for x in (-.357,-.191,-.064,.064,.191,.357):
   rad=inside-.265 if abs(x)>.34 else inside-.368
   m.rod(p(c,rad,x),p(c+step,rad,x),.036 if abs(x)<.35 else .048,'Steel' if abs(x)<.25 else 'Ivory',6)
  for k in range(16):
   t=c+step*k/16
   m.rod(p(t,inside-.291,-.448),p(t,inside-.291,.448),.019,'Steel',5)
  m.rod(p(c,inside-.351,-.466),p(c,inside-.351,.466),.051,'Ivory')
 for sign in [-1,1]:
  m.hoop((4.166*sign,0,0),60.977,.106,'Ivory',X,512,8)
  for t in ring(512):
   t2=t+tau/512
   corners=[p(t0,track+dy,sign*4.312+dx) for t0 in [t,t2] for dx,dy in [(-.112,-.163),(-.112,.163),(.112,.163),(.112,-.163)]]
   m.add(corners,cube,'Enamel')
   m.rod(p(t,track,sign*4.425),p(t2,track,sign*4.425),.052,'Steel',6)
 lattice=m.finish('Wheel Ø120 | 64 chord truss, side tracks & inner ladder',GR,parent=rotor)
 lattice['sectors']=64;lattice['clear span at outer tube axes']=6.846

 # Cantilevered bearing cradles. The transparent pods counter-rotate on paired running rings.
 m=Mesh();radius=base['orbit_m']
 for t in ring(32):
  r=p(t,1);d=p(t+pi/2,1)
  for sign in [-1,1]:
   for side0 in (-1,1):
    v=p(t,radius,sign*1.28)
    roller=v-2.429*cos(.486)*r+d*(side0*2.429*sin(.486))
    m.rod(roller-X*.141,roller+X*.141,.184,'Chassis',16)
    m.rod(roller-X*.259,roller+X*.259,.092,'Nickel',12)
    for dx in (-.197,.197):
     at=roller+X*dx
     m.rod(at,p(t,outside,sign*1.279+dx),.084,'Ivory',8)
     m.rod(at,p(t+side0*.041,outside,sign*1.273+dx),.103,'Enamel',8)
     m.rod(at-X*.058,at+X*.058,.118,'Steel',8)
    m.rod(roller-r*.104,p(t,outside,sign*2.76),.127,'Enamel',10)
    m.rod(p(t+side0*.041,outside,sign*1.279),p(t+side0*.041,outside,sign*3.34),.12,'Enamel',10)
   for q in [1.087,1.481]:
    pivot=p(t,radius,sign*q)
    m.path([pivot-r*(2.553*cos(k))+d*(2.553*sin(k)) for k in grid(-.541,.541,12)],.064,'Nickel',8)
 m.finish('Bearing cradles • four rollers per capsule',GR,parent=rotor)

 m=Mesh()
 for j,t in enumerate(ring(32,step*.5)):
  for s,x in [(-1,-5.34),(1,4.654)]:
   a=p(t,2.172,x);b=p(t,inside-.021,0)
   m.rod(a,b,.035,'Cable',8)
   m.rod(a,a.lerp(b,.027),.133,'Steel',12,.071)
   m.rod(b,b.lerp(a,.031),.097,'Nickel',8,.052)
   for h in (.016,.021,.03):m.rod(a.lerp(b,h),a.lerp(b,h+.002),.115,'Ivory',10)
   if j%4==0:
    start=p(t+.112*s,2.008,x+.06*s);end=p(t+4*step*s,inside,0)
    m.rod(start,end,.041,'Cable')
    m.rod(start,start.lerp(end,.024),.14,'Nickel',12,.079)
    m.rod(end,end.lerp(start,.017),.117,'Steel',8,.068)
 lines=m.finish('64 × 70 mm • spokes & 16 rotation stays',GR,parent=rotor)
 lines['radial']=64;lines['torque']=16
 pod=pod_mesh()
 for i,t in enumerate(ring(32)):
  at=p(t,radius)
  if i==0:
   proto=pod.finish('Capsule 01',GP,at,parent=rotor);o=proto
   o.asset_mark()
  else:o=clone(proto,GP,at,parent=rotor);o.name='Capsule %02d'%(i+1 if i<12 else i+2)
  tween(o,'rotation_euler',[(1,(0,0,0)),(43201,(-tau,0,0))])
wheel_13()
