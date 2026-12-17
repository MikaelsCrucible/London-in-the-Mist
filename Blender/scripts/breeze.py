# Wind in river corridor • unclipped mesh flags and full three-dimensional gulls
GFLAGS='70   MOTION/77   Banners';GBIRDS='70   MOTION/78   Black-headed gulls'
for k,h in [('Jack red','b52432'),('Jack blue','183060'),('Cotton','dcdcd7'),('Wing grey','b9bfc1'),('Primaries','343638'),('Beak','b25938')]:
 material(k,h,.65)
def flags():
 def jack():
  m=Mesh()
  def stripe(geom,depth,mat):
   # intersect each stripe with the same grid, allowing progressive bend without broken diagonals
   for j in range(45):
    part=geom.intersection(rect(60*j/45,0,60*(j+1)/45,30))
    if part.is_empty:continue
    for k in range(14):
     p=part.intersection(rect(0,30*k/14,60,30*(k+1)/14))
     if p.area<.0001:continue
     for poly in polys(p):
      if poly.area>.0001:m.face([(x/60,depth,z/60-.25) for x,z in list(poly.exterior.coords)[:-1]],mat)
  full=rect(0,0,60,30)
  crosses=rect(0,10,60,20).union(rect(25,0,35,30));reds=rect(0,12,60,18).union(rect(27,0,33,30))
  diagonals=sh.union_all([LineString(a).buffer(3.03) for a in [[(0,0),(60,30)],[(0,30),(60,0)]]])
  thin=sh.union_all([LineString([(30,15),pt]).buffer(2.016,single_sided=True) for pt in [(0,30),(60,30),(60,0),(0,0)]])
  white=diagonals.union(crosses)
  red=reds.union(thin.difference(crosses))
  stripe(full.difference(white),0,'Jack blue');stripe(white.difference(red),0,'Cotton');stripe(red,0,'Jack red')
  o=m.finish('Union flag • cloth',parts);o.asset_mark()
  return o
 global unionflag
 proto=jack()
 def mount(p,w,phase):
  o=clone(proto,GFLAGS,p,-.221+cos(phase)*.128,w);o.data=o.data.copy()
  o.shape_key_add(name='Luff')
  mesh=o.data;xyz=np.empty(len(mesh.vertices)*3,'f');mesh.vertices.foreach_get('co',xyz);xyz=xyz.reshape(-1,3)
  for j in range(8):
   key=o.shape_key_add(name='Gust %d'%j,from_mix=False)
   q=xyz.copy();x,y,z=xyz.T;a=tau*j/8+phase
   q[:,0]=x*.894+x*.058*np.sin(a-x*6.28+z*1.2)+z*.078*x
   q[:,1]=x*(.097*np.sin(8*x-a+1.41*z)+.029*np.cos(18.264*x-2*a+4.11*z)+.11*np.sin(4*x-a+.48*z))
   q[:,2]=z-.105*x+.056*x*np.cos(a-x*7.18-z*4.93)
   key.data.foreach_set('co',q.ravel())
   for t in range(9):key.value=float(t%8==j);key.keyframe_insert('value',frame=t*4+1)
  for fc in mesh.shape_keys.animation_data.action.fcurves:
   for k0 in fc.keyframe_points:k0.interpolation='LINEAR'
   fc.modifiers.new('CYCLES')
 unionflag=mount
 m=Mesh()
 mount(victoria_top+Z*(117.051 if stage>=13 else 110.896)+X*.112,8.262,3.134)
 for j,(x,y,z,h,w) in enumerate([(-219.36,-310.424,34.75,9.61,4.973),(-357.24,-178.32,6.162,12.1,4.581),(-365.24,-82.55,5.12,11.2,4.71),(-307.66,-101.77,5.128,10.824,4.122),(243.65,228.322,5.14,10.114,3.211),(250.362,239.067,5.133,10.147,3.25),(-482.25,-303.96,5.12,11.028,4.589)]):
  if stage>=10 and j in (4,5):
   x,y,z=rfh(56.638 if j==4 else 19.221,-15.82,8.344)
   h=7.455
  m.cyl((x,y,z+h*.5),.113,h,'Ivory',10,.049)
  m.ell((x,y,z+h),(.094,.094,.121),'Gold',9,5)
  m.cyl((x,y,z+.244),.167,.502,'Nickel',10)
  mount(V((x+.046,y,z+h-.356-.25*w)),w,j*1.169)
 m.finish('Standards',GFLAGS)
