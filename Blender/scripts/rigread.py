from pathlib import Path
import bpy,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from shots import FILM,STREET
from bakedshot import camera_path
bpy.ops.wm.read_factory_settings(use_empty=True)
src=sys.argv[sys.argv.index('--source')+1] if '--source' in sys.argv else 'build/S13Film.blend'
with bpy.data.libraries.load(str(ROOT/src),link=False) as (available,load):
 load.objects=[FILM,STREET]
for o in load.objects:
 bpy.context.scene.collection.objects.link(o)
 for data in [o,o.data]:
  act=data.animation_data.action
  print(data.name,act.name,data.animation_data.action_slot_handle,[(bag.slot_handle,[(c.data_path,c.array_index,len(c.keyframe_points),c.keyframe_points[0].interpolation)for c in bag.fcurves]) for l in act.layers for s in l.strips for bag in s.channelbags],flush=True)
path=list(camera_path());assert len(path)==1824
print('SAMPLED',len(path))
for i in (1,65,145,206,264,612,1128,1523,1584,1585,1716,1824):
 n,f,(x,yaw,tilt,lens,sh,roll)=path[i-1]
 bpy.context.scene.frame_set(f);cam=bpy.data.objects[FILM if n<13 else STREET]
 from mathutils import Euler,Vector,Matrix
 from math import pi
 m=Euler((pi*.5+tilt,0.,yaw-pi*.5),'XYZ').to_matrix()@Matrix.Rotation(roll,3,'Z')
 assert (cam.matrix_world.translation-Vector(x)).length<.0001
 assert max(abs(v) for row in (cam.matrix_world.to_3x3()-m) for v in row)<1e-5
 assert abs(lens-cam.data.lens)<1e-4 and abs(sh-cam.data.shift_y)<1e-5
 print('OK',n,f,lens)
