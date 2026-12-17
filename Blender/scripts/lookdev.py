# Physical, metre-scaled surface graphs. Local metric UV projection for masonry.
def node(tree,kind,x,y,n=None):
 k=tree.nodes.new(kind);k.location=(x,y)
 if n:k.label=n;k.name=n
 return k
def wire(t,a,b,src=0,dst=0):t.links.new(a.outputs[src],b.inputs[dst])
def op(t,kind,x,y,v=None):
 n=node(t,'ShaderNodeMath',x,y);n.operation=kind
 if v!=None:n.inputs[1].default_value=v
 return n
def noise(t,coord,x,y,scale,detail=3,rough=.62):
 n=node(t,'ShaderNodeTexNoise',x,y);wire(t,coord,n);n.inputs['Scale'].default_value=scale
 n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=rough
 return n
def multiply(t,coord,scale,x,y):
 n=node(t,'ShaderNodeVectorMath',x,y);n.operation='MULTIPLY';wire(t,coord,n);n.inputs[1].default_value=scale;return n
def ramp(t,inp,x,y,stops,label=''):
 n=node(t,'ShaderNodeValToRGB',x,y,label);c=n.color_ramp;c.elements.remove(c.elements[-1])
 for j,(pos,co) in enumerate(stops):
  e=c.elements.new(pos) if j else c.elements[0];e.position=pos
  e.color=(*((co,)*3 if isinstance(co,(int,float)) else rgb(co)),1)
 wire(t,inp,n);return n
def mix(t,x,y,one,two,fac=.5,mode='MIX'):
 n=node(t,'ShaderNodeMixRGB',x,y);n.blend_type=mode
 for j,it in enumerate((fac,one,two)):
  if hasattr(it,'outputs'):wire(t,it,n,0,j)
  elif j==0:n.inputs[0].default_value=it
  else:n.inputs[j].default_value=(*rgb(it),1)
 return n
def bump(t,height,x,y,dist=.02,strength=.38,normal=None):
 n=node(t,'ShaderNodeBump',x,y);wire(t,height,n,0,'Height')
 n.inputs['Strength'].default_value=strength;n.inputs['Distance'].default_value=dist
 if normal:wire(t,normal,n,0,'Normal')
 return n
def texfile(t,key,typ,coord,x,y):
 q=node(t,'ShaderNodeTexImage',x,y,key+' / '+typ)
 q.image=B.images.load(str(ROOT/'assets'/(key+'_'+typ+'.jpg')),check_existing=True)
 if typ!='Diffuse':q.image.colorspace_settings.name='Non-Color'
 wire(t,coord,q);return q
UVKEY=set()
def stone(key,tile,size,sat,wet=0,streak=False,normal=False,bumpdepth=.019):
 m=mats[key];t=m.node_tree;bs=t.nodes.get('Principled BSDF')
 bs.location=(530,100);t.nodes.get('Material Output').location=(840,110)
 coord=node(t,'ShaderNodeTexCoord',-1660,70)
 uv=node(t,'ShaderNodeUVMap',-1630,548,'One unit = one metre');uv.uv_map='Metres'
 UVKEY.add(key)
 scale=multiply(t,uv,(1/size,1/size,1/size),-1400,589)
 c=texfile(t,tile,'Diffuse',scale,-1100,855)
 n=texfile(t,tile,'Displacement',scale,-1100,201)
 r=texfile(t,tile,'Rough',scale,-1100,536)
 co=tuple(m.diffuse_color[:3])
 color=mix(t,-610,774,co,c,sat)
 w=node(t,'ShaderNodeNewGeometry',-1600,-482)
 ns=noise(t,w,-1120,-385,.284 if wet else .111,4)
 gloom=ramp(t,ns,-818,-216,[(.259,.52),(.51,.889),(.811,1.03)],'Wet and sheltered zones')
 color=mix(t,-354,678,color,gloom,.92 if wet else .64,'MULTIPLY')
 if streak:
  rain=multiply(t,w,(1.69,1.69,.091),-1360,-682)
  drops=noise(t,rain,-1027,-731,1.1,4)
  tint=ramp(t,drops,-711,-649,[(.278,.45),(.406,.812),(.622,1)],'Rain streaks')
  color=mix(t,-65,663,color,tint,.512,'MULTIPLY')
 if wet:
  mask=ramp(t,ns,-512,-302,[(.272,.22),(.435,.472),(.51,.698),(.659,.95)],'Residual moisture')
  rough=op(t,'MULTIPLY',-174,201);wire(t,mask,rough);wire(t,r,rough,0,1)
  limit=op(t,'MAXIMUM',122,186,.114);wire(t,rough,limit);wire(t,limit,bs,0,'Roughness')
  bs.inputs['Coat Weight'].default_value=.157;bs.inputs['Coat Roughness'].default_value=.217
  color=mix(t,147,517,color,(.513,.548,.573),wet,'MULTIPLY')
 else:
  rough=op(t,'MULTIPLY',-261,221,.914);wire(t,r,rough);wire(t,rough,bs,0,'Roughness')
 wire(t,color,bs,0,'Base Color')
 tangent=None
 if normal:
  nn=texfile(t,tile,'nor_gl',scale,-1121,-59)
  tangent=node(t,'ShaderNodeNormalMap',-484,67);tangent.uv_map='Metres';tangent.inputs[0].default_value=.434
  wire(t,nn,tangent,0,'Color')
 b=bump(t,n,132,-177,bumpdepth,.53,tangent)
 wire(t,b,bs,0,'Normal')
