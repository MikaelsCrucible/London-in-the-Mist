import bpy,os,sys,time
from pathlib import Path
S=bpy.context.scene;B=bpy.data;ROOT=Path(__file__).resolve().parent.parent;os.chdir(ROOT)
def param(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.refresh_devices()
for d in p.devices:d.use=d.type=='OPTIX'
S.cycles.device='GPU';S.render.engine='CYCLES';S.cycles.samples=int(param('--samples','6'));S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.denoising_use_gpu=False
S.render.use_persistent_data=True;S.cycles.max_bounces=int(param('--bounce','4'))
width=int(param('--width','768'));S.render.resolution_x=width;S.render.resolution_y=int(width*9/16);S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB';S.render.image_settings.compression=20
S.frame_set(int(param('--time','1')))
if '--relight' in sys.argv:exec((ROOT/'scripts/cutflares.py').read_text(encoding='utf8'))
if '--weather' in sys.argv:
 exec((ROOT/'scripts/weather.py').read_text(encoding='utf8'));weather(int(param('--weather','1')))
if '--ev' in sys.argv:S.view_settings.exposure=float(param('--ev','0'))
if '--additional' in sys.argv:
 ids=set(param('--cams','01').split(','))
 with B.libraries.load(str(ROOT/param('--additional','')),link=False) as (src,dst):
  dst.objects=[name for name in src.objects if name.split(' ')[0] in ids and ' | ' in name]
 imported={}
 for o in dst.objects:
  if o and o.type=='CAMERA':
   S.collection.objects.link(o);imported[o.name.split(' ')[0]]=o
else:imported={}
for cam in param('--cams','01').split(','):
 S.camera=imported.get(cam) or next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith(cam+' '))
 if '--far' in sys.argv:S.camera.data.clip_end=float(param('--far','32000'))
 path=ROOT/param('--dest','tests')/(param('--prefix',Path(B.filepath).stem+'_')+cam+'.png')
 S.render.filepath=str(path)
 print('TAKE',S.camera.name,path,flush=True)
 bpy.ops.render.render(write_still=True)

