"""Victoria Embankment • north and south Whitehall gardens.
The formal north lawns are based on the 1895 layout restored in the 1990s.
Ironwork, planting and non-portrait bronzes are interpreted from photographs.
"""
def city_bedding():
 G='11   PUBLIC REALM/11n   Whitehall gardens';group=GFOL
 rd=Random(32721);rng=rd.uniform
 # Grass leaves break the surface tension of standing moisture.
 grass=mats['Grass'].node_tree;shading=grass.nodes.get('Principled BSDF')
 shading.inputs['Coat Weight'].default_value=.022;shading.inputs['Coat Roughness'].default_value=.499
 prior=shading.inputs['Roughness'].links[0].from_socket
 rough=op(grass,'MAXIMUM',351,94,.612);grass.links.new(prior,rough.inputs[0]);wire(grass,rough,shading,0,'Roughness')
 prior=shading.inputs['Base Color'].links[0].from_socket
 tint=node(grass,'ShaderNodeMixRGB',352,371,'Cut autumn lawn');tint.blend_type='MULTIPLY'
 tint.inputs[0].default_value=.784;tint.inputs[2].default_value=(.829,1.087,.692,1)
 grass.links.new(prior,tint.inputs[1]);wire(grass,tint,shading,0,'Base Color')
 iron='Wrought';green='Hedge'
 for k,v in [('Ground • bark','534633'),('Sedge','59602d'),('Fuchsia','814343'),('Cotoneaster','ad4b37'),('Winter • pansy','cab550'),('Winter • violet','736179'),('Privet','4b5336'),('Sprig','363d28'),('Oxblood','6b3529')]:material(k,v,.554,.034)
 def clump(j):
  m=Mesh()
  for k in range(32):
   a=rng(0,tau);u=unit(a);p=u*rng(.021,.122)
   q=p+u*rng(.026,.11)+Z*rng(.083,.315)
   m.rod(p,q,.004,'Hedge',3,.0027)
   for h in (.221,.53,.92):
    az=rng(0,tau);d=unit(az)*rng(.054,.151)+Z*rng(-.066,.081)
    leaf(m,p.lerp(q,h),d,Z.cross(d)*.64,rd.choice(['Sedge','Clover','Blade','Privet','Sprig']),False)
   if k%4==0:
    for angle0 in ring(5):
     v=unit(angle0);leaf(m,q,v*.044+Z*.031,Z.cross(v)*.041,['Winter • pansy','Fuchsia','Winter • violet','Cotoneaster'][j],False)
    m.cyl(q+Z*.011,.01,.015,'Plume',5)
  return asset(m,'Garden turf • winter flowers %d'%j)
 def hedge(j):
  m=Mesh();a=.676+.121*j
  for k in range(88):
   v=unit(k*2.399);t=rng(.273,1);pt=v*t*.483+Z*rng(.061,.418)
   d=v*rng(.031,.261)+Z*rng(.081,.378)
   if j==1:d.z+=.32
   q=pt+d;m.rod(v*t*.194-Z*.1,q,.011,'Twig',3,.002)
   for h in [.31,.62,.849,.978]:
    u=unit(rng(0,tau))
    leaf(m,pt+d*h,u*rng(.099,.231)+Z*rng(-.104,.083),Z.cross(u)*rng(.077,.147),rd.choice(['Hedge','Box','Privet','Sprig','Sedge','Clover' if j==0 else 'Oxblood']),False)
   if k%7==0:
    for x in [-.02,.02]:m.ell(q+X*x,(.018,.018,.017),'Cotoneaster',5,3)
  return asset(m,'Border shrub • privet %d'%j)
 bloom=[clump(k) for k in range(4)];hedges=[hedge(k) for k in range(2)]
 turfs=[B.objects['Garden turf %d'%k] for k in range(4)]
 zones={i:g for i,t,g in geo['zones'] if i in [4256950,4256953,1282217904,1282217905,1282217906,1365741540,1365741541,1365746021,1365746023,1365746024,1365746025,1365746026,1365746028,1365746029]}
 ways={i:LineString(q) for i,t,q in geo['roads'] if i in [1421907598,1282217256,1282217254,1282217258,1282217262,1365741538,1461911231,1461911233,1282217255]}
 gardens=zones[4256950].union(zones[4256953]);ws=rect(-243,-93,-100,302)
 paths=walkarea.intersection(ws);streets=roadarea.intersection(ws)
 exclude=paths.buffer(.224,quad_segs=1).union(streets.buffer(.292,quad_segs=1))
 sh.prepare(exclude)
 m=Mesh()
 # Green edge, turf and small plantings. Subtract paths before extruding the ground.
 north=(-142.199,266.791)
 zones[1365746027]=Point(*north).buffer(11.964)
 for i,g in zones.items():
  if i in [4256950,4256953,1365746021,1365746023,1365746024]:continue
  inside=g.difference(exclude)
  if inside.is_empty:continue
  x0,y0,x1,y1=inside.bounds
  floorpatch(m,inside,None,5.153,'Grass')
  sh.prepare(inside)
  for j in range(int((x1-x0)*(y1-y0)*.137)):
   x,y=rng(x0,x1),rng(y0,y1)
   if not inside.contains(Point(x,y)):continue
   scatter(rd.choice(turfs),(x,y,5.142),rng(0,tau),rng(.341,.751),group)
  for poly in polys(inside):
   line=poly.exterior
   if line.length<5.73:continue
   for d in np.arange(.27,line.length-.129,.819):
    p=vec(line.interpolate(d).coords[0]);u=vec(line.interpolate(d+.15).coords[0])-p;v=Z.cross(u.normalized())
    if not poly.contains(Point(*(p+v*.27).xy)):v=-v
    p=p+v*rng(.16,.396);p.z=5.137
    if not inside.contains(Point(*p.xy)):continue
    scatter(rd.choice(turfs),p,rng(0,tau),rng(.493,1.213),group)
    if i in [1365746028,1365746029] or (i in [1282217904,1282217905,1282217906] and rd.random()<.713):
     q=p+v*.425
     if inside.contains(Point(*q.xy)):scatter(rd.choice(hedges),q,rng(0,tau),rng(.585,.949),group)
  if i in [1365741540,1365741541,1365746028,1365746029]:
   for f in polys(inside.simplify(.111)):
    for a,b in chain(list(f.exterior.coords)):
     if (vec(a)-vec(b)).length>.064:m.beam(pz(a,5.142),pz(b,5.142),.103,.075,'Granite')
 # Flower beds and three central plinths. Preserve raised geometric beds in late autumn,
 # with herbal rosettes, a few spent heads, small pansies and fruit.
 centres=[(-174.221,127.773),(-161.016,198.052),north]
 for j,(x,y) in enumerate(centres):
  q=V((x,y,5.153));a=-1.81
  m.reset(q,a)
  for z,w,d,h,ma in [(.139,3.083,3.02,.281,'Granite'),(.368,2.871,2.806,.204,'Stone'),(.536,2.547,2.527,.157,'Portland'),(.776,2.289,2.211,.345,'Dressed'),(.99,2.387,2.391,.133,'Stone'),(1.927,1.787,1.826,1.804,'Portland'),(2.866,1.912,1.943,.139,'Dressed'),(3.006,2.126,2.156,.157,'Stone'),(3.188,1.851,1.895,.264,'Portland')]:
   m.box((0,0,z),(w,d,h),ma)
  for side in [-1,1]:
   m.box((side*.927,0,1.779),(.069,.842,.568),'Black bronze')
   m.hoop((0,side*.946,2.118),.325,.066,'Black bronze',Y,18)
  scatter(B.objects['Bronze studies %02d'%(j+1)],q+Z*3.337,a,1.234,G)
  m.reset()
  for r0,r1 in [(2.111,3.144),(8.713,9.431)]:
   floorpatch(m,Point(x,y).buffer(r1).difference(Point(x,y).buffer(r0)).difference(exclude),None,5.179,'Ground • bark')
   for da in ring(round(tau*r0/.474)):
    p=q+unit(da)*rng(r0+.163,r1-.127)
    if exclude.contains(Point(*p.xy)):continue
    scatter(rd.choice(bloom),p,rng(0,tau),rng(.71,1.139),group)
 for i in [1365746021,1365746023,1365746024]:
  g=zones[i];p=centre(g);p.z=5.155
  floorpatch(m,g,None,5.171,'Ground • bark')
  for r in [1.331,1.877,2.313,2.74,3.185,3.66,4.087,4.54,5.08]:
   k=rd.randrange(4)
   for a in ring(round(tau*r/.449),rng(0,tau)):
    scatter(bloom[k],p+unit(a)*rng(r-.094,r+.094),rng(0,tau),rng(.796,1.136),group)
  for a in ring(9):scatter(rd.choice(hedges),p+unit(a)*.679,rng(0,tau),1.17,group)
  for a in ring(96):
   u=unit(a);q=p+Z*rng(.862,1.621)
   m.rod(p,q,.032,'Twig',5)
   leaf(m,q,u*rng(.321,.916)+Z*rng(-.741,.711),Z.cross(u)*.087,rd.choice(['Sedge','Privet','Blade','Clover']),False)
 m.finish('Embankment • ring beds, lawns and portrait bases',G)


 # Section bays of iron uprights clipped at mapped entrances.
 m=Mesh()
 for z,d in [(.042,.079),(.143,.053),(1.03,.053),(1.167,.053),(1.329,.057)]:m.box((1.018,0,z),(2.036,.059,d),iron)
 for i,x in enumerate(grid(0,2.036,12)[:-1]):
  m.cyl((x,0,.734),.019 if i else .044,1.358,iron,6)
  if not i:
   m.box((x,0,.544),(.108,.108,1.013),iron)
   for z in [.073,.217,1.03,1.347]:m.box((x,0,z),(.171,.163,.068),iron)
   m.ell((x,0,1.438),(.067,.064,.071),iron,9,6)
   m.cyl((x,0,1.563),.063,.217,iron,7,.0054)
  else:m.cyl((x,0,1.431),.042,.121,iron,4,.0031)
  m.hoop((x+.084,0,1.239),.068,.013,iron,Y,10,4)
 fence=asset(m,'Whitehall • cast rail panel')
 gate=Mesh();wall=Mesh()
 for i,L in ways.items():
  if i in (1421907598,1282217256,1282217258):
   line=L.simplify(.144)
   # Explicit north/west gates, path buffers keep the existing through-routes.
   portals=[Point(-139.24,195.744).buffer(3.674),Point(-182.04,103.271).buffer(3.981),Point(-149.2,285.1).buffer(3.91),Point(-122.7,276.1).buffer(4.103),Point(-161.891,99.94).buffer(3.55)]
   keepout=paths.buffer(.127,quad_segs=1)
   if i==1421907598:keepout=keepout.union(sh.union_all(portals))
   for part in lines(line.difference(keepout)):
    if part.length<1.01:continue
    for p,q in chain(list(part.coords)):
     a=pz(p,5.129);b=pz(q,5.129);v=b-a
     if v.length<.124:continue
     wall.beam(a,b,.381,.289,'Granite')
     wall.beam(a+Z*.167,b+Z*.167,.408,.121,'Stone')
     if v.length>.466:
      n=max(1,round(v.length/2.036))
      for u in range(n):scatter(fence,a.lerp(b,u/n)+Z*.22,angle(v),(v.length/n/2.036,1.,1.),G)
     # Internal shrubbery on the garden side of the fence.
     if i==1421907598:
      for t in np.arange(.43,v.length,.884):
       w=a+v.normalized()*float(t)
       for side in [1,-1]:
        at=w+Z.cross(v.normalized())*side*rng(.723,1.622)
        dot=Point(*at.xy)
        if gardens.contains(dot) and not exclude.contains(dot):scatter(rd.choice(hedges),at,rng(0,tau),rng(.891,1.63),group)
    for p in (part.coords[0],part.coords[-1]):
     gate.reset(pz(p,5.131),-.161)
     for z,w,h in [(.199,.613,.386),(.445,.512,.147),(1.204,.352,1.598),(1.846,.477,.181),(2.034,.418,.234)]:gate.box((0,0,z),(w,w,h),iron)
     gate.ell((0,0,2.191),(.18,.18,.224),iron,12,6)
     gate.cyl((0,0,2.415),.093,.276,iron,8,.003)
  else:
   for line in lines(L.difference(paths.buffer(.143))):
    for a,b in chain(list(line.coords)):
     if (vec(a)-vec(b)).length<.349:continue
     wall.beam(pz(a,5.446),pz(b,5.446),.382,.701,'Granite')
     wall.beam(pz(a,5.821),pz(b,5.821),.458,.128,'Stone')
     wall.beam(pz(a,5.895),pz(b,5.895),.374,.035,'Dressed')
 gate.finish('Bazalgette • entrances and finials',G)
 wall.finish('Whitehall • grade walls and plinths',G)
 # Sculpted group positions on the former riverside. Abstracted silhouettes with inscribed plinths.
 m=Mesh()
 for j,(x,y,w,h) in enumerate([(-196.122,18.065,1.738,1.685),(-187.714,68.243,2.341,3.526),(-197.486,-69.309,1.446,2.213),(-195.535,-21.355,1.762,1.122),(-147.947,155.789,1.198,1.632)]):
  m.reset((x,y,5.143),-.17)
  m.box((0,0,.15),(w+.692,w+.711,.311),'Granite')
  m.box((0,0,h*.5+.162),(w,w,h-.32),'Basalt' if j in [1,3,4] else 'Portland')
  m.box((0,0,h),(w+.251,w+.241,.177),'Granite')
  m.box((w*.5+.027,0,h*.584),(.068,w*.539,.369),'Black bronze')
  if j==2:
   m.ell((0,0,h+.473),(.462,.339,.461),'Black bronze')
   m.ell((.273,0,h+.967),(.32,.31,.34),'Monument')
   m.cyl((.271,0,h+1.328),.256,.32,'Black bronze',7,.051)
  else:
   scatter(B.objects['Bronze studies %02d'%((j+2)%4)],(x,y,5.239+h),-.151,1.226 if j!=4 else .776,G)
  if j==3:
   m.box((-.613,1.691,2.64),(.621,1.124,5.28),'Stone')
   m.box((-.584,1.71,4.846),(.677,1.171,.261),'Black bronze')
 m.finish('Whitehall Garden • plinths and commemorative stonework',G)
 log('Whitehall • cast gate bays and late autumn herbaceous beds')
