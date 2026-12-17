"""Horse Guards. Datum at centre of Whitehall gatehouse front. The long axis follows the foot passage."""
HP=V((-414.15,91.849,5.12));HA=.2263
def hg(x,y,z=0):return local(HP,HA,x,y,z)
def guards():
 group=WH+'/59a   Horse Guards'
 rd=Random(133153176);m=Mesh()
 # The street footprint beyond the clock block ends at the rear colonnade.
 g=buildings[133153176][1]
 def cut(a,b,c,d):return Polygon([hg(x,y)[:2] for x,y in [(a,b),(c,b),(c,d),(a,d)]])
 m.prism(g-cut(-26.1,-6.295,6.1,6.403),2.497,12.421,'Paine','Slate')
 # Carriageway and pedestrian passages through the gatehouse, between the two arcaded elevations.
 m.reset(HP,HA)
 m.box((-11.875,.062,9.383),(22.117,12.696,8.124),'Soane')
 for s in [-1,1]:
  m.box((-11.754,s*7.946,9.514),(20.625,3.67,7.572),'Soane')
  m.box((-11.426,s*12.747,9.008),(26.36,6.507,6.745),'Soane')
  m.box((-10.192,s*24.721,9.105),(9.924,17.098,5.465),'Soane')
  pyramid(m,-10.159,s*24.899,11.633,13.008,10.668,18.011,.337,12.919,'Slate')
  pyramid(m,3.965,s*24.73,7.31,10.811,18.914,18.364,8.219,.729,'Slate')
  pyramid(m,-14.511,s*40.097,11.314,14.547,16.158,13.056,5.381,.291,'Slate')
  # Roof to Whitehall outside pavilions
  pyramid(m,19.361,s*28.695,8.9,12.768,11.878,25.844,.397,17.179,'Slate')
  for x in (-19.492,-8.178,-3.528,7.353,16.714):
   y=s*(27.284 if x>-18 else 42.66);h=15.011 if x<0 else 12.793
   m.box((x,y,h-1.473),(1.337,1.023,4.083),'Paine')
   band(m,x,y,h+.529,1.512,.364,1.196)
   for u in (-.361,0,.352):m.cyl((x+u,y,h+.873),.117,.611,'Rustication',7,.092)
 pyramid(m,-11.769,.067,13.313,15.498,23.734,30.915,16.961,18.113,'Roof lead')
 # Four corner blocks. The roof of each rises above the linking balustrade.
 for face,front,sign in [(0,0,1),(-23.65,1,-1)]:
  angle0=HA+sign*pi/2
  m.reset(hg(face,.064),angle0)
  for u,v,w,ma in [(0,6.148,4.255,'Rustication'),(-4.591,3.121,1.876,'Paine'),(4.591,3.121,1.876,'Paine')]:
   streetbay(m,u,0,-.419,v,5.584,w,(4.679 if u==0 else 4.014)+.312,.101,ma,style='void',detail=1,courses=.439)
   m.box((u,-.089,4.891 if not u else 4.153),(.498,.443,.561),'Soane')
  for j in [-1,0,1]:
   x=3.821*j
   m.box((x,.41,9.166),(4.476,.58,8.572),'Soane')
   if j:
    streetbay(m,x,-.062,5.142,3.721,5.956,1.47,2.719,1.486,rd=rd)
   else:
    m.box((x,.17,7.998),(3.781,.57,5.68),'Paine')
    m.path([(1.986*cos(t),-.273,8.923+sin(t)*1.989) for t in grid(0,pi,24)],.061,'Rustication')
    for dx in [-1.957,1.957]:m.cyl((dx,-.189,7.441),.091,2.966,'Rustication',7)
    streetbay(m,x,-.21,5.228,3.762,5.38,1.529,2.711,1.391,rd=rd,moulding=2)
   decorated_rail(m,x,-.267,5.511,1.882,.664,'Jones')
   streetbay(m,x,-.101,10.659,3.766,2.974,1.229,1.356,.719,rd=rd,moulding=0)
  for dx in (-5.882,5.882):
   m.box((dx,.132,9.437),(.748,.51,8.377),'Soane')
  for h in [5.174,5.584,13.219]:
   band(m,0,-.096,h,12.412,.446,.566)
  lintel(m,0,-.067,13.713,12.947,2.886,'Soane',False,.787)
  for j,x in enumerate(grid(-6.09,6.112,24)):
   m.box((x,-.419,13.311),(.196,.391,.166),'Jones')
   m.box((x,-.421,13.631+(6.421-abs(x))*.446),(.221,.363,.178),'Jones')
  # Cartouche and paired relief supports. Silhouette relief, no portrait meshes.
  m.ell((0,-.251,14.634),(.851,.307,.886),'Paine',14,7)
  m.hoop((0,-.484,14.711),.57,.099,'Jones',Y,23)
  for s in [-1,1]:
   m.ell((s*1.192,-.303,14.526),(.411,.264,.671),'Jones',8,4)
   m.ell((s*1.101,-.383,15.161),(.328,.211,.318),'Paine',8,4)
   m.rod((s*1.283,-.291,14.657),(s*2.452,-.203,14.109),.277,'Jones',7,.171)
   m.path([(s*.391,-.42,13.977),(s*1.657,-.526,13.897),(s*2.37,-.463,14.187),(s*2.91,-.344,13.963)],.096,'Paine')
  for sign0 in [-1,1]:
   yp=(12.856 if not front else 13.039)*sign0
   fx=4.396 if not front else -24.939
   mid=fx-3.844*sign
   m.reset(hg(mid,yp),angle0)
   m.box((0,.128,9.769),(7.216,6.71,11.092),'Paine')
   pyramid(m,0,0,15.905,17.573,7.29,7.427,1.431,.928,'Dull lead')
   for k in range(4):
    b=angle0+k*pi*.5;t=hg(mid,yp)+unit(b-pi/2)*3.638
    m.reset(t,b)
    for level,h,win,z0,style in [(0,5.202,2.082,1.331,'arch'),(5.191,5.507,3.154,1.407,'arch'),(10.691,2.063,1.316,.354,'flat'),(12.869,3.539,1.529,1.037,'flat')]:
     streetbay(m,0,-.239,level,7.231,h,1.571 if level<10 else 1.369,win,z0,'Soane','Stone sash',2,3,rd,style,detail=int(k==0 or k==2),moulding=0,courses=.534 if level<1 else 0)
    for z0 in [.716,5.185,12.798,13.183,16.326]:band(m,0,-.232,z0,7.346,.288 if z0!=12.798 else .627,.642)
    if k==0:
     lintel(m,0,-.51,10.188,2.554,.692,arch=True)
     decorated_rail(m,0,-.491,5.819,2.11,.664,'Jones')
     for r0 in grid(-3.187,3.187,14):m.box((r0,-.423,12.414),(.166,.272,.171),'Paine')
    for d0 in [-1,1]:m.box((3.452*d0,-.164,6.417),(.344,.444,12.944),'Soane')
   m.reset(hg(mid,yp),angle0);skyurn(m,0,0,17.486,.884)
   # One-window links either side of the central block.
   link= -2.667 if not front else -22.91
   m.reset(hg(link,7.82*sign0),angle0)
   for z0,ww,h0,l in [(0,1.101,5.426,1.368),(5.422,1.497,4.826,1.123),(10.213,1.199,2.589,.621)]:
    streetbay(m,0,-.258,z0,3.675,h0,ww,h0-l-.553,l,'Paine',rd=rd,moulding=0,style='arch' if not z0 else 'flat')
   band(m,0,-.141,12.628,3.716,.48,.625)
   decorated_rail(m,0,-.131,12.946,3.597,.614)
 m.reset(hg(0,.064),HA+pi/2)
 for x,w,h in [(0,4.254,4.574),(-4.591,1.876,3.909),(4.591,1.876,3.909)]:
  vault(m,x,-.033,-.021,w,h,23.77,'Rustication')
  for y in [1.227,6.378,11.684,17.441,22.455]:
   vault(m,x,y,0,w-.159,h-.062,.306,'Soane',14)
   m.box((x,y,h-.163),(.367,.543,.111),'Platform LED')
  if not x:
   for y in [4.79,12.16,20.02]:
    li=light('Arcade • overhead','POINT',hg(-y,0,3.675),76,'ffdbab',group)
    li.data.shadow_soft_size=.546;li.data['watts']=132
 m.reset()
 floorpatch(m,cut(-26.884,-5.621,26.171,5.73),None,5.227,'Walkway')
 floorpatch(m,cut(-.072,-15.054,26.615,15.642),None,5.186,'Pavement')
 m.finish('Kent • Palladian gatehouse and three passages',group)
 horsewings(group,rd)
 hgtower(group)

