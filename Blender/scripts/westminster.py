run('gothic')
run('clocktower')
if stage>=10:
 run('minster')
 run('embroidery')
 if stage>=11:run('stephen')
def bay(style):
 m=Mesh()
 # The river windows are recessed between a rhythm of projecting masonry piers.
 m.box((0,.36,10.94),(5.19,1.4,22.1),'Ashlar')
 for z in [1.12,3.18,10.46,17.93,22.03]:mould(m,0,-.25,z,5.03,.57)
 for z in [3.6,10.91]:
  m.box((0,-.384,z+3.04),(3.86,.123,6.11),'Recess')
  for j in range(4):
   x=(j-1.5)*.88
   lancet(m,x,-.48,z+.28,.823,5.72,'Window' if (j+style)%3 else 'Inky','Carving',0,.063,1)
   m.box((x,-.594,z+2.887),(.94,.15,.167),'Carving')
   for zz in [.7,1.3,1.9,2.5,3.49,4.13,4.81]:
    m.box((x,-.501,z+zz),(.89,.034,.025),'Nickel')
   m.box((x,-.52,z+2.91),(.028,.034,5.149),'Steel')
 for x in grid(-1.51,1.51,3):
  m.box((x,-.36,19.84),(.845,.142,3.12),'Recess')
  lancet(m,x,-.471,18.38,.772,2.96,'Window','Carving',0,.078)
 for z in [9.96,17.37,21.69]:
  for j in range(4):
   x=(j-1.5)*.909
   m.box((x,-.49,z),(.806,.23,.72),'Recess')
   m.path([(x+.418*cos(a),-.681,z+.341*sin(a)) for a in grid(0,tau,4)],.048,'Carving',5)
   quatre(m,x,-.685,z,.26,.041,'Carving',5)
 for x in [-1.11,1.11]:
  m.box((x,-.402,1.44),(.89,.098,1.25),'Rail')
  for u in [-.44,0,.44]:m.box((x+u,-.49,1.44),(.106,.22,1.38),'Ashlar')
  m.box((x,-.51,2.11),(1.24,.42,.16),'Carving')
 m.box((-2.6,-.64,11.07),(.95,1.19,22.48),'Lime')
 for x in [-2.97,-2.61,-2.25]:
  m.cyl((x,-1.217,11.74),.122,21.4,'Ashlar',8,s=False,phase=pi/8)
 for z in [1.2,3.31,10.45,17.83,22.02]:
  mould(m,-2.6,-.72,z,1.084,.698)
  m.cyl((-2.6,-.85,z-.38),.464,.52,'Traceries',8,.653,s=False)
 for z in [7,14.35,20.02]:
  m.cyl((-2.6,-1.278,z),.158,.973,'Carving',7,.129)
  m.ell((-2.6,-1.278,z+.525),(.122,.115,.131),'Carving')
  spire(m,(-2.6,-1.215,z+.56),.254,1.788,'Ashlar',6,'Carving',0)
  m.cyl((-2.6,-1.3,z-.603),.142,.228,'Carving',8,.243)
 spire(m,(-2.598,-.706,22.05),.547,6.57 if style==1 else 5.57,'Ashlar',8,'Carving',2)
 for j in range(6):
  x=(j-2.5)*.747
  m.box((x,-.42,22.71),(.51,.392,.96),'Ashlar')
  m.box((x,-.42,23.22),(.594,.491,.135),'Carving')
  m.box((x,-.427,22.67),(.77,.273,.236),'Carving')
  spire(m,(x,-.428,23.21),.115,.794,'Carving',6,'Traceries',0)
 m.box((2.271,-.497,11.47),(.107,.11,22.13),'Bronze')
 for z in range(1,22,3):m.box((2.271,-.521,z),(.207,.181,.084),'Nickel')
 if stage>=10:baycarving(m,style)
 return m
