"""Whitehall. Short street fronts measured from the footprint edges, with individual masonry and attic profiles."""
RUS=V((-338.707,37.187,5.12));RA=.1878-pi*.5
GWY=V((-333.253,20.502,5.12));GWY_A=.1036-pi*.5
DOVER_P=V((-381.538,32.615,5.12));DOVER_A=.1396+pi*.5
CAB_P=V((-372.024,-34.171,5.12));CAB_A=.0491+pi*.5
def brickflat(m,x,y,z,w,ma,light):
 m.box((x,y+.002,z+.13),(w+.274,.137,.256),ma)
 for j in range(15):
  a=(j-7)/14
  m.beam((x+a*(w+.071),y-.074,z),(x+a*(w+.341),y-.073,z+.25),.016,.014,light)
def labelfront(t,p,a,x,y,z,h,ma,group):
 return label(t,local(p,a,x,y,z),h,ma,group,rot=(pi/2,0,a))
def crowncap(m,x,y,z,h,r,ma='Roof lead',n=28):
 loops=[]
 for f,d in [(.01,1),(.077,1.028),(.1,.99),(.311,.918),(.594,.719),(.822,.481),(.918,.283),(.947,.252),(1,.203)]:
  loops.append([V((x,y,z+h*f))+unit(a)*r*d for a in ring(n)])
 for qa,qb in chain(loops):
  m.add(qa+qb,side(n),ma,True)
 m.face(loops[-1],ma)
 for j in range(0,n,3):m.path([q[j] for q in loops],.027*r,'Steel' if ma=='Roof lead' else 'Jones',6)
def ends(m,x,y,z,w,h,ma,rd,cnt,top=0):
 for j in range(cnt):
  streetbay(m,x+w*((j+.5)/cnt-.5),y,z,w/cnt+.015,h,min(1.52,w/cnt*.544),h*.579,h*.191,ma,'Stone sash',2,3,rd,moulding=top,detail=0)
