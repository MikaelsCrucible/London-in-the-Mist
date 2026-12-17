"""Measure traffic envelopes and reconstruct lane order from the actual transformed vehicle meshes."""
from pathlib import Path
import json, numpy as np, collections
R=Path(__file__).resolve().parents[1]
rd=lambda p:json.loads((R/p).read_text(encoding='utf-8-sig'))
SV=R/'build'/'basin'/'Survey'
pop=rd(SV/'Population.json')
lights=rd(SV/'Lights.json')['fixtures']
li=[x for x in lights if x['track']!=-1]
from scipy.spatial.transform import Rotation
import struct
with open(SV/'Circulation.bin','rb') as f:
 h=f.read(8); clips=np.fromfile(f,np.dtype('u4,u4,f4,i4,i4'),pop['streamCount'])
 samples=np.fromfile(f,'<f4').reshape(-1,10)
cir=rd('build/basin/circulation.json')
cars=[x for x in cir['tracks'] if x['group']==4 and x['root']==x['i']]
movers=collections.defaultdict(list)
for a in pop['instances']:
 if a['track']>=0 and clips[a['track']][4]==4:movers[clips[a['track']][3]].append(a)
def geo(i):
 tr=samples[clips[i][0]]
 origin=tr[:3]
 inv=Rotation.from_quat(tr[3:7]).inv()
 b=[]
 for a in movers[i]:
  with open(R/'build/mesh'/(a['id']+'.bin'),'rb') as f:
   magic,n,nf,uv=struct.unpack('<4sIII',f.read(16))
   v=np.fromfile(f,'<f4',n*3).reshape(-1,3)
  t=samples[clips[a['track']][0]]
  b.append(inv.apply(Rotation.from_quat(t[3:7]).apply(v*t[7:])+t[:3]-origin))
 b=np.concatenate(b)
 return b.min(axis=0),b.max(axis=0)

def series(i):
 t=clips[i]
 return samples[t[0]:t[0]+t[1]]
rows=[]
report={}
for lane,info in cir['lanes'].items():
    group=[c['i'] for c in cars if abs(c['duration']-info['period_s'])<.015]
    assert len(group)==info['agents']
    ref=series(group[0])[:,:3].astype(np.float64)
    tail=np.roll(ref,-1,axis=0)-ref
    length=np.linalg.norm(tail,axis=1)
    at=np.cumsum(length)-length
    phase=[]
    for key in group:
        p=series(key)[0,:3]
        k=np.argmin(np.linalg.norm(p-ref,axis=1))
        frac=(p-ref[k])@tail[k]/max(length[k]**2,1e-6)
        s=(at[k]+frac*length[k])%length.sum()
        phase.append((s,key))
    phase.sort()
    nearest=1.e9
    for j,(s,key) in enumerate(phase):
        ns,leader=phase[(j+1)%len(phase)]
        gap=(ns-s)%length.sum()
        low,high=geo(key)
        row=dict(root=key,leader=leader,lane=lane,clear=round(float(gap),3),
           nominal=round(float(length.sum()/clips[key][2]),4),width=round(float(max(-low[0],high[0])),2),
           front=round(float(high[1]),2),rear=round(float(-low[1]),2),height=round(float(high[2]),2))
        rows.append(row)
        nearest=min(nearest,gap)
    report[lane]=dict(headway_m=round(float(nearest*.01),2),n=len(group),metres=round(float(length.sum()*.01),2))
    assert abs(info['spacing_m'][0]-nearest*.01)<.5
assert len(rows)==len(cars)==101
for r in rows:
    f=next(v for v in rows if v['root']==r['leader'])
    assert r['clear']-r['front']-f['rear']>160
out=SV/'Headways.json'
out.write_text(json.dumps({'version':1,'drivers':rows},ensure_ascii=False,separators=(',',':')),encoding='utf8')
(R/'reports'/'traffic.json').write_text(json.dumps(report,indent=1),encoding='utf8')
print('Vehicle body and axle bounds in centimetres. Lanes:',report)