def palace():
 gp=GW+'/52   Barry • river front'
 gq=GW+'/53   Courts & Westminster Hall'
 origin=(-188.6,-614.9,5.12);a=-.0946
 def pt(x,y,z=0):return local(origin,a,x,y,z)
 m=Mesh()
 for i,z in [(1567699,26.9),(367642704,22.51)]:
  if stage>=11 and i==367642704:continue
  g=buildings[i][1]
  if stage>=10 and i==1567699:
   def clip(x,x1,y,y1):return Polygon([tuple(pt(j,k)[:2]) for j,k in [(x,y),(x1,y),(x1,y1),(x,y1)]])
   g=g.difference(clip(-11.412,6,.118,208.11))
   g=g.difference(clip(-.341,6,-31,241))
  m.prism(g.simplify(.52),3,z,'Lime','Slate')
  m.prism(g.simplify(.43).buffer(.244,join_style=2),z-.45,z+.08,'Ashlar','Roof lead')
 for y in (() if stage>=10 else (-14.61,223.4)):
  m.reset(origin,a)
  m.box((-4.46,y,-2.31),(15.88,34.99,5.66),'Stone')
  m.box((-4.46,y,-.486),(16.31,35.52,.34),'Ashlar')
  m.box((-4.46,y,-3.31),(16.45,35.59,2.31),'Damp')
 m.finish('Palace • ten courts',gq)
 m=Mesh();m.reset(origin,a)
 for x,y,w,d,z,h in [(-23,105,21,211,21.82,6.92),(-62,53,20,141,22,7.4),(-59,149,19,82,22,8.63),(-29,232,56,11,21.72,5.68),(-6,-14,11,27,22,6),(-6,224,11,25,22,6),(-109.4,154.6,27.7,81,17.41,13.2),(-88,40,16.95,95,21.78,5.4)]:
  if stage>=11 and x==-109.4:continue
  hh=w>d
  pyramid(m,x,y,z,z+h,w,d,w*.84 if hh else .52,.52 if hh else d*.936,'Roof lead')
  m.box((x,y,z+h),(.49 if not hh else w*.85,.44 if hh else d*.955,.26),'Bronze')
  if not hh:
   for s in [-1,1]:
    for dy in grid(-d*.438,d*.438,max(4,int(d/2.35))):
     m.rod((x+s*w/2,y+dy,z),(x+s*.214,y+dy,z+h),.048,'Steel',5)
    for dy in grid(-d*.391,d*.391,max(2,int(d/16))):
     m.box((x+s*w*.29,y+dy,z+h*.734),(.98,1.66,5.12),'Lime')
     for dd in [-.52,0,.52]:m.cyl((x+s*w*.29,y+dy+dd,z+h*.734+2.98),.21,.89,'Traceries',8)
 for x,y,w,d,z in [(-23,15,14,18,27),(-23,203,14,18,27),(-34,104,29,17,27),(-62,104,20,22,26),(-47,139,25,11,25),(-47,70,25,10,25),(-60,230,12,14,28)]:
  if stage>=11:roofdrum(m,origin,a,x,y,w,d,z)
  else:m.box((x,y,z-.65),(w,d,2.15),'Roof lead')
  pyramid(m,x,y,z,z+4.2,w,d,w*.74,d*.44,'Slate')
  for dy in [-d*.416,d*.416]:
   for dx in [-w*.391,w*.391]:spire(m,(x+dx,y+dy,z),.889,8.41,'Lime',8,'Carving',1)
 m.finish('Lead ridges • stacks • vents',gq)
 templates={}
 def row(x,y,u,v,n,style=0,offset=0):
  p=pt(x,y,offset);q=pt(u,v,offset)
  ang=angle(q-p);sc=(q-p).length/n/5.19
  for j in range(n):
   t=(1 if j%6 in (0,5) else style)
   if stage>=10:t=(j*7+int(8*x+3*y))%11
   loc=p.lerp(q,(j+.5)/n)
   if t not in templates:
    o=bay(t).finish('Perpendicular bay • '+str(t),gp,loc,ang)
    o.asset_mark();o.scale.x=sc;templates[t]=o
   else:clone(templates[t],gp,loc,ang,(sc,1,1))
 for args in [(-10.47,.0,-10.46,208.12,39),(.39,208,.27,238.49,6),(.04,-29.19,.08,-.11,6),(.48,238.46,-58.87,237.13,11),(-70.12,242.6,-70.48,192.01,10),(-70.33,192.48,-92.78,191.57,4),(-97.89,38,-97.68,-7,9),(-98.13,85,-98.11,42.9,8),(-76.47,-28,-.21,-29.13,15),(-122.31,196.1,-124.1,114.31,14),(-92.61,194.31,-121.73,195.6,5),(-68.9,183.4,-69.99,111,13)]:
  if stage>=10 and (args[0] in (-10.47,.39,.04,.48)):continue
  if stage>=11 and args[0] in (-122.31,-92.61):continue
  row(*args)
 if stage>=10:
  row(-11.178,.531,-11.135,64.24,12)
  row(-11.035,74.363,-10.985,135.223,12)
  row(-10.994,145.321,-10.92,207.921,12)
  row(-.041,-19.926,-.041,-9.177,2)
  row(.503,217.331,.503,227.384,2)
  row(-10.337,238.608,-58.87,237.13,9)
  riverpavilions(pt,a,gp)
  membersterrace(pt,a,gp)
 # projecting turrets, narrow transverse wings along the river
 m=Mesh()
 for x,y in [(-10.64,0),(-10.64,52.2),(-10.64,105),(-10.64,157.1),(-10.64,208.14),(-.06,238.39),(-.08,208.46),(-.04,-28.87),(-.06,-.31),(-57.95,237),(-95,-5),(-122,194.1),(-93,193.1)]:
  if stage>=10 and x>-11:continue
  if stage>=11 and x in (-122,-93):continue
  m.reset(pt(x,y),a);m.box((0,0,15.95),(6.46,6.24,32.07),'Lime')
  for zz in [3.12,10.53,17.86,22.14,29.59,32.04]:m.box((0,0,zz),(6.99,6.85,.32),'Carving')
  for dx in [-2.88,2.88]:
   for dy in [-2.91,2.91]:
    m.cyl((dx,dy,16),.58,32,'Ashlar',8,s=False)
    spire(m,(dx,dy,31.76),.701,7.27,'Ashlar',8,'Carving',1)
  pyramid(m,0,0,31.71,35,6.21,6.14,1.21,1.21,'Roof lead')
  for b in ring(4):
   m.reset(pt(x,y),a+b)
   for xx in (-1.53,0,1.53):
    for z in [3.41,10.88,18.22,23.28]:
     lancet(m,xx,-3.262,z,1.234,5.71 if z!=18.22 else 3.53,'Window','Ashlar',1,.092)
   for j in [-2.28,-.76,.76,2.28]:
    m.box((j,-3.26,16.21),(.241,.39,31.92),'Carving')
    spire(m,(j,-3.19,32.08),.296,2.76,'Lime',6,'Ashlar',0)
 m.finish('River pavilions • flanking turrets',gp)
 # Inner courts with deep-set openings
 m=Mesh()
 for poly in polys(buildings[1567699][1]):
  for loop in poly.interiors:
   pts=list(orient(Polygon(loop),-1).exterior.coords)
   for a0,b0 in chain(pts):
    v=vec(b0)-vec(a0);n=int(v.length/3.1)
    if n<1:continue
    m.reset(pz(a0,5.12),angle(v))
    for z in [1.62,6.11,10.8,15.52]:
     for x in [(j+.5)*v.length/n for j in range(n)]:
      m.box((x,-.06,z+1.76),(1.7,.19,3.07),'Window');m.box((x,-.2,z+1.76),(.085,.18,3.22),'Ashlar')
      m.box((x,-.227,z+.178),(1.99,.46,.176),'Carving')
 m.finish('Courtyard lights & sills',gq)