def rusi():
 group=WH+'/59c   RUSI';rd=Random(31117836)
 m=Mesh();g=buildings[31117836][1]
 def limit(dx):return Polygon([local(RUS,RA,x,y)[:2] for x,y in [(-14,-3),(10,-3),(10,dx),(-14,dx)]])
 # 2 storey bowed reading room to the rear. Four storeys to the west.
 m.prism(g.buffer(-.53,join_style=2)-limit(.35),2.72,20.19,'Lime','Roof lead')
 m.prism(limit(18.3).intersection(g.buffer(-.639,join_style=2)),19.21,23.343,'Lime','Slate')
 m.reset(RUS,RA)
 for j in [-1.5,-.5,.5,1.5]:
  x=j*3.265
  for z,h,b,r,t,k in [(-.367,5.117,1.432,1.414,2.652,0),(4.747,4.217,.734,1.491,2.654,1),(8.963,4.928,.762,1.586,3.204,2),(13.873,3.92,.723,1.328,2.196,3)]:
   streetbay(m,x,-.039,z,3.28,h,r,t,b,'Victorian' if k<2 else 'Soane','Stone sash',2,4 if k<2 else 3,rd,'arch' if k==2 else 'flat',moulding=int(k>0),courses=.388 if k<2 else 0)
   if k==1:
    m.cyl((x,-.031,z+.677),1.071,.154,'Paine',18)
    m.cyl((x,-.035,z+.504),.967,.247,'Jones',18,1.036)
    for u in grid(-1,1,9):m.rod((x+.843*u,-.221-.659*sqrt(max(0,1-u*u)),z+.721),(x+.843*u,-.212-.659*sqrt(max(0,1-u*u)),z+1.067),.017,'Tarred iron',5)
    m.path([(x+.851*cos(a),-.187+.66*sin(a),z+1.071) for a in grid(pi,2*pi,16)],.032,'Tarred iron',6)
   if k==2:
    for s in [-1,1]:
     order(m,x+s*1.041,-.216,9.511,2.482,.117,'Jones',1)
    rosette(m,x,-.313,13.211,.211,8,'Paine')
   if k==3:carvedgarland(m,x,-.133,17.325,3.072,rd)
  decorated_rail(m,x,-.09,18.208,3.188,.846)
 for z,w,b in [(0.291,.462,.556),(4.602,.513,.874),(8.81,.457,.863),(13.672,.419,.893),(14.196,.273,.733),(16.998,.262,.662),(17.72,.692,1.01),(18.085,.169,1.15)]:band(m,0,-.071,z,13.091,w,b)
 for x in grid(-6.32,6.32,27):m.box((x,-.456,17.575),(.202,.513,.367),'Paine')
 # Central Gibbs surround. A dark lobby behind a real double door, external name tablets.
 m.box((0,-.172,2.327),(1.859,.384,4.721),'Jones')
 doorleaf(m,0,-.661,.195,1.767,3.423,'Tarred iron','Cedar')
 for s in [-1,1]:
  blockrow(m,s*1.013,-.584,-.13,.309,3.781,'Jones',.427,.458,True)
  walllamp(m,s*1.347,-.396,3.082,.691)
  m.box((s*1.183,-.668,1.429),(.413,.067,.296),'Bronze')
  m.box((s*1.183,-.708,1.429),(.357,.024,.241),'Gilt')
  labelfront('RUSI',RUS,RA,s*1.183,-.727,1.44,.089,'Recess',group)
 m.box((0,-.433,3.923),(2.324,.446,.451),'Jones')
 band(m,0,-.422,4.211,2.734,.442,.971)
 labelfront('ROYAL UNITED SERVICES INSTITUTE',RUS,RA,0,-.672,3.908,.102,'Tarred iron',group)
 m.box((0,-.711,.061),(2.873,1.058,.172),'Granite')
 # The polygonal corner turret has its own vertical axis, based on the measured DSM peak.
 tx=4.207;ty=2.96
 for z,r,d,ma in [(18.173,1.689,.343,'Soane'),(18.571,1.497,.529,'Victorian'),(18.953,1.677,.212,'Jones'),(19.799,.851,1.597,'Dark bronze' if 'Dark bronze' in mats else 'Black bronze'),(20.771,1.571,.413,'Jones')]:
  m.cyl((tx,ty,z),r,d,ma,8,phase=pi/8,s=False)
 for a in ring(8,pi/8):
  order(m,tx+1.247*cos(a),ty+1.247*sin(a),18.971,1.687,.128,'Jones',1)
 crowncap(m,tx,ty,20.921,1.423,1.422,'Soane',24)
 skyurn(m,tx,ty,22.121,.666)
 pipe(m,-6.518,.066,17.812,-.445)
 m.reset(local(RUS,RA,-8.087,.819),RA)
 for j,(z,h) in enumerate([(-.263,5.017),(4.745,4.216),(8.951,4.896),(13.839,3.955)]):
  ends(m,0,-.011,z,3.175,h,'Paine',rd,1)
  band(m,0,-.057,z+h,3.175,.287,.482)
 # East bow and returns of yellow stock brick.
 for a,b in chain(list(g.simplify(.425).exterior.coords)):
  p=V((*a,5.12));d=V((*b,5.12))-p;v=d.length
  if (p+d*.5-RUS).dot(unit(RA+pi*.5))<4.03 or v<2.5:continue
  m.reset(p+d*.5,atan2(d.y,d.x))
  h0=(18.13 if v>12 else 15.076)
  ns=4 if h0>16 else 3
  for j in range(ns):ends(m,0,-.078,j*h0/ns-.17,v,h0/ns+.176,'Lime',rd,max(1,round(v/2.691)),1)
  band(m,0,0,h0,v,.413,.783)
 m.finish('Aston Webb & Bell • Whitehall and turret',group)
