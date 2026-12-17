# Rain drainage, waterline mineral deposits and deck maintenance
Gwet='11   PUBLIC REALM/11d   Drainage'
def split_input(bs,key):
 return bs.inputs[key].links[0].from_node
def socketval(t,tag,x,y,v):
 n=node(t,'ShaderNodeValue',x,y,tag)
 n.outputs[0].default_value=v
 return n
def tidemark():
 stone('Tidal granite','large_sandstone_blocks_01',3.39,.61,.388,True,True)
 # Set this material only on pier masonry, not also on the road kerbs.
 ob0=B.objects['Masonry • splayed cutwaters']
 for i,s in enumerate(ob0.data.materials):
  if s.name in ['Moss','Damp','Granite','Stone']:ob0.data.materials[i]=mats['Tidal granite']
 t=mats['Tidal granite'].node_tree;bs=t.nodes['Principled BSDF']
 co=split_input(bs,'Base Color');r=split_input(bs,'Roughness')
 w=node(t,'ShaderNodeNewGeometry',-1788,-1176)
 xyz=node(t,'ShaderNodeSeparateXYZ',-1528,-1102);wire(t,w,xyz)
 coarse=noise(t,w,-1520,-1310,.58,4)
 fine=noise(t,multiply(t,w,(1.62,1.62,.53),-1771,-1638),-1523,-1641,4.16,3)
 tidal=op(t,'MULTIPLY_ADD',-1231,-1322,1.3);tidal.inputs[2].default_value=-.658;wire(t,coarse,tidal)
 warp=op(t,'ADD',-991,-1201);wire(t,xyz,warp,2,0);wire(t,tidal,warp,0,1)
 edge=op(t,'MULTIPLY_ADD',-1166,-1574,.53);wire(t,fine,edge);edge.inputs[2].default_value=-.234
 warp2=op(t,'ADD',-713,-1288);wire(t,warp,warp2);wire(t,edge,warp2,0,1)
 fac=op(t,'MULTIPLY',-459,-1275,.18);wire(t,warp2,fac)
 tone=ramp(t,fac,-121,-1318,[(0,'514b3b'),(.234,'736852'),(.293,'566137'),(.378,'556037'),(.416,'56603a'),(.472,'84806c'),(.497,'69604c'),(.561,'b3a994'),(.587,'e7dac1'),(.609,'ded4b8'),(.79,'ffffff')],'High water • wrack • silt')
 tint=mix(t,462,618,co,tone,.96,'MULTIPLY')
 gloss=ramp(t,fac,-71,-1642,[(0,.216),(.241,.294),(.403,.755),(.478,.619),(.623,1)],'Splash exposure')
 damp=op(t,'MULTIPLY',503,291);wire(t,r,damp);wire(t,gloss,damp,0,1)
 bs.location=(788,144);t.nodes['Material Output'].location=(1121,256)
 wire(t,tint,bs,0,'Base Color');wire(t,damp,bs,0,'Roughness')
