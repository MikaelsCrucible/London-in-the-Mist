import bpy,time,sys,math,json
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
t=time.perf_counter()
exec(compile(B.texts['London.py'].as_string(),'London.py','exec'),{'__name__':'__main__'})
api=bpy.app.driver_namespace['thames_tools']
routes=api['paths']()
print('TEST Open',len(routes),len(B.objects),round(time.perf_counter()-t,3),flush=True)
bvh=api['collider']()
print('TEST BVH ready',round(time.perf_counter()-t,3),flush=True)
log={}
for k,route in enumerate(routes):
 fail=[]
 d,q=route
 for i,p in enumerate(q[:-1]):
  v=q[i+1]-p
  v.z=0
  pt=api['step'](bvh,p,v)
  if (pt-q[i+1]).length>.241 or (p-pt).length<.007:
   fail.append([i,*[round(z,2) for z in p],round((pt-q[i+1]).length,2)])
 for j in range(41):
  s=d[-1]*j/40
  pt,yaw,pitch=api['track'](route,s)
  assert all(math.isfinite(x) for x in list(pt)+[yaw,pitch])
 print('TEST',k+1,'blocked moves',len(fail),'of',len(q),fail[:3],flush=True)
 log[k+1]=fail
(R/'logs/manualtest.json').write_text(json.dumps(log,indent=1))
for i in [4,2,6,5,3,1]:
 S.thames.sky=str(i)
 assert S.get('Weather')==i
for k in ('EYE','DIAL','WIND','WATER','RAIL','BOAT','BUS','WALK','PEDAL','FLAG','BIRD','RAIN','70r ','71 ','72 ','73 ','74 ','75 ','76 ','77 ','78 ','79 '):
 assert bpy.ops.thames.layer(key=k)=={'FINISHED'}
 assert bpy.ops.thames.layer(key=k)=={'FINISHED'}
print('TEST Weather and motion, toggle pairs OK',flush=True)

