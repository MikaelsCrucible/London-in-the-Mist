# Botanical understory • retained mapping of separate lawn polygons
GFOL='80   BOTANICAL/82   Garden details'
for key,h in [('Blade','46542d'),('Clover','6a703e'),('Wilt','907a47'),('Dew','b6c7c2'),('Hedge','3d4a32'),('Box','455738'),('Plume','a59264'),('Flower','aa8975'),('Root mat','5f4e38'),('Clay brick','9d6846')]:
 material(key,h,.526,.01)
bs=mats['Dew'].node_tree.nodes.get('Principled BSDF')
bs.inputs['Roughness'].default_value=.047;bs.inputs['IOR'].default_value=1.333;bs.inputs['Transmission Weight'].default_value=.678
def turf(k):
 rd=Random(2341+k*12)
 m=Mesh()
 for j in range(102):
  a=rd.uniform(0,tau);r=.526*sqrt(rd.random())
  p=unit(a)*r-Z*.007
  for n in range(rd.randrange(2,6)):
   v=unit(rd.uniform(0,tau));u=Z.cross(v)*rd.uniform(.006,.012)
   d=rd.uniform(.028,.098);h=rd.uniform(.068,.182) if k==3 else rd.uniform(.052,.111)
   m.add([p-u,p+u,p+v*d*.36+Z*h*.641+u*.63,p+v*d+Z*h,p+v*d*.36+Z*h*.641-u*.63],[(0,1,2,4),(2,3,4)],rd.choice(['Blade','Clover','Blade','Olive','Wilt','Box']))
  if rd.random()<.105:
   a=rd.uniform(0,tau);size=rd.uniform(.083,.144)
   leaf(m,p+Z*.032,unit(a)*size+Z*.012,unit(a+pi/2)*size+Z*.032,rd.choice(['Litter','Loam','Ochre','Goldleaf']),True)
 return asset(m,'Garden turf %d'%k)
def bush(k):
 m=Mesh();rd=Random(454+k);color=['Box','Olive','Hedge','Clover','Box'] if k else ['Umber','Clover','Loam','Wilt']
 for j in range(28):
  a=rd.random()*tau;vec0=unit(a);p=vec0*rd.uniform(.02,.239);r=rd.uniform(.148,.613);h=rd.uniform(.413,1.011)*(1-.197*r)
  q=p+vec0*r+Z*h
  m.rod(p,q,.014,'Twig',5,.004)
  for a1 in range(4):
   v=unit(rd.uniform(0,tau))
   act=p.lerp(q,rd.uniform(.381,.934))
   end=act+v*rd.uniform(.059,.319)+Z*rd.uniform(.076,.286)
   m.rod(act,end,.006,'Bud',4,.002)
   for n in range(8):
    pos=act.lerp(end,n/8);ang=rd.uniform(0,tau);u=unit(ang)
    d=u*rd.uniform(.084,.185)+Z*rd.uniform(-.076,.063)
    w=Z.cross(u)*rd.uniform(.039,.086)
    leaf(m,pos,d,w,rd.choice(color),False)
    if n==7 and j%3==0:
     m.ell(end,(.014,.014,.014),'Claret',6,4)
     m.ell(pos+d*.834+Z*.003,(.0048,.0048,.0039),'Dew',6,4)
 return asset(m,'Border shrub %d'%k)
def reed():
 m=Mesh();rd=Random(114)
 for j in range(47):
  a=rd.uniform(0,tau);u=unit(a);p=u*rd.uniform(.016,.166)
  tip=p+u*rd.uniform(.233,.445)+Z*rd.uniform(.334,.826)
  m.path([p,p.lerp(tip,.5)+Z*.121,tip],.004,'Wilt',4)
  if rd.random()<.121:m.rod(tip,tip+u*.068+Z*.153,.018,'Plume',6,.002)
 return asset(m,'Late seedheads')
def understory():
 turfs=[turf(j) for j in range(4)];border=[bush(k) for k in range(3)];grasses=reed()
 rd=Random(79433);groundm=Mesh()
 obs=walkarea.buffer(.42,quad_segs=1);sh.prepare(obs)
 zones=[(i,g) for i,t,g in geo['zones'] if i in (59683579,210855238,210856139,599411727,960879004,1436876074)]
 for i,g in zones:
  z=5.158 if i==59683579 else 5.134
  for part in polys(g.simplify(.133)):
   line=part.exterior
   x0,y0,x1,y1=part.bounds
   mask0=part.buffer(-.354,quad_segs=1)
   sh.prepare(mask0)
   # Grass at the margin and a light interior scatter
   for j in range(int(part.area*.137)):
    pt=Point(rd.uniform(x0,x1),rd.uniform(y0,y1))
    if not mask0.contains(pt) or obs.contains(pt):continue
    scatter(rd.choice(turfs),(pt.x,pt.y,z-.027),rd.random()*tau,rd.uniform(.614,1.087),GFOL)
   for d in np.arange(.357,line.length,.493):
    loc=line.interpolate(d)
    u=vec(line.interpolate(min(d+.27,line.length)).coords[0])-vec(line.interpolate(max(0,d-.27)).coords[0])
    v=Z.cross(u.normalized());p=pz(loc.coords[0],z-.022)
    if not part.contains(Point(*(p+v*.73)[:2])):v=-v
    q=p+v*rd.uniform(.291,.712)
    if obs.contains(Point(*q[:2])):continue
    scatter(rd.choice(turfs),q,rd.uniform(0,tau),rd.uniform(.69,1.291),GFOL)
    if i!=59683579 and not(int(d/11)+i)%3:
     pt=q+v*rd.uniform(.297,.896)
     if not obs.contains(Point(*pt[:2])):scatter(grasses if rd.random()<.61 else rd.choice(border),pt,rd.uniform(0,tau),rd.uniform(.519,.921),GFOL)
 for i,t,(x,y),z in geo['nodes']:
  if t.get('natural')!='tree' or not (131<x<278 and -46<y<124 or -431<x<-348 and -419<y<-319 or -178<x<-91 and -286<y<247):continue
  if roadarea.contains(Point(x,y)) or river.contains(Point(x,y)):continue
  if -425<x<-404 and -436<y<-397:continue
  p=V((x,y,roadbase(x,y)+.041));r=rd.uniform(.491,.799)
  groundm.cyl(p-Z*.021,r,.054,'Root mat',16)
  groundm.hoop(p,r,.022,'Bronze',Z,22,5)
  for j in range(9):
   q=p+unit(j*2.398)*rd.uniform(.481,.89)
   scatter(rd.choice(turfs),q-Z*.026,rd.random()*tau,rd.uniform(.519,.846),GFOL)
  for j in range(29):
   u=unit(rd.random()*tau);pos=p+u*rd.uniform(.45,1.66)
   leaf(groundm,pos,u*rd.uniform(.072,.182)+Z*.013,Z.cross(u)*rd.uniform(.077,.156),rd.choice(['Litter','Goldleaf','Loam','Ochre']),False)
 groundm.finish('Leaf fall and root wells',GFOL)
understory()
log('Gardens • herbaceous borders')