tidemark()
material('Reinstated','3d4145',.435);stone('Reinstated','asphalt_02',3.497,.472,.86,False,True,.007)
material('Mastic','2f3232',.379);weathered('Mastic',.347,.03,.7)
material('Seal','201f1f',.237,.022)
material('Inspection cover','4f4841',.415,.365);weathered('Inspection cover',.433,.367)
material('Fretted line','c8c4b5',.421)
def roadsurface():
 # Connect every paved material to the weather preset.
 for k in ['Road','Pavement','Reinstated','Granite','Stone','Concrete flags','Track','Setts']:
  t=mats[k].node_tree;bs=t.nodes['Principled BSDF']
  u=split_input(bs,'Roughness');c=split_input(bs,'Base Color')
  w=socketval(t,'Dry fraction',293,-550,.061)
  n=op(t,'MULTIPLY_ADD',429,-386,.647);n.inputs[2].default_value=.926;wire(t,w,n)
  r=op(t,'MULTIPLY',673,-107);wire(t,n,r);wire(t,u,r,0,1)
  a=op(t,'MULTIPLY_ADD',411,708,.354);a.inputs[2].default_value=.952;wire(t,w,a)
  color=mix(t,656,617,c,a,1,'MULTIPLY')
  wire(t,color,bs,0,'Base Color');wire(t,r,bs,0,'Roughness')
  bs.location=(913,203);t.nodes['Material Output'].location=(1227,292)
 # edge wear on applied paint
 t=mats['Stripe'].node_tree;bs=t.nodes['Principled BSDF'];w=node(t,'ShaderNodeNewGeometry',-1326,212)
 n=noise(t,w,-1093,301,21,4);p=noise(t,w,-1093,-31,.423,3)
 age=mix(t,-831,339,p,n,.712)
 a=ramp(t,age,-585,247,[(.195,.07),(.291,.431),(.374,.984),(.612,1)],'Scuffed traffic paint')
 wire(t,a,bs,0,'Alpha');wire(t,bump(t,n,-447,-55,.002,.37),bs,0,'Normal')
 # Thin film over settled water, separate from moisture in paving
 m=mats['Puddle'];t=m.node_tree;bs=t.nodes['Principled BSDF'];w=node(t,'ShaderNodeNewGeometry',-1227,131)
 n=noise(t,w,-879,25,4.82,3)
 wire(t,bump(t,n,-415,41,.00123,.261),bs,0,'Normal')
 bs.inputs['Base Color'].default_value=(*rgb('dedfda'),1)
 bs.inputs['IOR'].default_value=1.334;bs.inputs['Transmission Weight'].default_value=1
 bs.inputs['Roughness'].default_value=.047
 # Frosted enveloping glass. Grazing rays at leaded corners are darker.
 for k in ['Streetlamp','Lamp globe']:
  if k not in mats:continue
  t=mats[k].node_tree;bs=t.nodes['Principled BSDF']
  w=node(t,'ShaderNodeLayerWeight',-1142,361);w.inputs['Blend'].default_value=.357
  f=op(t,'MULTIPLY',-889,365,1);wire(t,w,f,'Facing',0)
  a=ramp(t,f,-656,364,[(0,'fff3cf'),(.187,'ffedca'),(.52,'ffca7e'),(.74,'ac7040'),(1,'a77449')],'Frosted glass')
  tex=noise(t,node(t,'ShaderNodeNewGeometry',-1235,-12),-889,39,7.9,3)
  v=ramp(t,tex,-614,62,[(.166,.782),(.611,.978)])
  wire(t,mix(t,-278,481,a,v,1,'MULTIPLY'),bs,0,'Emission Color')
  wire(t,bump(t,tex,-279,-46,.004,.238),bs,0,'Normal')
