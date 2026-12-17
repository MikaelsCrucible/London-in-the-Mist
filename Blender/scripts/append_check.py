"""Exercise relocation and Append with a new empty scene.
This is a scale model display, not a street from the full project. Render on CPU.
Blender -b --factory-startup -P scripts/append_check.py -- --isolated [--draft] [--save]
"""
import bpy,sys,math,time,json,hashlib
from pathlib import Path
from mathutils import Vector,Matrix
from math import pi
ROOT=Path(__file__).resolve().parents[1]
def option(key,d):return sys.argv[sys.argv.index(key)+1] if key in sys.argv else d
def assemble():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 B=bpy.data;S=bpy.context.scene
 f=ROOT/('build/RelocationCheck/A/B/C/LibraryDetached.blend' if '--isolated' in sys.argv else 'library/ThamesAssets.blend')
 rows={r['n']:r for r in json.loads((ROOT/'library/index.json').read_text(encoding='utf8'))}
 ids=[235,160,152,159,163,164,168,331,360,28,332,341,424,425,392,380,408,403,402]
 want=[rows[i] for i in ids]
 with B.libraries.load(str(f),link=False,assets_only=True) as (src,dst):
  names=[r['name'] for r in want if r['kind']=='model']
  tags=[r['name'] for r in want if r['kind']=='material']
  assert set(names)<=set(src.objects) and set(tags)<=set(src.materials)
  dst.objects=names[:];dst.materials=tags[:]
 collection=B.collections.new('01   ·   Cast');S.collection.children.link(collection)
 parts={}
 for id in ids:
  r=rows[id];name=r['name'];item=(B.objects if r['kind']=='model' else B.materials).get(name)
  assert item and not item.library and item.asset_data and item.asset_data.catalog_id==r['catalog']
  assert item.preview and item.preview.image_size[0]>0,name
  print('APPENDED',name,tuple(item.preview.image_size),flush=True)
  if r['kind']=='model':
   collection.objects.link(item);item.location=(0.,0.,0.)
   assert item.data.library is None and len(item.data.polygons)==r['faces']
   assert not item.parent and len(item.constraints)==0
  else:assert item.use_nodes and item.node_tree.nodes.get('Material Output')
  parts[id]=item
 bpy.context.view_layer.update()
 for n,item in parts.items():
  if n<380:assert all(abs(a-b)<.001 for a,b in zip(rows[n]['extent'],item.dimensions))
 files=[i for i in B.images if i.source=='FILE']
 assert all(i.packed_file and i.size[0] and not i.library for i in files)
 live=sum(Path(bpy.path.abspath(i.filepath)).exists() for i in files)
 if '--isolated' in sys.argv:assert live==0
 users=B.user_map()
 links=[(item.name,item.library.filepath) for item in users if item.library is not None]
 print('CHECK LIBRARY',[(l.name,l.users,len(l.users_id)) for l in B.libraries],links[:12],flush=True)
 assert not links,links
 for l in list(B.libraries):
  if not l.users_id:B.libraries.remove(l)
 assert not B.libraries
 report=dict(append_from=f.name,version=bpy.app.version_string,models=names,materials=tags,previews=len(ids),preview_sizes=sorted(set(tuple(o.preview.image_size) for o in parts.values())),packed=len(files),bytes=sum(i.packed_file.size for i in files),external_live=live,external_links=links)
 print('APPEND VERIFIED',report,flush=True)
 S.name='THAMES  /  Asset study • 1 m'
 S['Purpose']='Free-standing product study. This arrangement is not a location in the London master.'
 S['Read me']='A local Append example. See scripts/append_check.py. All parts are editable. 1 unit = 1 m.'
 S['Source']='ThamesAssets.blend. Includes CC0 people from Mint and CC0 materials from Poly Haven.'
 S.unit_settings.system='METRIC';S.unit_settings.scale_length=1.
 S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=12 if '--draft' in sys.argv else 96
 S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.denoising_use_gpu=False;S.cycles.max_bounces=7
 S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_min_samples=6;S.cycles.adaptive_threshold=.056 if '--draft' in sys.argv else .014
 S.cycles.transparent_max_bounces=10;S.cycles.sample_clamp_indirect=6
 S.render.threads_mode='FIXED';S.render.threads=int(option('--threads','3'))
 S.render.resolution_x=960 if '--draft' in sys.argv else 2880;S.render.resolution_y=S.render.resolution_x*5//12;S.render.resolution_percentage=100
 S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB';S.render.image_settings.color_depth='8'
 S.render.image_settings.compression=42;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
 S.world=B.worlds.new('Twilight');S.world.use_nodes=True
 bg=S.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.211,.315,.421,1);bg.inputs[1].default_value=.243
 stage=B.collections.new('02   ·   Stage');S.collection.children.link(stage)
 detail=B.collections.new('03   ·   Lettering');S.collection.children.link(detail)
 rig=B.collections.new('04   ·   Studio');S.collection.children.link(rig)
 def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
 def attach(key,x,y,z=0,rot=0,offset=0):
  o=parts[key];o.rotation_euler=(0,0,rot);o.location=(x,y,z+offset-rows[key]['bottom'])
  return o
 def stamp(parent,txt,point,r,size,material):
  face=B.curves.new(txt,'FONT');face.body=txt;face.align_x='CENTER';face.align_y='CENTER';face.size=size;face.resolution_u=3;face.extrude=.00083
  o=B.objects.new(txt,face);detail.objects.link(o);o.parent=parent
  o.location=point;o.rotation_euler=(math.pi*.5,0,r);face.materials.append(B.materials[material])
 def plinth(name,center,size,mat,bevel=.024):
  bpy.ops.mesh.primitive_cube_add(size=1,location=center)
  o=bpy.context.object;o.name=name;o.scale=size;stage.objects.link(o)
  for c in list(o.users_collection):
   if c!=stage:c.objects.unlink(o)
  bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
  o.data.materials.append(parts[mat])
  uv=o.data.uv_layers.active;uv.name='Metres'
  for face in o.data.polygons:
   n=face.normal;den=max(.000001,math.hypot(n.x,n.y))
   for i in face.loop_indices:
    p=o.data.vertices[o.data.loops[i].vertex_index].co+o.location
    uv.data[i].uv=((p.y*n.x-p.x*n.y)/den,p.z) if abs(n.z)<.69 else (p.x,p.y)
  if bevel:
   m=o.modifiers.new('Edge bevel','BEVEL');m.segments=3;m.width=bevel
  return o
 ground=plinth('Cycle • ground',(0,0,-.599),(960,960,.82),424,0)
 matte=B.materials.new('Studio • eddy');matte.use_nodes=True
 bs=matte.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=(.026,.042,.046,1)
 bs.inputs['Roughness'].default_value=.595
 bs.inputs['Metallic'].default_value=.13
 ground.data.materials[0]=matte
 plinth('Asphalt • sample',(0,0,-.126),(18.6,9.38,.25),424,.038)
 plinth('Flags • pavement',(0,-3.53,.039),(18.59,2.288,.199),425,.015)
 for j in range(18):plinth('Dress kerb %02d'%j,(-8.78334+1.03333*j,-2.257,.037),(1.025,.238,.209),392,.012)
 for k,y,z,m in [('Warm line',-4.688,-.046,403),('Lip',-4.691,-.053,408),('Skirt',-4.675,-.138,380)]:
  plinth(k,(0,y,z),(18.531,.015,.088 if m==380 else .012),m,.002)
 bus=attach(235,-3.395,.319,0,0,-.002)
 attach(160,5.163,.356,0,-.348,-.002)
 for sign in (-1,1):stamp(bus,'T H E    S O U T H    B A N K',(-2.23,sign*1.326,2.61),pi if sign>0 else 0,.229,'Blue steel')
 ph=attach(152,8.462,-3.541,.138,-.041,-.029)
 for j in range(4):
  a=j*pi*.5;stamp(ph,'TELEPHONE',(.482*math.sin(a),-.482*math.cos(a),2.385),a,.128,'Black')
 flag=attach(159,-1.467,-2.879,.138,.34,-.039)
 for s in [-1,1]:
  a=0 if s<0 else pi
  for txt,y,z,size,mat in [('C',.058,3.483,.278,'White'),('BUS STOP',.091,2.922,.076,'White'),('148    24',.056,2.103,.093,'Black'),('Westminster',.09,2.49,.066,'White')]:
   stamp(flag,txt,(0,y*s,z),a,size,mat)
 attach(360,-8.537,-3.757,.138,1.145,-.008)
 attach(28,3.816,-3.28,.138,.2,-.067)
 attach(332,.549,-1.83,.002,0,-.042)
 attach(331,-6.324,-3.624,.138,pi,-.005)
 attach(341,-3.731,-3.32,.138,.1)
 attach(163,-.652,-3.631,.138,-.606)
 attach(164,2.631,-3.335,.138,-1.735)
 attach(168,1.803,-3.797,.138,-.368)
 cd=B.cameras.new('General • medium format');cd.lens=78;cd.clip_end=260
 cam=B.objects.new('General • medium format',cd);rig.objects.link(cam)
 cam.location=(13.8,-44.6,10.59);aim(cam,(0,-.677,2.05));S.camera=cam
 for j,(loc,colour,power,width,height,target) in enumerate([
    ((1,-6,10),(1,.854,.651),1946,11.38,4.04,(-2,0,1)),
    ((-8,5,7.34),(.581,.74,1),2870,10.3,1.61,(-2,0,1.7)),
    ((10,2,4.5),(.734,.886,1),1336,4.32,4.18,(6,0,1)),
    ((-11,-3,3.1),(.766,.858,1),608,2,3.31,(-4,-1,2)),
    ((4.52,-8,3.1),(1,.8,.649),374,2.337,3.72,(5,-2,1.69))]):
  data=B.lights.new('Studio • %02d'%j,'AREA');data.shape='RECTANGLE';data.color=colour;data.energy=power
  data.size=width;data.size_y=height
  o=B.objects.new(data.name,data);rig.objects.link(o);o.location=loc;aim(o,target)
 for o in B.objects:o.select_set(False)
 bpy.context.view_layer.objects.active=bus
 bpy.context.view_layer.update()
 from mathutils.bvhtree import BVHTree
 graph=bpy.context.evaluated_depsgraph_get()
 test=[n for n in ids if n<380]
 trees={}
 for n in test:
  o=parts[n];me=o.evaluated_get(graph).data
  trees[n]=BVHTree.FromPolygons([o.matrix_world@v.co for v in me.vertices],[p.vertices[:] for p in me.polygons])
 report['overlap']=[(a,b) for i,a in enumerate(test) for b in test[i+1:] if trees[a].overlap(trees[b])]
 print('MODEL OVERLAP',report['overlap'],flush=True)
 assert not report['overlap']
 path=ROOT/('tests/append_draft.png' if '--draft' in sys.argv else 'library/Stop.png')
 t=time.perf_counter();S.render.filepath=str(path)
 bpy.ops.render.render(write_still=True)
 report['duration_s']=round(time.perf_counter()-t,2);report['image']=path.relative_to(ROOT).as_posix()
 report['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
 if '--save' in sys.argv:
  S.render.filepath='//renders/Study_';S.render.threads_mode='AUTO'
  dest=ROOT/'examples';dest.mkdir(exist_ok=True)
  path=dest/'BusStop.blend'
  if path.exists() and '--overwrite' not in sys.argv:raise FileExistsError(path)
  for screen in B.screens:
   for area in screen.areas:
    if area.type=='VIEW_3D':
     v=area.spaces.active;v.overlay.show_overlays=False;v.shading.type='SOLID';v.shading.color_type='MATERIAL'
     v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=7
  bpy.context.preferences.filepaths.save_version=0
  bpy.ops.wm.save_as_mainfile(filepath=str(path),relative_remap=True,compress=True)
  report['saved']=path.relative_to(ROOT).as_posix()
 (ROOT/'logs'/('append_draft.json' if '--draft' in sys.argv else 'append.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
 print('APPEND RESULT',report['image'],report['duration_s'],flush=True)
assemble()
