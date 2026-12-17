"""Render the animated sequence, timeline samples or the uninterrupted pub walk.
The frame list is safe to resume. Completed frames are checked for a PNG IEND footer and dimensions.
"""
import sys,time,bpy,json,os,datetime,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from performance import engine,opt
from shots import FILM,STREET,CHAPTERS
from weather import weather
from dolly import bake
B=bpy.data;S=bpy.context.scene
def valid(f,w,h):
 try:
  with f.open('rb') as r:
   r.seek(16);good=struct.unpack('>II',r.read(8))==(w,h);r.seek(-8,2)
   return good and r.read(4)==b'IEND'
 except (OSError,struct.error):return False
def record():
 if '--hostoidn' not in sys.argv:sys.argv.append('--hostoidn')
 if '--bake' in sys.argv or not B.objects.get(FILM):bake()
 W=int(opt('--width','2560'));H=W*9//16
 samples=int(opt('--samples','40'));blur=float(opt('--blur','.304'));noise=float(opt('--noise','.025'));bounces=int(opt('--bounce','6'))
 tile=int(opt('--tile','0'))
 dev=engine(W,samples,blur,noise,tile,bounces)
 S.render.image_settings.color_depth='8'
 assert dev,'No OptiX device'
 folder=ROOT/opt('--dest','film/frames');folder.mkdir(exist_ok=True,parents=True)
 name=opt('--label','river')
 cuts=opt('--frames','').split(',')
 if cuts[0]:
  pairs=[(13,int(f[1:])) if f.startswith('p') else (0,int(f)) for f in cuts]
 else:pairs=[(13 if '--pub' in sys.argv else 0,f) for f in range(int(opt('--first','1')),int(opt('--last','240' if '--pub' in sys.argv else '1584'))+1)]
 def iso():return datetime.datetime.now().isoformat(timespec='seconds')
 meta={'width':W,'height':H,'fps':24,'samples':samples,'noise':noise,'blur':blur,'bounces':bounces,'tile':tile,'devices':dev,'hostoidn':not S.cycles.denoising_use_gpu,'source':Path(B.filepath).name,'start_local':iso(),'frames':len(pairs)}
 info=ROOT/'logs'/(name+'.json')
 journal=info.with_suffix('.jsonl')
 if not info.exists() or '--replace' in sys.argv:info.write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf8')
 print('CUT',meta,flush=True)
 if '--replace' in sys.argv:journal.write_text('',encoding='utf8')
 state=None
 with journal.open('a',encoding='utf8') as h:
  for typ,f in pairs:
   pub=typ==13
   if pub:shot=13;world=1
   else:shot,world=next((j,item[2]) for j,item in enumerate(CHAPTERS,1) if item[0]<=f<=item[1])
   cam=B.objects[STREET if pub else FILM]
   p=folder/('%s_%s%04d.png'%(name,'p' if pub else '',f))
   if '--replace' not in sys.argv and '--force-frames' not in sys.argv and valid(p,W,H):continue
   if S.camera!=cam:S.camera=cam
   if world!=state:weather(world);state=world
   S.frame_set(f)
   if '--bias' in sys.argv:S.view_settings.exposure=float(opt('--bias','0'))
   out=p.with_name('_partial_'+p.name)
   S.render.filepath=str(out)
   print('START',name,shot,f,world,iso(),flush=True)
   t=time.perf_counter()
   bpy.ops.render.render(write_still=True)
   assert valid(out,W,H),out
   os.replace(out,p)
   elapsed=round(time.perf_counter()-t,3)
   rec=dict(path=p.name,f=f,chapter=shot,w=world,sec=elapsed,when=iso(),bytes=p.stat().st_size)
   h.write(json.dumps(rec)+'\n');h.flush()
   print('EXPOSED',rec,flush=True)
 print('WRAP',name,iso(),flush=True)
if __name__=='__main__':record()

