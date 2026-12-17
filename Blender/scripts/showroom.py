"""Read the isolated asset blocks on an empty Blender session, render transparent
thumbnails on the CPU, and embed them in a separately portable asset file.
Run with -b -t 5 --factory-startup -P scripts/showroom.py. --pick 5,8 renders a trial only.
"""
from pathlib import Path
import bpy,os,sys,re,json,math,csv,time,collections
from mathutils import Vector,Matrix
import numpy as np
ROOT=Path(__file__).resolve().parents[1];IN=ROOT/'build/shelf.blend'
DEST=ROOT/'library'
def arg(key,default):return sys.argv[sys.argv.index(key)+1] if key in sys.argv else default
W=int(arg('--size','256'));CAP=int(arg('--samples','12'))
people=['Pace','Observer','Londoner']
def init():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 global B,S
 B=bpy.data;S=bpy.context.scene
 with B.libraries.load(str(IN),link=False,assets_only=True) as (src,dst):
  dst.objects=list(src.objects);dst.materials=list(src.materials)
 index=json.loads((ROOT/'build/kit.json').read_text(encoding='utf8'))
 assert len(index)==len(dst.objects)+len(dst.materials)
 tags=[B.objects[r['name']] if r['kind']=='model' else B.materials[r['name']] for r in index]
 print('SHOWROOM',len(dst.objects),len(dst.materials),len(B.images),flush=True)
 missing=[i.name for i in B.images if i.source=='FILE' and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).exists()]
 if missing:raise FileNotFoundError(missing)
 preview=DEST/'previews';preview.mkdir(exist_ok=True)
 for j,(r,h) in enumerate(zip(index,tags),1):
  assert h.asset_data,h.name
  r.update(n=j,path='previews/%03d.png'%j,catalog=h.asset_data.catalog_id,author=h.asset_data.author)
  if r['kind']=='model':
   bb=[Vector(p) for p in h.bound_box]
   lo=Vector([min(p[i] for p in bb) for i in range(3)]);hi=Vector([max(p[i] for p in bb) for i in range(3)])
   r.update(extent=[round(x,5) for x in hi-lo],bottom=round(lo.z,5),faces=len(h.data.polygons),materials=[m.name for m in h.data.materials if m])
 return index,tags
def camera():
 c=B.cameras.new('Studio • orthographic');c.clip_start=.001;c.clip_end=16000;c.type='ORTHO'
 cam=B.objects.new(c.name,c);S.collection.objects.link(cam);S.camera=cam
 return cam
def aim(o,target):
 o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def setup():
 S.name='THAMES   /   Component library'
 S.unit_settings.system='METRIC'
 S.unit_settings.scale_length=1.
 S['About']='Objects use original pivots. 1 unit = 1 m. Components under 06 belong to other rigs. Separate renders in previews/.'
 S['Credits']='People adapted from Mint • CC0. Materials include Poly Haven CC0 maps. See docs/来源与许可.md'
 S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=CAP;S.cycles.use_denoising=True
 S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.denoising_use_gpu=False;S.cycles.max_bounces=5
 S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_min_samples=5;S.cycles.adaptive_threshold=.06
 S.cycles.transparent_max_bounces=10;S.cycles.sample_clamp_indirect=4
 S.render.threads_mode='FIXED';S.render.threads=int(arg('--threads','5'))
 S.render.resolution_x=S.render.resolution_y=W;S.render.resolution_percentage=100
 S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.image_settings.color_depth='8'
 S.render.image_settings.compression=44;S.render.film_transparent=True
 S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
 S.world=B.worlds.new('Overhead softbox');S.world.use_nodes=True
 bg=S.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.672,.732,.829,1);bg.inputs[1].default_value=.522
 lights=[]
 for loc,colour,power in [((1.15,-1.69,1.97),(1,.942,.836),144),((-1.56,-.89,.39),(.699,.811,1),67),((-.31,1.39,1.28),(.86,.94,1),194)]:
  lamp=B.lights.new('Softbox',type='AREA')
  lamp.shape='DISK';lamp.color=colour
  o=B.objects.new(lamp.name,lamp);S.collection.objects.link(o)
  lights.append((o,Vector(loc),power))
 return camera(),lights
