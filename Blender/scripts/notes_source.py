"""CC0 single notes for the chamber score. Fetch the selected sample bytes from a fixed revision."""
from pathlib import Path
import requests,hashlib,json,sys,concurrent.futures
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'source/notes';OUT.mkdir(exist_ok=True,parents=True)
repo='sgossner/VSCO-2-CE';sha='440300901dfe9275fd84e0b7763af1f8443ae62e'
def selections():
 return {
 'piano':('Keys/Upright Nr1/UR1_{}_pp_RR1.wav','C1 G1 C2 G2 C3 G3 C4 G4 C5 G5 C6'),
 'piano2':('Keys/Upright Nr1/UR1_{}_pp_RR2.wav','C2 G2 C3 G3 C4 G4'),
 'cello':('Strings/Cello Section/susvib/susvib_{}_v1_1.wav','C1 E1 G1 B1 D2 F2 A2 C3 E3 G3'),
 'viola':('Strings/Viola Section/susvib/ViolaEns_susvib_{}_v1_1.wav','C2 E2 G2 B2 D3 F3 A3 C4 E4 G4'),
 'violin':('Strings/Violin Section/susVib/VlnEns_susVib_{}_v1.wav','G2 B2 D3 F#3 A3 C4 E4 G4 B4'),
 'harp':('Strings/Harp/KSHarp_{}_mf.wav','A2 C3 E3 G3 B3 D4 F4 A4 C5 E5 G5'),
 'bass':('Strings/Solo Contrabass/SusNV/BKCtbss_SusNV_{}_v1_rr1.wav','F#0 G0 A#0 C1 D1 E1 F#1 G#1 A1'),
 'chime':('Percussion/Glock/glock_medium_{}.wav','G4 C5 G5 C6')}
def gather():
 cache=ROOT/'build/orchestra.json'
 if not cache.is_file() or json.loads(cache.read_text(encoding='utf8'))['sha']!=sha:
  p=requests.get('https://api.github.com/repos/'+repo+'/git/trees/'+sha,params={'recursive':'1'},timeout=25);p.raise_for_status();cache.write_bytes(p.content)
 tree={r['path']:r for r in json.loads(cache.read_text(encoding='utf8'))['tree'] if r['type']=='blob'}
 selected=[('LICENSE','LICENSE','licence',''),('README.md','README.md','description','')]
 for voice,(mask,notes) in selections().items():
  for n in notes.split():
   src=mask.format(n)
   if src not in tree:
    print('No recording',src,flush=True);continue
   selected.append((src,voice+'_'+n.replace('#','s')+'.wav',voice,n))
 def one(pair):
  src,dst,voice,n=pair;rec=tree[src];file=OUT/dst
  def check(b):return len(b)==rec['size'] and hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==rec['sha']
  url='https://raw.githubusercontent.com/'+repo+'/'+sha+'/'+quote(src)
  if file.is_file() and check(file.read_bytes()):b=file.read_bytes()
  else:
   for attempt in range(3):
    try:
     r=requests.get(url,headers={'User-Agent':'ThamesStudios/1.0 (CC0 sample acquisition)'},timeout=40)
     r.raise_for_status();b=r.content
     if not check(b):raise ValueError('Git blob mismatch')
     file.write_bytes(b)
     print('NOTE',voice,n,len(b),flush=True)
     break
    except Exception as ex:
     if attempt==2:print(src,repr(ex),flush=True);return None
  return dict(file=dst,voice=voice,label=n,upstream=src,url=url,bytes=rec['size'],sha256=hashlib.sha256(b).hexdigest(),git_blob=rec['sha'])
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:rows=[r for r in pool.map(one,selected) if r]
 (OUT/'manifest.json').write_text(json.dumps(dict(repository='https://github.com/'+repo,commit=sha,author='Versilian Studios · VSCO 2 Community Edition',license='CC0 1.0',source='https://versilian-studios.com/vsco-community/',files=rows),indent=1,ensure_ascii=False),encoding='utf8')
 print('Complete',len(rows),len(selected),sum(r['bytes'] for r in rows),flush=True)
 assert len(rows)==len(selected)
if __name__=='__main__':gather()
