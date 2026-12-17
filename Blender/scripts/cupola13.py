"""County Hall lantern from Cou2 and four survey ledges. Shape and ornament are reconstructions."""
def county_cap():
 # BNG local heights in AOD. The survey detected ledges at 45.2, 48.5, 55.2, 58.4 and 59.5 m.
 anchor=ch(24.876,112.367,-5.10)
 fresh='County • rolled copper'
 copper=B.materials.new(fresh);copper.use_nodes=True;copper.diffuse_color=(*rgb('7bb5a2'),1);mats[fresh]=copper
 graph=copper.node_tree;B0=graph.nodes['Principled BSDF']
 B0.inputs['Metallic'].default_value=.346;B0.inputs['Roughness'].default_value=.439
 def node0(typ,x,y):
  a=graph.nodes.new('ShaderNode'+typ);a.location=(x,y);return a
 def link(a,slot,b,key):graph.links.new(a.outputs[slot],b.inputs[key])
 pos=node0('NewGeometry',-1098,100)
 scale=node0('VectorMath',-896,115);scale.operation='MULTIPLY';link(pos,'Position',scale,0);scale.inputs[1].default_value=(2.66,2.66,.345)
 tex=node0('TexNoise',-697,124);link(scale,0,tex,'Vector');tex.inputs['Scale'].default_value=1.097;tex.inputs['Detail'].default_value=5.3
 pat=node0('ValToRGB',-441,220);pat.label='Oxide seams and rain streaking';link(tex,'Fac',pat,'Fac')
 stops=pat.color_ramp.elements
 for i,(t,colour) in enumerate([(.211,'526d64'),(.427,'74a294'),(.577,'83b3a3'),(.736,'90bbab')]):
  q=stops[i] if i<2 else stops.new(t);q.position=t;q.color=(*rgb(colour),1)
 link(pat,0,B0,'Base Color')
 bump0=node0('Bump',-223,-136);bump0.inputs['Distance'].default_value=.009;bump0.inputs['Strength'].default_value=.326
 link(tex,'Fac',bump0,'Height');link(bump0,'Normal',B0,'Normal')
 # Square flanks with chamfered corners. Corner mitres, rolls, weeps and panel seams are actual geometry.
 m=Mesh()
 def table(lo,hi,rad,top=None,ma=fresh,cut=.713):
  if top is None:top=rad
  def cross(rad,h):
   pts=[];c=rad*cut
   for x,y in [(rad,-c),(rad,c),(c,rad),(-c,rad),(-rad,c),(-rad,-c),(-c,-rad),(c,-rad)]:
    pts.append((x,y,h))
   return pts
  m.add(cross(rad,lo)+cross(top,hi),side(8)+[[j for j in range(7,-1,-1)],[j+8 for j in range(8)]],ma)
 def steps(z,outer):
  for dz,h,s,t,ma in [(-.312,.158,.876,.893,'Patina'),(-.154,.066,.912,.927,'Verdigris'),(-.088,.177,.925,.969,fresh),(.089,.086,.97,1.,fresh),(.175,.062,1.,1.,'Verdigris'),(.237,.091,.991,.942,fresh)]:
   table(z+dz,z+dz+h,outer*s,outer*t,ma)
 table(30.39,45.071,3.46,2.639)
 steps(44.937,3.174)
 table(45.185,48.424,2.653,2.052)
 steps(48.221,2.612)
 table(48.517,48.701,2.209)
 for t in ring(4):
  m.reset((0,0,0),t)
  for i,k in enumerate(grid(-.687,.687,10)):
   a=V((k*3.46,-3.464,30.39));b=V((k*2.634,-2.659,44.733))
   m.rod(a,b,.029,'Verdigris' if i%3 else fresh,7)
   if not i%4:
    for y in [37.77,41.89]:
     at=a.lerp(b,(y-30.39)/14.34)
     m.box(at,(.148,.094,.071),'Patina')
  for x in [-1.726,1.726]:
   m.beam((x,-2.671,45.141),(x*.872,-2.117,48.278),.297,.247,fresh)
   m.beam((x,-2.787,45.129),(x*.872,-2.261,48.441),.069,.104,'Verdigris')
   m.box((x,-2.622,45.557),(.535,.429,.439),fresh)
  m.path([(-1.477,-2.486,46.367),(0,-2.394,46.768),(1.477,-2.486,46.367)],.045,'Patina')
  m.path([(-1.477,-2.508,46.412),(0,-2.416,46.837),(1.477,-2.508,46.412)],.044,fresh)
  for sign in [-1,1]:
   x=sign*1.391
   m.cyl((x,-1.697,51.722),.221,6.134,fresh,20,.188)
   m.box((x,-1.687,48.887),(.701,.634,.457),'Verdigris')
   m.box((x,-1.687,49.141),(.606,.603,.143),fresh)
   m.box((x,-1.688,54.218),(.542,.533,.367),fresh)
   for h,r,rr in [(49.293,.317,.284),(49.414,.266,.235),(53.866,.198,.231),(54.017,.266,.327)]:
    m.cyl((x,-1.697,h),r,.139,'Verdigris' if h==53.866 else fresh,20,rr)
    m.hoop((x,-1.697,h+.06),rr,.027,'Patina',Z,20,5)
   m.box((1.508*sign,-1.277,51.7),(.461,.742,5.986),'Patina')
   for xx in [-.189,.189]:m.cyl((x+xx,-1.712,51.678),.028,4.386,fresh,7)
  # The four openings and their inner returns form a real loggia.
  for i in range(21):
   a=i*pi/21;b=(i+1)*pi/21
   u=V((1.315*cos(a),0,52.636+1.335*sin(a)));v=V((1.315*cos(b),0,52.636+1.335*sin(b)))
   m.add([(pt.x,depth,z) for depth in (-1.671,-1.018) for pt,z in [(u,u.z),(v,v.z),(v,54.824),(u,54.824)]],cube,fresh)
  for r,y,s,ma in [(1.29,-1.678,.079,'Patina'),(1.389,-1.723,.089,fresh),(1.5,-1.698,.048,'Verdigris')]:
   m.path([(r*cos(t),y,52.631+r*sin(t)) for t in grid(0,pi,22)],s,ma,8)
  m.box((0,-1.711,54.011),(.31,.209,.278),fresh)
  for sign in (-1,1):m.box((1.312*sign,-1.687,52.62),(.493,.393,.176),'Verdigris')
 m.reset()
 m.cyl((0,0,51.51),.827,5.72,'Patinated roof',12)
 for h in grid(48.841,53.964,31):m.cyl((0,0,h),.863,.091,'Dull lead',12,.893)
 steps(54.855,2.027);table(55.103,55.763,1.918,1.449)
 table(55.604,58.239,1.374,1.237)
 for a in ring(4):
  m.reset((0,0,0),a)
  m.box((0,-1.338,56.99),(.655,.172,1.943),'Inky')
  for s in [-1,1]:
   m.rod((s*.398,-1.429,55.833),(s*.339,-1.321,58.149),.067,fresh,8)
   m.rod((s*.806,-1.391,55.733),(s*.769,-1.259,58.164),.029,'Verdigris',7)
  for h in grid(56.112,57.848,11):m.box((0,-1.442,h),(.631,.053,.047),'Patina')
  for h in [55.977,58.082]:m.box((0,-1.414,h),(.911,.131,.091),fresh)
 m.reset();steps(58.134,1.515)
 table(58.389,58.617,1.466,1.249);table(58.601,59.177,1.211,.531)
 table(59.169,59.417,.567,.231)
 for a in ring(8):
  m.rod(unit(a)*1.412+Z*58.44,unit(a)*.497+Z*59.193,.04,'Verdigris',7)
 m.ell((0,0,59.543),(.231,.231,.28),fresh,16,7)
 m.cyl((0,0,60.074),.047,1.134,'Gilt')
 m.ell((0,0,60.722),(.173,.173,.203),'Gold')
 m.cyl((0,0,61.069),.031,.647,'Gilt')
 m.rod((-.711,0,61.086),(.687,0,61.086),.033,'Gilt',7)
 m.face([(-.841,-.004,61.254),(-.839,-.004,60.901),(-.329,-.004,61.088)],'Gilt')
 o=m.finish('County Hall • verdigris belvedere & weather vane',GC,anchor,CA)
 o['Registration']='TQ3075 • 2018 & 2020 / Cou2. 45.2 / 48.5 / 55.2 / 58.4 / 59.5 m AOD'
county_cap()