def horsewings(group,rd):
 m=Mesh()
 for s in [-1,1]:
  # South and north street pavilions.
  ylo,yhi=(15.628,41.656) if s>0 else (-46.599,-15.064)
  mid=.5*(ylo+yhi);wid=yhi-ylo;step=wid/7
  m.reset(hg(26.135,mid),HA+pi/2)
  for i in range(7):
   u=(i-3)*step
   streetbay(m,u,0,-.196,step,5.441,1.76,3.28,1.092,'Soane','Stone sash',2,3,rd,'arch',moulding=0,courses=.511)
   streetbay(m,u,0,5.243,step,5.182,1.587,2.879,1.128,'Soane','Stone sash',2,4,rd,'flat',moulding=0)
  for z in [.611,4.541,5.224,9.942,10.392]:band(m,0,-.05,z,wid,.451 if z>5 else .318,.491)
  for sign in [-1,1]:
   pipe(m,(wid*.5-.432)*sign,.096,9.991)
   m.box((sign*(wid*.5-.212),.151,5.133),(.485,.494,10.473),'Jones')
  # Paved court wings and inner returns.
  for sign in [-1,1]:
   y=s*(14.721 if sign<0 and s<0 else 15.342 if sign<0 else 41.734 if s>0 else 46.951)
   x=15.221 if sign<0 else 19.784
   w=21.731 if sign<0 else 12.524
   m.reset(hg(x,y),HA+(pi if s*sign>0 else 0))
   n=6 if sign<0 else 3
   for j in range(n):
    xx=w*((j+.5)/n-.5)
    tall=j in (0,n-1)
    streetbay(m,xx,0,-.271,w/n,5.119,1.68,3.529,1.049,'Paine','Stone sash',2,3,rd,'arch',detail=1,moulding=0,courses=.478)
    streetbay(m,xx,0,4.838,w/n,4.21 if not tall else 5.487,1.468,2.109 if not tall else 2.763,.943,'Soane','Stone sash',2,3,rd,moulding=0)
   for z in [.644,4.871,8.437]:band(m,0,-.108,z,w,.433,.474)
   for dx in (-w*.381,w*.391):pipe(m,dx,.144,8.341)
  # Rear return, colonnade and west terminal pavilion.
  y=25.071*s
  m.reset(hg(-17.927,y),HA-pi*.5)
  for j in range(5):
   xx=3.333*(j-2)
   streetbay(m,xx,0,-.241,3.333,5.725,1.786,3.529,1.241,'Paine','Stone sash',2,3,rd,'arch',moulding=0)
   streetbay(m,xx,0,5.482,3.333,4.167,1.517,2.873,.641,'Soane',rd=rd,moulding=1)
   streetbay(m,xx,0,9.648,3.333,2.434,1.314,1.231,.541,'Soane',rd=rd,moulding=0)
   streetbay(m,xx,-1.407,-.268,3.333,5.411,2.665,4.761,.027,'Soane',rd=rd,style='void',courses=.587)
  band(m,0,-1.294,5.093,17.103,.396,1.915)
  decorated_rail(m,0,-1.451,5.473,16.993,.86,'Jones',0)
  band(m,0,-.143,12.067,17.023,.651,.689)
  m.reset(hg(-23.209,40.11*s),HA-pi*.5)
  for j in (-1,0,1):
   x=4.29*j
   streetbay(m,x,0,-.238,4.296,5.791,1.842,3.44,1.287,'Paine','Stone sash',2,3,rd,'arch',moulding=0,courses=.466)
   streetbay(m,x,0,5.552,4.296,6.071,2.194,4.021,1.046,'Soane','Stone sash',2,4,rd,'arch')
   order(m,x-1.91,-.215,5.412,6.223,.264,mode=1)
  order(m,6.142,-.215,5.412,6.223,.264,mode=1)
  lintel(m,0,-.167,11.816,13.51,2.448,'Soane',False,.862)
  for z in [.611,5.411,11.622]:band(m,0,-.161,z,13.68,.581,.714)
  m.reset(hg(-14.978,s*47.161),HA+(pi if s>0 else 0))
  for xx in grid(-6.175,6.22,3):
   for z in [.965,5.771]:sash(m,xx,-.231,z+2,1.717,2.856,'Office','Paine',2,3,1)
  for z in [1.116,5.216,11.617]:band(m,0,-.088,z,16.281,.542,.534)
  # Flanking gatehouses.
  yc=8.004 if s>0 else -7.661
  m.reset(hg(25.387,yc),HA+pi/2)
  streetbay(m,0,0,-.742,4.646,5.289,2.982,4.45,.437,'Soane',rd=rd,style='void',courses=.41)
  vault(m,0,.391,-.178,2.982,4.212,3.119,'Rustication')
  m.box((0,3.541,2.113),(4.587,.229,5.332),'Tarred iron')
  for dx in [-1.967,1.967]:
   m.box((dx,1.934,2.113),(.772,3.468,4.975),'Soane')
   for h in [.321,2.476,4.491]:m.box((dx,1.759,h),(.882,3.922,.221),'Jones')
  pyramid(m,0,1.724,4.549,5.637,4.947,4.171,.214,4.013,'Slate')
  m.face([(-2.477,-.338,4.552),(2.477,-.338,4.552),(0,-.338,5.637)],'Soane')
  lintel(m,0,-.111,4.692,4.881,1.047,'Soane',False,.518)
  # Cast-iron screen on either side of the main gate with large lanterns.
  m.reset(hg(25.262,.143),HA+pi/2)
  fineiron(m,4.481*s,0,.043,2.181,3.431,True)
  fineiron(m,12.548*s,0,.037,4.797,3.438,True)
  for dx in [3.09*s,10.677*s,14.407*s]:
   m.box((dx,0,.096),(.832,.831,.301),'Limestone grey')
   m.box((dx,0,.512),(.563,.673,.646),'Tarred iron')
   for yy in [-.242,.242]:
    for sx in [-.223,.223]:m.cyl((dx+sx,yy,1.931),.041,3.183,'Tarred iron',7)
    for z in [.971,1.593,2.205,2.821]:
     m.hoop((dx,yy,z),.223,.036,'Tarred iron',Y,12,5)
     for ss in [-1,1]:m.rod((dx+ss*.212,yy,z-.322),(dx-ss*.212,yy,z+.334),.021,'Tarred iron',5)
   for z in [.837,3.214,3.389]:m.box((dx,0,z),(.672,.632,.124),'Tarred iron')
   m.cyl((dx,0,3.797),.064,.887,'Tarred iron')
   for ss in [-1,1]:m.hoop((dx+.162*ss,0,3.787),.14,.033,'Tarred iron',Y,12)
   walllamp(m,dx,.403,4.204,1.133)
  m.reset(hg(25.22,3.115*s),HA+pi/2+s*1.497)
  fineiron(m,-s*1.389,0,.044,2.738,3.211,True)
  # Post bases and low perimeter bollards leave a straight view through the arch.
  m.reset(hg(26.759,.139),HA+pi/2)
  for x in [2.084,5.464,10.485,14.371]:
   m.cyl((x*s,0,.549),.178,1.214,'Tarred iron',10,.127)
   m.cyl((x*s,0,.861),.155,.071,'Gilt')
   m.ell((x*s,0,1.153),(.128,.131,.148),'Wrought')
   m.cyl((x*s,0,.123),.226,.222,'Black')
 for yc in [8.004,-7.661]:
  m.reset(hg(24.058,yc),HA+pi/2)
  m.box((0,.227,3.754),(.842,.283,.078),'Platform LED')
  li=light('Gate lodge • ceiling','POINT',hg(24.631,yc,3.445),98,'ffddb6',group)
  li.data.shadow_soft_size=.712;li.data['watts']=116
 m.finish('Horse Guards • court wings, gate lamps and vaulted lodges',group)
 awash('Horse Guards • court',hg(18,2,2.616),hg(-6,0,13.753),9.577,6.44,2089)

