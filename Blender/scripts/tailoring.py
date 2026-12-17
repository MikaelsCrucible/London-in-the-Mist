# Wardrobe and IK retarget. Preserve the original UV islands on graded, posed garment panels.
def body_arrays(src):
 mesh=src.data;n=len(mesh.vertices);np0=len(mesh.polygons)
 a=np.empty((n,3),'f');mesh.vertices.foreach_get('co',a.ravel())
 f=np.empty((np0,3),'i');mesh.loops.foreach_get('vertex_index',f.ravel())
 uv=np.empty((np0,3,2),'f');mesh.uv_layers.active.data.foreach_get('uv',uv.ravel())
 return a,f,uv
def piece(src,positions,keep,name,ma=None,mask=None):
 xyz,tri,uv=body_arrays(src)
 fkeep=keep[tri].all(axis=1);idx,fi=np.unique(tri[fkeep],return_inverse=True)
 me=B.meshes.new(name);me.from_pydata(positions[idx].tolist(),[],fi.reshape(-1,3).tolist());me.update()
 me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
 me.uv_layers.new(name='UVMap',do_init=False).data.foreach_set('uv',uv[fkeep].ravel())
 me.materials.append(ma or src.data.materials[0])
 if mask is not None:
  me.attributes.new('Fabric','FLOAT','POINT').data.foreach_set('value',np.asarray(mask[idx],'f'))
 return ob(name,me,parts),idx
def overdye(src,name,color,contrast=1.,mix=.79):
 m=src.data.materials[0].copy();m.name='Wool • '+name;t=m.node_tree
 bs=t.nodes['Principled BSDF'];link=bs.inputs['Base Color'].links[0].from_socket
 attr=t.nodes.new('ShaderNodeAttribute');attr.attribute_name='Fabric';attr.location=(-892,541)
 amount=t.nodes.new('ShaderNodeMath');amount.operation='MULTIPLY';amount.inputs[1].default_value=mix;amount.location=(-642,474);t.links.new(attr.outputs['Fac'],amount.inputs[0])
 gray=t.nodes.new('ShaderNodeRGBToBW');gray.location=(-482,351);t.links.new(link,gray.inputs[0])
 tint=t.nodes.new('ShaderNodeMixRGB');tint.location=(-231,461);tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1
 tint.inputs[2].default_value=(*[v*contrast for v in rgb(color)],1)
 t.links.new(gray.outputs[0],tint.inputs[1])
 blend=t.nodes.new('ShaderNodeMixRGB');blend.location=(8,378)
 t.links.new(amount.outputs[0],blend.inputs[0]);t.links.new(link,blend.inputs[1]);t.links.new(tint.outputs[0],blend.inputs[2])
 t.links.new(blend.outputs[0],bs.inputs['Base Color']);bs.location=(248,162);t.nodes['Material Output'].location=(604,168)
 return m
def rider_body(n):
 src=cast[5];xyz=body_arrays(src)[0];v=xyz/xyz[:,2].max();x,y,z=v.T
 arm=armw['arm5'];ay=np.abs(y);sig=np.sign(y)
 arm=np.where(z<.551,arm,smooth((ay-.102)/.031)*smooth((.81-z)/.091))
 # Torso pitches forward from the hips. Flex the neck to put the gaze down the road.
 def curve(vx,vz,a):return vx*np.cos(a)+vz*np.sin(a),-vx*np.sin(a)+vz*np.cos(a)
 pitch=.531
 hip=-.179;hz=.981
 a,b=curve(x*1.69,np.where(z<.514,(z-.514)*.853,(z-.514)*1.715),pitch)
 a+=hip;b+=hz
 nx,nz=curve(.006,(.847-.514)*1.715,pitch)
 dx,dz=curve(x*1.68-.006,(z-.847)*1.69,.115)
 head=smooth((z-.812)/.086)*smooth((x+.093)/.041)
 a=a*(1-head)+(hip+nx+dx)*head;b=b*(1-head)+(hz+nz+dz)*head
 # Elbow to wrist, then fingers curl in around the grips.
 a1,c1=curve((x+.003)*1.53,(z-.623)*1.581,-.323)
 a2,c2=curve((x+.003-(.624-z)*.152)*1.63,(z-.623)*1.423,-.856)
 elb=smooth((z-.582)/.079)
 ax=.149+a1*elb+a2*(1-elb);az=1.154+c1*elb+c2*(1-elb)
 px=(.229+(ay-.143)*1.471)*sig
 handfree=arm*smooth((.5-z)/.061)
 out=np.stack([a*(1-arm)+ax*arm,(y*1.52)*(1-arm)+px*arm,b*(1-arm)+az*arm],axis=1)
 out[:,0]-=handfree*.019;out[:,2]-=arm*.034*smooth((.603-z)/.147)
 out[:,2]+=arm*.047*smooth((.453-z)/.042)
 mask=smooth((.869-z)/.021)*(1-arm*smooth((.501-z)/.029))
 mask=mask*(1-smooth((z-.828)/.036)*smooth(x/.042))
 ma=overdye(src,'Commute %d'%n,['d6c565','478bad','af4831','35364f'][n],[6.987,6.3,5.3,3.1][n],.941)
 o,_=piece(src,out,(z>.405)|(arm>.64),'Riding jacket %d'%n,ma,mask)
 return o,(float(hip+nx+.029),0,float(hz+nz+.201))
