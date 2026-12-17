"""Picture lock, original mix, location subtitles and chapter markers.
Run from the project root with tools/py/python -X utf8 scripts/finish.py
Specify --street for the single shot, or --opening to make an audio and colour proof.
The still images are not resized. There is no retiming or generation of intermediate frames.
"""
from pathlib import Path
import os,json,csv,re,sys,subprocess as sp,hashlib,statistics,math,argparse,wave
from imageio_ffmpeg import get_ffmpeg_exe
from soundlib import loudness
root=Path(__file__).resolve().parents[1];os.chdir(root)
ff=get_ffmpeg_exe()
def run(cmd,tag,quiet=True):
 result=sp.run([ff,'-hide_banner','-nostdin','-y','-nostats','-loglevel','info','-xerror',*map(str,cmd)],stdout=sp.PIPE,stderr=sp.PIPE)
 s=result.stderr.decode('utf8','replace')
 Path('logs/'+tag+'.fflog').write_text(s,encoding='utf8')
 if result.returncode!=0 or not quiet:print(s[-2300:],flush=True)
 result.check_returncode()
 return s
def clock(t,sep):
 ms=round(t*1000);s,ms=divmod(ms,1000);m,s=divmod(s,60);h,m=divmod(m,60)
 return '%02d:%02d:%02d%s%03d'%(h,m,s,sep,ms)
def sha(p):
 with open(p,'rb') as f:
  h=hashlib.sha256()
  for b in iter(lambda:f.read(4*1024*1024),b''):h.update(b)
 return h.hexdigest()
NAMES=[
 ('金禧步行桥   |   17A.2  朝上游','Golden Jubilee Footbridge   |   View 17A.2'),
 ('伦敦眼   |   观景舱','London Eye   |   The near rim'),
 ('西敏桥   |   望向郡政厅','Westminster Bridge   |   Towards County Hall'),
 ('女王步道   |   回望西敏','The Queen’s Walk   |   Looking west'),
 ('泰晤士河   |   西敏桥中央拱','The Thames   |   Below Westminster Bridge'),
 ('威斯敏斯特宫   |   沿河立面','Palace of Westminster   |   The river front'),
 ('伊丽莎白塔   |   大本钟','Elizabeth Tower   |   The clock face'),
 ('白厅大街   |   朝向议会广场','Whitehall   |   Towards Parliament Square'),
 ('亨格福德铁路桥   |   查令十字站外','Hungerford Bridge   |   Charing Cross'),
 ('泰晤士河   |   夜航之前','The Thames   |   The evening boat'),
 ('西敏桥   |   148 路双层巴士','Westminster Bridge   |   The 148'),
 ('南岸   |   夜雨','South Bank   |   After dark'),
 ('雨歇之后   |   片尾','After Rain   |   Credits')]
def put(file,content):
 Path(file).parent.mkdir(parents=True,exist_ok=True)
 Path(file).write_text(content,encoding='utf8')
def cards(cuts,output):
 stem=output.with_suffix('')
 chapters=[';FFMETADATA1','title=THAMES / After Rain','artist=Thames · Westminster and the South Bank','genre=Environment study','comment=Blender 4.5 / Cycles · © OpenStreetMap contributors ODbL 1.0 · © Environment Agency 2022 OGL v3.0']
 for i,(a,b,w,title) in enumerate(cuts):
  chapters+=['[CHAPTER]','TIMEBASE=1/24','START='+str(a-1),'END='+str(b),'title=%02d  ·  %s'%(i+1,NAMES[i if w else -1][1].replace('   |   ','  –  '))]
 meta=stem.with_suffix('.ffmeta');put(meta,'\n'.join(chapters)+'\n')
 for j,lang in enumerate(['zh','en']):
  for sep,ext in [(',','srt'),('.','vtt')]:
   lines=['WEBVTT',''] if ext=='vtt' else []
   for i,(a,b,w,title) in enumerate(cuts):
    if not w:continue
    lines+=[str(i+1),clock((a-1)/24+.235,sep)+' --> '+clock(min((b-1)/24-.236,(a-1)/24+3.248),sep),NAMES[i][j],'']
   put(stem.with_suffix('.'+lang+'.'+ext),'\n'.join(lines)+'\n')
 return meta,[stem.with_suffix('.zh.srt'),stem.with_suffix('.en.srt')]
def pcm(path,duration):
 with wave.open(str(path),'rb') as src:
  assert src.getsampwidth()==3 and src.getnchannels()==2 and src.getframerate()==48000
  if src.getnframes()<round(duration*48000):raise ValueError(('Short audio',path))
def inputpic(pattern,length):
 return ['-t','%.7f'%(length/24),'-threads','2','-f','image2','-start_number','1','-framerate','24','-i',str(pattern)]
def grade(end,fade=''):
 return (f'trim=end_frame={end},setpts=PTS-STARTPTS,format=rgb24,'+
 'scale=iw:ih:in_range=full:out_range=tv:out_color_matrix=bt709:flags=bicubic+accurate_rnd+full_chroma_int,'+
 'format=yuv420p'+fade)
