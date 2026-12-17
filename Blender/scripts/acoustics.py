"""Per-frame panning, distance and source movement from the two Blender cameras and traffic envelopes."""
from pathlib import Path
import json,csv,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from shots import CHAPTERS
def sources():
 meta,_=json.loads((ROOT/'build/extras.json').read_text(encoding='utf8'))
 x=np.load(ROOT/'build/extras.npz')['a']
 with (ROOT/'docs/运镜.csv').open(encoding='utf-8-sig') as h:poses=list(csv.DictReader(h))
 for k,(a,b,w,title) in enumerate([*CHAPTERS,(1,240,1,'Derby Gate')],1):
  cam=np.array([[q[i] for i in ('x','y','aod','bearing')] for q in poses if (q['camera']=='F')==(k<13) and a<=int(q['frame'])<=b],dtype=float)
  assert len(cam)==b-a+1,(k,len(cam))
  rad=np.deg2rad(cam[:,3])
  for j,(tag,name) in enumerate(meta):
   what={'72':'motor','75':'pedestrian','71':'vessel','70r':'train','76':'pedal'}[tag]
   if 'double deck' in name:what='bus'
   if 'cab •' in name:what='taxi'
   layer=x[j,a-1:b];px,py=layer[:,0]-cam[:,0],layer[:,1]-cam[:,1]
   pz=(layer[:,2]+layer[:,3])*.5-cam[:,2]
   side=px*np.cos(rad)-py*np.sin(rad);front=px*np.sin(rad)+py*np.cos(rad)
   dist=np.sqrt(side**2+front**2+pz**2)
   pos=side/np.maximum(.1,dist)
   dr=np.gradient(dist)*24.
   val=np.where(layer[:,9]<.5,1e6,dist)
   maxgap={'motor':18,'bus':36,'taxi':21,'vessel':132,'train':81,'pedal':9,'pedestrian':2.35}[what]
   if np.min(val)>maxgap:continue
   frame=np.arange(a,b+1)
   yield dict(shot=k,first=a,last=b,name=name,idx=j,kind=what,near=a+int(np.argmin(val)),d=val,pan=pos,radius=dr,front=front,frame=frame)
def make():
 result=list(sources());rows=[]
 for it in result:
  a=it['first']
  for i,f in enumerate(it['frame']):
   if it['d'][i]>220:continue
   rows.append([it['shot'],it['idx'],it['kind'],it['name'],f,round(float(it['d'][i]),4),round(float(it['pan'][i]),4),round(float(it['front'][i]),4),round(float(it['radius'][i]),4)])
 with (ROOT/'docs/walk/acoustics.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['shot','id','class','source','frame','distance_m','right_m_per_m','forward_m','radial_mps']);w.writerows(rows)
 for k in range(1,14):
  group=sorted((q for q in result if q['shot']==k),key=lambda q:np.min(q['d']))
  print('SHOT',k,', '.join('%s%d@%d:%.1fm pan%.2f'%(q['kind'],q['idx'],q['near'],np.min(q['d']),q['pan'][q['near']-q['first']]) for q in group[:12]))
 print('ROWS',len(rows),'events',len(result))
if __name__=='__main__':make()
