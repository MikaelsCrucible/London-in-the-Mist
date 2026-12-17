"""Device and quality parity test. All presets render the actual moving city in Cycles at native resolution."""
import bpy,sys,time,os,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];S=bpy.context.scene;B=bpy.data
def opt(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
def engine(width=2560,samples=48,blur=.31,adaptive=.023,tiles=0,bounces=6):
 p=bpy.context.preferences.addons['cycles'].preferences
 p.compute_device_type='OPTIX';p.refresh_devices()
 for d in p.devices:d.use=d.type=='OPTIX'
 S.render.engine='CYCLES';C=S.cycles;R=S.render
 C.device='GPU';C.samples=samples;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu='--hostoidn' not in sys.argv
 C.use_adaptive_sampling=True;C.adaptive_threshold=adaptive;C.adaptive_min_samples=8
 C.use_animated_seed=False;C.seed=37
 C.use_auto_tile=bool(tiles)
 if tiles:C.tile_size=int(tiles)
 C.max_bounces=bounces
 C.glossy_bounces=3;C.transmission_bounces=4;C.diffuse_bounces=2;C.transparent_max_bounces=9
 R.use_persistent_data=True;R.use_motion_blur=blur>0
 if blur:
  R.motion_blur_shutter=blur
  for o in B.objects:
   if not o.users_collection or not hasattr(o,'cycles'):continue
   key=o.users_collection[0].name.split(' ')[0]
   if hasattr(o.cycles,'use_motion_blur'):
    o.cycles.use_motion_blur=(key in {'42','43','70r','71','72','74','75','76','77','78'} and not (o.modifiers and o.modifiers[0].type=='NODES'))
    if hasattr(o.cycles,'use_deform_motion'):o.cycles.use_deform_motion=key in ('75','76','77','78')
 R.resolution_x=width;R.resolution_y=width*9//16;R.resolution_percentage=100
 R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.compression=18
 return [d.name for d in p.devices if d.use]
def bench():
 width=int(opt('--width','2560'));samples=int(opt('--samples','48'));blur=float(opt('--blur','.31'))
 tiling=int(opt('--tile','0'));prefix=opt('--prefix','Bench')
 ev=float(opt('--noise','.023'))
 C=engine(width,samples,blur,ev,tiling)
 stats=[]
 exec((ROOT/'scripts/weather.py').read_text(encoding='utf8'),globals())
 for pair in opt('--trials','11-101,11-102,03-203,116-312').split(','):
  parts=pair.split('-');key,f=parts[:2];S.frame_set(int(f))
  if len(parts)>2:weather(int(parts[2]))
  S.camera=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith(key+' '))
  S.render.filepath=str(ROOT/'tests'/(prefix+'_'+pair+'.png'))
  print('START',key,f,width,samples,blur,ev,tiling,C,flush=True);t=time.perf_counter()
  bpy.ops.render.render(write_still=True)
  elapsed=round(time.perf_counter()-t,3)
  stats.append([key,int(f),elapsed,S.get('Weather',1)])
  print('RESULT',stats[-1],flush=True)
  (ROOT/'logs'/(prefix+'.json')).write_text(json.dumps(dict(devices=C,width=width,samples=samples,blur=blur,adaptive=ev,tile=tiling,denoise_gpu=S.cycles.denoising_use_gpu,results=stats),indent=2))
if __name__=='__main__':bench()
