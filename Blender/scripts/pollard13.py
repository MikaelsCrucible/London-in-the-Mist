"""Pollard heads, spliced roots and mottled plane bark for the two inner tree levels.
Uses a per-prototype RNG and keeps the original stem, branching directions, canopy and geodata.
A single closed skin is remeshed before the branchlets and shape keys are attached.
"""
def pollard_materials():
 mat=material('Plane • exfoliating bark','786c53',.67)
 t=mat.node_tree;bs=t.nodes['Principled BSDF'];out=t.nodes['Material Output']
 bs.location=(876,224);out.location=(1182,224)
 coord=node(t,'ShaderNodeTexCoord',-1742,120,'Tree coordinates')
 xyz=node(t,'ShaderNodeVectorMath',-1564,247,'Flaked bands');xyz.operation='MULTIPLY'
 xyz.inputs[1].default_value=(.737,.737,.621);wire(t,coord,xyz,'Object')
 def barkmap(channel,x,y):
  n=texfile(t,'bark_platanus',channel,xyz,x,y);n.projection='BOX';n.projection_blend=.62
  return n
 c=barkmap('Diffuse',-1301,678);ht=barkmap('Displacement',-1286,-426);rough=barkmap('Rough',-1307,-108)
 sep=node(t,'ShaderNodeSeparateXYZ',-1289,935,'Height above roots');wire(t,coord,sep,'Object')
 h=op(t,'MULTIPLY',-1091,903,.303);wire(t,sep,h,'Z')
 streaks=multiply(t,xyz,(1.51,1.51,.455),-1301,301)
 islands=noise(t,streaks,-1043,270,5.14,4,.631)
 islands.inputs['Distortion'].default_value=.376
 patch=ramp(t,islands,-757,357,[(.289,'4e4436'),(.395,'5d5543'),(.402,'726f56'),(.486,'7e7b61'),(.498,'9a946e'),(.601,'9b9777'),(.608,'bdb398'),(.77,'c9bfa6')],'Peeling cream and olive plates')
 damp=ramp(t,h,-821,964,[(0.,.43),(.076,.584),(.194,.793),(.59,.929),(.92,1.)],'Splash band')
 blend=mix(t,-427,621,c,patch,.344)
 washed=mix(t,-181,666,blend,damp,.859,'MULTIPLY')
 split=ramp(t,islands,-697,-98,[(.362,.166),(.389,.217),(.397,.706),(.49,.779),(.501,.184),(.587,.243),(.616,.782)],'Exfoliation rims')
 albedo=mix(t,291,646,washed,(1.21,1.189,1.11),.777,'MULTIPLY')
 wire(t,albedo,bs,0,'Base Color')
 wet=op(t,'MULTIPLY',-131,124,.74);wire(t,rough,wet)
 bed=op(t,'ADD',191,185,.107);wire(t,wet,bed);wire(t,bed,bs,0,'Roughness')
 bs.inputs['Coat Weight'].default_value=.113;bs.inputs['Coat Roughness'].default_value=.315
 bp=bump(t,ht,-184,-303,.013,.514);lip=bump(t,split,281,-274,.004,.382,bp);wire(t,lip,bs,0,'Normal')
 material('Pruning • wet core','5b4230',.69)
 material('Pruning • lip','96816a',.68)
 # Opaque and thin scattering lobes share the same autumn pigment.
 for tone in ('Olive','Umber','Ochre','Goldleaf','Acid','Loam','Bud'):
  t=mats[tone].node_tree;bs=t.nodes['Principled BSDF'];out=t.nodes['Material Output']
  src=bs.inputs['Base Color'].links[0].from_node
  scatter0=node(t,'ShaderNodeBsdfTranslucent',273,454,'Thin leaf')
  light=mix(t,31,590,src,(2.51,2.09,1.71),1.,'MULTIPLY');wire(t,light,scatter0)
  blend=node(t,'ShaderNodeMixShader',587,229,'Leaf transmission')
  blend.inputs[0].default_value=.293 if tone not in ('Loam','Bud') else .159
  wire(t,bs,blend,0,1);wire(t,scatter0,blend,0,2);out.location=(838,229);wire(t,blend,out)
