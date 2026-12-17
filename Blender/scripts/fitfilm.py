"""Evaluate camera distance to extras, traffic and stage motion in metres."""
import json,math
import numpy as np
from pathlib import Path
from shots import sequence
ROOT=Path(__file__).resolve().parents[1]
def fitfilm():
 import sys
 suffix='13' if '--survey' in sys.argv else ''
 frames=json.loads((ROOT/'build/film_poses13.json').read_text(encoding='utf8')) if suffix else sequence()
 meta,props=json.loads((ROOT/f'build/extras{suffix}.json').read_text(encoding='utf8'))
 data=np.load(ROOT/f'build/extras{suffix}.npz');mob=data['a'];fixed=data['b']
 all0=meta+props;report=[];last={};minimum={};speeds={}
 for n,f,(p,yaw,tilt,lens,shift,roll) in frames:
  pos=np.array(p);vol=np.concatenate((mob[:,f-1],fixed))
  w=vol[:,6];l=vol[:,7]
  u=vol[:,4];v=vol[:,5]
  x=vol[:,0]-pos[0];y=vol[:,1]-pos[1]
  z=np.maximum(np.maximum(vol[:,2]-pos[2],pos[2]-vol[:,3]),0.)
  dx=np.maximum(0.,abs(x*u+y*v)-w);dy=np.maximum(0.,abs(x*v-y*u)-l)
  d=np.sqrt(dx*dx+dy*dy+z*z)
  d[vol[:,9]<.5]=1.e6
  i=int(np.argmin(d))
  if n not in minimum or d[i]<minimum[n][0]:minimum[n]=(round(float(d[i]),3),f,all0[i][1])
  if d[i]<.215:report.append([n,f,all0[i][1],round(float(d[i]),4)])
  direction=np.array([math.cos(yaw)*math.cos(tilt),math.sin(yaw)*math.cos(tilt),math.sin(tilt)])
  if n in last:
   p0,d0=last[n];speeds.setdefault(n,[]).append((24*np.linalg.norm(pos-p0),24*math.degrees(math.acos(float(np.clip(d0@direction,-1,1))))))
  last[n]=pos,direction
 totals={}
 for key,rows in speeds.items():
  vel=np.array(rows)
  totals[key]=dict(closest=minimum[key],metres=round(vel[:,0].sum()/24,3),max_mps=round(vel[:,0].max(),3),max_deg_per_s=round(vel[:,1].max(),3))
  print(key,*totals[key].values())
 print('WARN',len(report),report[:2])
 (ROOT/f'logs/filmrisk{suffix}.json').write_text(json.dumps({'shots':totals,'risks':report},ensure_ascii=False,indent=2),encoding='utf8')
if __name__=='__main__':fitfilm()
