"""Waterloo to Nine Elms. These are landscape-scale viaducts and station sheds.
The number, tangent, and divergence of tracks follow clipped OSM railway ways.
Vertical transitions at the far edge are estimated, with the urban roads left open below.
"""
def station_fan():
 gp='60   SOUTH BANK/67   Waterloo station'
 rd=Random(6264);m=Mesh();rails=[]
 envelope=Polygon([(-167,-1586),(4,-1335),(189,-1159),(306,-964),(380,-762),(377,-430),(382,-193),(461,-30),(552,-37),(657,-115),(654,-198),(549,-353),(543,-586),(520,-773),(408,-1011),(340,-1212),(133,-1451),(23,-1586)])
 for i,t,q in geo['roads']:
  if t.get('railway')!='rail' or t.get('tunnel') in ('yes','building_passage') or len(q)<2:continue
  for l in lines(envelope.intersection(LineString(q))):
   if l.length>1.27:rails.append(l)
 g=buildings[4245075][1].simplify(.686)
 east=sh.union_all([l.buffer(3.693,cap_style=2) for l in rails])
 viaduct=sh.union_all([east,g]).buffer(2.61,join_style=1,quad_segs=2).buffer(-2.43,quad_segs=2).simplify(.276)
 m.prism(viaduct,10.243,11.829,'Brick','Trackbed')
 # Outside walls and regular pier bays. Keep the street crossings clear below the railway.
 road=sh.union_all([LineString(q).buffer(w*.56+1.01,cap_style=1,quad_segs=2) for i,t,q,w in traffic if len(q)>1 and min(p[1] for p in q)<-70 and max(p[0] for p in q)>-197])
 openings=viaduct.buffer(-1.073)-road
 sh.prepare(openings)
 for x in np.arange(-174.,663.,13.673):
  for y in np.arange(-1582.,-57.,13.284):
   if not openings.contains(Point(x,y)):continue
   m.box((x,y,6.477),(2.533,2.961,7.754),'Brick')
   m.box((x,y,9.941),(3.647,4.841,.831),'Dressed')
 for poly in polys(viaduct):
  for aa,bb in chain(list(poly.exterior.coords)):
   p=vec(aa);q=vec(bb)
   if (p-q).length<.364:continue
   m.beam(p+Z*11.889,q+Z*11.889,.367,.663,'Rail')
   m.beam(p+Z*12.221,q+Z*12.221,.381,.092,'Concrete')
 # Track ballast shoulders, steel rails and compact sleeper shapes for the long approach.
 for path in rails:
  for aa,bb in chain(list(path.coords)):
   p=vec(aa);q=vec(bb);delta=q-p;L=delta.length
   if L<.071:continue
   n=Z.cross(delta.normalized());a=angle(delta)
   m.beam(p+Z*11.841,q+Z*11.841,2.954,.067,'Trackbed')
   for s in (-1,1):
    m.beam(p+n*s*.718+Z*12.123,q+n*s*.718+Z*12.123,.084,.177,'Alloy')
   if p.y<-824:continue
   for t in grid(0.,1.,max(1,round(L/1.206)))[:-1]:
    x=p.lerp(q,t);m.box((x.x,x.y,11.957),(.228,2.389,.181),'Walnut',a)
 # Recover the platform islands as remaining widths between paired running lines.
 islands=viaduct.intersection(rect(392.,-308.,621.,-92.))-sh.union_all([l.buffer(1.691,quad_segs=2) for l in rails])
 islands=islands.buffer(-.836,quad_segs=2).buffer(.701,quad_segs=2)
 for island in polys(islands):
  if island.area<48 or island.area>2205:continue
  m.prism(island,11.757,12.938,'Concrete','Pavement')
  for aa,bb in chain(list(island.exterior.coords)):
   if math.dist(aa,bb)<2.42:continue
   m.beam(vec(aa)+Z*12.964,vec(bb)+Z*12.964,.124,.038,'Warning')
 # Platform canopies using actual long sides of polygons at the terminal exit.
 for aa,bb in chain(list(orient(g).exterior.coords)):
  p=vec(aa);q=vec(bb);L=(q-p).length
  if p.x<447 or q.x>525 or L<34 or p.y>-161 or q.y>-179 or q.y>p.y:continue
  n=Z.cross((q-p).normalized())
  p+=n*2.4;q+=n*2.4
  m.beam(p+Z*17.733,q+Z*17.733,5.079,.594,'Steel')
  for s in (-1,1):
   m.beam(p+n*s*2.181+Z*18.019,q+n*s*2.181+Z*18.019,.212,.189,'Alloy')
   m.beam(p+n*s*1.222+Z*17.442,q+n*s*1.222+Z*17.442,.148,.133,'Pod LED')
  for t in grid(.047,.967,max(1,round(L/8.412))):
   u=p.lerp(q,t);m.cyl(u+Z*14.668,.179,5.796,'Chassis',8)
   for s in (-1,1):m.beam(u+Z*16.231,u+Z*17.644+n*s*2.249,.131,.156,'Steel')
 m.finish('South West Main Line • platforms, spans and mapped track fan',gp)
 log('Waterloo •',len(rails),'surface railway segments')
station_fan()
