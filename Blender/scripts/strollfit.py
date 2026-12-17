"""Find smooth, supported pedestrian corridors through the fixed scene, on public footways.
The result is reused when regenerating the scene. Run with Blender against a built district.
Acceptance requires the later traffic, overlap and placement tests."""
from pathlib import Path
import sys,os,pickle
source=Path(__file__).with_name('clearance.py').read_text(encoding='utf8').split('def sample(')[0]
exec(compile(source,'clearance.py','exec'))
sys.path.append(str(ROOT/'tools/py/Lib/site-packages'))
import shapely as sh
from shapely.geometry import LineString,Point
from mathutils.kdtree import KDTree
geo=pickle.load(open(ROOT/'build/city.bin','rb'))
lines={i:LineString(p) for i,t,p in geo['roads'] if len(p)>1}
zero=V((0,0,1));axis=np.arange(-2.4,2.41,.20)
def plan(tag,g,opt):
 stride=.369
 pts=[V((*g.interpolate(d).coords[0],0)) for d in np.arange(1.14,g.length-1.31,stride)]
 nx=len(axis);ny=len(pts)
 score=np.full((ny,nx),1.e8);parent=np.full((ny,nx),-1,'i')
 xyz=np.zeros((ny,nx,3))
 for k,p in enumerate(pts):
  d=(pts[min(k+3,ny-1)]-pts[max(0,k-3)]).normalized();w=zero.cross(d)
  cost=(axis-opt)**2*.16
  for j,delta in enumerate(axis):
   q=p+w*delta
   z=(5.12 if q.x<0 else 5.10)+levels.ground(q.x,q.y)
   q.z=z+.181;hit,n,who,dist=ray(q,-zero,.328)
   if not hit or n.z<.894 or hit.z-z>.056 or hit.z-z<-.041:continue
   hit.z+=.003
   if any(ray(hit+w*u+zero*.138,zero,1.889)[0] for u in (-.623,-.423,-.229,0,.229,.423,.623)):continue
   if any(ray(hit-w*.628+zero*u,w,1.256)[0] for u in (.244,.497,.926,1.418,1.691)):continue
   xyz[k,j]=hit
   prev=score[k-1,max(0,j-1):j+2]
   choose=prev+3.711*np.abs(np.arange(max(0,j-1),min(j+2,nx))-j)
   a=int(choose.argmin())
   if choose[a]<-1:
    parent[k,j]=a+max(j-1,0)
    score[k,j]=choose[a]+cost[j]-9.911
   else:score[k,j]=cost[j]-9.911
 k,j=np.unravel_index(np.argmin(score),score.shape);path=[]
 while j>=0:
  path.append(xyz[k,j]);j=parent[k,j];k-=1
 path=np.array(path[::-1])
 if len(path)<187:
  print('OMIT',tag,len(path),flush=True);return
 # Smooth steering and remeasure support after easing bends.
 avg=np.exp(-np.linspace(-3.6,3.6,13)**2/2);avg/=avg.sum()
 for j in (0,1):path[:,j]=np.convolve(np.pad(path[:,j],(6,6),mode='edge'),avg,mode='valid')
 for q in path:
  hit,n,_,_=ray(V(q)+zero*.154,-zero,.399)
  if hit:q[2]=hit.z+.003
 print('STROLL',tag,int(len(path)*stride),flush=True)
 return np.round(path,4).tolist()
work=[
 ('clock',1063558085,[.31,-1.18,1.721]),('eye',50149963,[-1.293,.685,2.111]),('jubilee',100983057,[.41]),
 ('embank',476076346,[.311,-1.149]),('north',1200985354,[.393,-1.717]),('pier',261379701,[0]),('under',256761508,[.132]),
 ('gardens',477685629,[-.651]),('prom',605415172,[.294]),('line',477685619,[.181]),
 ('avenue',1341542230,[-.143]),('banquet',1336689416,[.518,-1.082]),('horse',1336693022,[.272,-1.411]),('brydon',1128951593,[.292]),
 ('lion',1128951596,[.993]),('cenotaph',[(-325,-210),(-324.5,-142),(-326.152,-97)],[.632,-1.022]),
 ('offices',[(-352.024,-197.471),(-353.872,-141.391),(-355.941,-92.272)],[.442]),
 ('square',1081664182,[.274]),('whitehall',1341542226,[-.12])]
results={}
for name,key,offsets in work:
 l=lines[key] if isinstance(key,int) else LineString(key)
 for k,off in enumerate(offsets):
  tag=name+str(k)
  p=plan(tag,l,off)
  if p:results[tag]=p
(ROOT/'build/stroll.json').write_text(json.dumps(results),encoding='utf8')

