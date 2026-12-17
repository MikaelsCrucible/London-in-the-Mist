"""Controlled street comparisons using the same final camera matrix and settings in both scenes.
The observer is fixed at each station. No scene files are saved during this process.
"""
from pathlib import Path
import sys,bpy,json,collections,time,os,hashlib,struct
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from weather import weather
B=bpy.data;S=bpy.context.scene
def get(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
def work():
 base=Path(B.filepath);old='--old' in sys.argv;mode='A' if old else 'C' if S.get('Landmark pass',0)>=13 else 'B'
 if mode=='C' and '--cams' not in sys.argv:raise ValueError('Specify the views to compare with S11, e.g. --cams 269,315')
 chosen=get('--cams','129,130,131,308,309,310,311,313,314,315,316,317,318,319,33,34,37,39,44,47,75,77,240,247,263,269,271').split(',')
 if old:
  with B.libraries.load(str(ROOT/'versions/S11.blend'),link=False) as (src,dst):
   dst.objects=[o for o in src.objects if o.split(' ')[0] in chosen and ' | ' in o]
  cams={}
  for ob in dst.objects:
   assert ob.type=='CAMERA' and not ob.parent
   S.collection.objects.link(ob);cams[ob.name.split(' ')[0]]=ob
 else:cams={o.name.split(' ')[0]:o for o in S.objects if o.type=='CAMERA' and ' | ' in o.name}
 assert set(chosen)<=set(cams)
 # Suppress traffic and crowds in BOTH builds. Keep railings, shop furniture, trees and lighting.
 skip=('70r ','71 ','72 ','73 ','74 ','75 ','76 ','78 ')
 for c in B.collections:
  if c.name.startswith(skip):c.hide_render=c.hide_viewport=True
 width=int(get('--width','1536'));samples=int(get('--samples','24'))
 S.render.engine='CYCLES';R=S.render;C=S.cycles
 C.device='CPU';R.threads_mode='FIXED';R.threads=int(get('--threads','5'))
 if '--optix' in sys.argv:
  from performance import engine
  dev=engine(width,samples,0,.02,0,5)
  assert dev
 C.samples=samples;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False
 C.adaptive_threshold=.020;C.use_adaptive_sampling=True;C.adaptive_min_samples=8;C.max_bounces=5
 C.use_animated_seed=False;C.seed=407;C.diffuse_bounces=2;C.glossy_bounces=3;C.transmission_bounces=4;C.transparent_max_bounces=9
 C.use_auto_tile=False;C.sample_clamp_indirect=5
 R.use_motion_blur=False;R.resolution_x=width;R.resolution_y=width*9//16;R.resolution_percentage=100
 R.use_persistent_data=True;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.color_depth='8';R.image_settings.compression=24
 S.frame_set(1);weather(1);S.view_settings.exposure=-.162;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
 folder=ROOT/'tests/pairs';folder.mkdir(exist_ok=True,parents=True)
 log=ROOT/'logs'/('streets_'+mode+'.jsonl')
 def ok(p):
  if not p.is_file() or p.stat().st_size<20000:return False
  with p.open('rb') as fp:
   fp.seek(16);dims=struct.unpack('>II',fp.read(8));fp.seek(-8,2)
   return dims==(width,width*9//16) and fp.read(4)==b'IEND'
 for key in chosen:
  out=folder/(key+'_'+mode+'.png')
  if ok(out) and '--replace' not in sys.argv:continue
  cam=cams[key];S.camera=cam;bpy.context.view_layer.update()
  cn=cam.data;fig=dict(path=out.name,scene=base.name,view=key,version=mode,
   physical=dict(matrix=[[round(v,7) for v in row] for row in cam.matrix_world],lens=cn.lens,shift=[cn.shift_x,cn.shift_y],sensor=[cn.sensor_width,cn.sensor_height,cn.sensor_fit],clip=[cn.clip_start,cn.clip_end],frame=S.frame_current,sky=S.world.name,ev=S.view_settings.exposure,grade=S.view_settings.look,hidden=skip,device=C.device,algorithm=R.engine,seed=C.seed,dimensions=[R.resolution_x,R.resolution_y],samples=C.samples,threshold=C.adaptive_threshold,max_bounces=C.max_bounces,colour=S.view_settings.view_transform))
  start=time.perf_counter()
  part=out.with_name('temp_'+out.name);R.filepath=str(part)
  print('COMP',out.name,cam.name,flush=True);bpy.ops.render.render(write_still=True)
  assert ok(part)
  os.replace(part,out)
  fig.update(seconds=round(time.perf_counter()-start,3),sha256=hashlib.sha256(out.read_bytes()).hexdigest())
  with log.open('a',encoding='utf8') as fp:fp.write(json.dumps(fig,ensure_ascii=False)+'\n')
  print('DONE',out.name,fig['seconds'],flush=True)
work()