def ball():
 bpy.ops.mesh.primitive_uv_sphere_add(segments=72,ring_count=48,radius=.835,location=(0,0,1.003))
 a=bpy.context.object;a.name='Test sphere'
 for f in a.data.polygons:f.use_smooth=True
 bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.083))
 b=bpy.context.object;b.name='Test kerb';b.scale=(1.89,1.89,.166)
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 mod=b.modifiers.new('Roundover','BEVEL');mod.width=.039;mod.segments=5
 bpy.ops.object.modifier_apply(modifier=mod.name)
 # Match the production shaders. The sphere has a continuous 2πr by πr unwrap in metres.
 uv=a.data.uv_layers.active;uv.name='Metres'
 for p in uv.data:p.uv.x*=math.tau*.835;p.uv.y*=math.pi*.835
 uv=b.data.uv_layers.active;uv.name='Metres'
 for face in b.data.polygons:
  n=face.normal;den=max(.000001,math.hypot(n.x,n.y))
  for i in face.loop_indices:
   p=b.data.vertices[b.data.loops[i].vertex_index].co
   uv.data[i].uv=((p.y*n.x-p.x*n.y)/den,p.z) if abs(n.z)<.69 else (p.x,p.y)
 for x in [a,b]:S.collection.objects.unlink(x)
 return a,b
def portrait(r,h,cam,lights,samples):
 is_object=r['kind']=='model'
 contents=[h] if is_object else samples
 for o in contents:
  if not is_object:o.data.materials.clear();o.data.materials.append(h)
  S.collection.objects.link(o)
 bpy.context.view_layer.update()
 bb=[o.matrix_world@Vector(p) for o in contents for p in o.bound_box]
 target=sum(bb,Vector())/len(bb)
 target=Vector([.5*(min(p[i] for p in bb)+max(p[i] for p in bb)) for i in range(3)])
 cat=r['category']
 loc=(1,-2.575,.972)
 if cat in ('01','03','06'):loc=(1.071,-1.71,.735)
 if cat in ['05','08','10','09']:loc=(.629,-2.91,.607)
 if cat=='05' and r['source'].startswith(('Londoner','Pace','Observer')):loc=(2.17,-.93,.476)
 if cat in ('12','13','14'):loc=(.873,-2.38,1.048)
 if r['source'].startswith(('New London','London cab','Saloon','Networker','Hybrid','Excursion','River service')):loc=(1.581,-2.25,.747)
 if r['source'].startswith(('Storm drain','Garden turf','Larus')):loc=(1.,-1.65,2.51)
 u=Vector(loc).normalized()
 cam.location=target+u;aim(cam,target)
 inv=cam.rotation_euler.to_matrix().transposed()
 radius=max(max(abs(v.x),abs(v.y)) for v in [inv@(p-target) for p in bb])
 scale=max(.024,2.184*radius);cam.data.ortho_scale=scale
 cam.location=target+u*scale*3.71
 S.cycles.samples=CAP
 if r['source'].startswith('Rain curtains'):
  # The full array is a ~31 m block of 1-2 mm droplets with distance fade.
  # Show the densest actual 1.25 m window along the axis instead of moving drops.
  dots=np.array([tuple(inv@(h.matrix_world@p.co)) for p in list(h.data.vertices)[::6]])
  score=[]
  for a in dots:
   dist=np.max(abs(dots[:,:2]-a[:2]),axis=1)
   score.append(int((dist<.495).sum())-int(((dist>.518)&(dist<.761)).sum())*3)
  v=dots[np.argmax(score)]
  z=max(dots[np.max(abs(dots[:,:2]-v[:2]),axis=1)<.713,2])
  scale=1.254;cam.data.ortho_scale=scale
  target=inv.transposed()@Vector((v[0],v[1],z))
  cam.location=target+u*1.594
  S.cycles.samples=128
 for l,v,power in lights:
  l.data.size=1.314*scale;l.data.energy=power*scale*scale
  l.location=target+v*scale;aim(l,target)
 path=DEST/r['path'];tmp=path.with_name('.draft_'+path.name)
 S.render.filepath=str(tmp)
 bpy.ops.render.render(write_still=True)
 os.replace(tmp,path)
 for o in contents:S.collection.objects.unlink(o)
def preview(h,r):
 path=str(DEST/r['path'])
 with bpy.context.temp_override(id=h):
  status=bpy.ops.ed.lib_id_load_custom_preview(filepath=path)
 assert 'FINISHED' in status and h.preview and h.preview.image_size[0]>0,h.name
