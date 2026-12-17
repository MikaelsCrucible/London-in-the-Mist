"""Rain in the gutters. Settled leaf piles, storm inlets, lifted joints and bitumen cover repairs."""
def storm():
 rd=Random(5021969);un=rd.uniform
 iron=Mesh();edge=Mesh();fall=Mesh();water=Mesh();roadwork=Mesh()
 plate0='Inspection cover'
 for x in [-1,1]:
  iron.box((.287*x,0,.005),(.042,.424,.017),plate0)
  iron.box((0,.187*x,.006),(.591,.04,.016),plate0)
  iron.box((.117*x,0,.003),(.016,.368,.013),'Bronze')
  for y in [-1,1]:iron.cyl((.277*x,.166*y,.018),.014,.013,'Nickel',7)
 iron.box((0,0,-.007),(.559,.377,.023),'Inky')
 for j in range(13):
  iron.box(((j-6)*.041,0,.011),(.015,.347,.015),'Rail')
 grille=asset(iron,'Storm drain • cover')
 water_count=0;leaves=0;drains=0
 def cluster(q,len0,d,axis,base,limit):
  nonlocal water_count
  if not limit.contains(Point(*q[:2])):return
  surf=[]
  phi=un(0,6.256);phi2=un(0,6.273)
  for a in ring(30):
   f=1+.19*sin(3*a+phi)+.088*sin(6*a+phi2)+.061*cos(8*a+phi)+un(-.104,.11)
   surf.append((q+unit(axis)*len0*f*cos(a)+unit(axis+pi/2)*d*f*sin(a))[:2])
  blob=Polygon(surf)
  if not sh.contains(limit,blob):blob=blob.intersection(limit)
  if blob.area<.008:return
  water.prism(blob,base-.0012,base+.00267,'Puddle')
  water_count+=1
 def blow(q,u,spread,count,base,region):
  nonlocal leaves
  w=Z.cross(u)
  for j in range(count):
   b=q+u*rd.gauss(0,spread)+w*rd.gauss(0,.092+.163*spread)
   if not region.contains(Point(*b[:2])):continue
   b.z=base+un(.002,.008)
   span=un(.066,.163);a=un(0,tau);v=unit(a)*span+Z*un(-.002,.018)
   leaf(fall,b,v,unit(a+pi*.5)*span*.976+Z*un(-.007,.006),rd.choice(['Litter','Loam','Olive','Ochre','Goldleaf','Umber','Bud','Loam']),rd.random()<.28)
   leaves+=1
 # Segment existing road polygons at real intersections. Orient each ring with road to its left.
 limits=sh.union_all([rect(-562,-523,-297,211),rect(-287,-303,-86,302),rect(132,-299,386,148),rect(-382,-762,-219,-377)])
 safe=limits.difference(rect(-337,-361,251,-304)).difference(river).difference(terrace_cut)
 margin=roadarea.intersection(safe)
 pavement=walkarea.intersection(safe).difference(roadarea.buffer(.233,quad_segs=2))
 sh.prepare(pavement);sh.prepare(margin)
 for g in polys(margin):
  if g.area<17:continue
  r=orient(g)
  for path0 in [r.exterior,*r.interiors]:
   path=LineString(path0)
   if path.length<13:continue
   dist=un(.8,3.12);last=dist-13
   while dist<path.length-1.142:
    d=dist;dist+=un(2.846,8.19)
    p=vec(path.interpolate(d).coords[0]);u=(vec(path.interpolate(d+.481).coords[0])-vec(path.interpolate(d-.477).coords[0])).normalized();v=Z.cross(u)
    if not margin.contains(Point(*(p+v*.223)[:2])) or roadarea.contains(Point(*(p-v*.087)[:2])):continue
    base=roadbase(*p[:2]);a=angle(u);road=base+.071;walk=base+.034
    wet=p+v*un(.092,.377)
    if rd.random()<.57:
     l=un(.331,2.116);f=un(.079,.326)
     cluster(wet,l,f,a,road,margin)
     if rd.random()<.413:cluster(wet+u*(l+un(.119,.773)),un(.128,.647),f*.533,a+.071,road,margin)
    if rd.random()<.56:blow(wet,u,un(.363,1.312),rd.randint(4,21),road,margin)
    # Street furniture at the lower edge. Leave breaks at crossings and sharp corners.
    if d-last>un(14.1,29.5) and (p-vec(path.interpolate(d-.557).coords[0])).length>.501:
     q=p+v*.229;q.z=road+.001
     if all(margin.contains(Point(*(q+u*du+v*dv)[:2])) for du in (-.292,.292) for dv in (-.186,.186)):
      scatter(grille,q,a,1,Gwet);drains+=1;last=d
      blow(p+v*.187,u,.272,rd.randint(6,17),road+.009,margin)
    for dx in range(round(min(dist-d,3.617)/1.064)):
     q=vec(path.interpolate(d+dx*1.063).coords[0])
     if (q-p-u*(dx*1.063)).length>.064:break
     q+=v*(-.096);q.z=base+.159
     edge.reset(q,a)
     edge.box((0,0,-.028),(.012,.21,.063),'Damp')
    pq=p-v*un(.412,2.424)
    if pavement.contains(Point(*pq[:2])):
     if rd.random()<.29:cluster(pq,un(.251,1.581),un(.093,.379),a+un(-.211,.181),walk,pavement)
     if rd.random()<.44:blow(pq,u,un(.212,.65),rd.randrange(2,11),walk,pavement)
    if rd.random()<.17:
     q=p+v*un(.916,2.636);l=un(.486,1.922);f=un(.108,.419)
     corners=[q+u*du+v*dv for du,dv in [(-l,-f),(un(-.4,.4)*l,-f-.061),(l,-f),(l+.046,f),(.32*l,f+.036),(-l+.022,f)]]
     poly=Polygon([k[:2] for k in corners])
     if margin.contains(poly):
      roadwork.prism(poly,None,road+.00181,'Reinstated')
      roadwork.path([k+Z*(road+.00233) for k in corners+[corners[0]]],.006,'Seal',4)
 # Additional gathers on the riverward pavements around plane trees.
 for i,t,(x,y),height in geo['nodes']:
  if t.get('natural')!='tree' or not (-458<x<245 and -539<y<334):continue
  v=unit(un(-.56,.66))
  if -335<x<186 and -361<y<-308:continue
  q=V((x,y,0))+v*un(.49,2.881)
  blow(q,v,un(.349,1.382),rd.randrange(4,21),roadbase(x,y)+.034,pavement)
 # Bridge Street has its own grade. Keep the threshold clear.
 water.reset()
 for k in range(37):
  q=bsat(un(-28.51,68),un(-3.747,-1.189))
  if rd.random()<.543:
   blob=Polygon([(q+unit(WA)*1.193*cos(t)+unit(WA+pi/2)*.273*sin(t)*(1+.12*cos(3*t)+un(-.201,.24)))[:2] for t in ring(29)])
   water.prism(blob,lambda x,y:bridge_causeway(x,y)-.0003,lambda x,y:bridge_causeway(x,y)+.00281,'Puddle')
  for j in range(rd.randrange(2,12)):
   b=q+unit(WA)*rd.gauss(0,.848)+unit(WA+pi/2)*rd.gauss(0,.368)
   b.z=bridge_causeway(b.x,b.y)+.00391
   size=un(.073,.161);a=un(0,tau)
   leaf(fall,b,unit(a)*size+Z*.005,unit(a+pi/2)*size,rd.choice(['Loam','Ochre','Umber','Olive']),True)
 edge.finish('Kerb • transverse joints',Gwet)
 roadwork.v=[(x,y,min(roadbase(x,y)+.0771,max(z,roadbase(x,y)+.07161))) for x,y,z in roadwork.v]
 roadwork.finish('Carriageways • maintenance cuts',Gwet)
 fall.finish('Autumn • collected plane litter',Gwet)
 water.finish('Gutter water • intermittent ponds',Gwet)
 log('Kerbside •',drains,'grilles',water_count,'pools',leaves,'leaves')
storm()
