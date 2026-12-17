"""Matched S11/S13 Cycles studies. Original lens, dimensions and roll. No camera-dependent rescaling or crop."""
import bpy,sys,json,math,time,struct,hashlib,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from weather import weather
import surveycam
def arg(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
B=bpy.data;S=bpy.context.scene;R=S.render;C=S.cycles
def image_ok(out,size):
 if not out.is_file() or out.stat().st_size<38000:return False
 with out.open('rb') as f:
  f.seek(16);dim=struct.unpack('>II',f.read(8));f.seek(-8,2)
  return list(dim)==size and f.read(4)==b'IEND'
def main():
 base=Path(B.filepath);edition='S13' if S.get('Landmark pass',0)>=13 else 'S11'
 keys=arg('--views','Lon9,Sight10,Sight05,Sight08,Sight07,Sight09,Court06').split(',')
 separated='--isolated' in sys.argv
 folder=ROOT/('tests/registered/isolated' if separated else 'tests/registered')
 folder.mkdir(exist_ok=True,parents=True)
 log=ROOT/'logs'/('register-'+edition+('-isolated' if separated else '')+'.jsonl')
 if separated:
  assert not B.libraries and all(i.packed_file and not Path(bpy.path.abspath(i.filepath)).exists() for i in B.images if i.source=='FILE')
  exec(compile(B.texts['London.py'].as_string(),'London.py','exec'),{'__name__':'__main__'})
  assert bpy.ops.thames.quality(mode='FULL')=={'FINISHED'}
 S.frame_set(1);cams=surveycam.create();rows={r['key']:r for r in surveycam.readings()}
 # Keep the fixed architecture, the periods of the wheel and water, trees, flags and the lighting.
 # Exclude street and river traffic for these two trials to avoid an accidental occluder.
 skip=('70r ','71 ','72 ','73 ','74 ','75 ','76 ','78 ')
 for c in B.collections:
  if c.name.startswith(skip):c.hide_render=c.hide_viewport=True
 R.engine='CYCLES';C.device='CPU';R.threads_mode='FIXED';R.threads=int(arg('--threads',7))
 C.samples=int(arg('--samples',34));C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False
 C.adaptive_threshold=.018;C.use_adaptive_sampling=True;C.adaptive_min_samples=8;C.max_bounces=5
 C.use_animated_seed=False;C.seed=313;C.diffuse_bounces=2;C.glossy_bounces=3;C.transmission_bounces=4;C.transparent_max_bounces=9
 C.use_auto_tile=False;C.sample_clamp_indirect=5;R.use_motion_blur=False
 R.resolution_percentage=100;R.pixel_aspect_x=R.pixel_aspect_y=1
 R.use_persistent_data=True;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.color_depth='8';R.image_settings.compression=24
 S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
 for key in keys:
  row=rows[key];out=folder/(key+'_'+edition+'.png')
  if image_ok(out,row['size']) and '--replace' not in sys.argv:continue
  sky=1 if key in ('Lon9','Sight10') else 6
  weather(sky)
  if sky==1:S.view_settings.exposure=-.079
  camera=cams[key];S.camera=camera;R.resolution_x,R.resolution_y=row['size'];bpy.context.view_layer.update()
  checks=surveycam.verify(camera,row)
  phys=dict(m=[[round(v,6) for v in row] for row in camera.matrix_world],lens=camera.data.lens,sensor=camera.data.sensor_width,
            shift=[camera.data.shift_x,camera.data.shift_y],size=row['size'],sky=sky,ev=S.view_settings.exposure,seed=C.seed,
            frame=S.frame_current,hidden=skip,noise=C.adaptive_threshold,samples=C.samples,bounces=C.max_bounces,
            grade=S.view_settings.look,transform=S.view_settings.view_transform)
  part=out.with_name('pending_'+out.name);R.filepath=str(part)
  print('EXPOSURE',key,base.name,sky,'EV',phys['ev'],flush=True);t=time.monotonic()
  bpy.ops.render.render(write_still=True)
  assert image_ok(part,row['size'])
  os.replace(part,out)
  entry=dict(key=key,build=base.name,edition=edition,physical=phys,readback=checks,
   src=out.relative_to(ROOT).as_posix(),seconds=round(time.monotonic()-t,3),sha256=hashlib.sha256(out.read_bytes()).hexdigest())
  with log.open('a',encoding='utf8') as f:f.write(json.dumps(entry,ensure_ascii=False)+'\n')
  print('FINISHED',out.name,entry['seconds'],flush=True)
main()
