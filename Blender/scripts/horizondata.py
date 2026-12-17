"""Export checked walk rays for file:// access. Each 32-bit value encodes object index and metres / 0.005."""
from pathlib import Path
import csv,json,hashlib,os,base64
import numpy as np
root=Path(__file__).resolve().parents[1];os.chdir(root)
read=lambda f:json.loads(Path(f).read_text(encoding='utf-8-sig'))
def main():
 src=np.load('build/horizon.npz',allow_pickle=False)
 cfg=read('docs/walk/horizon.json')
 with Path('docs/walk/horizon.csv').open(encoding='utf-8-sig') as h:rows=list(csv.DictReader(h))
 dist=src['dist'].astype('d')
 names=[tuple(r) for r in src['names'].tolist()]
 idx=src['indices'];legend=[('—','5 km 内没有交点')]
 ref={x:i for i,x in enumerate(legend)}
 for i in np.unique(idx):
  if i>=0 and names[i] not in ref:ref[names[i]]=len(ref)
 legend=list(ref)
 lookup=np.array([ref.get(x,0) for x in names]+[0],dtype='u4')
 assert len(legend)<4096 and idx.min()>=-1 and dist.max()<5242
 codes=(lookup[idx]<<20)+np.rint(dist*200).astype('u4')
 payload=base64.b64encode(codes.astype('<u4').tobytes()).decode('ascii')
 test=np.frombuffer(base64.b64decode(payload),dtype='<u4').reshape(dist.shape)
 err=np.abs((test&1048575)*.005-dist)
 assert err.max()<.002501 and np.array_equal(test>>20,lookup[idx])
 n,g,b=dist.shape
 assert (g,b)==(3,72) and len(rows)==n*g and cfg['directions']==g*b
 assert np.array_equal(src['az'],np.arange(0,360,5))
 paths=list(read('docs/walk/report.json').values());stations=[[] for _ in paths]
 for i,x in enumerate(src['xyz']):
  for j in range(g):
   r=rows[i*g+j]
   assert abs(float(r['elevation_deg'])-src['angle'][j])<.0001
   assert np.allclose(x,[float(r[k]) for k in ('X','Y','eye_AOD')],rtol=0,atol=.00051)
   assert int(r['open'])==int(np.sum(idx[i,j]<0))
   v=dist[i,j][idx[i,j]>=0]
   if len(v):assert abs(v.max()-float(r['max_m']))<.00051
  stations[int(r['route'])-1].append([float(r['distance']),*(round(float(z),4) for z in x),i*g*b])
 for a,p in zip(stations,paths):
  assert abs(a[-1][0]-p['length'])<.011 and max(np.diff([s[0] for s in a]))<cfg['step_m']+.0011
 data=dict(routes=stations,count=n,directions=b,elev=src['angle'].tolist(),names=legend,buffer=payload)
 dest=Path('docs/atlas/rays.js')
 dest.write_text('window.RAYS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
 audit=dict(source=cfg['source'],stations=n,physical_objects=len(legend)-1,rays=n*g*b,ray_error_m=float(err.max()),open=int(np.sum(idx<0)),
              longest_m=dist.max(),sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),bytes=dest.stat().st_size)
 Path('logs/horizon-viewer.json').write_text(json.dumps(audit,indent=1),encoding='utf8');print(audit)
if __name__=='__main__':main()