pollard_materials()
def pollard_base(wood,m,q,th,index,level):
 rd=Random(18341772+index+87*level);un=rd.uniform
 n=28 if not level else 18
 # Cardinal spline interpolates through the original control points. No changes to the recorded stem location.
 def centre(k,t):
  a,b,c,d=[q[min(len(q)-1,max(k+j,0))] for j in [-1,0,1,2]]
  return b+((c-a)*t+(a*2-b*5+c*4-d)*t*t+(-a+b*3-c*3+d)*t**3)*.5
 ra=[1.472,1.16,1.047,.996,.984,.946,1.03,1.094,.927]
 pts=[];fs=[];ph=un(0,tau);knot=un(0,tau)
 samples=[(i,t/4.) for i in range(8) for t in range(4)]+[(7,1.)]
 for row,(k,t) in enumerate(samples):
  c=centre(k,t);u=k+t
  thick=(ra[k]*(1-t)+ra[k+1]*t)*th
  for a in ring(n):
   root=.219*exp(-u*.936)*cos(a*7+ph+.23*u)
   ridges=.044*sin(5*a+.647*u)+.019*cos(8*a+.421*u+ph)+.028*cos(2*a-.573*u)
   knot0=.135*exp(-2.23*(u-4.988)**2-5.64*(1-cos(a-knot)))
   pts.append(c+unit(a)*thick*(1+root+ridges+knot0))
  if row:fs.extend([tuple(i+(row-1)*n for i in f) for f in side(n)])
 fs.append(tuple(range(n-1,-1,-1)));fs.append(tuple(range(len(pts)-n,len(pts))))
 wood.add(pts,fs,'Bark',True)
 # The branches overlap the irregular pollard heads. Voxel union removes the buried end caps and abrupt T-joints.
 for idx in (6,7,8):
  b=q[idx];s=th*un(1.026,1.16)
  wood.ell(b,(s,s*.98,s*un(1.19,1.346)),'Bark',18,10)
  for j in range(rd.randrange(2,5)):
   p=b+unit(un(0,tau))*un(.72,.987)*th+Z*un(-.143,.197);r=un(.35,.62)*th
   wood.ell(p,(r,r,r*1.172),'Bark',12,7)
 for j in range(7):
  a=j*tau/7+un(-.17,.17)+ph;d=unit(a);w=Z.cross(d)
  b=q[2];scale=un(.7,1.11)
  limb=[b-d*.052,b.lerp(q[1],.62)+d*th*.598,q[1]*.5+d*th*1.05+Z*.008,d*th*1.634+Z*.037+w*un(-.143,.137),d*(.767+un(-.067,.158))*scale-Z*.046+w*un(-.209,.209)]
  branch(wood,limb,[th*.793,th*.68,th*.49,th*.382,.032],'Bark',10)
 # Wound wood is modelled in the plane of each old pruning cut. The live cambium rolls over the darker inset.
 for j in range(rd.randrange(1,4)):
  z0=un(4.11,7.651)
  b=centre(int(z0),z0-int(z0));a=knot+un(-.004,.005) if not j else ph+j*2.344
  v=unit(a);w=Z.cross(v);normal=(v+Z*un(.09,.526)).normalized();up=normal.cross(w).normalized()
  b=b+v*th*un(.987,1.208)
  r=th*un(.177,.341);p=b+normal*r*.813
  wood.rod(b-v*th*.721,p,.176 if r>.139 else r*1.249,'Bark',12,r*.866)
  wood.ell(b,(r*1.233,r*1.233,r*1.566),'Bark',14,8)
  n1=12 if level else 20
  rings=[]
  for size,depth in [(1.62,-.62),(1.114,.119),(.813,.282),(.684,.19),(.567,.114),(.227,.082),(.017,.09)]:
   rings.append([p+(w*cos(k)+up*sin(k)*1.264)*(size*r*(1+.064*cos(k*5+ph)))+normal*r*(depth+.048*sin(k*4+ph)) for k in ring(n1)])
  for i,(r0,r1) in enumerate(chain(rings)):
   m.add(r0+r1,side(n1),'Plane • exfoliating bark' if i<2 else 'Pruning • lip' if i==2 else 'Pruning • wet core',True)
  m.face(rings[-1],'Pruning • wet core')
def fuse_plane(m,wood,level):
 # Work on a temporary object in a visible collection. The remesh is baked before wind shape keys.
 mesh=B.meshes.new('Temporary • closed pollard skin');mesh.from_pydata(wood.v,[],wood.f);mesh.update()
 obj=B.objects.new('Temporary • pollard',mesh);S.collection.objects.link(obj)
 previous=bpy.context.view_layer.objects.active
 try:
  obj.select_set(True);bpy.context.view_layer.objects.active=obj
  mesh.remesh_voxel_size=.0371 if not level else .0641
  mesh.remesh_voxel_adaptivity=.264 if not level else .324
  mesh.use_remesh_preserve_volume=True
  result=bpy.ops.object.voxel_remesh()
  assert 'FINISHED' in result
  mesh=obj.data
  import bmesh
  bm=bmesh.new();bm.from_mesh(mesh)
  for j in range(3 if not level else 2):bmesh.ops.smooth_vert(bm,verts=bm.verts[:],factor=.574,use_axis_x=True,use_axis_y=True,use_axis_z=True)
  bm.verts.index_update()
  coords=[v.co.copy() for v in bm.verts];faces=[tuple(v.index for v in f.verts) for f in bm.faces]
  assert len(coords)>512
  m.add(coords,faces,'Plane • exfoliating bark',True)
  log('Pollard • L',level,len(wood.f),'→',len(faces),'faces')
  bm.free()
 finally:
  bpy.context.view_layer.objects.active=previous
  B.objects.remove(obj,do_unlink=True)
  if not mesh.users:B.meshes.remove(mesh)

