"""Public CC0 archive. Offline mix reads the locally checksummed recording files.
Request source audio only via explicit AudioObject MediaObject content URLs.
"""
from pathlib import Path
import requests,json,re,hashlib,sys,time,subprocess,os
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1];DEST=ROOT/'source/sound';DEST.mkdir(exist_ok=True,parents=True)
library=[
 ('city','london-street-s0641','London Street','伦敦 Palace Theatre 外的街声'),
 ('gull','gulls-on-the-harbor-s2573','Gulls on the Harbor','渔港鸥群'),
 ('river','pontoon-marina-s1444','Pontoon, marina','法国多维尔浮码头与细浪'),
 ('rail','train-passes-s0900','Passage of a train #1','慢行的列车'),
 ('spray','truck-passage-on-a-wet-floor-s0574','Truck: Passage on a wet floor','湿路面轮胎声'),
 ('steps','footsteps-shoe-on-concrete-s0514','Footsteps, Shoe on Concrete','混凝土上运动鞋跑步的分步采样'),
 ('drops','rain-on-puddle-s1290','Rain on Puddle','雨落水洼'),
 ('bus','london-bus-s0644','London bus','伦敦双层巴士内部'),
 ('cafe','atmosphere-bar-2-s0480','Atmosphere Bar #2','咖啡馆的室内人声')]
def download(pick=None):
 s=requests.Session()
 s.headers.update({'User-Agent':'ThamesStudios/1.0 (London modelling project, open media research)'})
 missing=[]
 for name,slug,title,desc in library:
  if pick and name not in pick:continue
  url='https://bigsoundbank.com/'+slug+'.html'
  mark=DEST/(name+'.json')
  if mark.exists():
   meta=json.loads(mark.read_text(encoding='utf8'));p=DEST/meta['file']
   if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==meta['sha256']:continue
  print('GET',url,flush=True)
  try:
   res=s.get(url,timeout=24);res.raise_for_status()
   html=res.content.decode('utf8','replace')
   assert 'CC0 (public domain)' in html or 'CC0 (domaine public)' in html
   line=next(t for t in html.splitlines() if '"@type":"AudioObject"' in t)
   v=json.JSONDecoder().raw_decode(line[line.index('{'):])[0]
   choices=[t['contentUrl'] for t in v['encoding'] if t.get('encodingFormat') in ('audio/wav','audio/x-wav','audio/ogg','audio/mpeg')]
   choices.sort(key=lambda u:0 if u.endswith('.wav') else 1 if u.endswith('.ogg') else 2)
   for src in choices:
    print('MEDIA',src,flush=True)
    if urlsplit(src).hostname!='bigsoundbank.com':continue
    ext=Path(urlsplit(src).path).suffix
    path=DEST/(name+ext)
    try:
     r=s.get(src,headers={'Referer':url},timeout=(10,50))
     r.raise_for_status()
     raw=r.content
     if len(raw)<16000 or raw[:4] not in [b'RIFF',b'RF64',b'OggS'] and not(raw[:3]==b'ID3' or raw[0]==255):raise ValueError('Unrecognized audio')
     path.write_bytes(raw)
     meta=dict(name=name,title=title,about=desc,site=url,author='DavidGreck' if name=='cafe' else 'Joseph SARDIN',license='CC0 1.0',license_url='https://creativecommons.org/publicdomain/zero/1.0/',file=path.name,source=src,duration=v.get('duration'),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
     mark.write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf8')
     print('SAVED',path.name,len(raw),flush=True)
     break
    except (requests.RequestException,ValueError) as exc:print('Unavailable',str(exc)[:160],flush=True)
   if not mark.exists():missing.append(name)
  except Exception as exc:print('URL',name,repr(exc),flush=True);missing.append(name)
 print('Not available',missing,flush=True)
 return not missing
if __name__=='__main__':sys.exit(0 if download(sys.argv[1:]) else 1)