def gwydyr():
 group=WH+'/59d   Gwydyr House';rd=Random(31119923)
 m=Mesh();g=buildings[31119923][1]
 m.prism(g.buffer(-.598,join_style=2),2.42,21.987,'Lambeth stock','Slate');m.reset(GWY,GWY_A)
 levels0=[(-.366,5.093,1.524,2.43),(4.713,5.413,1.139,3.116),(10.118,4.258,.886,2.487),(14.373,2.802,.542,1.612)]
 for side0 in [-1,1]:
  m.reset(local(GWY,GWY_A,0,0 if side0==-1 else 13.76),GWY_A+(0 if side0==-1 else pi))
  for x in [-8.185,-4.85,0,4.85,8.185]:
   for j,(z,h,k,sz) in enumerate(levels0):
    center=(x==0 and side0<0);w=3.35 if abs(x)>6 else 3.347 if x else 6.361
    if center and j<2:
     if j==0:
      streetbay(m,0,0,z,w,h,2.941,3.663,1.045,'Lambeth stock','Tarred iron',2,3,rd,'gate')
      for s in [-1,1]:
       order(m,s*1.333,-.39,.661,3.663,.181,'Jones',0)
       order(m,s*.833,-.354,.661,3.672,.099,'Paine',0)
       walllamp(m,s*1.939,-.146,3.027,.732)
       m.box((s*1.847,-.139,1.943),(.522,.064,.391),'Bronze')
       labelfront('GWYDYR' if s<0 else 'CYMRU',GWY,GWY_A,s*1.847,-.185,1.938,.079,'Gilt',group)
      band(m,0,-.325,4.446,3.811,.694,1.028)
      for j0 in range(4):m.box((0,-1.767+j0*.383,.088+j0*.159),(3.491,.41,.191),'Granite')
      for s in (-1,1):
       for k0 in range(5):m.rod((1.737*s,-1.871+k0*.34,.033+k0*.149),(1.737*s,-1.871+k0*.34,1.141+k0*.117),.024,'Tarred iron',5)
       m.rod((1.737*s,-1.924,1.131),(1.737*s,-.311,1.694),.035,'Tarred iron')
     else:
      for dx in [-1.104,0,1.104]:
       streetbay(m,dx,-.138,z,1.387 if not dx else .884,h,1.24 if not dx else .614,3.694 if not dx else 3.077,1.048,'Jones','Stone sash',2 if not dx else 1,5,rd,'arch' if not dx else 'flat',moulding=0)
      for dx in [-2.344,2.344]:m.box((dx,.376,7.417),(1.723,.762,5.411),'Lambeth stock')
      for dx in [-1.506,-.706,.706,1.506]:order(m,dx,-.381,5.474,3.581,.135,'Jones',1)
      decorated_rail(m,0,-.355,4.831,3.183,.81)
      lintel(m,0,-.247,9.452,1.24,.338,'Jones',True,.361)
     continue
    sw=1.367 if j<3 else 1.202
    streetbay(m,x,.009,z,w,h,sw,sz,k,'Lambeth stock','Stone sash',2,4 if j<3 else 2,rd,moulding=0)
    brickflat(m,x,0,z+k+sz,sw,'St James coal','Paine')
    for s in (-1,1):
     m.box((x+s*(sw*.5+.069),.003,z+k+sz*.5),(.068,.104,sz+.012),'St James coal')
  for z,d,w in [(.167,.416,.472),(4.713,.183,.334),(10.116,.148,.301),(13.991,.509,.681),(14.384,.268,.96),(17.167,.579,.708)]:band(m,0,-.066,z,19.868,d,w,'Paine','Jones')
  for x in grid(-9.784,9.784,49):m.box((x,-.31,14.102),(.181,.414,.331),'Jones')
  for s in [-1,1]:pipe(m,s*9.578,.04,16.948,-.304)
 m.reset(GWY,GWY_A)
 for s in [-1,1]:
  fineiron(m,5.947*s,-2.186,0,8.02,1.474,True)
  m.box((s*5.95,-2.17,.113),(8.071,.307,.239),'Granite')
  for k in [1.961,6.373,9.853]:
   m.box((s*k,-2.198,.833),(.263,.296,1.669),'Tarred iron')
   m.ell((s*k,-2.198,1.729),(.166,.166,.141),'Bronze',9,4)
  m.box((s*7.021,7.91,17.496),(2.126,1.147,2.416),'St James coal')
  band(m,s*7.021,7.91,18.708,2.201,.27,1.281)
  for u in range(5):m.cyl((s*7.021+(u-2)*.383,7.91,19.074),.149,.624,'Chimney' if 'Chimney' in mats else 'Cedar',8)
  m.reset(local(GWY,GWY_A,s*9.884,6.752),GWY_A+s*pi/2)
  for z,h,_,_ in levels0:ends(m,0,0,z,13.524,h,'Lambeth stock',rd,4)
  m.reset(GWY,GWY_A)
 m.finish('London stock • Venetian window and entrance',group)
