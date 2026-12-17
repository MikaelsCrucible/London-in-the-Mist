"""Swept camera point vs static set, incl. frames near cuts in both independent cameras.
Dynamic bodies are tested in fitfilm.py. Names are preserved for visual diagnosis.
"""
import bpy,sys,json,math,collections
from mathutils import Vector as V,Euler,Matrix
from mathutils.bvhtree import BVHTree
import numpy as np
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from shots import sequence
S=bpy.context.scene;S.frame_set(1);G=bpy.context.evaluated_depsgraph_get()
shots=collections.defaultdict(list)
suffix='13' if S.get('Landmark pass',0)>=13 else ''
if suffix:
 from bakedshot import camera_path
 sequence=camera_path
for n,f,pose in sequence():shots[n].append((f,pose))
boxes=[]
radius=3.25
for n,items in shots.items():
 for k in range(0,len(items),48):
  pp=np.array([q[0] for _,q in items[k:k+48]])
  boxes.append([pp.min(axis=0)-radius,pp.max(axis=0)+radius])
lo,hi=np.array(boxes).transpose(1,0,2)
def outside(a,b):return not np.any(np.all((a<hi)&(b>lo),axis=1))
verts=[];tri=[];tags=[];tagids=[];count=0;cache={};touched=0
for px in G.object_instances:
 o=px.object
 if o.type!='MESH' or o.hide_render:continue
 first=o.name.split(' ')[0]
 if first in ('Air','Calm','Flock','River','Leaf','Londoner','Umbrella','Pace','Observer','EOS','Coach','Saloon','New','London','Garden','Fenestration'):continue
 if px.is_instance:
  p=np.array(px.matrix_world.translation)
  if outside(p-21,p+21):continue
 else:
  if any(c.name.startswith(('7','8','98','99','42','43')) for c in o.users_collection):continue
  if len(o.modifiers) and o.modifiers[0].type=='NODES':continue
 m=o.data
 if not len(m.polygons):continue
 mat=np.array(px.matrix_world,dtype='f')
 box=np.array(o.bound_box)@mat[:3,:3].T+mat[:3,3]
 if outside(box.min(axis=0),box.max(axis=0)):continue
 if px.is_instance and m.name in cache:local,faces=cache[m.name]
 else:
  local=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',local);local=local.reshape(-1,3)
  faces=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',faces);faces=faces.reshape(-1,3)
  if px.is_instance:cache[m.name]=local,faces
 touched+=1
 xyz=local@mat[:3,:3].T+mat[:3,3];lower,upper=xyz.min(axis=0),xyz.max(axis=0)
 if outside(lower,upper):continue
 pts=xyz[faces];mn=pts.min(axis=1);mx=pts.max(axis=1)
 take=np.zeros(len(pts),bool)
 for a,b in zip(lo,hi):
  if np.any(upper<a) or np.any(lower>b):continue
  take|=np.all((mn<b)&(mx>a),axis=1)
 if not take.any():continue
 idx,inv=np.unique(faces[take],return_inverse=True)
 verts.append(xyz[idx]);tri.append(inv.reshape(-1,3)+count);count+=len(idx)
 tagids.append(np.full(take.sum(),len(tags),'i'));tags.append(o.name)
C=np.concatenate(verts);F=np.concatenate(tri);ids=np.concatenate(tagids)
tree=BVHTree.FromPolygons(C.tolist(),F.tolist(),all_triangles=True)
print('LENS Checking',touched,'sets',len(C),'vertices',len(F),'faces',flush=True)
report={}
for n,items in shots.items():
 closest=(radius,None,'');centre=(radius,None,'');hits=0;black=[];fraction=0
 for f,(p,yaw,tilt,lens,shift,roll) in items:
  eye=V(p);q,_,i,d=tree.find_nearest(eye,radius)
  if i!=None and d<closest[0]:closest=(round(d,4),f,tags[ids[i]])
  if d is not None and d<.12:hits+=1
  mat=Euler((math.pi*.5+tilt,0.,yaw-math.pi*.5),'XYZ').to_matrix()@Matrix.Rotation(roll,3,'Z')
  blocked=0
  for j in range(-2,3):
   for k in range(-4,5):
    v=mat@V((k*.115*36/lens,(j*.128+shift)*36/lens,-1.))
    q,_,i,d=tree.ray_cast(eye,v.normalized(),radius)
    if i==None:continue
    if k==0 and j==0 and d<centre[0]:centre=(round(d,4),f,tags[ids[i]])
    if d<1.15:blocked+=1
  fraction=max(fraction,blocked)
  if blocked>14:black.append(f)
 report[n]=dict(frames=len(items),closest=closest,within_12cm=hits,axis=centre,max_under_115cm_of_45=fraction,obscured=black)
 print('LENS',n,closest,centre,hits,fraction,len(black),flush=True)
(ROOT/f'logs/lens_sweep{suffix}.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
