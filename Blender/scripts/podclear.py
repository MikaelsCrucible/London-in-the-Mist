"""Rigid pod vs fixed platform. Sample the lower arc with full mesh BVH overlaps.
For the rest of the wheel we test against the A-frame and spindle every two degrees.
The co-rotating cabin yoke on the lattice shares the mounting surface by design.
"""
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
import bpy,math,numpy as np,json,collections,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
S.frame_set(1);bpy.context.view_layer.update()
base=B.objects['EYE • survey spindle axis'];pod=B.objects['Capsule 01']
radius=float(base.get('orbit_m',62.77))
def geo(o):
 m=o.data
 xyz=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',xyz)
 tri=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',tri)
 return xyz.reshape(-1,3),tri.reshape(-1,3)
points=[];faces=[];names=[];start=0
for o in S.objects:
 if o.type!='MESH' or not o.users_collection[0].name.startswith(('41 ','44 ','45 ')):continue
 x,t=geo(o);m=np.array(base.matrix_world.inverted()@o.matrix_world)
 x=x@m[:3,:3].T+m[:3,3]
 if len(x)==0:continue
 if x[:,0].min()>4.32 or x[:,0].max()<-4.32:continue
 points.extend(x.tolist());faces.extend((t+start).tolist());start+=len(x)
 names.extend([o.name]*len(t))
fixed=BVHTree.FromPolygons(points,faces,all_triangles=True)
def pod_shell(o):
 p,q=geo(o)
 f=np.empty(len(q),'i');o.data.loop_triangles.foreach_get('polygon_index',f)
 labs=[o.data.materials[o.data.polygons[j].material_index].name for j in f]
 m=np.array(pod.matrix_world.inverted() @ o.matrix_world)
 return p@m[:3,:3].T+m[:3,3],q,labs
p,q,labs=pod_shell(pod)
trim=B.objects.get('Car fittings 01')
if trim:
 x,t,l=pod_shell(trim)
 q=np.concatenate([q,t+len(p)]);p=np.concatenate([p,x]);labs.extend(l)
idx=q.tolist()
def kind(i):return labs[i]
# Compute the tongue clearance from the actual toe boxes and fixed slip strips.
px=p[(p[:,0]>3.946)&(abs(p[:,1])<.95)]
pp=np.array(points);fp=pp[(pp[:,0]>3.937)&(pp[:,0]<4.24)&(abs(pp[:,1])<.95)&(pp[:,2]<-radius-.93)]
table={'chassis_edge_z_rel':float(px[:,2].min()-radius),'station_strip_z_rel':float(fp[:,2].max())}
table['at_bottom_m']=table['chassis_edge_z_rel']-table['station_strip_z_rel']
print('BOARDING',table,len(p),len(q),flush=True)
results=[];n=0
for angle in [*np.arange(-30,30.001,.125),*range(32,330,2)]:
 a=math.radians(angle)
 loc=np.array((0,radius*math.sin(a),-radius*math.cos(a)))
 cab=BVHTree.FromPolygons((p+loc).tolist(),idx,all_triangles=True)
 pairs=cab.overlap(fixed);n+=1
 if pairs:
  categories=collections.Counter((kind(i),names[j]) for i,j in pairs)
  i,j=pairs[0]
  results.append(dict(offset_deg=float(angle),intersections=len(pairs),by_kind=[[k,c] for k,c in categories.items()],local_example=p[q[i]].mean(axis=0).tolist()))
 if n%100==0:print('SWEEP',n,len(results),flush=True)
out=dict(poses=n,lower_step_deg=.125,elsewhere_step_deg=2,triangles=len(q),fixed_triangles=len(faces),deck=table,contacts=results)
(ROOT/('logs/pod_sweep13.json' if 'orbit_m' in base else 'logs/pod_sweep.json')).write_text(json.dumps(out,indent=1,ensure_ascii=False),encoding='utf8')
print('POD',n,len(results),results[:2],flush=True)
