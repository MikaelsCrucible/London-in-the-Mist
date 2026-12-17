"""Render a named selection of full-size plates with a repeatable exposure and frame.
Cameras are looked up by number. For the two animation rigs use 'F' or 'P'. Example
tools/Blender/blender -b versions/S11.blend -P scripts/plates.py -- --takes 01:1:1,11:4:31,F:1:162
"""
import os,sys,bpy,json,datetime,time,struct,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from performance import engine,opt
from shots import FILM,STREET
from weather import weather
from expose import valid
S=bpy.context.scene
def main():
 if '--hostoidn' not in sys.argv:sys.argv.append('--hostoidn')
 width=int(opt('--width','3840'));height=width*9//16
 depth=opt('--depth','16')
 folder=ROOT/opt('--dest','stills');folder.mkdir(exist_ok=True,parents=True)
 prefix=opt('--label','TH')
 spec=opt('--takes','01:1:1').split(',')
 samples=int(opt('--samples','192'));noise=float(opt('--noise','.0115'))
 blur=float(opt('--blur','0'));bounces=int(opt('--bounce','7'));tile=int(opt('--tile','2048'))
 dev=engine(width,samples,blur,noise,tile,bounces)
 if '--cpu' in sys.argv:
  S.cycles.device='CPU';S.cycles.denoising_use_gpu=False
  S.render.threads_mode='FIXED';S.render.threads=int(opt('--threads','7'));dev=['CPU × '+str(S.render.threads)]
 elif not dev:raise RuntimeError('No OptiX device. For CPU rendering, add --cpu --threads 8')
 S.render.image_settings.color_depth=depth
 S.render.image_settings.compression=26
 S.cycles.adaptive_min_samples=int(opt('--min','12'))
 def iso():return datetime.datetime.now().isoformat(timespec='seconds')
 state=None
 with (ROOT/'logs'/(prefix+'.jsonl')).open('a',encoding='utf8') as log:
  for block in spec:
   parts=block.split(':');key,w,f=parts[:3];w=int(w);f=int(f)
   filename=f'{prefix}_{key}_w{w}_{f:04d}.png'
   path=folder/filename
   if '--replace' not in sys.argv and valid(path,width,height):continue
   if key in ['F','P']:cam=bpy.data.objects[FILM if key=='F' else STREET]
   else:cam=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith(key+' |'))
   S.camera=cam
   if w!=state or len(parts)>3:weather(w);state=w
   S.frame_set(f)
   if len(parts)>3:S.view_settings.exposure+=float(parts[3]);state=None
   bbox=cam.matrix_world.translation
   info=dict(path=filename,source=Path(bpy.data.filepath).name,cam=key,name=cam.name,xyz=list(bbox),lens=cam.data.lens,shift_y=cam.data.shift_y,w=w,world=S.world.name,f=f,transform=S.view_settings.view_transform,look=S.view_settings.look,ev=S.view_settings.exposure,devices=dev,samples=samples,base=S.cycles.adaptive_min_samples,noise=noise,blur=blur,bounce=bounces,tile=tile,width=width,height=height,depth=depth,start=iso())
   print('PLATE',info,flush=True)
   partial=path.with_name('_partial_'+filename)
   S.render.filepath=str(partial)
   t=time.perf_counter()
   bpy.ops.render.render(write_still=True)
   assert valid(partial,width,height),partial
   os.replace(partial,path)
   info['sec']=round(time.perf_counter()-t,3);info['end']=iso();info['bytes']=path.stat().st_size;info['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
   log.write(json.dumps(info,ensure_ascii=False)+'\n');log.flush()
   print('PLATE SAVED',filename,info['sec'],info['bytes'],flush=True)
if __name__=='__main__':main()
