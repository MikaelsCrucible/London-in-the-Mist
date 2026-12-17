"""Render monoscopic 2:1 spheres at existing camera stations. Runs on CPU by default.
Blender 4.5 LTS. Example
tools/Blender/blender -b -t 6 versions/S12.blend -P scripts/panorama.py -- --threads 6 --keys 01,02,03
A separate --directions test on a factory scene checks true grid bearings.
"""
from pathlib import Path
import os,sys,time,math,json,hashlib,struct,datetime
import bpy
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT);sys.path.insert(0,str(ROOT/'scripts'))
from weather import weather
S=bpy.context.scene;B=bpy.data;R=S.render;C=S.cycles
def arg(k,v):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else v
def settings():
 test='--directions' in sys.argv
 size=int(arg('--width',1024 if test else 4096))
 assert size%4==0
 tile=int(arg('--tile',0 if test else 2048))
 R.engine='CYCLES';C.device='CPU'
 R.threads_mode='FIXED';R.threads=int(arg('--threads',1 if test else 6))
 names=['CPU']
 if '--optix' in sys.argv:
  p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.refresh_devices()
  for d in p.devices:d.use=d.type=='OPTIX'
  names=[d.name for d in p.devices if d.use];assert names;C.device='GPU'
 C.use_auto_tile=tile>0
 if tile:C.tile_size=tile
 C.samples=int(arg('--samples',4 if test else 96))
 C.use_denoising=not test;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False
 C.use_adaptive_sampling=True;C.adaptive_min_samples=int(arg('--min',2 if test else 10))
 C.adaptive_threshold=float(arg('--threshold','.017'))
 C.seed=37;C.use_animated_seed=False
 C.max_bounces=int(arg('--bounce',6));C.diffuse_bounces=2;C.glossy_bounces=3;C.transmission_bounces=4;C.transparent_max_bounces=9
 R.resolution_x=size;R.resolution_y=size//2;R.resolution_percentage=100
 R.pixel_aspect_x=R.pixel_aspect_y=1;R.use_persistent_data=True;R.use_motion_blur=False
 R.film_transparent=False;R.use_border=False;R.use_multiview=False
 R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB'
 R.image_settings.color_depth=arg('--depth','8' if test else '16');R.image_settings.compression=22
 cd=B.cameras.new('Sphere • Y+ north')
 cd.type='PANO';cd.panorama_type='EQUIRECTANGULAR'
 cd.latitude_min=-math.pi/2;cd.latitude_max=math.pi/2;cd.longitude_min=-math.pi;cd.longitude_max=math.pi
 cd.shift_y=cd.shift_x=0.;cd.clip_start=.052;cd.clip_end=32000;cd.dof.use_dof=False
 rig=B.objects.new('360 • survey station',cd);S.collection.objects.link(rig)
 rig.rotation_mode='XYZ';rig.rotation_euler=(math.pi/2,0.,0.)
 S.camera=rig
 return rig,dict(width=size,height=size//2,projection=cd.panorama_type,central_meridian='Grid north +Y',mode=C.device,device=names,threads=R.threads,depth=R.image_settings.color_depth,samples=C.samples,adaptive=C.adaptive_threshold,base=C.adaptive_min_samples,bounce=C.max_bounces,tile=tile)
def directions():
 # Y north is red, X east green, south blue, west yellow, up white, down magenta.
 bpy.ops.wm.read_factory_settings(use_empty=True)
 global S,B,R,C
 S=bpy.context.scene;B=bpy.data;R=S.render;C=S.cycles
 cam,settings_used=settings()
 S.view_settings.view_transform='Standard';S.view_settings.look='None'
 for i,(pos,color) in enumerate([((0,5,0),(1,0,0)),((5,0,0),(0,1,0)),((0,-5,0),(0,0,1)),((-5,0,0),(1,1,0)),((0,0,5),(1,1,1)),((0,0,-5),(1,0,1))]):
  bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=pos,radius=1.06)
  m=B.materials.new('Calibration '+str(i));m.use_nodes=True
  nodes=m.node_tree.nodes
  em=nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*color,1)
  m.node_tree.links.new(em.outputs[0],nodes['Material Output'].inputs[0])
  bpy.context.object.data.materials.append(m)
 R.filepath=str(ROOT/'tests/compass.png');bpy.ops.render.render(write_still=True)
 print(settings_used,flush=True)
def valid(path,size):
 try:
  with path.open('rb') as f:
   f.seek(16);ok=struct.unpack('>II',f.read(8))==(size,size//2);f.seek(-8,2)
   return ok and f.read(4)==b'IEND'
 except (OSError,struct.error):return False
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
 cam,cfg=settings()
 rel=Path(arg('--dest','panoramas'))
 folder=ROOT/rel;folder.mkdir(exist_ok=True,parents=True)
 keybook={r['camera']:r for r in json.loads((ROOT/'docs/poses.json').read_text(encoding='utf8'))}
 keys=arg('--keys','01,02,03,308,313,314,315,316').split(',')
 prefix=arg('--label','pano')
 # Each sphere represents one camera origin and a single instant.
 frames={'01':1,'02':368,'03':421,'308':61,'313':70,'314':244,'315':763,'316':1184}
 source=Path(B.filepath)
 print('SPHERES',source,cfg,keys,flush=True)
 weather(int(arg('--sky',1)))
 for key in keys:
  row=keybook[key]
  shot=next(obj for obj in S.objects if obj.type=='CAMERA' and obj.name.startswith(key+' |'))
  f=round(float(arg('--frame',frames.get(key,1))));S.frame_set(f)
  cam.location=shot.matrix_world.translation
  bpy.context.view_layer.update()
  assert math.dist(cam.matrix_world.translation,[row['x'],row['y'],row['aod']])<.002
  basename=prefix+'_'+key;png=folder/(basename+'.png');jpeg=folder/(basename+'.jpg')
  if '--replace' not in sys.argv and valid(png,cfg['width']) and jpeg.is_file() and jpeg.stat().st_size>8192:continue
  meta=dict(camera=key,name=shot.name,xyz=list(cam.location),frame=f,sky=S.get('Weather'),ev=S.view_settings.exposure,transform=S.view_settings.view_transform,look=S.view_settings.look,source=source.name,**cfg)
  meta['start']=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
  print('SPHERE START',meta,flush=True)
  start=time.perf_counter()
  part=folder/('_'+png.name);small=folder/('_'+jpeg.name)
  R.filepath=str(part)
  bpy.ops.render.render(write_still=True)
  assert valid(part,cfg['width']),part
  R.image_settings.file_format='JPEG';R.image_settings.color_mode='RGB';R.image_settings.quality=97
  B.images['Render Result'].save_render(str(small),scene=S)
  assert small.stat().st_size>8192
  R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.color_depth=cfg['depth'];R.image_settings.compression=22
  os.replace(part,png);os.replace(small,jpeg)
  meta.update(sec=round(time.perf_counter()-start,3),png=png.name,jpeg=jpeg.name,sha256=digest(png),jpg_sha256=digest(jpeg))
  with (ROOT/'logs'/(prefix+'.jsonl')).open('a',encoding='utf8') as h:h.write(json.dumps(meta,ensure_ascii=False)+'\n')
  print('SPHERE SAVED',key,meta['sec'],flush=True)
if __name__=='__main__':
 if '--directions' in sys.argv:directions()
 else:main()