def weathered(key,rough=.39,metal=.27,amount=.63):
 m=mats[key];t=m.node_tree;bs=t.nodes.get('Principled BSDF');co=tuple(m.diffuse_color[:3])
 maintained=stage>=11 and key=='Enamel'
 if maintained:
  metal=.064;amount=.21;bs.inputs['Coat Weight'].default_value=.23
 w=node(t,'ShaderNodeNewGeometry',-1321,0)
 ns=noise(t,w,-1071,312,.692,4)
 mix0=ramp(t,ns,-796,358,[(.3,.64),(.54,.949),(.75,1)],'Exposure')
 fine=noise(t,w,-981,-96,16,4)
 color=mix(t,-510,377,co,mix0,amount,'MULTIPLY')
 cap=ramp(t,fine,-733,-167,[(.137,.3),(.223,.099),(.276,0)] if maintained else [(.204,.697),(.279,.429),(.361,.019),(.59,0)],'Local oxidation')
 under='735043' if metal>.21 else '564b40'
 final=mix(t,-274,422,color,under,cap);wire(t,final,bs,0,'Base Color')
 r=ramp(t,fine,-554,16,[(.24,rough+.176),(.553,rough),(.786,rough*.782)])
 wire(t,r,bs,0,'Roughness');bs.inputs['Metallic'].default_value=metal
 b=bump(t,fine,-387,-234,.00116,.223);wire(t,b,bs,0,'Normal')
def uvmap():
 for mesh in B.meshes:
  if not any(m.name in UVKEY for m in mesh.materials):continue
  npol=len(mesh.polygons);nl=len(mesh.loops)
  xyz=np.empty(len(mesh.vertices)*3,'f');ids=np.empty(nl,'i');norms=np.empty(npol*3,'f');sizes=np.empty(npol,'i')
  mesh.vertices.foreach_get('co',xyz);mesh.loops.foreach_get('vertex_index',ids);mesh.polygons.foreach_get('normal',norms);mesh.polygons.foreach_get('loop_total',sizes)
  q=xyz.reshape(-1,3)[ids];norm=np.repeat(norms.reshape(-1,3),sizes,axis=0)
  vert=np.abs(norm[:,2])<.69
  denom=np.maximum(.00001,np.hypot(norm[:,0],norm[:,1]))
  u=np.where(vert,(q[:,1]*norm[:,0]-q[:,0]*norm[:,1])/denom,q[:,0])
  v=np.where(vert,q[:,2],q[:,1])
  layer=mesh.uv_layers.new(name='Metres',do_init=False)
  layer.data.foreach_set('uv',np.column_stack([u,v]).ravel())
 m=0
for k,h in [('Marl','928579'),('Dirt','715944'),('Puddle','3b4042'),('Brick red','8c4e40'),('Bark','54483f'),('Setts','786e63'),('Silt','423b31'),('Autumn','6c5b38')]:material(k,h)
for key,tile,size,blend,wet,fine in [('Road','asphalt_02',5.7,.87,.861,1),('Pavement','concrete_pavement_02',4.21,.73,.743,1),('Granite','sandstone_blocks_05',3.68,.423,.42,0),('Stone','large_sandstone_blocks_01',3.43,.553,.44,0),('Lime','sandstone_blocks_05',2.27,.358,0,0),('Ashlar','sandstone_blocks_05',1.77,.251,0,0),('Portland','white_sandstone_blocks_02',2.02,.32,0,0),('Moss','concrete_moss',2.36,.52,.792,0),('Damp','large_sandstone_blocks_01',3.47,.276,.812,0),('Grass','grass_ground',4.86,.824,.392,0),('Brick red','red_bricks_04',2.718,.713,0,0),('Brick','red_bricks_04',2.529,.701,0,0),('Stock','brown_brick_02',1.548,.418,0,0),('Bark','bark_platanus',1.77,.71,0,0),('Setts','cobblestone_floor_03',2.31,.84,.51,1),('Autumn','winter_leaves',1.91,.89,.56,0)]:
 stone(key,tile,size,blend,wet,not fine and key not in ('Grass','Autumn'),fine,.008 if key in ('Portland','Ashlar','Lime','Road') else .024)