def gulls():
 rd=Random(2931)
 m=Mesh();m.ell((0,0,0),(.158,.058,.065),'Cotton',13,8)
 m.ell((.131,0,.044),(.066,.051,.05),'Ivory',11,7)
 m.rod((.183,0,.046),(.238,0,.037),.014,'Beak',7,.003)
 for y in [-1,1]:
  m.ell((.158,y*.048,.056),(.006,.005,.007),'Black',7,4)
  m.ell((.127,y*.05,.062),(.012,.006,.016),'Wing grey',7,4)
  m.rod((-.042,.031*y,-.039),(-.119,.024*y,-.091),.004,'Beak',5)
 for j in range(9):m.ell((-.165+.007*abs(4-j),(j-4)*.014,.011),(.069,.014,.006),'Ivory',7,4)
 body=asset(m,'Larus • winter plumage')
 m=Mesh()
 sections=[(.022,.09,-.098,.01),(.126,.061,-.104,.054),(.224,.134,-.071,.061),(.328,.108,-.063,.028),(.432,.036,-.099,-.021),(.529,-.069,-.116,-.069)]
 for j,((y,x,x0,h),(y1,x1,x01,h1)) in enumerate(chain(sections)):
  m.add([(x,y,h),((x+x0)/2,y,h+.023),(x0,y,h), (x1,y1,h1),((x1+x01)/2,y1,h1+.02),(x01,y1,h1)],[(0,3,4,1),(1,4,5,2)],'Wing grey' if j<4 else 'Primaries',True)
  for s in range(5):
   d=s/5
   a=V((lerp(x0,x01,d)+.041,lerp(y,y1,d),lerp(h,h1,d)))
   m.rod(a,a+V((-.089+.009*j,.014*j,-.007)),.013,'Cotton' if j<3 else 'Primaries',6,.004)
 wing=asset(m,'Black tip • wing')
 for j in range(27):
  x=rd.uniform(-101,43);y=rd.uniform(-267,280);z=rd.uniform(3.4,23)
  if j<5:x=rd.uniform(-45,-21);y=rd.uniform(-213,-183);z=rd.uniform(6.2,11.6)
  direction=1 if j%3 else -1;speed=rd.uniform(6.8,10.66);amp=rd.uniform(9.1,22.45)
  root=ob('Gull %02d'%(j+1),None,GBIRDS)
  bird=clone(body,GBIRDS,(0,0,0),scale=rd.uniform(.911,1.427),parent=root)
  for s in [-1,1]:
   b=clone(wing,GBIRDS,(0,0,0),scale=(1,s,1),parent=bird)
   b.driver_add('rotation_euler',0).driver.expression=f'{s}*(.13+sin(frame*.65+{j})*(.329+.272*cos(frame*.043+{j})))'
  pos=[];rot=[]
  for f in range(1,1620,8):
   t=f/24;yy=y+direction*t*speed;xx=x+amp*sin(.208*t+j)
   zz=z+1.221*cos(.431*t+j*.682)
   for center in [-338,244]:
    zz+=max(0,19-z)*exp(-((yy-center)/76)**2)
   if yy< -395:xx-=min(120,(-yy-395)*.152)
   if yy>212:xx+=min(306,(yy-212)*.514)
   p=V((xx,yy,zz));pos.append((f,p))
   yaw=direction*pi/2-direction*atan2(amp*.208*cos(.208*t+j)+(.514*direction*speed if yy>212 else 0),speed)
   rot.append((f,(.226*sin(.21*t+j),-.083*cos(.43*t+j),yaw)))
  tween(root,'location',pos);tween(root,'rotation_euler',rot)
flags();gulls()
log('Wind • union colours and river birds')