def hgtower(group):
 p=hg(-11.891,.128);m=Mesh()
 for z,r,h,t,ma in [(16.147,4.28,4.234,4.16,'Paine'),(18.249,4.351,.496,4.226,'Jones'),(18.811,4.103,.713,3.881,'Stone'),(21.308,3.814,4.436,3.814,'Soane'),(23.594,4.141,.389,4.209,'Paine'),(23.986,4.011,.467,3.883,'Jones')]:
  m.cyl((0,0,z),r,h,ma,8,t,s=False,phase=pi/8)
 for b in ring(8):
  m.reset((0,0,0),b)
  for x in (-1.336,1.336):
   m.box((x,-3.481,21.4),(.319,.422,4.034),'Jones')
   for z in (19.511,23.04):m.box((x,-3.49,z),(.432,.57,.307),'Paine')
  m.rod((0,-3.503,21.424),(0,-3.706,21.424),.919,'Portland',36)
  m.hoop((0,-3.701,21.424),.981,.081,'Jones',Y,32)
  m.hoop((0,-3.746,21.424),.826,.028,'Gilt',Y,32)
  for q in ring(12):
   u=V((sin(q),0,cos(q)));m.rod(V((0,-3.764,21.424))+u*.667,V((0,-3.764,21.424))+u*.792,.036,'Black bronze',5)
  for q,d in [(4.6333*tau/12,.53),(38*tau/60,.722)]:
   m.rod((0,-3.771,21.424),(sin(q)*d,-3.781,21.424+cos(q)*d),.048,'Tarred iron',6,.022)
  m.ell((0,-3.856,21.424),(.071,.067,.061),'Bronze',7,4)
  for x in [-1.468,1.47]:
   m.box((x,-3.728,18.63),(.536,.472,.382),'Paine')
  m.box((0,-1.232,27.236),(1.364,.461,2.368),'Paine')
  roman(m,0,-1.496,26.308,.773,1.757,.094,'Jones','Inky')
 m.reset()
 for z,r,h in [(24.099,3.869,2.911),(28.524,1.806,1.171)]:
  for v,u in chain(grid(0,1.177,11)):
   m.cyl((0,0,z+h*(sin(v)+sin(u))/2),r*cos(v),h*(sin(u)-sin(v))+.018,'Dull lead',24,r*cos(u))
  for a in ring(12):
   m.path([(cos(a)*r*cos(t),sin(a)*r*cos(t),z+h*sin(t)) for t in grid(0,1.193,9)],.051,'Steel')
 m.cyl((0,0,26.53),1.979,.259,'Jones',8,s=False,phase=pi/8)
 m.cyl((0,0,28.426),1.913,.252,'Repoint',8,s=False,phase=pi/8)
 m.cyl((0,0,29.819),.697,.419,'Slate',16,.138)
 m.cyl((0,0,30.73),.042,1.921,'Gilt')
 m.ell((0,0,30.426),(.239,.239,.228),'Gold')
 m.rod((-.872,0,31.447),(.872,0,31.447),.048,'Gilt',8,.063)
 m.face([(-.982,0,31.447),(-.496,0,31.19),(-.538,0,31.674)],'Gilt')
 m.finish('Eight faces • Horse Guards lantern and vane',group,p,HA)
guards()
