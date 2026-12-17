"""Sweep the rounded glass body in the local bearing plane; check the continuously stabilised orbit."""
import bpy,math,numpy as np,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=bpy.context.scene;B=bpy.data
base=B.objects['EYE • survey spindle axis']
out={};N=0;mind=100.
for o in S.objects:
 if o.type!='MESH' or not o.users_collection[0].name.startswith(('41 ','44 ','45 ')):continue
 m=o.data
 xyz=np.empty(3*len(m.vertices),'f')
 m.vertices.foreach_get('co',xyz)
 mat=np.array(base.matrix_world.inverted() @ o.matrix_world)
 xyz=xyz.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
 tri=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',tri)
 obj=xyz[tri.reshape(-1,3)]
 if not len(obj):continue
 mask=(obj[:,:,0].min(axis=1)<4.62)&(obj[:,:,0].max(axis=1)>-4.62)
 obj=obj[mask]
 if not len(obj):continue
 N+=len(obj)
 p=obj.reshape(-1,3)
 for i in range(3):p=np.concatenate([p,*[obj[:,i]*t+obj[:,(i+1)%3]*(1-t) for t in [.125,.25,.375,.5,.625,.75,.875]]])
 p=np.concatenate([p,obj.mean(axis=1)])
 x,y,z=p.T
 r=np.maximum(abs(x)-1.35,0.)/2.92
 dist=np.sqrt((np.hypot(y,z)-float(base.get('orbit_m',62.77)))**2+(r*2.03)**2)-2.03
 danger=dist<0
 edge=p[danger]
 imin=int(np.argmin(dist));mind=min(dist[imin],mind)
 row=dict(least=round(float(dist[imin]),4),where=p[imin].round(3).tolist(),hits=int(danger.sum()),tested=len(p))
 if danger.any():row.update(xrange=[round(float(abs(edge[:,0]).min()),3),round(float(abs(edge[:,0]).max()),3)],yrange=[round(float(edge[:,1].min()),3),round(float(edge[:,1].max()),3)])
 out[o.name]=row
 print('WHEEL',o.name,row,flush=True)
print('RING',N,round(mind,3))
(ROOT/('logs/wheel13.json' if 'orbit_m' in base else 'logs/wheel.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
