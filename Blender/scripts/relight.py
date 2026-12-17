# Practical lighting and physical rain. Lamps illuminate the geometry, including the intrados.
def lightrevision():
 for li in B.lights:
  name=li.name
  if name.startswith('Terrace • warm wash'):
   li['watts']=8811;li.color=rgb('ffdaa3');li.size_y=9.35;li.size=23.34
  if name.startswith('Wheel • radial wash'):
   li['watts']=19216;li.color=rgb('a7c9e9');li.size=22.46
  if name.startswith('Undercroft'):
   li['watts']=76;li.color=rgb('92e4b5')
  if name.startswith('Pier light'):
   li['watts']=212;li.color=rgb('ffd393')
  if name.startswith('County Hall'):
   li['watts']=8995;li.color=rgb('ffe4c9')
 for j,(x0,x1) in enumerate(chain(PIERS)):
  mid=(x0+x1)*.5
  for s in (-1,1):
   # A line fixture grazes the ironwork across the arch. Wind-blown rain is not modelled in the undercroft.
   li=lightarea('Arch • green grazers',wp(mid,s*14.48,-3.873),wp(mid,s*11.2,-1.63),876,'8cfbc5',x1-x0-6,1.26)
   li.rotation_euler=Euler((1.95 if s<0 else -1.95,0,WA))
  for dx in [-1,1]:
   li=lightarea('Arch • intrados',wp(mid+(x1-x0)*.301*dx,0,-4.573),wp(mid,0,-2.061),378,'8befb9',17.35,1.67)
   li.rotation_euler=Euler((1.892,0,pi/2+WA if dx>0 else -pi/2+WA))
 for x,y,h,dx,dy,zz in [(-197,-384,12,-224,-369,24),(-246,-340,11,-232,-361,26),(-234,-382,42,-234,-360,66),(-296,-578,37,-308,-601,72),(-192,-626,34,-267,-656,56),(-228,-459,45,-242,-506,72)]:
  lightarea('Clock & Palace • high lantern',(x,y,h),(dx,dy,zz),3142,'ffd696',7.71,4.43)
 for q in [(1,0),(0,1),(-1,0),(0,-1)]:
  u,v=q
  lightarea('Wheel • crown',ez(-13,u*45,v*45),ez(1,55*u,55*v),3789,'abcfff',9.32,4.377)
 # Recessed luminaire segments rotate as part of the wheel. Glass lenses and dark cable runs.
 rotor=B.objects['Rotor | 30 minutes per turn']
 material('Rim LEDs','b5becc',.278,.143,0,'779fff')
 m=Mesh()
 def at(t,r,x):return V((x,r*sin(t),r*cos(t)))
 if stage>=13:
  for t in ring(64):
   for s in (-1,1):
    a=at(t+.003,61.867,s*3.677);b=at(t+tau/64-.003,61.867,s*3.677)
    m.beam(a,b,.131,.094,'Inky');m.rod(a+X*s*.065,b+X*s*.065,.036,'Rim LEDs',8)
    for h in (.011,.046,.085):
     v0=at(t+h,61.81,s*3.382)
     m.rod(v0,v0+X*s*.325,.037,'Nickel',7)
   u=at(t+tau/128,54.71,0);v=at(t+tau/128+tau/64,54.71,0)
   m.rod(u+X*.321,v+X*.321,.02,'Cable',5)
  m.finish('Inspection rail • luminaire housings',GR,parent=rotor)
  return
 for i,t in enumerate(ring(160)):
  for s in (-1,1):
   a=at(t+.006,59.668,s*1.468);b=at(t+tau/160-.006,59.668,s*1.468)
   m.beam(a,b,.132,.11,'Inky');m.rod(a+X*s*.067,b+X*s*.067,.049,'Rim LEDs',6)
   for off in [.011,.031]:
    p=at(t+off,59.681,s*1.263);m.rod(p,p+X*s*.197,.032,'Nickel',6)
  u=at(t,57.217,0);w=at(t+tau/160,57.217,0)
  m.rod(u+X*.311,w+X*.311,.017,'Cable',5)
  for off in [-.34,.34]:
   m.rod(u+X*off,u+X*off+Z*.418,.019,'Rail',6)
 m.finish('Inspection rail • luminaire housings',GR,parent=rotor)