param='setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709'
def common(args):
 if args.street:
  label='street';key='Derby_Gate'
 elif args.opening:label='river';key='Opening'
 elif args.proof:label='river';key='TitleProof'
 elif args.cuts:label='river';key='Reel%02d'%args.cuts
 else:label='river';key='After_Rain'
 short=args.opening or args.proof or args.cuts
 out=Path('tests/film' if short else 'film')/(key+'.mp4')
 manifest=json.loads(Path('logs/'+label+'-manifest.json').read_text(encoding='utf8'))
 cuts=manifest['shots'][:args.cuts or (1 if short else 99)]
 n=cuts[-1][1];credits=bool(args.proof or (not short and not args.street))
 spec=Path(manifest['subdir'])/(label+('_p' if args.street else '_')+'%04d.png')
 inargs=inputpic(spec,n);lens=n
 if credits:
  cuts=cuts+[[n+1,n+144,0,'Credits']];lens+=144
  inargs+=inputpic('film/titles/credits_%04d.png',144)
  graph='[0:v]'+grade(n,f',fade=t=out:s={n-17}:n=16')+'[plates];[1:v]'+grade(144,',fade=t=in:s=0:n=10,fade=t=out:s=127:n=16')+'[tag];[plates][tag]concat=n=2:v=1:a=0,settb=1/24,setpts=N,'+param+'[final]'
 else:graph='[0:v]'+grade(n)+',settb=1/24,setpts=N,'+param+'[final]'
 return key,out,manifest,cuts,inargs,graph,lens,n,credits,spec
def selectable_captions(path):
 # MP4 muxers may enable one track of every type even when -disposition is 0.
 # In this locally generated faststart file, clear only the two subtitle track enable bits.
 import struct
 with path.open('r+b') as f:
  def read(i,n):f.seek(i);return f.read(n)
  def allof(i,end,name):
   while i<end:
    size,kind=struct.unpack('>I4s',read(i,8))
    if size==1:size=struct.unpack('>Q',read(i+8,8))[0]
    assert size>=8 and i+size<=end
    if kind==name:yield i+8,i+size
    i+=size
  def one(bounds,name):return next(allof(*bounds,name))
  moov=one((0,path.stat().st_size),b'moov');offsets=[]
  for trak in allof(*moov,b'trak'):
   atom=one(one(trak,b'mdia'),b'hdlr')[0]
   if read(atom+8,4)!=b'sbtl':continue
   offset=one(trak,b'tkhd')[0]+3
   value=read(offset,1)[0]
   assert value in (2,3)
   offsets.append(offset)
  assert len(offsets)==2
  for offset in offsets:f.seek(offset);f.write(b'\x02')
def encode(args):
 key,out,book,cuts,inp,graph,lens,n,credits,seq=common(args);secs=lens/24
 audio=['Derby_Gate'] if args.street else ['After_Rain','Field']
 count=2 if credits else 1
 mapping=['-map','[final]'];marks=[]
 if not args.street:
  meta,srts=cards(cuts,out)
  inp+=['-f','ffmetadata','-i',meta]
  marks=['-map_metadata',count,'-map_chapters',count]
  count+=1
 else:marks=['-metadata','title=Derby Gate  /  Parliament Street','-metadata','comment=© OpenStreetMap contributors · ODbL 1.0 · openstreetmap.org/copyright / © Environment Agency 2022 · Open Government Licence v3.0']
 for i,track in enumerate(audio):
  file=Path('film/audio')/(track+'.wav');pcm(file,secs)
  inp+=['-i',file]
  mapping+=['-map',f'{count}:a:0'];count+=1
  marks+=[f'-metadata:s:a:{i}','handler_name='+('Field sound only' if track!='After_Rain' else 'Original mix / Waterline'),f'-metadata:s:a:{i}','language=und',f'-disposition:a:{i}','0' if i else 'default']
 if not args.street:
  for i,path in enumerate(srts):
   inp+=['-f','srt','-i',path]
   mapping+=['-map',f'{count}:s:0'];count+=1
   marks+=[f'-metadata:s:s:{i}','handler_name='+['地点 · 简体中文','Locations · English'][i],f'-metadata:s:s:{i}','language='+['zho','eng'][i],f'-disposition:s:{i}','0']
 fades=args.opening or args.proof or args.cuts
 enc=['-c:v','libx264','-profile:v','high','-threads:v',args.threads,'-preset',args.preset,'-crf',args.crf,'-pix_fmt','yuv420p','-r:v',24,'-fps_mode:v','cfr','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-x264-params','bframes=3:keyint=48:min-keyint=1:scenecut=40:open-gop=0:aq-mode=3:aq-strength=0.82','-c:a','aac','-ar:a','48000','-b:a','288k','-ac:a','2','-c:s','mov_text','-movflags','+faststart','-video_track_timescale','24000','-t','%.7f'%secs]
 if fades:enc+=['-af',f'afade=t=out:st={secs-.51:.5f}:d=.48'.replace('d=.48','d=0.48')]
 partial=out.with_name('_'+out.name)
 cmd=['-filter_complex_threads',2,*inp,'-filter_complex',graph,*mapping,*enc,*marks,partial]
 print('ENCODING',key,lens,graph,flush=True)
 put('logs/'+key+'-params.json',json.dumps(list(map(str,cmd)),indent=1,ensure_ascii=False))
 run(cmd,key+'-encode')
 if not args.street:selectable_captions(partial)
 check(args,partial)
 os.replace(partial,out)
 print('DELIVERED',out,out.stat().st_size,flush=True)
