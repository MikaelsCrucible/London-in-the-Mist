"""Frame-level integrity log with within-shot temporal and exposure checks.
Run at any shot boundary. No grade, frame synthesis or temporal filtering takes place.
"""
from pathlib import Path
import sys,os,csv,json,time,statistics,math,argparse,hashlib
from PIL import Image,ImageDraw,ImageFont,ImageStat
import numpy as np
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
def luma(im):
 thumb=np.asarray(im.resize((320,180),Image.Resampling.BILINEAR),dtype=np.float32)
 return thumb[:,:,0]*.2126+thumb[:,:,1]*.7152+thumb[:,:,2]*.0722
def stats(l):
 return dict(mean=round(np.mean(l).item(),4),sigma=round(np.std(l).item(),4),
    light=round(np.mean(l>250)*100.,5),dark=round(np.mean(l<2)*100.,5),
    contrast=round(np.std(np.diff(l,axis=1)).item(),4))
def audit(book,i,contact=True):
 label=book['label'];dest=Path(book['subdir'])
 a,b,sky,title=book['shots'][i-1]
 def png(f):return dest/(label+('_p' if label=='street' else '_')+'%04d.png'%f)
 dims=(book['width'],book['height']);t=time.perf_counter()
 picks=list(map(int,np.round(np.linspace(a,b,12))))
 w=472;h=round(w*dims[1]/dims[0])
 if contact:
  sheet=Image.new('RGB',(3*w+8,4*(h+26)+40),(10,24,27))
  draw=ImageDraw.Draw(sheet)
  draw.text((9,9),('%02d   /   '%i+title+'         '+str(dims[0])+' x '+str(dims[1])+'     /     W'+str(sky)+'    /    '+str(a)+'-'+str(b)).replace('’',"'"),fill='#d5dedb',font=ImageFont.load_default(16))
 rows=[];seen=set();prev=None;pp=None;flags=[]
 for f in range(a,b+1):
  path=png(f)
  try:
   assert path.is_file(),path
   with Image.open(path) as rgb:
    assert rgb.size==dims and rgb.mode=='RGB'
    rgb.load()
    l=luma(rgb)
    if contact and f in picks:
     j=picks.index(f);x=j%3*w+4;y=38+(j//3)*(h+26)
     sheet.paste(rgb.resize((w-3,h),Image.Resampling.LANCZOS),(x,y))
     draw.text((x+3,y+h+4),str(f)+'    .    %05.2f s'%((f-1)/24),fill='#dae3df',font=ImageFont.load_default(13))
   sha=hashlib.sha256(path.read_bytes()).hexdigest()
   assert sha not in seen,('repeated PNG',path)
   seen.add(sha)
   row=dict(frame=f,shot=i,sky=sky,file=path.name,sha256=sha,**stats(l),difference=None,mean_jump=None,temporal_residual=None,high_change=None)
   if row['sigma']<1 or row['mean']<2 or row['mean']>252 or row['dark']>45 or row['light']>40:flags.append((f,'exposure'))
   if prev is not None:
    delta=np.abs(l-prev)
    row['difference']=round(np.mean(delta).item(),4);row['mean_jump']=round(abs(np.mean(l-prev).item()),4)
    row['high_change']=round(100.*np.mean(delta>28),4)
    if pp is not None:rows[-1]['temporal_residual']=round(np.mean(np.abs(prev-.5*(l+pp))).item(),4)
    if row['difference']<.002:flags.append((f,'possible hold'))
   rows.append(row)
   pp=prev;prev=l
  except Exception as e:
   print('ERROR frame',path,repr(e),flush=True);raise
 diagnostics={}
 for field,threshold in [('difference',4.31),('mean_jump',1.5),('temporal_residual',3.73)]:
  series=[(r[field],r['frame']) for r in rows if r[field] is not None]
  vals=[s for s,f in series];median=statistics.median(vals)
  peak,peak_frame=max(series);p95=round(np.percentile(vals,95).item(),4)
  diagnostics[field]=dict(median=round(median,4),max=peak,frame=peak_frame,p95=p95)
  for val,f in series:
   ref=[r[field] for r in rows[max(0,f-a-9):f-a+10] if r[field] is not None and r['frame']!=f]
   if val>max(threshold,statistics.median(ref)*4.25):flags.append((f,field))
 if contact:sheet.save('tests/film/%s_%02d.jpg'%(label,i),quality=94,subsampling=0)
 p=Path('logs/qa/%s_%02d'%(label,i))
 summary=dict(chapter=i,title=title,source=book['source'],weather=sky,first=a,last=b,count=len(rows),verified=len(seen),resolution=dims,luma_min=min(r['mean'] for r in rows),luma_max=max(r['mean'] for r in rows),metrics=diagnostics,scrutinize=flags,elapsed=round(time.perf_counter()-t,2))
 p.with_suffix('.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf8')
 with p.with_suffix('.csv').open('w',encoding='utf-8-sig',newline='') as h:
  wri=csv.DictWriter(h,fieldnames=list(rows[0]));wri.writeheader();wri.writerows(rows)
 print('QA',label,i,len(rows),'luma',summary['luma_min'],summary['luma_max'],'peak',diagnostics['difference'],'flags',flags[:10],'seconds',summary['elapsed'],flush=True)
 return summary
def merge(book):
 label=book['label'];frames=[];info=[]
 for i,(a,b,sky,name) in enumerate(book['shots'],1):
  p=Path('logs/qa/%s_%02d'%(label,i))
  data=json.loads(p.with_suffix('.json').read_text(encoding='utf8'))
  assert data['verified']==b-a+1 and data['first']==a and data['last']==b
  info.append(data)
  with p.with_suffix('.csv').open(encoding='utf-8-sig') as h:frames.extend(csv.DictReader(h))
 assert len({r['sha256'] for r in frames})==len(frames)==book['shots'][-1][1]
 assert [int(r['frame']) for r in frames]==list(range(1,len(frames)+1))
 with Path('film/%s_checksums.csv'%label).open('w',encoding='utf-8-sig',newline='') as h:
  wr=csv.DictWriter(h,fieldnames=list(frames[0]));wr.writeheader();wr.writerows(frames)
 Path('logs/'+label+'-qa.json').write_text(json.dumps(info,indent=1,ensure_ascii=False),encoding='utf8')
 print('COMPLETE',label,len(info),len(frames),flush=True)
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('--street',action='store_true')
 parser.add_argument('--shot',type=str)
 parser.add_argument('--merge',action='store_true')
 parser.add_argument('--merge-only',action='store_true')
 args=parser.parse_args()
 (ROOT/'tests/film').mkdir(exist_ok=True);(ROOT/'logs/qa').mkdir(exist_ok=True)
 name='street' if args.street else 'river'
 book=json.loads(Path('logs/'+name+'-manifest.json').read_text(encoding='utf8'))
 if not args.merge_only:
  for i in (list(map(int,args.shot.split(','))) if args.shot else range(1,len(book['shots'])+1)):audit(book,i)
 if not args.shot or args.merge or args.merge_only:merge(book)
if __name__=='__main__':main()
