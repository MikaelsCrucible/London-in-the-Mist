"""Two extra collision checks for the LiDAR study wheel.
1. Pivot cradle near the uppermost capsule versus the level car as its bearing turns.
2. One sector of the moving rim / supports versus platform, plant and entrance structures.
"""
from pathlib import Path
import bpy,numpy as np,math,time,json,sys,collections
from mathutils.bvhtree import BVHTree as Tree
from mathutils import Matrix
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene;S.frame_set(1);bpy.context.view_layer.update()
base=B.objects['EYE • survey spindle axis'];pod=B.objects['Capsule 01']
def geom(items,parent,select=None):
 pts=[];ids=[];nam=[];mi=[];offset=0
 for ob in items:
  if ob.type!='MESH':continue
  me=ob.data
  v=np.empty((len(me.vertices),3),'f');i=np.empty((len(me.loop_triangles),3),'i')
  me.vertices.foreach_get('co',v.ravel());me.loop_triangles.foreach_get('vertices',i.ravel())
  m=np.array(parent.matrix_world.inverted()@ob.matrix_world)
  v=v@m[:3,:3].T+m[:3,3]
  take=select(v[i]) if select else np.ones(len(i),dtype=bool)
  if not take.any():continue
  idx,rem=np.unique(i[take].ravel(),return_inverse=True)
  pts.append(v[idx]);ids.extend((rem.reshape(-1,3)+offset).tolist());offset+=len(idx)
  nam.extend([ob.name]*int(take.sum()))
  f=np.empty(len(i),'i');me.loop_triangles.foreach_get('polygon_index',f)
  mi.extend([me.materials[me.polygons[j].material_index].name for j in f[take]])
 return np.vstack(pts),ids,nam,mi
def near(p):return (abs(p[:,:,0]).min(1)<5.)&(abs(p[:,:,1]).min(1)<3.14)&(abs(p[:,:,2]).min(1)<3.)
def angular(p):
 # Limit the rotating shell to the underside plus a generous overlap.
 return (p[:,:,2].min(1)<-44.)&(abs(p[:,:,1]).min(1)<47.)
def stationary(p):return (abs(p[:,:,0]).min(1)<5.3)&(p[:,:,2].min(1)<-48.)
def run(fixed,turn,angles):
 p,q,n,f=fixed;U,I,N,M=turn
 bvh=Tree.FromPolygons(p.tolist(),q,all_triangles=True);store=[];hits=0;now=time.time()
 for degree in angles:
  a=math.radians(degree);co=math.cos(a);si=math.sin(a)
  v=U.copy();v[:,1]=U[:,1]*co-U[:,2]*si;v[:,2]=U[:,2]*co+U[:,1]*si
  rv=Tree.FromPolygons(v.tolist(),I,all_triangles=True)
  pairs=bvh.overlap(rv)
  if pairs:
   hits+=1
   if len(store)<15:
    kind=collections.Counter((n[i],f[i],N[j],M[j]) for i,j in pairs)
    loc=np.round(p[q[pairs[0][0]]].mean(axis=0),3).tolist()
    store.append(dict(deg=float(degree),count=len(pairs),at=loc,types=kind.most_common(8)))
 print('ROLL',len(angles),len(q),len(I),hits,'examples',store[:1],'sec',round(time.time()-now,2),flush=True)
 return dict(poses=len(angles),fixed=len(q),moving=len(I),contacts=hits,examples=store)
rim=[o for o in S.objects if o.name.startswith(('Bearing cradles','Wheel Ø120','64 × 70 mm','Inspection rail • luminaire'))]
plate=[o for o in S.objects if any(c.name.startswith(('44 ','45 ')) for c in o.users_collection)]
assert len(rim) in (3,4)
data={}
data['yoke']=run(geom([pod,B.objects['Car fittings 01']],pod),geom(rim,pod,near),np.arange(0,360,.5))
data['drives']=run(geom(plate,base,stationary),geom(rim,base,angular),np.linspace(-5.625,5.625,121))
def hub_area(p):
 return (np.abs(p[:,:,0]).min(1)<6.29)&(np.hypot(p[:,:,1],p[:,:,2]).min(1)<24.9)
sockets=[o for o in S.objects if o.name.startswith(('64 × 70 mm','Drum •'))]
supports=[o for o in S.objects if o.name.startswith('A frame |')]
assert len(sockets)==2 and len(supports)==1
data['frame']=run(geom(supports,base,hub_area),geom(sockets,base,hub_area),np.linspace(-22.5,22.5,91))
(ROOT/'logs/roller_clear.json').write_text(json.dumps(data,indent=1,ensure_ascii=False),encoding='utf8')
