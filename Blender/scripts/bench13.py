"""Isolated turntable for the measured landmark pass. Can be built in parallel with production.
Run from Blender's factory startup, not from the master file.
"""
from pathlib import Path
exec(compile(Path(__file__).with_name('core.py').read_text(encoding='utf8'),'core.py','exec'))
stage=13;bench_only=True
def reg():
 # Load only materials needed by the isolated studies, with packed maps.
 req=('Lime','Anti-slip','Anston','Anston light','Anston smoke','Ashlar','Bronze','Cable','Carving','Chassis','Cut stone','Damp','Destination','Dull lead','Dressed','Enamel','Gilt','Gold','Granite','Hood mould','Inky','Ivory','Nickel','New gilt','Oak','Patina','Patinated roof','Plant • orange','Plant • primer','Plant • red','Pavement','Post blue','Recess dark','Recess','Relief','Resin shade','Rail','Rim LEDs','Roof lead','Rubber','Slate','Steel','Stone','Toughened • roofs','Visor','Pod LED','Blue steel','Laminated','White','Black','Blackout','Pod tread','Portland','Stanchion','Sirens','Window','Warning','Drive belt','Opal','Weather bed','Grey grisaille','Sapphire','Office','Cobalt lights','Tenancy','Lead','Verdigris','Bath','Traceries','Dull brass','Tournai','Repoint','Burgundy','Limestone grey')
 with B.libraries.load(str(ROOT/'versions/S12.blend'),link=False) as (src,dst):
  dst.materials=[m for m in src.materials if m in req]
 for m in dst.materials:mats[m.name]=m
 print('BENCH',len(dst.materials),len(B.images),flush=True)
reg()
def material(key,*args,**kwargs):return mats[key]
def glass(key,*args,**kwargs):return mats[key]
def local(p,a,x=0,y=0,z=0):return vec(p)+unit(a)*x+unit(a+pi/2)*y+Z*z
def railing(m,a,b,height=1.157,thin=False,mat='Steel'):
 a,b=vec(a),vec(b);w=(b-a).length
 for u in grid(0,1,max(1,int(w/1.696))):
  p=a.lerp(b,u);m.rod(p,p+Z*height,.037,mat,6)
 for z in [height,height-.226,.128]:m.rod(a+Z*z,b+Z*z,.046 if z==height else .027,mat,8)
 if not thin:
  for z in grid(.228,height-.31,6):m.rod(a+Z*z,b+Z*z,.009,'Cable',5)
EYE=V((102.332,-57.310,73.6));EA=-.1023
def ez(x,y,z=0):return local(EYE,EA,x,y,z)
BA=-.093;GW='50   WESTMINSTER'
run('gothic')
if '--county' in sys.argv:
 CA=-.1042;GC='60   SOUTH BANK/61   County Hall'
 def ch(x,y,z=0):return local((105.,-313.5,5.1),CA,x,y,z)
 run('cupola13')
 camera('A | From the Eye',ch(17,147,66.52),ch(24.876,112.367,42.57),28)
 camera('B | From the water',ch(-30,112,12.042),ch(24.876,112.367,41.342),39)
 camera('C | Arcade',ch(13,109,47.212),ch(24.876,112.367,46.992),25)
 camera('D | The vane',ch(19,125,51.262),ch(24.876,112.367,52.056),28)
elif '--tower' not in sys.argv:
 run('eye');run('boarding');run('wheelworks')
 camera('A | Across',ez(-174,-96,-32),ez(0,0,-1),26)
 camera('B | Carriage',ez(-13,8,55),ez(-1,0,65),31)
 camera('C | At the gate',ez(38,-4,-66.82),ez(0,0,-58),25)
 camera('D | Wheelhouse',ez(-11,2,-63),ez(0,0,-64.2),25)
 camera('E | Nose',ez(-19,-16,-8),ez(.23,0,-.51),34)
 camera('F | Bearing',ez(7.98,4,-64.987),ez(.01,0,-64.985),29)
 camera('G | Machine deck',ez(-23.3,-7.02,-54.08),ez(-1.3,-18.127,-58),37)
 camera('H | Riverside',ez(-51.2,12.22,-65.9),ez(0,0,-60.55),27)
 if '--palaces' in sys.argv:run('lantern13')
else:
 run('lantern13')
 camera('A | Upper lantern',(-197.241,-511.141,58.432),(-236.75,-505.75,55.417),12.7)
 camera('B | Lower chamber',(-215.729,-510.883,44.731),(-236.75,-505.75,46.062),22)
 camera('C | Openings',(-220.528,-516.281,62.932),(-236.75,-505.75,62.014),31)
 camera('D | Spire',(-216.856,-510.271,72.726),(-236.75,-505.75,73.161),20)
 camera('E | Profile',(-132.625,-485.704,11.010),(-236.75,-505.75,56.417),38)
 camera('F | Balcony',(-224.619,-510.524,64.141),(-236.75,-505.75,65.637),36)
 camera('G | Pal8',(-68.48,-450.328,14.691),(-236.75,-505.75,56.93),62)
for me in B.meshes:
 if not me.polygons or me.uv_layers:continue
 cnt=len(me.loops);nv=len(me.vertices);nf=len(me.polygons)
 co=np.empty(nv*3,'f');nm=np.empty(nf*3,'f');ind=np.empty(cnt,'i');ln=np.empty(nf,'i')
 me.vertices.foreach_get('co',co);me.loops.foreach_get('vertex_index',ind);me.polygons.foreach_get('normal',nm);me.polygons.foreach_get('loop_total',ln)
 xyz=co.reshape(-1,3)[ind];n=np.repeat(nm.reshape(-1,3),ln,axis=0);vertical=np.abs(n[:,2])<.69
 uv=np.column_stack([np.where(vertical,(xyz[:,1]*n[:,0]-xyz[:,0]*n[:,1])/np.maximum(np.hypot(n[:,0],n[:,1]),.0001),xyz[:,0]),np.where(vertical,xyz[:,2],xyz[:,1])])
 me.uv_layers.new(name='Metres',do_init=False).data.foreach_set('uv',uv.ravel())
S.world=B.worlds.new('Turntable daylight');S.world.use_nodes=True
nt=S.world.node_tree;bg=nt.nodes.get('Background')
tex=nt.nodes.new('ShaderNodeTexEnvironment')
tex.image=B.images.load(str(ROOT/'assets/kloppenheim_07_puresky_hdri.hdr'))
nt.links.new(tex.outputs[0],bg.inputs[0])
bg.inputs[1].default_value=1.471
S.camera=next(c for c in B.objects if c.type=='CAMERA' and c.name.startswith('A | '))
S.frame_set(1);S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.use_denoising=True;C.denoising_use_gpu=False;C.samples=24;C.adaptive_threshold=.022;C.max_bounces=5
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
k='County' if '--county' in sys.argv else 'Tower' if '--tower' in sys.argv else 'Wheel'
path=ROOT/'build'/('Bench'+k+'.blend')
bpy.ops.wm.save_as_mainfile(filepath=str(path),relative_remap=True,compress=True)
print('WROTE',path,len(B.objects),sum(len(q.polygons) for q in B.meshes))