def crankset(m,a):
 for s in [-1,1]:
  ped=V((-.059+s*.167*cos(a),s*.127,.303-s*.167*sin(a)))
  m.box(ped,(.081,.117,.022),'Grip');m.rod((-.059,s*.087,.303),ped-Y*s*.04,.014,'Nickel')
def rider_legs(j):
 src=cast[7];xyz=body_arrays(src)[0];v=xyz/xyz[:,2].max();x,y,z=v.T;sgn=np.where(y>=0,1.,-1.)
 def pose(a):
  co=v.copy()
  for s in (-1,1):
   hip=V((-.183,s*.091,.966));ped=V((-.059+s*.167*cos(a),s*.127,.303-s*.167*sin(a)))
   ank=ped+V((-.091,0,.104))
   u=ank-hip;dist=u.length;u.normalize()
   d=(dist**2+.449**2-.407**2)/(2*dist)
   knee=hip+u*d+u.cross(Y).normalized()*sqrt(max(.001,.449**2-d**2));knee.y=s*.127
   def fit(p,q,z0,z1,x0,x1):
    # Direction and perpendicular in the sagittal plane
    tx=(z0-z)/(z0-z1)
    dx=(x-(x0+(x1-x0)*tx))*1.642
    axis=(q-p).normalized();x1=p.x+tx*(q.x-p.x)-dx*axis.z;z2=p.z+tx*(q.z-p.z)+dx*axis.x
    yy=p.y+(q.y-p.y)*tx+(y-s*(.051+.027*smooth((.399-z)/.323)))*1.386
    return np.stack([x1,yy,z2],axis=1)
   thigh=fit(hip,knee,.512,.271,.002,-.004)
   shin=fit(knee,ank,.271,.062,-.004,-.028)
   foot=np.stack([ank.x+(x+.028)*1.5,ank.y+(y-s*.076)*1.305,ank.z+(z-.062)*1.518],axis=1)
   wk=smooth((z-.208)/.133)[:,None];wf=smooth((.101-z)/.056)[:,None]
   shape=(shin*(1-wk)+thigh*wk)*(1-wf)+foot*wf
   pelvis=np.stack([hip.x+x*1.723,y*1.596,hz+(z-.507)*1.76],axis=1)
   w=smooth((z-.382)/.146)[:,None]
   shape=shape*(1-w)+pelvis*w
   co[sgn==s]=shape[sgn==s]
  return co
 hz=.962
 o,idx=piece(src,pose(0),z<.533,'Denim • rolling %d'%j);o.shape_key_add(name='Basis')
 for k in range(10):
  a=tau*(k/10+j*.246);key=o.shape_key_add(name='Power %d'%k);key.data.foreach_set('co',np.asarray(pose(a)[idx],'f').ravel())
  for f in range(1,22,2):
   key.value=float(((f-1)//2)%10==k);key.keyframe_insert('value',frame=f)
 for fc in o.data.shape_keys.animation_data.action.fcurves:
  for p in fc.keyframe_points:p.interpolation='LINEAR'
  fc.modifiers.new('CYCLES')
 return o
def safety(m,j,c):
 x,y,z=c
 m.ell(c,(.141,.106,.062),['Ivory','Black','Black','Shell'][j],24,12)
 m.ell((x+.059,y,z-.004),(.124,.094,.016),'Lycra',16)
 for s in [-1,1]:
  m.path([(x-.086,.084*s,z-.006),(x+.019,.08*s,z-.096),(x+.048,.044*s,z-.161)],.006,'Grip')
  m.path([(x+.081,.082*s,z-.003),(x+.017,.082*s,z-.11)],.006,'Grip')
  for k in [0,1]:m.ell((x-.013,(.032+.042*k)*s,z+.057-k*.016),(.063,.012,.008),'Grip',8,6)
  m.rod((.263,s*.247,1.042),(.281,s*.247,1.026),.073,'Stripe',17)
  m.ell((.341,s*.255,.991),(.046,.042,.042),'Grip',14,9)
  m.ell((.319,s*.225,.99),(.031,.019,.027),'Grip',10,6)
  m.rod((.336,s*.256,1.002),(.312,s*.254,1.022),.043,'Grip',12,.052)
 if j in (0,2,3):
  m.ell((-.228,0,1.211),(.121,.152,.189),'Lycra',18,10)
  m.ell((-.271,0,1.16),(.115,.153,.159),'Lycra',18,10)
  m.ell((-.178,0,1.31),(.118,.146,.124),'Grip',18,10)
  m.ell((-.296,0,1.245),(.099,.131,.104),'Grip',18,8)
  m.box((-.368,0,1.276),(.031,.141,.025),'Stripe')
  for s in [-1,1]:
   m.path([(-.32,s*.107,1.116),(-.251,s*.142,1.121),(-.132,s*.165,1.146),(-.026,.165*s,1.165),(.181,.126*s,1.358),(.143,.135*s,1.435),(.032,.136*s,1.463),(-.121,.116*s,1.41),(-.224,.117*s,1.336)],.023,'Grip')

