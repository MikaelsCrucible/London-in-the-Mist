"""Fit district vehicles and pedestrian GN fields. Run after editing streets and before caching the first-person proxy.
Keeps linked hand props in the same move/removal transaction. Does not change any building or traffic path.
"""
from pathlib import Path
import bpy,sys,json,csv,math,collections,numpy as np
from mathutils import Vector as V
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import conflicts as c
from routes import ROUTES
QA_DISTRICT=True
source=(ROOT/'scripts/clearance.py').read_text(encoding='utf8').split('def sample(')[0]
exec(compile(source,'clearance.py','exec'))
B=bpy.data
moving=[(mode,name,a[::3]) for o in B.objects if o.parent is None and o.users_collection if (pair:=c.mk(o)) for mode,name,a in [pair]]
def fields(kind):
 for fld in next(co for co in B.collections if co.name.startswith(kind+' ')).objects:
  if fld.type!='MESH' or not fld.modifiers or fld.modifiers[0].type!='NODES':continue
  proto=next(n for n in fld.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value
  if 'coffee' in proto.name:continue
  geo=fld.data
  for i,v in enumerate(geo.vertices):
   attr=lambda name:geo.attributes[name].data[i].vector.copy()
   yield dict(actor=proto,id=i,field=fld,p=v.co.copy(),r=attr('bearing'),s=attr('size_m'),mode=kind,original=v.co.copy(),reason='',asset=None)
def props():
 people=[];items=[]
 for rec in fields('74'):
  (items if rec['actor'].name.startswith(('EOS','Umbrella')) else people).append(rec)
 for rec in people:
  if 'grip' not in rec['actor']:continue
  p=rec['p']+V(rec['actor']['grip'])*rec['s'].z
  d,ang=rec['p'],rec['r'].z
  q=d+(p-d)*math.cos(ang)+V((0,0,1)).cross(p-d)*math.sin(ang)
  q.z=p.z
  if not items:break
  item=min(items,key=lambda v:(q-v['p']).length)
  if (q-item['p']).length<.045:
   rec['asset']=item;items.remove(item)
 print('FIELD',len(people),'people',len(items),'unpaired props',flush=True)
 return people,items
def estimate(rec):
 p=rec['p'];ang=rec['r'].z;h=rec['s'].z;car=rec['mode']=='73'
 u=V((math.cos(ang),math.sin(ang),0));v=V((-u.y,u.x,0));up=V((0,0,1))
 bus=car and rec['actor'].name.startswith('New')
 w,b,z1,z2=(5.71,1.313,.134,4.361) if bus else (2.401,.998,.167,1.652) if car else (.229*h,.296*h,.187,1.787*h)
 # First fit to a physical walking surface. A missing support generally means water or a fence line.
 if -903<p.x<706 and -986<p.y<507:
  floor,n,tag,d=ray(p+up*.217,-up,.459)
  if floor is None:return 'no ground'
  if abs(floor.z-p.z)>.117 or abs(n.z)<.85:return 'poor support '+str(tag)
  if not car and tag.startswith(('Setts','Asphalt','Roads •','Carriageways')):return 'carriageway'
  p.z=floor.z+(.007 if car else .002)
  for along in ((0,w*.751,-w*.751) if car else (0,)):
   k=p+u*along
   if car:
    floor,n,tag,d=ray(k+up*.218,-up,.441)
    if floor is None or abs(floor.z-k.z)>.143:return 'axle'
   for dx in (-b*.816,0,b*.816):
    hit,_,tag,_=ray(k+v*dx+up*z1,up,z2-z1)
    if hit:return 'overlaps '+str(tag)
   for z in (.52,1.41):
    hit,_,tag,_=ray(k+up*z-v*b,v,2*b)
    if hit:return 'occupies '+str(tag)
  if rec['asset'] and rec['asset']['actor'].name.startswith('Umbrella'):
   q=rec['asset']['p']+up*.622*h
   for alpha in range(8):
    vec=V((math.cos(alpha*.7854),math.sin(alpha*.7854),-.16))
    hit,_,tag,_=ray(q,vec,.549*h)
    if hit:return 'umbra '+str(tag)
 else:return 'out of bounds'
 rec['foot']=np.array([[*p.xy,p.z+z1,p.z+z2,u.x,u.y,w,b,math.hypot(w,b),1.]])
 rec['large']=math.hypot(w,b)
 return ''
def on_path(rec):
 f=rec['foot']
 r=rec['large']+.38
 for mode,name,b,x0,x1,y0,y1 in mb:
  if not(x0-r<f[0,0]<x1+r and y0-r<f[0,1]<y1+r):continue
  if c.conflicts(np.broadcast_to(f,b.shape),b):return 'track '+mode
 if rec['mode']=='73':
  p=rec['p'];ang=rec['r'].z;u=V((math.cos(ang),math.sin(ang),0))
  for s in np.arange(-f[0,6],f[0,6]+.31,.731):
   if lens.find(p+u*s)[2]<f[0,7]+1.031:return 'camera parking'
   if kdt.find(p+u*s)[2]<f[0,7]+.461:return 'walk parking'
 if rec['mode']=='74':
  p=rec['p']
  d,ix,r=kdt.find(p)
  if r<.553:return 'path buffer'
  near,ix,r=lens.find(p)
  if r<1.326:return 'lens buffer'
 return ''
def rows(people,items):
 cars=list(fields('73'))
 entries=people+items+cars
 for r in items:r['reason']='missing hand'
 buckets=collections.defaultdict(list)
 for rec in cars+people:
  msg=estimate(rec)
  if not msg:msg=on_path(rec)
  if not msg:
   cx=math.floor(rec['p'].x/14.);cy=math.floor(rec['p'].y/14.)
   for ix in range(cx-1,cx+2):
    for iy in range(cy-1,cy+2):
     for other in buckets[ix,iy]:
      d=(other['p']-rec['p']).length
      if d>rec['large']+other['large']+.831:continue
      if d<(.989 if rec['asset'] or other['asset'] else .616) or c.conflicts(rec['foot'],other['foot']):
       msg='nearby '+other['mode'];break
     if msg:break
    if msg:break
   if not msg:buckets[cx,cy].append(rec)
  rec['reason']=msg
  if rec['asset'] is not None:
   other=rec['asset'];other['reason']=msg;other['p']+=rec['p']-rec['original'];entries.append(other)
 return entries
def apply(data):
 meshes=collections.defaultdict(list)
 for row in data:
  meshes[row['field']].append(row)
 for obj,array in meshes.items():
  keep=[r for r in array if not r['reason']]
  mesh=obj.data
  if not keep:B.objects.remove(obj,do_unlink=True);continue
  assert len(mesh.vertices)==len(array),(obj,len(array),len(mesh.vertices))
  mesh.clear_geometry();mesh.from_pydata([r['p'] for r in keep],[],[]);mesh.update()
  for key,attr in (('bearing','r'),('size_m','s')):
   layer=mesh.attributes.get(key)
   if layer is None:layer=mesh.attributes.new(key,'FLOAT_VECTOR','POINT')
   layer.data.foreach_set('vector',np.array([r[attr] for r in keep],dtype='f').ravel())
  mesh.update()
  obj.name=obj.name.split('   ×')[0]+'   × '+str(len(keep))
from mathutils.kdtree import KDTree
def search(points):
 t=KDTree(len(points))
 for j,p in enumerate(points):t.insert(p,j)
 t.balance()
 return t
kdt=search([V(a).lerp(V(b),j/sub) for _,line in ROUTES for a,b in zip(line,line[1:]) for sub in [max(1,math.ceil((V(a)-V(b)).length/.2))] for j in range(sub)])
if S.get('Road datum'):
 import levels
 def adjust(p):
  p.z+=levels.ground(p.x,p.y);return p
 kdt=search([adjust(V(a).lerp(V(b),j/sub)) for _,line in ROUTES for a,b in zip(line,line[1:]) for sub in [max(1,math.ceil((V(a)-V(b)).length/.2))] for j in range(sub)])
lens=search([o.matrix_world.translation-V((0,0,1.655)) for o in B.objects if o.type=='CAMERA' and (o.name[0].isdigit() or o.get('Reference'))])
mb=[]
for mode,name,b in moving:
 r=b[:,8].max()
 mb.append((mode,name,b,b[:,0].min()-r,b[:,0].max()+r,b[:,1].min()-r,b[:,1].max()+r))
data=rows(*props());stats=collections.Counter((r['mode'],r['reason']) for r in data)
print('CHECK',len(data),stats.most_common(24),flush=True)
with open(ROOT/'docs/walk/district.csv','w',newline='',encoding='utf-8-sig') as fp:
 wr=csv.writer(fp);wr.writerow(['mode','prototype','x','y','z0','z snap','omit'])
 for r in data:wr.writerow([r['mode'],r['actor'].name,*[round(q,4) for q in r['original']],round(r['p'].z-r['original'].z,4),r['reason']])
if '--fit' in sys.argv:
 apply(data);S.frame_set(1);bpy.context.view_layer.update()
 if S.get('Landmark pass',0)>=13:
  from groundfall import settle
  settle(ray)
 path=ROOT/sys.argv[sys.argv.index('--fit')+1]
 bpy.ops.wm.save_as_mainfile(filepath=str(path),relative_remap=True,compress=True)
 print('FITTED',str(path),flush=True)

