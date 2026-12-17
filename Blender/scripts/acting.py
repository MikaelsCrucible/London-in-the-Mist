import bpy,sys
from mathutils import Vector as V
S=bpy.context.scene;B=bpy.data
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
for c in S.collection.children:c.hide_render=True
gs=B.collections.new('Casting');S.collection.children.link(gs)
l=B.lights.new('Light','SUN');l.energy=3.74;l.angle=.4;a=B.objects.new('Light',l);a.rotation_euler=(.63,.788,-.233);gs.objects.link(a)
def copy0(o,p):
 b=B.objects.new(o.name,o.data);gs.objects.link(b);b.location=p;return b
def key0(o):return o.name.split(' • ')[-1]
def test():
 rows=[sorted([o for o in B.objects if o.name.startswith('Pace •') and 'edit originals' in o.users_collection[0].name],key=key0),
 [o for o in B.objects if (o.name.startswith('Observer •') or o.name.startswith('Shelter •')) and 'edit originals' in o.users_collection[0].name]]
 print([len(u) for u in rows])
 for i,row in enumerate(rows):
  for j,o in enumerate(row):
   x,y=0,(j%6-2.5)*1.54;z=2.414*(1-j//6) if i==0 else -2.414
   a=copy0(o,(x,y,z));a.rotation_euler.z=-.836
   if i==1:
    q=next(v for v in B.objects if v.name.startswith('EOS •' if j==0 else 'Umbrella •') and v.users_collection[0].name.startswith('98'))
    if 'grip' in o:b=copy0(q,o['grip']);b.parent=a
   for p in list(B.objects):
    if p.data==o.data and len(p.children) and p!=a:
     for k in p.children:
      if k.type=='MESH':b=copy0(k,k.location);b.parent=a
     break
 d=B.cameras.new('Casting');a=B.objects.new('Casting',d);a.location=(12,0,1.066);a.rotation_euler=V((-1,0,0)).to_track_quat('-Z','Y').to_euler();gs.objects.link(a)
 d.type='ORTHO';d.ortho_scale=9.33;S.camera=a;S.render.resolution_x=1395;S.render.resolution_y=1065;S.cycles.samples=8;S.cycles.device='CPU';S.render.use_persistent_data=True
 for f in [1,8,16]:
  S.frame_set(f);S.render.filepath=str(ROOT/'tests'/('Pose%d.png'%f));bpy.ops.render.render(write_still=True)
test()
