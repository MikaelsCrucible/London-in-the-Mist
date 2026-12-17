# Evaluate walking paths against final geometry, including GN furniture and trees.
import bpy,sys,math,time,json,csv,collections
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from routes import ROUTES,three_views
if '--circuit' in sys.argv:ROUTES=[*ROUTES,three_views()]
import levels
S=bpy.context.scene
S.frame_set(1)
G=bpy.context.evaluated_depsgraph_get()
print('TRAVEL Creating BVH',flush=True)
def mat(o):return o.material_slots[0].name if o.material_slots else ''
def meshtri(mesh):
 n=len(mesh.vertices);v=np.empty(n*3,'f');mesh.vertices.foreach_get('co',v);v=v.reshape(-1,3)
 nt=len(mesh.loop_triangles);f=np.empty(nt*3,'i');mesh.loop_triangles.foreach_get('vertices',f)
 return v,f.reshape(-1,3)
def buildtree():
 pts=[];faces=[];total=0;names=[];who=[];keep={};ignored=set();used=0
 def register(xyz,faces0,tag):
  nonlocal total
  p=xyz[faces0]
  mask=np.all((p[:,:,2]>2.41)&(p[:,:,2]<15.3),axis=1)|((p[:,:,2].min(axis=1)<15.3)&(p[:,:,2].max(axis=1)>2.41))
  if not np.any(mask):return
  q=faces0[mask]
  idx,inv=np.unique(q,return_inverse=True)
  pts.append(xyz[idx]);faces.append(inv.reshape(-1,3).astype('i')+total);total+=len(idx)
  who.append(np.full(len(q),len(names),'i'));names.append(tag)
 broad=globals().get('QA_DISTRICT',False)
 xmin,xmax,ymin,ymax=(-913,733,-1012,647) if broad else (-681,423,-822,486)
 moving={o.name for col in bpy.data.collections if col.name.startswith(('70 ','70r ','71 ','72 ','73 ','74 ','75 ','76 ','77 ','78 ','79 ')) for o in col.objects}
 for proxy in G.object_instances:
  o=proxy.object
  if o.type!='MESH' or o.hide_render:continue
  name=o.name;first=name.split(' ')[0]
  if name in moving:continue
  if proxy.is_instance:
   if name.startswith(('Garden turf','Late seedheads','Border shrub')):continue
   p=proxy.matrix_world.translation
   if not (xmin<p.x<xmax and ymin<p.y<ymax and p.z<14.99):continue
   if first in ('Shelter',) and 'Londoner' in name:continue
   if first in ('Londoner','Pace','Observer','Umbrella','Saloon','New','EOS','London','Fenestration','Coach'):continue
   if 'Platanus' in name or 'plane' in name:
    # Conservative trunk hull from lowest three metres
    ma=proxy.matrix_world
    rad=.391*max(ma.to_scale()[:2])
    xyz=np.asarray([(p.x+math.cos(a*math.pi/4)*rad,p.y+math.sin(a*math.pi/4)*rad,p.z+z) for z in (-.1,3.11) for a in range(8)],'f')
    tri=np.asarray([(i,(i+1)%8,i+8) for i in range(8)]+[((i+1)%8,i+8,8+(i+1)%8) for i in range(8)]+[(8,i+8,i+9) for i in range(1,7)],'i')
    register(xyz,tri,name);continue
  else:
   if S.get('Landmark pass',0)>=13 and name.startswith('Autumn • collected'):continue
   if first in ('Anchors','River','Leaf','Calm','Flock','Rotor','Capsule') or 'Air •' in name:continue
   if any(c.name.startswith(('7','8','98','99','42','43')) for c in o.users_collection):continue
   if len(o.modifiers) and o.modifiers[0].type=='NODES':continue
   if not o.data.polygons:continue
  if len(o.data.polygons)==0:continue
  a=np.array(proxy.matrix_world,dtype='f')
  if proxy.is_instance and o.data.name in keep:v,f=keep[o.data.name]
  else:
   v,f=meshtri(o.data)
   if proxy.is_instance:keep[o.data.name]=v,f
  xyz=v@a[:3,:3].T+a[:3,3]
  if xyz[:,0].min()>xmax or xyz[:,0].max()<xmin or xyz[:,1].min()>ymax or xyz[:,1].max()<ymin or xyz[:,2].min()>15.39 or xyz[:,2].max()<1.83:continue
  register(xyz,f,name);used+=1
 print('TRAVEL',used,total,'vertices',sum(len(f) for f in faces),'triangles',flush=True)
 coords=np.concatenate(pts);tri=np.concatenate(faces)
 # Coarse collision cache for modal first-person mode. Full detail stays in the independent validation BVH.
 if '--cache' in sys.argv:
  keep=[]
  for t in np.array_split(tri,40):
   a0,b0,c0=coords[t[:,0]],coords[t[:,1]],coords[t[:,2]]
   n0=np.cross(b0-a0,c0-a0);size=np.einsum('ij,ij->i',n0,n0)
   lo=np.minimum(np.minimum(a0,b0),c0);hi=np.maximum(np.maximum(a0,b0),c0)
   large=(size>.0044)|((size>.000078)&((hi[:,2]-lo[:,2])>.49))
   mask=large&(lo[:,2]<14.52)&(hi[:,2]>2.49)&(lo[:,0]<411)&(hi[:,0]>-651)&(lo[:,1]<461)&(hi[:,1]>-788)
   keep.append(t[mask])
  idx,inv=np.unique(np.concatenate(keep).reshape(-1),return_inverse=True)
  np.savez_compressed(ROOT/'build/walk_cache.npz',v=coords[idx],f=inv.reshape(-1,3).astype('i'))
  print('TRAVEL navigation cache',len(idx),len(inv)//3,flush=True)
 return BVHTree.FromPolygons(coords.tolist(),tri.tolist(),all_triangles=True),np.concatenate(who),names
tree,who,names=buildtree()
def ray(p,v,r):
 hit,n,t,dist=tree.ray_cast(p,v,r)
 return (hit,n,names[who[t]],dist) if hit!=None else (None,None,None,None)
def sample(waypoints,interval=.17):
 s=0
 for k,(pa,pb) in enumerate(zip(waypoints,waypoints[1:])):
  a,b=V(pa),V(pb);delta=b-a;length=delta.xy.length
  n=max(1,math.ceil(length/interval))
  for j in range(n):
   p=a.lerp(b,j/n)
   yield s+j*length/n,p,(delta.x/length,delta.y/length,0),k
  s+=length
 yield s,V(waypoints[-1]),(delta.x/length,delta.y/length,0),k
def verify():
 routes={};logs=[];summary={}
 for k,(name,points) in enumerate(ROUTES,1):
  last=None;rows=[];types=collections.Counter()
  for s,p,d,j in sample(points,.14):
   if S.get('Road datum'):p.z+=levels.ground(p.x,p.y)
   x,y,z=p
   floor,n,tag,dist=ray(p+V((0,0,.477)),(0,0,-1),1.206)
   err=''
   if floor==None:
    floor,n,tag,dist=ray(p+V((0,0,2.5)),(0,0,-1),7.812)
    err='missing'
   if floor==None:floor=V((p.x,p.y,-3))
   dz=floor.z-p.z
   if abs(dz)>.284:err='height'
   if last and abs(last.z-floor.z)>.253:err='step' if not err else err
   last=floor
   for off in (0,-.225,.225):
    temp=p+V((-d[1]*off,d[0]*off,.329))
    hit,normal,key,distance=ray(temp,(0,0,1),1.638)
    if hit is not None:
     err='blocked' if off==0 else 'edge';tag=key;break
   if not err:
    across=V((-d[1],d[0],0))
    for h in (.337,.71,1.144,1.717):
     hit,n0,tag0,_=ray(p+V((0,0,h))-across*.243,across,.486)
     if hit!=None:err='width';tag=tag0;break
   if err:
    logs.append((k,round(s,2),j,round(x,2),round(y,2),round(z,2),round(dz,3),err,tag))
    types[err]+=1
   rows.append([round(q,4) for q in (s,x,y,floor.z,d[0],d[1])]+[j,err or 'OK'])
  routes[name]=rows
  print('TRAVEL',name,'length',round(s,2),'m',len(rows),'samples',dict(types),flush=True)
  summary[name]=dict(samples=len(rows),length=round(s,2),remarks=dict(types))
 out=ROOT/'docs'/'walk';out.mkdir(exist_ok=True)
 for i,(name,rows) in enumerate(routes.items()):
  with (out/('R%d.csv'%(i+1))).open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.writer(f);w.writerow(['distance','X','Y','AOD','east','north','segment','test']);w.writerows(rows)
 with (out/'clearance.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['route','m','segment','x','y','AOD','delta','flag','obstacle']);w.writerows(logs)
 (out/'report.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
 (ROOT/'build'/'tracks.json').write_text(json.dumps(routes,ensure_ascii=False),encoding='utf8')
verify()

if '--probe' in sys.argv:exec((ROOT/'scripts/obstacle.py').read_text(encoding='utf-8-sig'))