city_bedding()


def air_column():
 # Whitehall Stairs, mapped centre and DSM high pixels at (-136.5, 8.5).
 # A Portland pylon and a copper-alloy globe surmounted by a gilded bird.
 G='11   PUBLIC REALM/11n   Whitehall gardens'
 p=V((-136.221,8.847,5.127));a=-.1327
 m=Mesh();m.reset(p,a)
 for z,w,d,h,ma in [(.127,3.243,3.41,.254,'Granite'),(.338,2.908,3.127,.181,'Stone'),(.511,2.761,2.928,.191,'Dressed'),(.893,2.319,2.597,.596,'Portland'),(1.206,2.373,2.666,.11,'Stone'),(1.333,2.17,2.435,.161,'Dressed'),(1.463,1.995,2.253,.178,'Portland'),(5.691,1.785,2.09,.138,'Dressed'),(5.931,1.858,2.146,.419,'Stone'),(6.182,2.211,2.481,.121,'Dressed'),(6.319,2.382,2.634,.158,'Portland'),(6.482,1.853,2.09,.187,'Dressed')]:
  m.box((0,0,z),(w,d,h),ma)
 m.add([(u*w,v*d,z) for z,w,d in [(1.527,.91,1.039),(5.63,.84,.946)] for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],cube,'Portland')
 for dx in [-1,1]:
  for dy in [-1,1]:
   m.beam((dx*.902,dy*1.036,1.572),(dx*.832,dy*.94,5.658),.064,.061,'Dressed')
 for j in range(1,7):
  z=1.527+.586*j
  m.box((0,0,z),(1.833-j*.020,2.087-j*.0266,.011),'Stone')
 for text0,z,h in [('PER ARDUA AD ASTRA',5.95,.137),('IN MEMORY OF',4.953,.154),('ROYAL AIR FORCE',4.49,.166),('1914 – 1918',3.241,.141),('1939 – 1945',2.844,.133)]:
  x=-.936 if z>5.6 else -.917+(z-1.527)*.01706
  label(text0,local(p,a,x,0,z),h,'Monument',G,rot=(pi/2+.016,0,a-pi/2),depth=.002)
 for x in [-.725,.725]:
  for y in [-.796,.796]:
   m.box((x,y,6.578),(.37,.363,.156),'Stone')
   m.cyl((x,y,6.754),.165,.263,'Portland',4,.107)
 m.cyl((0,0,6.681),.924,.272,'Black bronze',8,.597)
 m.cyl((0,0,6.892),.602,.368,'Black bronze',12,.346)
 m.ell((0,0,7.434),(.617,.617,.617),'Black bronze',28,16)
 m.hoop((0,0,7.434),.618,.009,'Monument',Z,36,5)
 # Shoulder, breast and talons on the patinated bronze sphere
 material('Leaf gold • bird','d8af51',.269,.838)
 gilt='Leaf gold • bird'
 for y in [-.151,.151]:
  m.rod((.007,y,7.951),(.008,y,8.326),.056,gilt,9,.087)
  for n in [-.073,0,.073]:
   m.path([(-.04,y,8.054),(.137,y+n,8.067),(.244,y+n,8.008),(.222,y+n,7.97)],.025,gilt,6)
 m.rod((-.348,0,8.081),(.417,0,8.496),.155,gilt,12,.206)
 m.ell((.027,0,8.363),(.506,.291,.302),gilt,18,11)
 m.ell((.392,0,8.52),(.213,.171,.169),gilt,14,9)
 m.rod((.486,0,8.532),(.73,0,8.485),.107,gilt,9,.045)
 m.rod((.717,0,8.492),(.688,0,8.408),.048,gilt,8,.012)
 for s in [-1,1]:
  m.ell((.479,s*.146,8.561),(.023,.018,.022),'Gold')
 def feather(root,tip,w,wide,ma):
  d=tip-root;sz=wide.normalized()*w;v=d.cross(sz).normalized()
  u=root+d*.627
  m.add([root,root+sz*.579+d*.121,u+sz,tip+sz*.177,tip-sz*.233,u-sz,root-sz*.671+d*.138,u+v*.029,u-v*.021],[(7,k,(k+1)%7) for k in range(7)]+[(8,(k+1)%7,k) for k in range(7)],ma,True)
  m.rod(root,tip,.014,ma,5,.002)
 # Overlapping radiused tail vanes. A shallow curl turns the outer tips back to the sphere.
 for i,t in enumerate(grid(-1.,1.,11)):
  u=V((-.234,t*.121,8.539-.122*t*t));v=V((-1.024+.154*t*t,t*.619,7.325+.168*t*t))
  forward=(v-u).normalized();across=V((0,1,.251*t));normal=forward.cross(across).normalized()
  if normal.x>0:normal.negate()
  def spine(f):return u.lerp(v,f)+normal*(.11*sin(pi*f)+.024*(i%2))
  pts=[spine(.164*j) for j in range(6)]
  for j in range(6):
   a0=j*.164;b0=a0+.164
   def contour(f):
    w=.109*(.47+.686*sin(pi*min(.91,f*.829)))*(.247 if f>.957 else 1.)
    w0=spine(f)
    return [w0-across*w-normal*.027,w0+normal*.017,w0+across*w-normal*.026]
   m.add(contour(a0)+contour(b0),[(0,1,4,3),(1,2,5,4)],gilt,True)
   m.rod(spine(a0)+normal*.023,spine(b0)+normal*.023,.013*(1-.699*a0),gilt,6)
  m.ell(spine(.937),(.054,.076,.068),gilt,11,6)
 for layer in range(3):
  for t in grid(-1.,1.,7+layer*2):
   base=V((-.199-layer*.09,t*(.093+layer*.038),8.529-.061*layer))
   feather(base,base+V((-.312,.137*t,-.304+.107*t*t)),.088,Y,gilt)
 # The tilted metal band across the globe.
 path=[V((.62*cos(a)*.955,.62*sin(a),.62*cos(a)*.296+7.434)) for a in grid(0,tau,55)]
 for u,v in chain(path):m.beam(u,v,.092,.142,'Bronze')
 for s in [-1,1]:
  m.rod((0,s*.107,8.389),(.168,s*.41,8.926),.186,gilt,12,.139)
  m.rod((.168,s*.41,8.926),(.041,s*.879,9.657),.146,gilt,12,.061)
  for t in grid(0,1,21):
   pt=V((.132+.083*sin(pi*t),s*(.19+.728*t),8.464+1.171*t))
   tip=pt+V((-.558+.41*t,-s*(.07-.531*t),-.115+1.098*t*t))
   feather(pt,tip,.114,V((.11,s*.66,.69))*(1-t)+X*t,gilt if t<.884 else 'Gold')
  # Rounded covert feathers lie over the spars. Secondary tips diverge slightly.
  for j in range(19):
   t=j/18
   u=V((-.093-.051*sin(pi*t),s*(.227+.853*t),8.583+1.417*t))
   d=V((.097,s*.25,.424+.171*t*t))
   tip=u+d
   w=.136-.069*t
   feather(u,tip,w,V((0,s*.921,-.42)),gilt)
   m.ell(u+d*.23,(w*.727,w,w*1.071),gilt,14,7)
  for j in range(3):
   a0=V((-.081+j*.062,s*(.729+.081*j),9.526))
   feather(a0,a0+V((-.053,s*(.462+.071*j),.947+.078*j)),.058,V((0,s*.819,-.344)),gilt)
  for t in grid(0,1,17):
   pt=V((.321,s*(.202+t*.548),8.447+.942*t))
   feather(pt,pt+V((-.509,.186*s,.279)),.086,Z,gilt)
 m.finish('Whitehall Stairs • 1923 eagle and sphere',G)
