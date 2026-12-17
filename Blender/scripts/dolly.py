"""Bake the two separate cameras. No global camera bindings or changes to building transforms."""
import bpy,sys,math,json
from mathutils import Matrix,Euler
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from shots import CHAPTERS,FILM,STREET,pub,pose
def bake():
 B=bpy.data;S=bpy.context.scene
 city=S.camera
 c=B.collections.get('00m   Cinema')
 if c is None:
  c=B.collections.new('00m   Cinema');S.collection.children.link(c)
 def rig(name):
  old=B.objects.get(name)
  if old:
   old.animation_data_clear();old.data.animation_data_clear()
   return old
  o=B.objects.new(name,B.cameras.new(name));c.objects.link(o)
  o.data.clip_start=.046;o.data.clip_end=32000;o.data.display_size=.42
  return o
 a=rig(FILM);b=rig(STREET)
 def master_pose(n,f):
  q=pose(n,f)
  if S.get('Landmark pass',0)<13 or n!=2:return q
  from shots import ep,rel
  theta=12*math.tau/32-(f-1)*math.tau/43200
  old=ep(0.,62.77*math.sin(theta),62.77*math.cos(theta))
  new=rel((102.332,-57.31),-.1023,0.,65.405*math.sin(theta),73.6+65.405*math.cos(theta))
  p,yaw,tilt,lens,shift,roll=q
  c=math.cos(-.0003);s=math.sin(-.0003)
  dx,dy,dz=[a-b for a,b in zip(p,old)]
  return (new[0]+dx*c-dy*s,new[1]+dy*c+dx*s,new[2]+dz),yaw-.0003,tilt,lens,shift,roll
 def keys(o,start,end,path,step=3):
  last=None
  for f in [start-.344,*range(start,end,step),end,end+.344]:
   p,yaw,tilt,lens,shift,roll=path(f)
   orientation=Euler((math.pi*.5+tilt,0.,yaw-math.pi*.5),'XYZ').to_matrix() @ Matrix.Rotation(roll,3,'Z')
   r=orientation.to_euler('XYZ',last) if last is not None else orientation.to_euler('XYZ')
   o.rotation_euler=r;last=r
   o.location=p;o.data.lens=lens;o.data.shift_y=shift
   for channel in ['location','rotation_euler']:o.keyframe_insert(channel,frame=f)
   for channel in ['lens','shift_y']:o.data.keyframe_insert(channel,frame=f)
 for m in list(S.timeline_markers):
  if m.name.startswith('TH '):S.timeline_markers.remove(m)
 for n,(lo,hi,sky,name) in enumerate(CHAPTERS,1):
  keys(a,lo,hi,lambda f:master_pose(n,f),2 if n in (2,11) else 3)
  S.timeline_markers.new('TH %02d    W%d    '%(n,sky)+name,frame=lo)
 keys(b,1,240,pub,2)
 from bakedshot import action_channels
 for obj in [a,a.data,b,b.data]:
  channels=action_channels(obj) if S.get('Landmark pass',0)>=13 else obj.animation_data.action.fcurves
  for fc in channels:
   for k in fc.keyframe_points:k.interpolation='LINEAR'
 a['shots']=json.dumps(CHAPTERS,ensure_ascii=False)
 a['format']='1–1584   •   24 fps   •   edited sequence'
 b['format']='1–240   •   24 fps   •   single take • after rain'
 S.camera=city;S.frame_set(1);bpy.context.view_layer.update()
 print('CINEMA   •   12 chapters and a 10 second continuous take',flush=True)
if __name__=='__main__':
 bake()
 if '--output' in sys.argv:
  bpy.context.preferences.filepaths.save_version=0
  bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/sys.argv[sys.argv.index('--output')+1]),relative_remap=True,compress=True)