lightrevision()
def raingraph():
 mr=material('Falling rain','b8cadf',.221,.161,.174,'c6ddfb')
 t=mr.node_tree;bs=t.nodes['Principled BSDF'];bs.inputs['IOR'].default_value=1.33
 z=node(t,'ShaderNodeCameraData',-841,0)
 fade=node(t,'ShaderNodeMapRange',-535,36,'Skyglow in rain');wire(t,z,fade,'View Distance',0)
 fade.inputs[1].default_value=3.;fade.inputs[2].default_value=53
 fade.inputs[3].default_value=.379;fade.inputs[4].default_value=.001;fade.clamp=True
 wire(t,fade,bs,0,'Alpha')
 mr.cycles.emission_sampling='NONE'
 material('Fresh dew','b9cedc',.032)
 bs=mats['Fresh dew'].node_tree.nodes['Principled BSDF']
 bs.inputs['Transmission Weight'].default_value=.96;bs.inputs['IOR'].default_value=1.334
 for k in ['Umber','Ochre','Olive','Goldleaf','Loam','Bud','Litter','Garden shade']:
  t=mats[k].node_tree;bs=t.nodes['Principled BSDF']
  p=node(t,'ShaderNodeTexCoord',-1189,0);coord=multiply(t,p,(1,1,1),-931,23);wire(t,p,coord,'Object',0)
  n=noise(t,coord,-713,37,117,3)
  drops=ramp(t,n,-481,36,[(.491,0),(.646,0),(.671,.321),(.725,.833),(.78,1)],'Dew')
  wire(t,drops,bs,0,'Coat Weight');bs.inputs['Coat Roughness'].default_value=.046
  wire(t,bump(t,drops,-219,-67,.0018,.731),bs,0,'Coat Normal')
 se=Random(263388)
 m=Mesh()
 for x in grid(-122,122,401):
  for s in (-1,1):
   x0=x+se.uniform(-.239,.239);p=wp(x0,s*(12.648+se.uniform(-.044,.044)),1.225)
   y=se.uniform(-.068,.066)
   p=wp(x0,s*(12.711+y),1.163+sqrt(.113**2-y**2))
   r=se.uniform(.002,.0061)
   m.ell(p,(r*1.25,r,r*.633),'Fresh dew',6,3)
 m.finish('Rain drops • beads on handrail',Gwet)
raingraph()
def squall():
 group='70   MOTION/79   Showers'
 cell=31.;h=16
 se=Random(433112)
 # Four interleaved prototype grids at two terminal velocities. World-fixed, no dependence on camera framing.
 for i in range(2):
  m=Mesh()
  for j in range(1472):
   p=V((se.uniform(-.5,.5)*cell,se.uniform(-.5,.5)*cell,se.uniform(0,h)))
   k=se.uniform(.063,.144)
   d=V((.183+se.uniform(-.044,.044),.099,-1))*k
   rr=se.uniform(.00104,.00221)
   # cross section tapers to both tips
   m.add([p,p+d*.58+X*rr,p+d,p+d*.58-X*rr,p+d*.58+Y*rr,p+d*.58-Y*rr],[(0,1,2,3),(0,4,2,5)],'Falling rain')
  proto=m.finish('Rain curtains %i'%i,parts)
  for j in range(-16,9):
   x=cell*j
   for l in range(-19,11):
    y=cell*l
    if not (-366<y<-310 and -339<x<205 or 49<x<181 and -322<y<128 or -209<x<-78 and -416<y<182 or 136<x<312 and 63<y<306 or -413<x<-207 and -460<y<-212 or -102<x<171 and 143<y<316):continue
    if se.randrange(2)!=i:continue
    for layer in range(4):
     scatter(proto,(x,y,(layer-1)*h+(10.64 if -370<y<-316 else 0)),0,1,group)
 flush()
 for j,fld in enumerate(col(group).objects):
  fld.display_type='WIRE';fld.visible_shadow=False;fld.visible_diffuse=False;fld.visible_glossy=False;fld.visible_transmission=False
  fld.cycles.use_motion_blur=False
  fld.driver_add('location',2).driver.expression=f'(-frame*{.2831+j*.0428})%16'
  fld.driver_add('location',0).driver.expression=f'((frame*{.284+j*.043})%16)*.183'
  fld.driver_add('location',1).driver.expression=f'((frame*{.284+j*.043})%16)*.099'
squall()
weather(1)
