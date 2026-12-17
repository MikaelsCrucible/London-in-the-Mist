# Native survey coordinates relative to the scene origin, metres AOD.
EYE=V((102.31,-56.93,75.18));EA=-.102
if stage>=13:
 EYE=V((102.332,-57.310,73.600));EA=-.1023
 S['Landmark pass']=13
BEN=V((-230.01,-359.26,5.02));BA=-.093
WB=V((-37.0,-338.32,0));WA=-.0184
JA=-.43465;J0=V((-107.8,305.52,0))
def local(p,a,x=0,y=0,z=0):return vec(p)+unit(a)*x+unit(a+pi/2)*y+Z*z
TQB=V((-114.98,154.64,5.156));TQA=1.3505
def tq(x,y,dz=0):return local(TQB,TQA,x,y,dz)
ty_coast=[(.002,.001),(-.079,-12.38),(16.48,-12.46),(16.431,-27.16),(40.371,-27.269),(40.41,-16.323),(53.615,-16.386),(53.666,-2.653),(51.18,-2.712),(51.161,.197)]
ty_cut=Polygon([tuple(tq(x,y).xy) for x,y in ty_coast])
def WZ(x):return 10.57-1.82*(x/124.5)**2
def wp(x,y,z=0):return local(WB,WA,x,y,WZ(x)+z)
def jp(x,y,z=0):return local(J0,JA,x,y,11.82+z)
def ez(x,y,z=0):return local(EYE,EA,x,y,z)
def ground(x,y):
 return 5.1 if x>0 else 5.12
def bankz(x,y):return 5.1 if x>0 else 5.12
TIDE=1.22
def approach(x,y):
 if 84<x<238 and -357<y<-325:
  return 5.1+3.65*clamp((232-x)/145)
 if -339<x<-158 and -358<y<-318:
  return 5.12+3.63*clamp((x+335)/174)
 return ground(x,y)
def extent(p):
 x,y=p[:2];return max(abs((x+75)/690),abs((y+170)/695))
RFH=V((284.83,275.277,0))
RFA=angle(V((243.688,211.783,0))-RFH)
def rfh(x,y,z=0):return local(RFH,RFA,x,y,z)
terrace_cut=Polygon([tuple(rfh(x,y)[:2]) for x,y in [(-8.062,-35.441),(81.441,-35.441),(81.441,-5.071),(-8.062,-5.071)]])
def bases():
 m=Mesh()
 # Keep pier islands out of terrain and separate both banks
 water=max(polys(river),key=lambda k:k.area)
 water=Polygon(water.exterior)
 for k in polys(rect(-2150,-2150,2150,1600).difference(water)):
  east=k.centroid.x>0
  if stage>=11 and not east:k=k.difference(ty_cut.buffer(-.046,join_style=2))
  floorpatch(m,(k.simplify(.12)-terrace_cut) if stage>=10 else k.simplify(.12),-6,5.1 if east else 5.12,'Stone','Pavement')
 m.finish('Embankments | survey shoreline','10   RIVER /10a   Land')
 if stage<7:
  m=Mesh();m.box((0,0,TIDE-.5),(4400,4400,1),'Water');m.finish('Tidal datum','10   RIVER /10b   Channel')
 m=Mesh()
 for i,t,g in geo['bridges']:
  if t.get('bridge:support') or i in (19306462,5640782,184107136) and stage>=5:continue
  if t.get('man_made')!='bridge' or g.area<900 or not g.intersects(water):continue
  if stage>=10 and i in (123464163,147968997,208169532,10224724,378283142,378460900,378492763,659424463):continue
  z=11.82 if i==5640782 else 10.4 if i==184107136 else 9.7
  m.prism(g,z-1.08,z,'Slate','Pavement')
 m.finish('Crossings • deck massing','20   CROSSINGS/20c   Outer spans')
 if stage<5:
  m=Mesh()
  for i,t,g in geo['bridges']:
   if 'bridge:support' in t:m.prism(g,-3,9.15,'Stone')
  m.finish('Water piers • survey','20   CROSSINGS/20d   Piers')
def district(g):
 x,y=centre(g)[:2]
 return '30   CITY /30'+('f   Skyline' if extent((x,y))>1.22 else 'a   South Bank' if x>20 else 'b   Whitehall' if y>-300 else 'c   Westminster')
def block_height(t,v,area):
 z=v[1]
 if z<8 or z>274 or v[0]<7 and z<12:
  try:z=5+float(t['height'].split(' ')[0])
  except:
   try:z=5+float(t['building:levels'])*3.44
   except:z=5+clamp(area**.4*1.5,3,19)
 return z
waterfront={85436708,100674156,147969007,153701560,153701571,186177881,256618955,256618956,1256346289,1320378320,1424896012}
hero=[315860437,54486345,153273222,1133007198,367642706,204068874,123557148,123557145,367642689,1567699,1789966,364313092,367642704]
def shells():
 tiles={}
 for i,(t,g,v) in buildings.items():
  if i in hero:
   if stage>=4:continue
   if i in (204068874,153273222,1133007198,367642706):continue
  if t['building'] in ['bridge','pier','floating_home','ship'] or g.is_empty:continue
  if g.area<14 and not t.get('name'):continue
  p=centre(g);r=extent(p);key=(district(g),int(p.x//280),int(p.y//280))
  if stage>=6 and r<1.13:continue
  if r>1.56 and v[1]<17:continue
  if stage>=10:
   choose(['Stone','Stock','Portland','Slate'])
   continue
  m=tiles.setdefault(key,Mesh())
  z=block_height(t,v,g.area)
  m.prism(g.simplify(.35 if r<1.2 else 1.1),1.5,z,'Clay' if stage<6 else choose(['Stone','Stock','Portland','Slate']),'Slate' if stage>=6 else 'Clay')
 for (group,i,j),m in tiles.items():m.finish(f'Blocks  {i:+d} / {j:+d}',group)
 if stage<4:
  m=Mesh();m.reset(EYE,EA);m.hoop((0,0,0),60,1.75,'Ivory',X,128)
  for a in ring(32):
   q=V((0,cos(a),sin(a)));m.rod((0,0,0),q*59,.15,'Steel',6);m.ell(q*62.2,(4.2,2,2),'Slate')
  for j in (-1,1):m.rod((0,0,0),(30,j*15,-70),1.55,'Ivory')
  m.finish('135m | axis envelope','40   EYE')
def green():
 m=Mesh()
 for i,t,g in geo['zones']:
  if t.get('leisure') not in ('garden','park','playground','pitch') and not t.get('landuse') and t.get('natural') not in ('grassland','wood','scrub'):continue
  if extent(centre(g))>(3.47 if stage>=10 else 1.62):continue
  floorpatch(m,(g.simplify(.16)-terrace_cut) if stage>=10 else g.simplify(.16),None,(5.1 if centre(g).x>0 else 5.12)+.014+(i%7)*.001,'Grass')
 m.finish('Gardens • public realm','11   PUBLIC REALM/11a   Green')
bases()
if stage>=2:green()
if stage>=3:shells()
log('GIS issued')