air_column()


def garden_grain():
 rd=Random(21741);u=rd.uniform;styles=[]
 # Fine blades over lawns with higher stalks at the drip lines. Broken silhouettes, shared mesh.
 for k in range(5):
  m=Mesh()
  for j in range(476):
   a=u(0,tau);r=1.375*sqrt(rd.random());pt=unit(a)*r-Z*.018
   v=unit(u(0,tau));width=Z.cross(v)*u(.0056,.014)
   d=Z*u(.034,.079)+v*u(.016,.064)
   ma=rd.choice(['Hedge','Sedge','Privet','Clover','Box','Hedge','Blade','Blade','Olive','Wilt'])
   m.add([pt-width,pt+width,pt+d],[(0,1,2)],ma)
   if j%3==1:m.add([pt+v*.012,pt-width-v*.01,pt+d+width*3.74],[(0,1,2)],ma)
   if j%23==0:
    leaf(m,pt+Z*.027,v*u(.082,.15)+Z*.028,Z.cross(v)*u(.056,.117),rd.choice(['Wilt','Litter','Goldleaf','Loam','Umber']),False)
  styles.append(asset(m,'Garden turf • cut grass '+str(k)))
 areas=sh.union_all([g for i,t,g in geo['zones'] if i in (4256950,4256953,1282217904,1282217905,1282217906,1365741540,1365741541,1365746025,1365746026,1365746028,1365746029)])
 mask=areas.difference(walkarea.intersection(rect(-246,-86,-106,303)).buffer(.7,quad_segs=1))
 interior=sh.union_all([g for i,t,g in geo['zones'] if i in (1365741540,1365741541,1365746025,1365746026,1365746028,1365746029)])
 sh.prepare(mask);sh.prepare(interior)
 for i,x in enumerate(np.arange(-228,-110,1.697)):
  for y in np.arange(-84+(i%2)*.883,291,1.69):
   p=Point(x+u(-.265,.265),y+u(-.253,.253))
   if not mask.contains(p):continue
   scale0=u(.864,1.146)
   scatter(rd.choice(styles),(p.x,p.y,5.146 if interior.contains(p) else 5.126),u(0,tau),(scale0,scale0,u(.629,1.135)),GFOL)
garden_grain()