def leaf_skeleton():
 # Attribute supplied by the near trees only. Other leaf and litter materials keep their existing tint.
 group=B.node_groups.new('Plane • five primary veins','ShaderNodeTree')
 group.interface.new_socket(name='Midrib',in_out='OUTPUT',socket_type='NodeSocketFloat')
 g_out=group.nodes.new('NodeGroupOutput');g_out.location=(921,164)
 attr=node(group,'ShaderNodeAttribute',-1163,234,'Leaf coordinates');attr.attribute_name='Lamina'
 sep=node(group,'ShaderNodeSeparateXYZ',-913,208);wire(group,attr,sep,'Vector')
 x=op(group,'ABSOLUTE',-699,366);wire(group,sep,x,0)
 y=op(group,'SUBTRACT',-702,37,.083);wire(group,sep,y,1)
 old=x
 for k,(a,h) in enumerate([(.719,48),(2.193,-251)]):
  proj=op(group,'MULTIPLY',-515,h,a);wire(group,y,proj)
  diff=op(group,'SUBTRACT',-324,h);wire(group,x,diff);wire(group,proj,diff,0,1)
  dist=op(group,'ABSOLUTE',-135,h);wire(group,diff,dist)
  low=op(group,'MINIMUM',49+165*k,281-93*k);wire(group,dist,low);wire(group,old,low,0,1);old=low
 width=op(group,'MULTIPLY',413,257,51.);wire(group,old,width)
 fade=op(group,'SUBTRACT',585,266);fade.inputs[0].default_value=1.
 fade.use_clamp=True;wire(group,width,fade,0,1)
 visible=op(group,'MULTIPLY',748,192);wire(group,fade,visible);wire(group,sep,visible,'Z',1);wire(group,visible,g_out)
 for name in ('Olive','Umber','Ochre','Goldleaf','Acid','Loam','Bud'):
  t=mats[name].node_tree;bs=t.nodes['Principled BSDF']
  color=bs.inputs['Base Color'].links[0].from_node;relief=bs.inputs['Normal'].links[0].from_node
  line=node(t,'ShaderNodeGroup',-427,-481,'Blade veins');line.node_tree=group
  rib=mix(t,-84,808,color,(2.436,2.235,1.591),line,'MULTIPLY')
  wire(t,rib,bs,0,'Base Color')
  raised=bump(t,line,66,-396,.00047,.481,relief);wire(t,raised,bs,0,'Normal')
leaf_skeleton()
def platanus_leaf(m,p,d,u,ma,fine):
 # Paired basal lobes and two irregular secondary teeth, folded around the midrib.
 k=len(m.v)
 seed=p.x*115.33-p.y*53.71+d.z*644.7
 w=d.cross(u).normalized()*d.length
 outline=[(0,0),(-.32,.164),(-.277,.342),(-.562,.485),(-.211,.542),(-.314,.796),(-.128,.73),(0,1.),(.135,.679),(.285,.732),(.21,.487),(.503,.462),(.295,.304),(.369,.201),(.146,.149)]
 if not fine:outline=[outline[i] for i in (0,1,2,3,4,6,7,8,10,11,12,13)]
 pts=[];uv=[];amp=.157+.122*sin(seed*.59)
 for i,(x,y) in enumerate(outline+[(0,.419)]):
  off=(.115*cos(seed+y*5.1)+.026*sin(seed*2+i*5.41))*min(abs(x)*4.5,1.)
  x0=x*(1+.12*sin(seed+i*4.071))
  height=abs(x0)*amp+off*.38-(y**2)*.136*cos(.897*seed)
  if i==len(outline):height-=.048
  pts.append(p+d*y+u*x0+w*height);uv.append((x,y,1.))
 n=len(outline);m.add(pts,[(n,k0,(k0+1)%n) for k0 in range(n)],ma,True)
 m.lamina.append((k,uv))
def leaf_coordinates(obj,m):
 n=len(obj.data.vertices);data=np.zeros((n,3),dtype='f')
 for i,uv in m.lamina:data[i:i+len(uv)]=uv
 obj.data.attributes.new(name='Lamina',type='FLOAT_VECTOR',domain='POINT').data.foreach_set('vector',data.ravel())
 obj['Lobed leaves']=len(m.lamina)