def arrange(index,tags,cam,lights,swatches):
 for o in swatches:B.objects.remove(o,do_unlink=True)
 for l,_,_ in lights:B.objects.remove(l,do_unlink=True)
 z=B.lights.new('Studio daylight','SUN');z.energy=2;z.angle=.510
 sun=B.objects.new(z.name,z);S.collection.objects.link(sun);sun.rotation_euler=(.541,-.315,-.311)
 # Place full-size objects on measured rows with a margin for their real bounds.
 y=0.;collections={}
 for k in sorted({r['category'] for r in index}):
  batch=[(r,h) for r,h in zip(index,tags) if r['category']==k and r['kind']=='model']
  if not batch:continue
  cat=collections[k]=B.collections.new(batch[0][0]['group']);S.collection.children.link(cat)
  x=0.;span=0.
  for j,(r,o) in enumerate(batch):
   width,depth,height=r['extent']
   if x+width>109 and x>0:x=0.;y+=span;span=0.
   lower=Vector([min(p[i] for p in o.bound_box) for i in range(3)])
   o.location=Vector((x,y,0))-lower
   cat.objects.link(o);r['shelf']=[round(v,4) for v in o.location]
   x+=width+max(.71,width*.126,height*.187)
   span=max(span,depth+max(.965,depth*.19,height*.334))
  y+=span+3.516
  cat['About']=batch[0][0]['group']
 bpy.context.view_layer.update()
 for r,o in zip(index,tags):
  if r['kind']=='model':r['extent']=[round(x,4) for x in o.dimensions]
  preview(o,r)
 b=next((h for r,h in zip(index,tags) if r['source']=='New London double deck'),None)
 look=b.matrix_world@Vector((0,0,2)) if b else Vector((40,y/2,5))
 cam.data.ortho_scale=162;cam.location=(145.,y*.5-179.,195.);aim(cam,(50,y*.5,5));cam.hide_set(True);sun.hide_set(True)
 for screen in B.screens:
  for a in screen.areas:
   if a.type!='VIEW_3D':continue
   v=a.spaces.active;v.clip_start=.022;v.clip_end=8040
   v.region_3d.view_perspective='PERSP'
   v.region_3d.view_distance=16.5;v.region_3d.view_location=look
   v.region_3d.view_rotation=Vector((-1.44,1.91,-1.14)).to_track_quat('-Z','Y')
   v.shading.type='SOLID';v.shading.color_type='MATERIAL';v.shading.show_cavity=True
   v.shading.background_type='VIEWPORT';v.shading.background_color=(.131,.158,.192)
   v.overlay.show_overlays=False;v.shading.show_object_outline=False
 S.render.filepath='//test/Shelf_';S.render.film_transparent=False
 S.render.resolution_x=1920;S.render.resolution_y=1080;S.cycles.samples=64;S.cycles.adaptive_threshold=.024
 S.render.threads_mode='AUTO';S.render.use_persistent_data=False
 S.frame_set(1);bpy.context.view_layer.update()
 if b:bpy.context.view_layer.objects.active=b
 t=B.texts.new('START HERE  ·  资产库')
 t.write('THAMES   /   London\n\n这里按区陈列原尺寸模型。切换编辑器为 Asset Browser，选择 Current File。也可以把 library 文件夹注册为资产库。\n\nCategories 01–11 contain object assets with original pivots. 12–14 contain shader assets. 06 holds parts for rigs.\n\n人物原始模型来自 Mint，部分 PBR 来自 Poly Haven，均为 CC0。细目在项目 docs。\n')
 t.cursor_set(0)
 bpy.ops.file.pack_all()
 miss=[i.name for i in B.images if i.source=='FILE' and not i.packed_file]
 assert not miss,miss
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(DEST/'ThamesAssets.blend'),relative_remap=True,compress=True)
 (DEST/'index.json').write_text(json.dumps(index,ensure_ascii=False,indent=1),encoding='utf8')
 with (DEST/'inventory.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['ID','Type','Asset','Collection','Pivot','Source','X','Y','Z','Polygons','Catalog','PNG'])
  for v in index:w.writerow([v['n'],v['kind'],v['name'],v['group'],v['origin'],v['source'],*v.get('extent',['','','']),v.get('faces',''),v['catalog'],v['path']])
 print('SHOWROOM complete',len(index),'packed',sum(bool(i.packed_file) for i in B.images),flush=True)
def main():
 index,tags=init()
 cam,lights=setup();samples=ball()
 pick=arg('--pick','')
 want=set(map(int,pick.split(','))) if pick and pick!='trial' else set()
 if pick=='trial':
  for item in ['New London double deck','Elizabeth • gilded spandrels','Londoner 01','Archer • mansion window 3','London cab','Trefoil panel','Butler','Perpendicular bay • 1.','House pour • 1','Networker • DMOS','Platanus 1 • LOD 0','Capsule','Anston','Brick red','Portland','Road','Verdigris','Pavement','Saloon • Maroon','K6']:
   v=next((v for v in index if v['source'].startswith(item)),None)
   if v:want.add(v['n'])
 print('WANTED',sorted(want),flush=True)
 (ROOT/'build/portraits.json').write_text(json.dumps(index,ensure_ascii=False,indent=1),encoding='utf8')
 t=time.perf_counter()
 for j,(r,h) in enumerate(zip(index,tags),1):
  if pick and j not in want:continue
  p=DEST/r['path']
  if '--force' in sys.argv or not p.exists() or p.stat().st_size<128:
   print('PHOTO',j,h.name,flush=True)
   portrait(r,h,cam,lights,samples)
  if pick:preview(h,r)
  print('BUFF',j,h.name,p.stat().st_size,round(time.perf_counter()-t,2),flush=True)
 if not pick:arrange(index,tags,cam,lights,samples)
if __name__=='__main__':main()