rusi()
gwydyr()
def dover():
 group=WH+'/59e   Dover House';rd=Random(1902531);m=Mesh()
 g=buildings[1902531][1]
 m.prism(g.buffer(-.422,join_style=2),3.044,10.968,'Soane','Slate')
 m.reset(DOVER_P,DOVER_A)
 m.box((-1.127,26.47,8.879),(28.225,20.048,9.074),'Paine')
 pyramid(m,-1.235,26.461,13.271,16.045,27.675,19.607,18.242,.901,'Slate')
 for x in [-10.24,-6.742,-3.461,-.07,3.28,6.717,10.162]:
  m.box((x,19.921,14.813),(2.026,1.619,1.818),'Soane')
  m.box((x,19.021,14.787),(1.216,.229,1.346),'Window')
  m.box((x,18.906,14.788),(.061,.125,1.401),'Stone sash')
  pyramid(m,x,19.944,15.617,16.12,2.222,1.933,.197,1.84,'Slate')
 for x in [-11.296,-5.634,5.634,11.296]:
  m.box((x,24.473,15.397),(1.314,2.227,4.744),'Victorian')
  band(m,x,24.473,17.706,1.467,.416,2.363)
  for y in [23.716,24.206,24.711,25.216]:m.cyl((x,y,18.093),.201,.566,'Cedar',9)
 for p0,ang in [(local(DOVER_P,DOVER_A,0,16.016),DOVER_A),(local(DOVER_P,DOVER_A,0,37.32),DOVER_A+pi)]:
  m.reset(p0,ang)
  for x in [-10.211,-5.112,0,5.113,10.219]:
   for j,(z,h,sz) in enumerate([(-.2,4.462,2.512),(4.261,4.941,2.64),(9.199,4.061,2.197)]):
    streetbay(m,x,-.036,z,5.118,h,1.931,sz,1.066,'Paine','Stone sash',2,3,rd,'arch' if not j else 'flat',moulding=2 if j==1 else 1)
  band(m,0,-.011,13.307,25.619,.711,.852)
  band(m,0,-.015,4.211,25.639,.416,.741)
  fineiron(m,0,-.594,4.429,24.741,.942)
 m.reset(DOVER_P,DOVER_A)
 m.cyl((.086,8.699,7.103),6.883,3.687,'Soane',36)
 m.cyl((.086,8.699,8.965),6.954,.457,'Jones',36)
 crowncap(m,.086,8.699,9.139,1.421,6.636,'Roof lead',36)
 m.cyl((.086,8.699,10.745),1.62,.517,'Crown glass',24)
 m.cyl((.086,8.699,11.076),1.821,.298,'Roof lead',24,1.413)
 # Paine's central gate, projecting Holland portico and pairs of columns along the screen.
 streetbay(m,0,-.133,-.177,8.846,6.711,2.182,4.526,.394,'Soane','Cornflower',2,3,rd,'gate',courses=.434)
 m.box((0,-.021,2.011),(1.968,.138,3.468),'Cornflower')
 for s in [-1,1]:
  for h,sz in [(.764,.804),(2.464,1.837)]:
   m.box((s*.468,-.138,h),(.867,.119,sz),'Cornflower')
   for t in [-1,1]:
    m.box((s*.468+t*.366,-.196,h),(.036,.069,sz-.073),'Steel')
    m.box((s*.468,-.198,h+t*(sz*.5-.076)),(.741,.066,.026),'Steel')
  m.ell((s*.131,-.219,1.317),(.06,.063,.057),'Gilt',7,4)
  for x in [1.426,4.046]:order(m,s*x,-2.167,-.127,5.921,.307,'Jones',1)
  # Left and right wing length differs with the shape of the surviving palace.
  ex=-22.217 if s<0 else 18.66
  blockrow(m,s*7.881,-.029,-.29,6.957,6.117,'Soane',.441,.81)
  for j in (5.092,10.517):
   order(m,s*j,-.599,-.062,5.879,.319,'Jones',1)
   band(m,s*j,-.273,6.163,1.483,.905,1.586)
   skyurn(m,s*j,-.532,6.632,1.093)
  bw=abs(ex)-11.241;mx=ex-s*bw*.5
  blockrow(m,mx,-1.347,-.241,bw+.131,6.231,'Soane',.462,1.674)
  decorated_rail(m,mx,-1.229,6.611,bw,.796)
  band(m,mx,-1.276,6.21,bw,.747,.892)
  band(m,s*7.821,-.054,6.161,6.98,.79,.927)
  for u in grid(12.229,abs(ex)-.5,3):
   m.box((s*u,-1.433,6.971),(.471,.652,1.077),'Jones')
  for u in [5.733,7.301,9.333]:
   m.box((s*u,-.009,3.162),(.045,.13,6.072),'Paine')
  fineiron(m,s*6.924,-1.094,.033,11.011,1.613,True)
  fineiron(m,s*2.579,-1.864,.022,2.106,1.517)
  m.box((s*1.637,-.143,1.928),(.639,.088,.427),'Bronze')
  labelfront('DOVER HOUSE' if s<0 else 'SCOTLAND',DOVER_P,DOVER_A,s*1.637,-.209,1.927,.077,'Gilt',group)
 band(m,0,-1.24,6.193,9.377,.987,3.035)
 lintel(m,0,-2.333,6.947,9.514,1.768,'Jones',False,1.359)
 for x in [-4.511,-2.746,2.746,4.511]:
  m.cyl((x,-3.017,.513),.099,1.119,'Tarred iron',8,.079);m.cyl((x,-3.017,1.046),.094,.046,'Nickel',9)
 m.finish('Holland • screen, portico, rear range & domed hall',group)
 awash('Dover House • upwash',local(DOVER_P,DOVER_A,0,-3.617,.529),local(DOVER_P,DOVER_A,0,0,5.321),3.281,1.719,257)
