"""Test the highest point in each thin column of the moving hull against the underside of the model.
Reports are for animation QA only. Contains no navigation data for use outside Blender.
"""
from pathlib import Path
import bpy,math,numpy as np,json
from mathutils.bvhtree import BVHTree
ROOT=Path(__file__).resolve().parents[1];B=bpy.data
def points(o):
 p=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',p)
 return p.reshape(-1,3)
coords=[];idx=[];n=0
for o in next(c for c in B.collections if c.name.startswith('21 ')).all_objects:
 if o.type!='MESH' or not len(o.data.polygons) or o.name.startswith('Anchors'):continue
 p=points(o);a=np.array(o.matrix_world)
 p=p@a[:3,:3].T+a[:3,3]
 t=np.empty(len(o.data.loop_triangles)*3,'i');o.data.loop_triangles.foreach_get('vertices',t)
 faces=t.reshape(-1,3);r=p[faces]
 sel=(r[:,:,0].min(axis=1)<14)&(r[:,:,0].max(axis=1)>-16)&(r[:,:,2].max(axis=1)>2.67)
 if not sel.any():continue
 idx.append(faces[sel]+n);coords.append(p);n+=len(p)
v=BVHTree.FromPolygons(np.concatenate(coords).tolist(),np.concatenate(idx).tolist(),all_triangles=True)
o=B.objects['Lambeth run'];q=next(a for a in o.children if a.type=='MESH' and 'hull' in a.name)
scale=o.scale.x;ang=o.rotation_euler.z
curves=[o.animation_data.action.fcurves.find('location',index=i) for i in range(3)]
p=points(q);p=p[p[:,2]>2.74];p=p[np.argsort(-p[:,2])]
_,sel=np.unique(np.floor(p[:,:2]/.141).astype('i'),axis=0,return_index=True);p=p[sel]
rows=[];rays=0
for f in range(1,1585):
 x,y,z=[a.evaluate(f) for a in curves]
 if not -369<y<-309:continue
 roll=.012*math.sin(f*.039+4);bob=.054*math.cos(f*.076+4)
 c,d=math.cos(ang),math.sin(ang);cs,sn=math.cos(roll),math.sin(roll)
 matrix=np.array([[c,-d*cs,d*sn],[d,c*cs,-c*sn],[0,sn,cs]])
 vs=(p@matrix.T)*scale + np.array([x,y,z+bob*scale])
 best=float('inf');at=None
 for xx,yy,zz in vs[(vs[:,1]>-354)&(vs[:,1]<-323)]:
  rays+=1
  contact,_,_,dist=v.ray_cast((xx,yy,1.68),(0,0,1),9.234)
  if dist is not None and contact[2]-zz<best:best=contact[2]-zz;at=[float(xx),float(yy),float(zz),float(contact[2])]
 if at:rows.append((f,float(best),at))
best=min(rows,key=lambda q:q[1])
s={'samples per frame':len(p),'vertical probes':rays,'overlap frames':[rows[0][0],rows[-1][0]],'minimum [frame, space m, (x y top soffit)]':best}
print(s,flush=True)
(ROOT/'docs/walk/boat_clearance.json').write_text(json.dumps(dict(s,frames=rows),indent=1))
assert best[1]>.0

