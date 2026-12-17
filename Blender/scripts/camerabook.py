"""Recover the actual world poses and sensor gates, including both animated takes."""
from pathlib import Path
import bpy,json,math,csv,sys
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
def main():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 scene=bpy.context.scene
 src=ROOT/(sys.argv[sys.argv.index('--source')+1] if '--source' in sys.argv else 'Thames.blend')
 with bpy.data.libraries.load(str(src),link=False) as (avail,load):
  load.objects=[k for k in avail.objects if (k.split(' ')[0].isdigit() and ' | ' in k) or k in ('Film • After the rain','Walk • Parliament Street')]
 for o in load.objects:
  if o.type!='CAMERA':
   print('OTHER',o.name,flush=True);continue
  if o.parent:
   print('PARENT',o.name,o.parent.name,flush=True)
   ancestor=o.parent
   while ancestor:
    if ancestor.name not in scene.objects:scene.collection.objects.link(ancestor)
    ancestor=ancestor.parent
  scene.collection.objects.link(o)
 scene.frame_set(1)
 def record(o,tag):
  mat=o.matrix_world;x,y,z=mat.translation
  v=mat.to_quaternion()@Vector((0,0,-1))
  h=math.degrees(math.atan2(v.x,v.y))%360
  l=o.data.lens;fx=2*math.degrees(math.atan(.5*o.data.sensor_width/l))
  return dict(camera=tag,name=o.name.split(' | ')[-1],x=round(x,4),y=round(y,4),aod=round(z,4),easting=round(x+530500,4),northing=round(y+180000,4),lens_mm=round(l,4),bearing=round(h,4),pitch=round(math.degrees(math.asin(max(-1,min(v.z,1)))),4),hfov=round(fx,4),shift_y=round(o.data.shift_y,5),shift_x=round(o.data.shift_x,5),gate=o.data.sensor_width)
 static=[record(o,o.name.split(' ')[0]) for o in load.objects if o.name[:2].isdigit() and o.type=='CAMERA']
 static.sort(key=lambda r:int(r['camera']))
 assert len(static) in (331,341,346) and [int(r['camera']) for r in static]==list(range(1,len(static)+1))
 with (ROOT/'docs/机位表.csv').open('w',encoding='utf-8-sig',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(static[0]));w.writeheader();w.writerows(static)
 (ROOT/'docs/poses.json').write_text(json.dumps(static,indent=1,ensure_ascii=False),encoding='utf8')
 animated=[]
 for c,limit in [('Film',1584),('Walk',240)]:
  cam=next(o for o in load.objects if o.name.startswith(c+' •'))
  for f in range(1,limit+1):
   scene.frame_set(f);r=record(cam,c[0]);r['frame']=f;animated.append(r)
 with (ROOT/'docs/运镜.csv').open('w',encoding='utf-8-sig',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(animated[0]));w.writeheader();w.writerows(animated)
 print('CAMERAS',len(static),len(animated),static[0],flush=True)
 d=bpy.data.cameras.new('query')
 print('PANO',hasattr(d,'panorama_type'),hasattr(d.cycles,'panorama_type') if hasattr(d,'cycles') else False)
 print('CAMERA',d.lens,d.sensor_width,d.type)
main()