roadsurface()
def runoff():
 se=Random(28433);un=se.uniform
 a=Mesh();m=Mesh();edge=Mesh()
 def pool(x,y,l,w,zz,restrict,rot=0):
  phase=un(0,6);ph2=un(0,6);q=[]
  for t in ring(53):
   k=1+.176*sin(t*3+phase)+.178*sin(t*4+ph2)+.073*cos(6*t+ph2)+.092*cos(11*t+phase)+un(-.103,.109)
   dx=l*cos(t)*k;dy=w*sin(t)*k
   q.append((x+dx*cos(rot)-dy*sin(rot),y+dx*sin(rot)+dy*cos(rot)))
  g=Polygon(q).intersection(restrict)
  if type(zz)==float:a.prism(g,zz-.0008,zz+.0025,'Puddle')
  else:a.prism(g,lambda x,y:zz(x,y)-.0017,lambda x,y:zz(x,y)+.0033,'Puddle')
 for f in m,a,edge:f.reset(WB,WA)
 for s in [-1,1]:
  walkway=rect(-124,9.013,124,12.447) if s>0 else rect(-124,-12.447,124,-9.013)
  bike=rect(-124,6.862,124,8.602) if s>0 else rect(-124,-8.602,124,-6.862)
  running=rect(-124,.28,124,6.206) if s>0 else rect(-124,-6.206,124,-.28)
  for j in range(108):
   x=un(-123,123);q=se.random()
   if q<.47:
    y=s*se.choice([un(8.98,9.548),un(9.363,12.493),un(11.987,12.373)])
    pool(x,y,un(.136,1.414),un(.064,.519),lambda x,y:WZ(x)+.131,walkway,un(-.276,.276))
   elif q<.78:
    y=s*un(8.223,8.551)
    pool(x,y,un(.165,1.56),un(.085,.273),lambda x,y:WZ(x),bike)
   else:
    pool(x,s*se.choice([un(.21,.59),un(2.917,3.414),un(5.728,6.271)]),un(.273,1.871),un(.09,.431),lambda x,y:WZ(x),running)
  # Sawcuts in the deck and gutter seams.
  for x in grid(-123.91,124.3,221):
   m.box((x,s*8.872,WZ(x)+.149),(.011,.224,.004),'Mastic')
  for x in PIERS[::2]:
   for t,w in [(0,.058),(.041,.018),(-.041,.018)]:
    m.box((x+t,s*4.39,WZ(x+t)+.0036),(w,8.78,.003),'Mastic' if not t else 'Inspection cover')
    m.box((x+t,s*10.711,WZ(x+t)+.133),(w,3.4,.002),'Mastic' if not t else 'Inspection cover')
  # utility access covers with perimetric gasket and diamond pattern
  for x in [-98.77,-47.14,2.69,67.44,103.52]:
   x+=un(-4.4,4.4);y=s*un(9.396,10.343)
   for d,zz,ma in [(.379,.132,'Inky'),(.348,.135,'Inspection cover')]:
    m.prism(rect(x-d,y-d*.841,x+d,y+d*.841),None,lambda x,y:WZ(x)+zz,ma)
   for v in range(-4,5):
    for u in range(-4,5):
     jx=x+v*.067;jy=y+u*.056
     m.box((jx,jy,WZ(jx)+.136),(.042,.012,.005),'Bronze',.785 if (u+v)%2 else -.785)
  # Linear pavement repairs with local black bitumen sealant
  for j in range(11):
   x=un(-118,118);y=s*un(.87,5.733);l=un(.368,2.466);w=un(.221,.54)
   g=Polygon([(x-l,y-w),(x+un(-.5,.5),y-w+un(-.1,.1)),(x+l,y-w+.06),(x+l+.053,y+w),(x-l,y+w-.04)]).buffer(.048,quad_segs=2)
   m.prism(g,None,lambda x,y:WZ(x)+.0024,'Reinstated')
   line=list(g.exterior.coords)
   edge.path([(x,y,WZ(x)+.0038) for x,y in line],.016,'Mastic',5)
  for j in range(77):
   x=un(-120,120);y=s*un(.8,8.488);dir0=un(-.66,.66)
   pts=[]
   for i in range(se.randint(6,22)):
    x+=un(.048,.251);y+=un(-.107,.107)+dir0*.071
    pts.append((x,y,WZ(x)+.0026))
   edge.path(pts,un(.004,.012),'Seal' if j%3==0 else 'Mastic',4)
   if j%2==0:
    u,v,z=pts[len(pts)//2]
    edge.path([(u,v,z),(u-.176,v+.112,WZ(u-.176)+.003),(u-.227,v+.321,WZ(u-.227)+.003)],.006,'Mastic',4)
 m.finish('Bridge • highway joints & resurfacing',Gwet)
 edge.v=[(x,y,WZ((x+37)*cos(WA)+(y+338.32)*sin(WA))+.0039+.151*(z-WZ((x+37)*cos(WA)+(y+338.32)*sin(WA)))) for x,y,z in edge.v]
 edge.finish('Bridge • bituminous seals',Gwet)
 a.reset()
 # Drop pools only where a public GIS way intersects the low, flat embankment datum.
 mask=walkarea.difference(roadarea.buffer(.31)).difference(terrace_cut).difference(rect(-340,-360,253,-312)).difference(river)
 sh.prepare(mask)
 for k in range(12):
  for j in range(252):
   x=un(-490,344);y=un(-527,394)
   if not mask.contains(Point(x,y)):continue
   pool(x,y,un(.134,1.376),un(.11,.524),roadbase(x,y)+.034,mask,un(0,pi))
 a.reset(RFH,RFA)
 for k in range(32):
  pool(un(12,81.238),un(-24.9,-18.8),un(.354,1.235),un(.131,.419),4.046,rect(8,-25.169,81.449,-18.57))
 a.finish('Low points • transparent rain pools',Gwet)
runoff()
weather(1)
log('River register, deck wear and rain pools')
