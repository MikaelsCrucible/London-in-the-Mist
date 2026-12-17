"""Evaluate the actual keyed lens and rig at each frame without updating the whole city."""
import math,sys,json
from pathlib import Path
from shots import FILM,STREET,CHAPTERS
ROOT=Path(__file__).resolve().parents[1]
def action_channels(ob):
 anim=ob.animation_data
 return [fc for layer in anim.action.layers for strip in layer.strips for bag in strip.channelbags if bag.slot_handle==anim.action_slot_handle for fc in bag.fcurves]
def camera_path():
 import bpy
 from mathutils import Matrix,Vector,Euler
 rigs={}
 for key in (FILM,STREET):
  cam=bpy.data.objects[key];assert cam.parent is None and cam.rotation_mode=='XYZ' and not cam.constraints
  rigs[key]={(fc.data_path,fc.array_index):fc for a in (cam,cam.data) for fc in action_channels(a)}
 for n,(a,b,*_) in enumerate([*CHAPTERS,(1,240)],1):
  rig=rigs[STREET if n==13 else FILM]
  for f in range(a,b+1):
   get=lambda k,j=0:rig[k,j].evaluate(f)
   x=[get('location',j) for j in range(3)]
   m=Euler([get('rotation_euler',j) for j in range(3)],'XYZ').to_matrix()
   d=m@Vector((0,0,-1))
   yaw=math.atan2(d.y,d.x);tilt=math.atan2(d.z,math.hypot(d.x,d.y))
   axis=Euler((math.pi*.5+tilt,0.,yaw-math.pi*.5),'XYZ').to_matrix()
   R=axis.transposed()@m;roll=math.atan2(R[1][0],R[0][0])
   copy=axis@Matrix.Rotation(roll,3,'Z')
   assert max(abs(v) for row in (m-copy) for v in row)<.00001
   yield n,f,(x,yaw,tilt,get('lens'),get('shift_y'),roll)
def record():
 path=list(camera_path());assert len(path)==1824
 (ROOT/'build/film_poses13.json').write_text(json.dumps(path,ensure_ascii=False),encoding='utf8')
 print('SAMPLED actual F-curves',len(path),flush=True)