def rearbays(m,g,p,a,ns,h,ma,rd,skip=1.43):
 # Secondary elevations follow the winding plan, including the courtyard loops.
 for r in [orient(g).exterior,*orient(g).interiors]:
  for a0,b0 in chain(list(r.simplify(.55).coords)):
   dx=V((*b0,0))-V((*a0,0));l=dx.length;mid=V((*a0,5.12))+dx*.5
   if l<2.545 or (mid-p).dot(unit(a+pi/2))<skip:continue
   m.reset(mid,atan2(dx.y,dx.x))
   for j in range(ns):ends(m,0,-.046,h/ns*j-.254,l,h/ns+.267,ma,rd,max(1,round(l/3.711)),int(j==1))
   band(m,0,0,h,l,.573,.742,'Soane','Paine',0)
   band(m,0,0,h/ns,l,.327,.466,'Paine','Jones',0)
def cabinet():
 group=WH+'/59f   Cabinet Office';rd=Random(1105485949);m=Mesh()
 g=buildings[1105485949][1].simplify(.241)
 m.prism(g.buffer(-.587,join_style=2),2.137,20.22,'Paine','Slate')
 rearbays(m,g,CAB_P,CAB_A,3,15.151,'Stock',rd)
 m.reset(CAB_P,CAB_A)
 w=3.891
 pyramid(m,0,9.724,15.142,18.873,88.68,12.566,80.782,6.097,'Roof lead')
 for s in (-1,1):
  m.box((s*34.931,7.751,16.733),(19.453,13.727,3.269),'Victorian')
  for y in [4.466,10.732]:
   for x in [-22.214,-13.1,14.756,21.888]:
    m.box((x,y,17.781),(1.333,1.942,5.276),'Stock')
    band(m,x,y,20.267,1.512,.252,2.07)
    for jj in [-.656,-.239,.18,.607]:m.cyl((x,y+jj,20.616),.151,.519,'Cedar',8)
 for i in range(-11,12):
  x=i*w
  y=-.384 if abs(i)>=7 else 0
  door=i in [-9,-4,4,9]
  streetbay(m,x,y,-.433,w+.008,6.616,1.852 if door else 1.714,4.294 if door else 3.231,.842 if door else 1.982,'Soane','Tarred iron' if door else 'Stone sash',3,5,rd,doors=door,courses=.431)
  if door:
   m.box((x,y+.071,2.369),(1.643,.114,3.824),'Tarred iron')
   for s in [-1,1]:
    m.box((x+s*.937,y-.126,2.666),(.203,.397,4.572),'Jones')
    for k,d in [(1.464,1.41),(3.375,1.891)]:
     m.box((x+s*.411,y-.013,k),(.669,.111,d),'Wrought')
     m.box((x+s*.411,y-.069,k),(.594,.067,d-.156),'Tarred iron')
    m.ell((x+s*.157,y-.141,1.701),(.057,.066,.061),'Gilt',9,5)
    m.box((x+s*1.464,y-.16,2.059),(.657,.091,.227),'Bronze')
    m.box((x+s*1.464,y-.221,2.057),(.601,.063,.189),'Gilt')
    labelfront('CABINET OFFICE' if s==-1 else 'WHITEHALL',CAB_P,CAB_A,x+s*1.464,y-.268,2.066,.066,'Recess',group)
   band(m,x,y-.187,4.836,2.711,.533,.714)
   labelfront('70',CAB_P,CAB_A,x,y-.249,4.269,.211,'Gilt',group)
   for u in range(3):m.box((x,y-2.331+u*.279,-.002+.073*u),(2.564,.356,.337+.148*u),'Granite')
   m.box((x,y-1.128,.231),(2.561,1.713,.492),'Jones')
   for s in [-1,1]:
    m.box((x+s*1.2,y-1.091,.891),(.231,1.847,1.261),'Jones')
    band(m,x+s*1.2,y-1.094,1.53,.316,.179,1.977)
   if i in (-9,9):
    f=local(CAB_P,CAB_A,x,y-.296,5.344);tip=local(CAB_P,CAB_A,x,y-4.737,7.972)
    m.rod((x,y-.248,5.306),(x,y-4.737,7.972),.047,'Ivory',10,.031)
    m.ell((x,y-4.737,7.972),(.079,.072,.09),'Gilt',9,4)
    unionflag(tip-Z*.757,2.812,.086*i)
  else:
   decorated_rail(m,x,y-1.755,.381,w+.04,1.066)
   m.box((x,y-1.674,.232),(w+.021,.417,.527),'Soane')
   m.box((x,y-.929,.062),(w,1.441,.133),'Recess')
  streetbay(m,x,y,6.16,w+.027,5.113,1.673,3.114,.696,'Jones','Stone sash',2,5,rd,moulding=1)
  decorated_rail(m,x,y-.291,6.159,1.863,.722)
  streetbay(m,x,y,11.268,w+.028,3.524,1.721,1.706,.277,'Soane','Stone sash',2,2,rd,moulding=1)
  if abs(i)>=7:
   streetbay(m,x,y,15.016,w+.022,3.427,1.517,1.728,.667,'Paine','Stone sash',2,2,rd,moulding=1)
   band(m,x,y-.29,18.358,w,.456,.877)
   for s in (-1,1):m.box((x+1.733*s,y-.133,16.694),(.432,.531,3.209),'Soane')
  else:decorated_rail(m,x,y-.074,15.284,w-.017,1.047)
  for z,d,t in [(5.707,.366,.696),(6.095,.334,1.026),(10.958,.238,.566),(13.907,.253,.652),(14.392,.609,.839),(14.916,.376,1.293),(15.178,.213,1.384)]:
   band(m,x,y-.116,z,w+.013,d,t,'Jones','Paine',0)
  for j in range(10):m.box((x+(j-4.5)*.389,y-.61,14.761),(.157,.409,.279),'Paine')
  for j in [-1,0,1]:rosette(m,x+1.03*j,y-.574,14.424,.134,7,'Soane')
 for j in range(24):
  x=(j-11.5)*w;y=-.385 if abs(x)>25.03 else 0
  order(m,x,y-.123,6.179,7.728,.351,'Jones',2)
  if abs(x)>24.37:m.box((x,y+.103,9.972),(1.167,.461,7.915),'Jones')
  z=18.611 if abs(x)>24.37 else 15.274
  m.box((x,y-.124,z+.604),(.718,.803,1.157),'Jones')
  band(m,x,y-.123,z+1.162,.766,.137,.773)
  if j%2 or abs(x)>24:skyurn(m,x,y-.124,z+1.263,1.128)
  if j in (5,18,0,23):pipe(m,x+.519*(1 if j<12 else -1),.015,14.912,-.697)
 m.finish('Privy Council • 23 windows, 4 entrances',group)
dover()
cabinet()
