"""Write 24-bit mixdowns and synchronous stems. The primary cue has two monitor mixes.
The default includes the score. The second is sound design alone. The street study has no music.
"""
from pathlib import Path
import sys,json,os,hashlib
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from soundlib import *
def master(parts,name,target,ceiling=-1.86,emit=True):
 pre=sum(parts.values())
 if abs(pre).max()>=.89:pre*=np.float32(.89/abs(pre).max())
 scratch=WORK/'pre.wav';save(scratch,pre)
 pre_loud=loudness(scratch);gain=target-pre_loud['LUFS']
 src=sum(parts.values());gain+=float(level(rms(pre)/rms(src)))
 report={}
 for z in range(3):
  x=src*np.float32(db(gain))
  y,change=limit(x,ceiling,look=.008,smooth=.101)
  save(scratch,y);info=loudness(scratch)
  if abs(info['LUFS']-target)>.16 and z<2:gain+=target-info['LUFS'];continue
  break
 if info['dBTP']>-1.36:
  y*=np.float32(db(-1.36-info['dBTP']))
 # Same master gain on all stems to allow reassembly at unity.
 if emit:
  unit=np.abs(src).max(axis=1)>1e-9
  signed=src[np.arange(len(src)),np.argmax(np.abs(src),axis=1)]
  out=y[np.arange(len(y)),np.argmax(np.abs(src),axis=1)]
  factor=np.full(len(src),db(gain),dtype='f');factor[unit]=out[unit]/signed[unit]
  total=np.zeros_like(y)
  for id,a in parts.items():
   stem=a*factor[:,None];save(MEDIA/(id+'.wav'),stem);total+=stem
  assert abs(total-y).max()<.00015
  report['stem_reassembly_error']=float(abs(total-y).max())
  report['stems']=list(parts)
 dest=MEDIA/(name+'.wav');save(dest,y)
 metrics=loudness(dest)
 report.update(file=dest.name,seconds=len(y)/RATE,rate=RATE,channel_count=2,depth=24,gain_dB=round(gain,2),lowest_limiter_gain_dB=change,correlation=round(float(np.corrcoef(y[:,0],y[:,1])[0,1]),4),levels=metrics,rms_1s=report_level(y),sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
 print('MASTER',report['file'],metrics,'gain',report['gain_dB'],'minGain',change,'correlation',report['correlation'],flush=True)
 return report
def report_level(x):return [round(float(level(rms(x[i:i+RATE]))),1) for i in range(0,len(x),RATE)]
def go():
 report=[]
 keys=chan('keys');strings=chan('strings')
 air=chan('air');traffic=chan('travel');step=chan('steps')
 for q in [air,traffic,step]:
  print('Max',round(float(np.max(np.abs(q))),3),'at',round(np.argmax(np.abs(q))/(2*RATE),3),'s',flush=True)
 air,ar=limit(air,-14.38,.004,.055);traffic,tr=limit(traffic,-14.46,.007,.13);step,st=limit(step,-17.94,.006,.061)
 fx={'03_River_City':air*.947,'04_Machines':traffic*1.16,'05_Footsteps':step*1.253}
 music={'01_Keys_Harp':keys,'02_Strings':strings}
 report.append(master({**music,**fx},'After_Rain',-17.8))
 report.append(master(fx,'Field',-21.33,emit=False))
 report.append(master(music,'Waterline',-19.26,emit=False))
 ps=chan('corner_steps')
 ps,st=limit(ps,-17.23,.006,.064)
 t0,tr=limit(chan('corner_travel'),-16.,.007,.115)
 corner={'06_Corner_Air':chan('corner_air'),'07_Corner_Cars':t0,'08_Corner_Steps':ps*.786}
 report.append(master(corner,'Derby_Gate',-20.1))
 (MEDIA/'mixes.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf8')
if __name__=='__main__':go()