def victoria():
 group=GW+'/54   Victoria Tower'
 p=V((-277.9,-624.86,5.12));a=-.075
 m=Mesh()
 m.box((0,0,41.46),(20.61,20.61,83.15),'Lime')
 for z in [3,19.4,22.2,31.91,39.25,53.45,56.88,71.23,76.09,81.05,83.33]:
  m.box((0,0,z),(21.84,21.84,.56),'Ashlar')
  m.box((0,0,z-.31),(21.38,21.38,.278),'Recess')
  m.box((0,0,z+.336),(21.96,21.96,.147),'Carving')
 for x in [-9.31,9.31]:
  for y in [-9.31,9.31]:
   m.cyl((x,y,41.2),2.36,82.73,'Ashlar',8,s=False,phase=pi/8)
   for z in [19.5,31.89,39.4,53.49,56.9,71.3,81.18]:
    m.cyl((x,y,z),2.643,.713,'Carving',8,s=False,phase=pi/8)
   for b in ring(8,pi/8):
    m.cyl(V((x,y,41.3))+unit(b)*2.36,.18,82.28,'Carving',6)
   spire(m,(x,y,79.5),2.31,19.0 if stage>=13 else 18.9,'Ashlar',8,'Carving',2)
 if stage>=13:
  # UK Parliament • Victoria Tower Project. 98.5 m masonry, flagpole extends a further 22 m.
  top=120.5;lower=83.17
  m.cyl((0,0,(lower+top-.345)/2),.152,top-.345-lower,'Steel',16,.079)
  m.ell((0,0,top-.345),(.253,.253,.345),'Gilt')
  for h in [88.27,94.95,103.74,112.341,119.873]:m.cyl((0,0,h),.191,.135,'Nickel',12)
  for u in ring(4,pi/4):
   m.rod(unit(u)*5.797+Z*87.479,unit(u)*.104+Z*97.898,.042,'Steel',7)
 else:
  m.cyl((0,0,98.54),.112,30.74,'Steel')
  m.ell((0,0,114),(.253,.253,.345),'Gilt')
 for b in ring(4):
  m.reset((0,0,0),b)
  for j in range(-1,2):
   x=j*4.39
   for z,h in [(2,16),(23.12,7.82),(40.41,12.15),(57.35,13.53),(76.66,3.86)]:
    lancet(m,x,-10.46,z,3.85,h,'Window','Ashlar',3,.133,1)
   for z in [32.42,72]:
    for xx in [-1.24,0,1.24]:lancet(m,x+xx,-10.39,z,1.073,3.3,'Recess','Ashlar',0,.074)
   for z in (20.82,37.45,55.13,82.23):quatre(m,x,-10.549,z,1.18,.104,'Carving')
  for xx in grid(-6.59,6.59,3):
   m.box((xx,-10.512,41.11),(.44,.74,82.59),'Ashlar')
   spire(m,(xx,-10.5,81.14),.52,5.5,'Carving',8,'Carving',1)
  for xx in grid(-7.44,7.44,12):m.box((xx,-10.361,83.98),(.79,.801,1.431),'Carving')
 m.finish("Sovereign’s entrance | Victoria • 98.5 m" if stage>=13 else "Sovereign’s entrance | Victoria • 98.4 m",group,p,a)
 return p
