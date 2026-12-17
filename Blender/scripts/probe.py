"""Inspect registered camera rays (u,v with 0,0 top left) against evaluated meshes."""
from pathlib import Path
import bpy,sys,math
from mathutils import Vector
s=bpy.context.scene;g=bpy.context.evaluated_depsgraph_get()
for spec in sys.argv[sys.argv.index('--')+1:]:
 id0,uv=spec.split(':')
 cam=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(id0+' '))
 f=cam.data.view_frame(scene=s)
 for uv0 in uv.split(','):
  x,y=[float(i)/100 for i in uv0.split('/')]
  d=(cam.matrix_world.to_3x3()@f[3].lerp(f[0],x).lerp(f[2].lerp(f[1],x),y)).normalized()
  p=cam.matrix_world.translation.copy()
  for j in range(4):
   hit,loc,n,idx,obj,m=s.ray_cast(g,p,d,distance=10000)
   if not hit:break
   if obj.name.startswith('River air') or obj.hide_render:
    p=loc+d*.11;continue
   break
  if hit:
   slots=obj.material_slots;mat='?'
   if obj.type=='MESH' and 0<=idx<len(obj.data.polygons) and len(slots):mat=slots[obj.data.polygons[idx].material_index].name
   print('RAY',id0,uv0,obj.name,idx,mat,tuple(round(q,2) for q in loc),round((cam.location-loc).length,2))
  else:print('RAY',id0,uv0,'empty')

