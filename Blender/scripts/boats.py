def vessel(cat):
 m=Mesh()
 # Bow points along local +X
 for y in ([-2.672,2.672] if cat else [0]):
  w=1.18 if cat else 3.61
  stations=[(-16.72,.72,.55),(-15,.927,.59),(-8,1,.71),(7,1,.74),(11,.92,.84),(14,.68,1.39),(16,.219,1.52),(16.65,.039,1.589)]
  for (x,a,h),(xx,b,hh) in chain(stations):
   m.add([(x0,y+side*w*f*scale,z) for scale,h0 in [(.64,-1.18),(1,None)] for x0,side,f,H in [(x,-1,a,h),(xx,-1,b,hh),(xx,1,b,hh),(x,1,a,h)] for z in [H if h0==None else h0]],cube,'Inky' if cat else 'Ferry blue')
   for s in [-1,1]:
    m.beam((x,y+s*w*a,h-.036),(xx,y+s*w*b,hh-.036),.142,.166,'Ivory')
    m.beam((x,y+s*w*a,h-.215),(xx,y+s*w*b,hh-.215),.072,.071,'Red')
 m.box((-1.76,0,.959),(29.025,7.819,.535),'Ivory')
 m.box((-1.76,0,1.19),(29.041,7.938,.169),'Chassis')
 m.box((-.69,0,2.353),(22.657,7.494,2.179),'Enamel')
 m.box((-.69,0,2.641),(22.891,7.604,1.443),'Inky')
 for s in [-1,1]:
  for x in grid(-11.11,9.959,14):
   m.box((x,s*3.833,2.731),(1.365,.074,1.069),'Reflect' if cat else 'Office')
   m.box((x,s*3.886,2.343),(1.358,.024,.041),'Steel')
  m.box((-.414,s*3.817,1.61),(23.141,.143,.169),'Ferry blue' if cat else 'Red')
  m.box((-.62,s*3.884,3.478),(23.269,.119,.16),'Steel')
  for x in [-14.183,-8.11,7.739]:
   m.hoop((x,s*3.991,1.842),.349,.081,'Tangerine',Y,24)
   for a in ring(4):m.ell((x+.351*cos(a),s*4.006,1.842+.351*sin(a)),(.083,.083,.092),'Ivory',7,5)
  for x in grid(-13,11,7):m.ell((x,s*3.974,.753),(.156,.178,.423),'Rubber',8,5)
  railing(m,(-16.215,s*3.811,1.292),(-11.74,s*3.81,1.292),.935,True,'White')
  railing(m,(10.512,s*3.671,1.302),(14.26,s*2.114,1.331),.911,True,'White')
  m.beam((10.432,s*3.627,3.37),(12.249,s*3.562,1.541),.208,.325,'Enamel')
 m.box((-.37,0,3.526),(23.86,7.926,.237),'Ivory')
 m.box((7.241,0,4.148),(5.684,5.72,1.294),'White')
 m.box((7.303,0,4.368),(5.758,5.86,.786),'Inky')
 for y in grid(-2.68,2.68,5):m.box((10.237,y,4.427),(.091,.07,1.153),'Steel')
 m.box((7.119,0,4.872),(6.721,6.72,.228),'Ivory')
 m.box((3.16,0,4.723),(.184,.178,2.318),'Enamel')
 m.box((3.17,0,5.544),(.18,1.95,.137),'Steel')
 for s in [-1,1]:
  m.cyl((3.17,s*.93,5.757),.118,.224,'Red' if s>0 else 'Streetlamp')
  m.cyl((5.842,s*1.669,5.245),.382,.52,'White',16)
 if not cat:
  for x in grid(-11.518,3.158,14):
   for y in [-2.3,-1.446,-.65,.65,1.446,2.3]:
    m.box((x,y,3.968),(.577,.644,.098),'Ferry blue')
    m.box((x-.266,y,4.118),(.123,.644,.47),'Ferry blue')
  for sign in [-1,1]:
   railing(m,(-11.721,sign*3.78,3.663),(4.394,sign*3.78,3.663),1.096,False,'Enamel')
 else:
  for s in [-1,1]:
   m.box((-4.174,s*2.51,3.774),(14.21,1.436,.342),'Ferry blue')
   for j in range(5):m.box((-8.26+1.267*j,s*2.51,3.98),(.849,1.158,.158),'Chassis')
 return m
def wake(root):
 m=Mesh()
 for sign in [-1,1]:
  for j in range(5):
   x0=11.6-j*6.4
   q=[]
   for u in seq(65):
    q.append((x0-65*u,sign*(3.84+u*(14.68+1.52*j)+.115*sin(37*u)),.039+.04*sin(u*30+j)))
   m.path(q,.075 if j==0 else .043,'Wake',5)
   for k in range(90):
    u=R()**1.86
    m.ell((x0-64*u,sign*(3.84+u*(14.68+1.52*j)+U(-.529,.529)),U(.018,.097)),(U(.1,.67),U(.047,.186),.046),'Foam' if j<2 else 'Wake',5,3)
  for j in range(207):
   u=R()**1.59;m.ell((-16.39-u*49,sign*(U(.46,3.914)+u*U(-.89,1.39)),U(-.002,.109)),(U(.187,.997),U(.086,.436),U(.021,.097)),'Foam',6,3)
 m.finish('Kelvin train | aerated wake',GBO,parent=root)
def boats():
 for j,(x,y,a,scale,rate,cat,name) in enumerate([(-17,36,-1.628,.91,4.07,True,'River service • south'),(-79,-213,1.503,.832,3.78,False,'Excursion • north'),(35,-59,1.47,.84,0,False,'Waterloo • alongside'),(-124,-249,1.525,.81,0,True,'Westminster • alongside'),(-6,-524,1.59,.68,2.39,False,'Lambeth run')]):
  root=ob(name,None,GBO,(x,y,TIDE),a);root.scale=(scale,)*3
  if rate:
   tween(root,'location',[(1,root.location.copy()),(1584,root.location+unit(a)*rate*66)])
   wake(root)
  ship=vessel(cat).finish(name+' • hull',GBO,parent=root,bev=.037)
  if j<2:ship.asset_mark()
  ship.driver_add('rotation_euler',0).driver.expression=f'.014*sin(frame*.039+{j})'
  ship.driver_add('location',2).driver.expression=f'.042*cos(frame*.076+{j})'
  for s in [-1,1]:
   label('RIVER  BUS' if cat else 'THAMES    •    LONDON',(-5.4,s*3.852,1.811),.312,'Inky',GBO,rot=(pi/2,0,pi if s==1 else 0),parent=ship)
 for x,y in [(-64,115),(-95,-87),(-119,-127),(18,-211),(12,135),(24,-399)]:
  m=Mesh();m.cyl((0,0,.133),.561,.771,'Signal',14,.227);m.cyl((0,0,.792),.053,.786,'Bronze')
  m.ell((0,0,1.21),(.089,.089,.132),'Streetlamp')
  m.finish('Fairway • buoy',GBO,(x,y,TIDE))
boats()