def central():
 p=V((-236.75,-505.75,5.12));group=GW+'/55   Central lobby'
 m=Mesh()
 for z,z1,r,r2,mat in [(19,48,10.59,10.59,'Lime'),(48,53,10.9,7,'Ashlar'),(53,66,6.93,5.91,'Recess'),(66,69,6.13,4.74,'Ashlar'),(69,90,4.46,.31,'Roof lead'),(90,91.4,.46,.06,'Gilt')]:
  if stage>=10 and z==53:continue
  m.cyl((0,0,(z+z1)/2),r,z1-z,'Anston' if stage>=10 and z==69 else mat,8,r2,s=False,phase=pi/8)
 for z,r in [(27,10.92),(47,11.44),(49,10.91),(52.25,8.1),(63.21,6.775),(67.9,5.913)]:
  m.cyl((0,0,z),r,.68,'Carving',8,s=False,phase=pi/8)
 for a in ring(8):
  m.reset((0,0,0),a)
  for z,y,w,h in [(28.85,-9.86,6.17,16.57),(53.238,-6.36,3.98,10.83)]:
   lancet(m,0,y,z,w,h,None if stage>=10 and z>50 else 'Inky','Ashlar',3,.147,1)
   for s in [-1,1]:m.rod((s*w*.544,y,z),(s*w*.544,y,z+h),.141,'Carving',6)
  spire(m,(4.16,-9.85,31),1.16,26.26,'Ashlar',8,'Carving',2)
  spire(m,(2.56,-6.33,51),.81,22.61,'Ashlar',8,'Carving',1)
  m.rod((1.72,-4.136,68),(0,0,90.63),.211,'Carving',7,.055)
  for j in grid(0,.91,10):m.ell((1.72*(1-j),-4.136*(1-j),68+22.63*j),(.276,.276,.294),'Ashlar',6,4)
 m.finish('Central Tower | octagon • 91.4 m',group,p,BA)
palace();victoria_top=victoria()
if stage<13:central()
log('River façade • linked Perpendicular bays')

if stage>=11:run('hawksmoor')
run('abbey')