if stage>=10:
 for key,c in [('Mint','7ea693'),('Rib','668c7d'),('Teal','4e7560'),('Cast','446453')]:
  mats[key].diffuse_color=(*rgb(c),1)
 for key,rr,me in [('Parapet',.259,.314),('Lantern cap',.239,.57),('Bell metal',.303,.682)]:weathered(key,rr,me,.432)
for k,r,me in [('Enamel',.298,.321),('Steel',.293,.728),('Rib',.439,.46),('Cast',.417,.44),('Teal',.327,.48),('Mint',.32,.39),('Verdigris',.438,.52),('Roof lead',.439,.643),('Gold',.331,.69),('Red tiles',.601,0),('Carving',.644,0),('Dressed',.528,0),('Rail',.342,.48),('Bronze',.398,.56),('Slate',.514,.23)]:weathered(k,r,me)
for k,c in [('Window','263439'),('Reflect','455663'),('Office','32414d'),('Half blind','686965'),('Shopfront','1d2429'),('Opal grey','788289'),('Glints','465860')]:
 if k not in mats:material(k,c)
 m=mats[k];bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=.15;bs.inputs['Metallic'].default_value=.364
 bs.inputs['Coat Weight'].default_value=.531;bs.inputs['Coat Roughness'].default_value=.115
 t=m.node_tree;w=node(t,'ShaderNodeNewGeometry',-891,-64)
 skew=noise(t,w,-671,-19,.89,3)
 b=bump(t,skew,-383,-59,.014,.52);wire(t,b,bs,0,'Normal')
material('Lit','917657',.281,.06,.82,'ffcf95')
material('Desk','6c574e',.282,.16,.454,'f1a964')
material('Curtain','807a72',.335,.17,.14,'ffd6ab')
for k in ['Gilt','Opal','Tenancy','Pod LED','Streetlamp','Window','Inky']:
 mats[k].use_fake_user=True
log('PBR • projection in metres')

if stage>=10:
 for k,bc,st in [('Bath',.37,2.037),('Repoint',.29,2.257),('Tournai',.288,1.701),('Weather bed',.38,2.477),('Hood mould',.293,1.719),('Limestone grey',.31,2.714),('Relief',.237,1.376),('Recess dark',.228,1.325)]:
  stone(k,'white_sandstone_blocks_02' if k in ('Repoint','Limestone grey') else 'sandstone_blocks_05',st,bc,0,True,False,.0063)
 weathered('Dull lead',.416,.464)
 weathered('Old oak',.465,.034)
 for k in set(PG):
  t=mats[k].node_tree;bs=t.nodes['Principled BSDF']
  w=node(t,'ShaderNodeNewGeometry',-1131,483);n=noise(t,w,-841,277,4.12,4)
  pigment=ramp(t,n,-568,463,[(.24,'482b33'),(.419,'2d4357'),(.485,'273850'),(.548,'395571'),(.607,'304568'),(.674,'836650'),(.768,'86443d')],'Bottle glass')
  wire(t,mix(t,-249,522,tuple(mats[k].diffuse_color[:3]),pigment,.557),bs,0,'Base Color')
  wire(t,bump(t,n,-206,113,.0072,.324),bs,0,'Normal')
  bs.inputs['Coat Weight'].default_value=.369
if stage>=10:
 for k,blend,size in [('Anston',.286,2.378),('Anston light',.227,1.772),('Anston smoke',.264,1.913),('Cut stone',.183,1.821)]:
  stone(k,'sandstone_blocks_05',size,blend,0,True,False,.0073)
 for k,r,me in [('Patinated roof',.37,.531),('Jet',.367,.389),('Terrace green',.463,.113),('Lead drop',.398,.437),('Terrace skirt',.528,.01)]:weathered(k,r,me,.36)
 for k in ['Room A','Room B','Room C','Lamp bay','Bay shade']:
  bs=mats[k].node_tree.nodes['Principled BSDF']
  bs.inputs['Coat Weight'].default_value=.468;bs.inputs['Coat Roughness'].default_value=.12
  bs.inputs['Emission Color'].default_value=(*rgb('ffcb8c' if k=='Lamp bay' else 'f4be79'),1)