def verify_sources(label,n,seq,credits):
 proof=[]
 if Path('film/'+label+'_checksums.csv').exists():
  with Path('film/'+label+'_checksums.csv').open(encoding='utf-8-sig') as h:proof=list(csv.DictReader(h))
 else:
  for f in sorted(Path('logs/qa').glob(label+'_??.csv')):
   with f.open(encoding='utf-8-sig') as h:proof.extend(csv.DictReader(h))
 assert len(proof)>=n
 for i in range(n):
  p=Path(str(seq)%(i+1));r=proof[i]
  assert r['file']==p.name and int(r['frame'])==i+1 and sha(p)==r['sha256'],str(p)
 if credits:
  info=json.loads(Path('logs/titles.json').read_text(encoding='utf8'))
  assert len(info['frames'])==144
  for f,code in info['frames']:assert sha('film/titles/credits_%04d.png'%f)==code
 print('CHECKED',n,'city frames',144 if credits else 0,'title frames',flush=True)
def check(args,path=None):
 key,out,book,cuts,inp,graph,lens,n,credits,seq=common(args)
 media=path or out
 verify_sources(book['label'],n,seq,credits)
 # Decode the complete deliverable. Verify frame count, optional tracks and chapters.
 s=run(['-threads',4,'-i',media,'-map','0:v:0','-map','0:a','-f','null','-'],key+'-decode')
 streams=s.split('Stream mapping:')[0]
 assert re.search(r'Video: h264 .*yuv420p\(tv, bt709.*\), '+str(book['width'])+'x'+str(book['height'])+r'\b.*24 fps',streams),streams
 assert streams.count('Audio: aac')==(1 if args.street else 2)
 assert streams.count('Subtitle: mov_text')==(0 if args.street else 2)
 assert not re.search(r'Subtitle: [^\n]+\(default\)',streams)
 assert streams.count('Chapter #0:')==(0 if args.street else len(cuts)),streams
 assert int(re.findall(r'frame=\s*(\d+)',s)[-1])==lens,s[-460:]
 assert 'Duration: '+clock(lens/24,'.')[:-1] in streams,streams
 if not args.street:
  for i in range(2):
   path_srt=Path('logs')/(key+'_read'+str(i)+'.srt')
   run(['-i',media,'-map',f'0:s:{i}','-c:s','srt',path_srt],key+'-sub'+str(i))
   t=path_srt.read_text(encoding='utf8')
   for j,(_,_,w,_) in enumerate(cuts):
    if w:assert NAMES[j][i].split('   ')[0] in t,(j,i)
 # Each decoded H.264 frame is checked against the correctly ranged BT.709 source.
 stat='logs/'+key+'-ssim.txt'
 sg=graph+';[final][%d:v]ssim=stats_file=%s:shortest=1[measured]'%(2 if credits else 1,stat)
 run(['-filter_complex_threads',3,*inp,'-threads',3,'-i',media,'-filter_complex',sg,'-map','[measured]','-f','null','-'],key+'-compare')
 sim=[float(v) for v in re.findall('All:([0-9.]+)',Path(stat).read_text())]
 assert len(sim)==lens and min(sim)>.82,(len(sim),min(sim))
 sound=loudness(media)
 report=dict(title=key,path=out.as_posix(),bytes=media.stat().st_size,sha256=sha(media),seconds=lens/24,total=lens,scene=n,title_frames=lens-n,render=book['source'],resolution=[book['width'],book['height']],audio=1 if args.street else 2,subtitles=0 if args.street else 2,chapters=0 if args.street else len(cuts),fps=24,delivery='H.264 High / 4:2:0 TV BT.709 / stereo AAC-LC 48 kHz',main_mix=sound,ssim=dict(mean=round(statistics.mean(sim),6),minimum=min(sim),frame=sim.index(min(sim))+1),sha_verified=n)
 put('logs/'+key+'-delivery.json',json.dumps(report,indent=2,ensure_ascii=False))
 print('VERIFIED',report,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__)
 mode=ap.add_mutually_exclusive_group()
 for flag in ('street','opening','proof'):mode.add_argument('--'+flag,action='store_true')
 mode.add_argument('--cuts',type=int,choices=range(1,13))
 ap.add_argument('--threads',type=int,default=8);ap.add_argument('--preset',default='slow');ap.add_argument('--crf',type=float,default=14.5)
 ap.add_argument('--check',action='store_true')
 args=ap.parse_args()
 if args.check:check(args)
 else:encode(args)
