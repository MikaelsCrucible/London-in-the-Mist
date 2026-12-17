"""Sequential Cycles render and frame integrity check. Resumable, no scheduler or service.
Run with tools/py/python scripts/runfilm.py [--street] [--first 1] [--last 1584].
--quicktest writes a small set of frames in tests, without touching release frames.
"""
from pathlib import Path
import sys,os,subprocess,time,hashlib,json,datetime,math,shutil,argparse,collections
from PIL import Image
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from shots import CHAPTERS
def iso():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def run():
 parser=argparse.ArgumentParser()
 parser.add_argument('--street',action='store_true');parser.add_argument('--quicktest',action='store_true')
 parser.add_argument('--first',type=int,default=1);parser.add_argument('--last',type=int)
 parser.add_argument('--source',default='versions/S11.blend')
 parser.add_argument('--name');parser.add_argument('--width',type=int);parser.add_argument('--samples',type=int);parser.add_argument('--noise',type=float)
 parser.add_argument('--folder');parser.add_argument('--cut',type=int)
 args=parser.parse_args();pub=args.street;test=args.quicktest
 label=args.name or (('GateP' if pub else 'GateC') if test else ('street' if pub else 'river'))
 dest=Path(args.folder or ('tests' if test else 'film/street' if pub else 'film/frames'))
 folder=ROOT/dest;folder.mkdir(exist_ok=True,parents=True)
 width=args.width or (960 if test else 1920 if pub else 2304);height=width*9//16
 cap=args.samples or (12 if test else 32 if pub else 36);noise=args.noise or (.034 if test else .028 if pub else .027)
 cuts=[(1,240,1,'The corner')] if pub else CHAPTERS
 blend=ROOT/args.source
 if not blend.is_file():raise FileNotFoundError(blend)
 first=max(1,args.first);last=min(cuts[-1][1],args.last or (2 if test else cuts[-1][1]))
 executable=ROOT/'tools/Blender/blender.exe'
 assert label and label.isalnum() and first<=last
 records=ROOT/'logs'/(label+'-roll.jsonl')
 def note(event,**kw):
  s=json.dumps(dict(when=iso(),event=event,**kw),ensure_ascii=False)
  print(s,flush=True)
  with records.open('a',encoding='utf8') as h:h.write(s+'\n')
 def frame(f):return folder/(label+('_p' if pub else '_')+'%04d.png'%f)
 def check(path,full=False):
  try:
   if path.stat().st_size<16384:return False
   with Image.open(path) as img:
    if img.size!=(width,height) or img.mode!='RGB':return False
    if full:img.verify()
   return True
  except Exception:return False
 book=ROOT/'logs'/(label+'-manifest.json')
 signature=dict(source=blend.name,source_sha256=hashlib.sha256(blend.read_bytes()).hexdigest(),width=width,height=height,cap=cap,threshold=noise,blur=.304,bounce=5,fps=24,label=label,subdir=str(dest),shots=cuts)
 if book.exists() and not test:
  prev=json.loads(book.read_text(encoding='utf8'))
  for k in ['source_sha256','width','height','cap','threshold','blur','bounce','fps','label','subdir']:
   if prev[k]!=signature[k]:raise RuntimeError("Existing pass has other settings: "+k+"; pick --name / --folder.")
 book.write_text(json.dumps(signature,indent=2,ensure_ascii=False),encoding='utf8')
 note('open',first=first,last=last,source=str(blend),pid=os.getpid())
 gpu=shutil.which('nvidia-smi')
 log=ROOT/'logs'/(label+'-gpu.csv')
 env=os.environ.copy();env['PYTHONUTF8']='1'
 for ci,(lo,hi,w,title) in enumerate(cuts,1):
  if hi<first or lo>last or (args.cut and args.cut!=ci):continue
  a,b=max(lo,first),min(hi,last)
  def missing():return [f for f in range(a,b+1) if not check(frame(f),True)]
  todo=missing()
  if not todo:note('verified',shot=ci,frames=b-a+1);continue
  for attempt in (1,2,3):
   if shutil.disk_usage(folder).free<2.5e9:raise OSError('Low disk space')
   cmd=[str(executable),'-b',str(blend),'--python-exit-code','25','-P',str(ROOT/'scripts/expose.py'),'--','--label',label,'--dest',str(dest),'--first',str(todo[0]),'--last',str(todo[-1]),'--width',str(width),'--samples',str(cap),'--noise',str(noise),'--bounce','5','--blur','.304']
   if pub:cmd.append('--pub')
   if attempt>1:cmd+=['--frames',','.join(('p' if pub else '')+str(i) for i in todo),'--force-frames']
   native=ROOT/'logs'/('%s-%02d.log'%(label,ci))
   with native.open('ab',buffering=0) as h:
    proc=subprocess.Popen(cmd,cwd=ROOT,stdout=h,stderr=subprocess.STDOUT,env=env)
    note('start',shot=ci,title=title,waiting=len(todo),first=todo[0],last=todo[-1],attempt=attempt,pid=proc.pid)
    while proc.poll() is None:
     try:proc.wait(timeout=28)
     except subprocess.TimeoutExpired:
      if gpu:
       try:
        line=subprocess.check_output([gpu,'--query-gpu=timestamp,memory.used,temperature.gpu,power.draw,utilization.gpu','--format=csv,noheader,nounits'],timeout=6,stderr=subprocess.DEVNULL)
        with log.open('ab') as f:f.write(line)
       except (OSError,subprocess.SubprocessError):pass
   todo=missing()
   note('close',shot=ci,code=proc.returncode,missing=len(todo))
   if not todo:break
   if proc.returncode==0 and len(todo)>10:raise RuntimeError('Unexpected output directory or naming scheme')
  if todo:raise RuntimeError('Inspect '+str(native)+' for errors at '+str(todo[:4]))
 note('verified run',first=first,last=last)
if __name__=='__main__':run()
