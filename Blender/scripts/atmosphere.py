# Weather collection • HDR radiance plus secondary solar disc.
GL='01   ATMOSPHERE';GX='01   ATMOSPHERE/02   Practical lights'
def envsky(n,name,img,hue,strength,rot):
 w=B.worlds.new(f'{n}  •  {name}');w.use_nodes=True;w.use_fake_user=True
 t=w.node_tree;bg=t.nodes.get('Background')
 pos=node(t,'ShaderNodeTexCoord',-1533,60)
 def fetch(i,r,y):
  mapping=node(t,'ShaderNodeMapping',-1284,y)
  mapping.inputs['Rotation'].default_value[2]=r
  wire(t,pos,mapping,'Generated','Vector')
  env=node(t,'ShaderNodeTexEnvironment',-982,y)
  env.image=B.images.load(str(ROOT/'assets'/(i+'_puresky_hdri.hdr')),check_existing=True)
  wire(t,mapping,env);return env
 source=fetch(img,rot,220)
 if n==1:source=mix(t,-622,13,source,fetch('kloofendal_overcast',.99,-178),.286)
 if n==6:
  sky=node(t,'ShaderNodeTexSky',-941,-275);sky.sky_type='NISHITA';sky.sun_disc=False;sky.sun_elevation=.741;sky.sun_rotation=.66
  source=mix(t,-613,61,source,sky,.052)
 tint=mix(t,-331,71,source,hue,1,'MULTIPLY')
 wire(t,tint,bg,0,'Color');bg.inputs['Strength'].default_value=strength
 return w
envsky(1,'After rain','overcast_soil',(.721,.849,1.0),.573,-1.91)
envsky(2,'First light • fog','kloofendal_misty_morning',(1,.945,.904),.81,-1.12)
envsky(3,'Last sun','belfast_sunset',(1,.817,.612),.66,1.39)
envsky(4,'Blue hour','kloppenheim_07',(.386,.598,1.0),.85,1.98)
envsky(5,'Rain at night','overcast_soil',(.253,.341,.612),.071,-.161)
envsky(6,'Clear day','kloofendal_43d_clear',(1,.978,.945),.66,1.94)
sun=B.objects['Westerly • study'];sun.name='Sol • sun'
def lightarea(name,p,q,energy,h,sz,szy=None):
 o=light(name,'AREA',p,energy,h,GX);o.rotation_euler=(vec(q)-vec(p)).to_track_quat('-Z','Y').to_euler()
 o.data.shape='RECTANGLE';o.data.size=sz;o.data.size_y=szy or sz*.55
 o.data['watts']=energy;return o
for x,y,z in [(-152,-622,11),(-158,-563,9),(-144,-512,9),(-131,-457,9),(-125,-406,10)]:
 lightarea('Terrace • warm wash',(x,y,z),(x-49,y+6,28),15412,'ffc57b',18.1,4.1)
for a in ring(4):
 lightarea('Clock chamber',BEN+unit(a)*18+Z*44,BEN+Z*53,2510,'ffd18e',5.55)
for y in [-300,-241,-167,-117]:
 lightarea('County Hall • uplight',(75+.091*(y+320),y,9),(147,y,24),6218,'ffe2b8',13.41)
for dx in [-1,1]:
 lightarea('Wheel • radial wash',ez(-19,dx*41,-32),ez(0,dx*51,1),34017,'bfd8ff',14)
for x in PIERS[1:-1]:
 for side0 in [-1,1]:lightarea('Undercroft',wp(x,side0*9,-1.43),wp(x,side0*15,-5.31),255,'f7cb90',2.681)
for o in B.objects:
 if o.type=='LIGHT' and o.data.type=='POINT':o.data['watts']=o.data.energy
m=B.materials.new('Air • tidal haze');m.use_nodes=True;mats['Haze']=m
t=m.node_tree;t.nodes.remove(t.nodes.get('Principled BSDF'))
vol=node(t,'ShaderNodeVolumeScatter',-190,0,'Aerosols')
vol.inputs['Density'].default_value=.0004;vol.inputs['Color'].default_value=(.806,.855,.94,1)
vol.inputs['Anisotropy'].default_value=.171;wire(t,vol,t.nodes.get('Material Output'),0,'Volume')
m=Mesh();m.box((0,-95,84),(3820,3140,188),'Haze')
fog=m.finish('River air • participating medium',GL);fog.display_type='WIRE';fog.show_all_edges=False
# Photographic response
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.cycles.volume_bounces=0
S.use_nodes=True
t=S.node_tree;layer=t.nodes.get('Render Layers');out=t.nodes.get('Composite')
glare=node(t,'CompositorNodeGlare',-82,150,'Diffusion')
glare.glare_type='FOG_GLOW';glare.quality='HIGH'
if 'Threshold' in glare.inputs:
 glare.inputs['Threshold'].default_value=2.6
 glare.inputs['Strength'].default_value=.122
 if 'Size' in glare.inputs:glare.inputs['Size'].default_value=.29
else:
 glare.threshold=2.63;glare.mix=-.864;glare.size=7
wire(t,layer,glare,0,0);wire(t,glare,out,0,0)
run('weather')
weather(1)
log('6 environments • AgX')

