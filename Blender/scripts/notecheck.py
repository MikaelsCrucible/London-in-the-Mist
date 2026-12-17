"""Summarize tuning from sustained spectral partials (A4 = 440 Hz). No WAV files are modified."""
from pathlib import Path
import sys,math,json,warnings
from scipy.io import wavfile
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
def midi(q):
 names={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
 return 12*(int(q[-1])+1)+names[q[0]]+('#' in q)
def pitch(f):return 69+12*np.log2(np.maximum(1,f)/440)
def scan():
 notes=ROOT/'source/notes';data=json.loads((notes/'manifest.json').read_text(encoding='utf8'));all=[]
 for r in data['files']:
  if not r['file'].lower().endswith('.wav'):continue
  with warnings.catch_warnings():
   warnings.simplefilter('ignore');fs,s=wavfile.read(notes/r['file'])
  full=s.astype('f')/float(np.iinfo(s.dtype).max)
  d=full.mean(axis=1) if s.ndim>1 else full
  t=len(d)/fs
  isattack=r['voice'] in ['piano','piano2','harp','chime']
  a=.06 if isattack else .35
  z=d[int(fs*a):int(fs*min(t*.85,2.32 if isattack else 3.57))]
  m=midi(r['label'])
  n=262144
  mag=np.abs(np.fft.rfft(z*np.hanning(len(z)),n));mag[:60]=0
  freq=np.fft.rfftfreq(n,1/fs);top=freq[np.argmax(mag)]
  trials=[]
  # The section files put middle C at C3. Harp and upright use C4.
  # The high partials of the low strings can exceed their fundamentals.
  for rep in ([0] if r['voice'] in ('piano','piano2','harp') else [12]):
   mid=m+rep
   if mid<23 and mid<m:continue
   h=np.linspace(mid-.562,mid+.562,561)
   f=440.*2**((h-69)/12)
   score=np.zeros_like(h)
   for j in range(1,10):
    seen=np.interp(f*j,freq,mag)
    score+=seen/math.sqrt(j)
   best=np.argmax(score)
   trials.append((score[best],mid,round(float((h[best]-mid)*100),2)))
  _,k,c=max(trials)
  energy=np.sqrt(np.mean(d[:len(d)//(fs//20)*(fs//20)].reshape(-1,fs//20)**2,axis=1))
  nonzero=np.where(energy>energy.max()*.073)[0]
  all.append(dict(file=r['file'],voice=r['voice'],note=r['label'],estimate=k,cents=c,strong=round(float(pitch(top)),1),labelled=m,seconds=round(t,3),start=int(nonzero[0])*.05,end=round(int(nonzero[-1])*.05+.05,2),rate=fs))
 (ROOT/'logs/tuning.json').write_text(json.dumps(all,indent=1),encoding='utf8')
 for g in dict.fromkeys(r['voice'] for r in all):
  group=[r for r in all if r['voice']==g]
  print(g,' '.join('{note}={estimate}{cents:+.0f}({strong:.0f})@{end:.1f}'.format(**r) for r in group))
if __name__=='__main__':scan()
