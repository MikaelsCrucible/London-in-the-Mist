# Attach verified centre lines and static navigation geometry to the editable scene.
from pathlib import Path
import bpy,sys,os,numpy as np,json
ROOT=Path(__file__).resolve().parent.parent
def embed():
 B=bpy.data;S=bpy.context.scene
 for path,name in [('scripts/weather.py','Weather.py'),('scripts/panel.py','London.py'),('build/tracks.json','Walk paths.json')]:
  tx=B.texts.get(name) or B.texts.new(name)
  content0=(ROOT/path).read_text(encoding='utf-8-sig')
  if name.endswith('.json'):content0=content0.replace('], [','],'+chr(10)+'[')
  tx.clear();tx.write(content0);tx.cursor_set(0)
  print('TRAVEL stored',name,len(content0),flush=True)
 if B.objects.get('Walk | proxy'):return
 cache=np.load(ROOT/'build/walk_cache.npz')
 mesh=B.meshes.new('Walk | static simplified collision surfaces')
 mesh.from_pydata(cache['v'].tolist(),[],cache['f'].tolist());mesh.update()
 c=B.collections.new('99   NAVIGATION • baked')
 S.collection.children.link(c)
 o=B.objects.new('Walk | proxy',mesh);c.objects.link(o)
 c.hide_viewport=True;c.hide_render=True
 o.display_type='WIRE';o.hide_select=True
 for n,rows in json.loads((ROOT/'build/tracks.json').read_text(encoding='utf8')).items():
  cv=B.curves.new(n,type='CURVE');cv.dimensions='3D'
  spline=cv.splines.new('POLY')
  pts=[(x,y,z+.096,1) for _,x,y,z,*_ in rows[::2]]
  spline.points.add(len(pts)-1);spline.points.foreach_set('co',np.array(pts,'f').ravel())
  obj=B.objects.new(n,cv);c.objects.link(obj);obj.show_in_front=True;obj.hide_render=True;obj['distance_m']=rows[-1][0]
 print('TRAVEL stored',len(mesh.vertices),flush=True)
embed()
if '--navout' in sys.argv:
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/sys.argv[sys.argv.index('--navout')+1]),compress=True,relative_remap=True)

