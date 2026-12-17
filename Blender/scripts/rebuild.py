r"""Rebuild the survey edition from the local GIS and asset caches. No network and no film rendering.
Run from the project root with tools\py\python.exe scripts\rebuild.py --tag Study01 --list
Drop --list to build. A new tag isolates the .blend outputs. Derived tables in docs/walk and build are shared.
"""
from pathlib import Path
import sys,os,argparse,re,json,subprocess,hashlib,time,datetime,shutil
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
PY=Path(sys.executable)
BL=ROOT/'tools/Blender/blender.exe'
SCRIPTS=ROOT/'scripts'
def stamp():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def rows(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def digest(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for b in iter(lambda:f.read(1<<22),b''):h.update(b)
 return h.hexdigest()
def graph(args):
 t=args.tag
 master=('Thames_Survey.blend' if t=='S13' else 'Thames_'+t+'.blend')
 out=f'versions/{t}.blend'
 files={s:f'build/{t}{s}.blend' for s in ['raw','Seats','Film','Routes','Viewport','Release']}
 def blender(step,program,src='',extra=None,save=None):
  cmd=[BL,'-b','--factory-startup','-t',str(args.threads)]
  if src:cmd.append(files.get(src,src))
  cmd+=['--python-exit-code','43','-P',f'scripts/{program}.py','--']+(extra or [])
  if save:cmd+=list(save)
  return (step,cmd,save[-1].split(',') if save else [])
 return [
  blender('build','main',extra=['--stage','13'],save=('--out',files['raw'])),
  blender('seat','seating','raw',save=('--fit',files['Seats'])),
  blender('film','dolly','Seats',save=('--output',files['Film'])),
  blender('walk','clearance','Film',['--cache','--circuit']),
  blender('rehearse','rehearsal','Film'),
  ('spacing',[PY,'-X','utf8','scripts/fitfilm.py','--survey'],[]),
  blender('sweep','filmlens','Film'),
  blender('cameras','camerabook',extra=['--source',files['Film']]),
  blender('lenses','lenses','Film'),
  blender('embed','embed','Film',save=('--navout',files['Routes'])),
  blender('preview','preview','Routes',save=('--out',files['Viewport'])),
  blender('blocks','batches','Viewport',save=('--out',files['Release'])),
  blender('pack','pack','Release',save=('--dest',out+','+master)),
  blender('audit','inventory',out,['--tag',t]),
  blender('panel','panelcheck',out),
  blender('motion','conflicts',out),
  blender('nav','navcheck',out),
  blender('stride','stride',out),
  blender('pods','podclear',out),
  blender('wheel','wheelqa',out),
  blender('rollers','rollerclear',out),
  blender('field','flightmatch',extra=['--id','B' if t=='S13' else t,'--sources',out]),
  ('map',[PY,'-X','utf8','scripts/mapdata.py'],[]),
  blender('horizon','horizon',out),
  ('rays',[PY,'-X','utf8','scripts/horizondata.py'],[]),
  *([('comparison',[PY,'-X','utf8','scripts/surveydata.py'],[])] if t=='S13' else [])]
def validate(step):
 if step=='rollers':assert not any(c['contacts'] for c in rows('logs/roller_clear.json').values()),'Inspect moving and fixed joints'
 if step=='pods':assert not rows('logs/pod_sweep13.json')['contacts'],'Inspect station and capsule shell'
 if step=='walk':
  r=rows('docs/walk/report.json')
  assert len(r)==14 and all(not x['remarks'] for x in r.values()),'Inspect individual samples in docs/walk/clearance.csv before baking'
 if step=='spacing':assert not rows('logs/filmrisk13.json')['risks'],'Check moving extras'
 if step=='sweep':
  lens=rows('logs/lens_sweep13.json')
  assert all(not v['within_12cm'] and not v['obscured'] for v in lens.values()),'Inspect lens sweep before publishing'
 if step=='stride':assert not rows('docs/walk/stride.json')['failures']
 if step=='cameras':
  r=rows('docs/poses.json');assert len(r)==346 and abs(r[0]['aod']-13.52)<.002
 if step=='lenses':
  import csv
  with open('docs/camera_near.csv',encoding='utf-8-sig') as f:assert len(list(csv.DictReader(f)))==346
 if step=='nav':assert not any(rows('logs/manualtest.json').values()),'Inspect logs/manualtest.json'
 if step=='motion':assert not rows('docs/walk/motion.json')['overlap_pairs'],'Inspect docs/walk/pairwise.csv'
def backup(target):
 for src in ('docs/walk','docs/poses.json','docs/运镜.csv','docs/机位表.csv','docs/camera_near.csv','docs/dependencies.json','docs/atlas/plan.js','docs/atlas/returns.js','docs/atlas/rays.js','build/horizon.npz','build/walk_cache.npz','build/tracks.json'):
  p=Path(src);q=target/p
  if not p.exists():continue
  q.parent.mkdir(parents=True,exist_ok=True)
  if p.is_dir():shutil.copytree(p,q)
  else:shutil.copy2(p,q)
def main():
 cfg=argparse.ArgumentParser(description=__doc__)
 cfg.add_argument('--tag',default='Local01',help='A unique name. S13 is the original survey release.')
 cfg.add_argument('--threads',type=int,default=8)
 cfg.add_argument('--start',default='build',help='Begin with a named step. All previous steps must be ready.')
 cfg.add_argument('--through',default=None,help='Stop after the named step.')
 cfg.add_argument('--list',action='store_true',help='Print commands only')
 args=cfg.parse_args()
 if not re.fullmatch(r'[a-zA-Z][a-zA-Z0-9_]{0,32}',args.tag) or args.tag.lower() in {'s%02d'%i for i in range(13)}:cfg.error('Use a fresh tag such as Study01')
 if not 1<=args.threads<=128:cfg.error('Choose 1 through 128 threads')
 steps=graph(args)
 labels=[x[0] for x in steps]
 if not args.through:args.through=labels[-1]
 if args.start not in labels or args.through not in labels:cfg.error(', '.join(labels))
 first,last=labels.index(args.start),labels.index(args.through)
 if first>last:cfg.error('Start must precede the final step')
 wanted=steps[first:last+1]
 if args.list:
  for label,cmd,_ in wanted:print(label,' ',subprocess.list2cmdline(list(map(str,cmd))))
  return
 assert BL.is_file() and Path('build/city.bin').is_file() and Path('build/fit_cameras.json').is_file()
 for k in ('build','versions','docs/walk','docs/atlas','logs'):Path(k).mkdir(exist_ok=True,parents=True)
 for label,cmd,save in wanted:
  for path in save:
   p=Path(path).resolve();p.relative_to(ROOT)
   if p.exists():raise FileExistsError(f'{p} exists. Use another tag or resume at the next unfinished step.')
 logdir=ROOT/'logs'/('build_'+args.tag)
 logdir.mkdir(exist_ok=True);history=logdir/'steps.jsonl'
 if first==0:
  b=ROOT/'build'/('before_'+args.tag)
  if not b.exists():backup(b)
 for label,cmd,save in wanted:
  cmd=list(map(str,cmd))
  when=stamp();start=time.monotonic()
  log=logdir/(label+'.txt')
  if log.exists():shutil.copy2(log,logdir/(label+'-'+str(time.time_ns())+'.txt'))
  print('BEGIN',label,when,str(log.relative_to(ROOT)),flush=True)
  rc=-1;detail=''
  try:
   with log.open('wb') as f:rc=subprocess.call(cmd,cwd=str(ROOT),stdout=f,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
   if rc:raise RuntimeError(f'{label} exited with code {rc}')
   validate(label)
   for file in save:assert Path(file).stat().st_size>64000
   print('DONE',label,round(time.monotonic()-start,2),'seconds',flush=True)
  except Exception as e:
   detail=str(e) or repr(e)
   if log.exists():print(log.read_text(encoding='utf8',errors='replace')[-1600:],flush=True)
   raise
  finally:
   entry=dict(step=label,at=when,end=stamp(),seconds=round(time.monotonic()-start,3),cmd=cmd,rc=rc,error=detail,
              files=[dict(path=p,bytes=Path(p).stat().st_size,sha256=digest(p)) for p in save if Path(p).is_file()])
   with history.open('a',encoding='utf8') as f:f.write(json.dumps(entry,ensure_ascii=False)+'\n')
 print('COMPLETED',args.tag,args.start,args.through,flush=True)
if __name__=='__main__':main()
