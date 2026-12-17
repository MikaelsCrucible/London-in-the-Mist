"""Build reduced versions of repeated street assets in the editing file only.
Every switch has an Is Viewport gate. F12 and background renders use the original.
"""
import bpy,sys,json,collections,time,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];B=bpy.data;S=bpy.context.scene
def viewport():
 src=B.collections.get('98   PARTS • edit originals')
 c=B.collections.new('98p   Viewport helpers')
 S.collection.children.link(c)
 c.hide_render=True;c.hide_viewport=True
 targets={};links={};records=[];count=collections.Counter()
 groups=('73 ','74 ','Trees • L0','Trees • L1','11f ','82 ','11d   Drainage','Trees • L3')
 t0=time.perf_counter()
 for o in list(S.objects):
  if o.type!='MESH' or not o.modifiers or o.modifiers[0].type!='NODES':continue
  name=o.users_collection[0].name
  if not name.startswith(groups):continue
  mod=o.modifiers[0];tree=mod.node_group
  if tree.nodes.get('Viewport • enabled'):continue
  srcinfo=next((n for n in tree.nodes if n.type=='OBJECT_INFO'),None)
  if srcinfo is None:continue
  model=srcinfo.inputs['Object'].default_value
  tri=len(model.data.loop_triangles)
  if tri<773:continue
  if name.startswith('Trees • L') and not name.endswith('3'):
   links[model]=B.objects['Platanus %d • LOD 2'%((int(model.name.split(' ')[1])-1)%4+1)]
  elif model not in targets:
   ratio=.127 if 'Londoner' in model.name else .182 if name.startswith(('73 ','11f ')) else .146
   if name.startswith('Trees • L3'):ratio=.211
   if name.startswith('82 '):ratio=.138
   tmp=B.objects.new('Budget • work',model.data);S.collection.objects.link(tmp)
   dec=tmp.modifiers.new('Draft','DECIMATE');dec.ratio=ratio
   targets[model]=tmp
  records.append((tree,model,srcinfo,len(o.data.vertices),name))
 # Collapse on a snapshot. Reference models keep UVs, colour attributes, shape keys and animation.
 bpy.context.view_layer.update();g=bpy.context.evaluated_depsgraph_get()
 for model,tmp in targets.items():
  mesh=B.meshes.new_from_object(tmp.evaluated_get(g),preserve_all_data_layers=False,depsgraph=g)
  mesh.name='Reduced • '+model.name
  v=B.objects.new('Reduced • '+model.name,mesh);c.objects.link(v)
  links[model]=v
 for tmp in targets.values():B.objects.remove(tmp,do_unlink=True)
 for tree,model,srcinfo,n,name in records:
  tiny=links[model]
  count['before']+=n*len(model.data.loop_triangles);count['after']+=n*len(tiny.data.loop_triangles)
  if tree.nodes.get('Viewport • enabled'):continue
  count['switches']+=1
  def add(type0,x,y,label):
   v=tree.nodes.new(type0);v.location=(x,y);v.name=label;v.label=label;return v
  srcinfo.location=(-1112,-337)
  for key,n0 in enumerate([n for n in tree.nodes if n.type=='INPUT_NAMED_ATTRIBUTE']):n0.location=(-479+key*184,-541)
  inst=next(n for n in tree.nodes if n.type=='INSTANCE_ON_POINTS')
  dec=add('GeometryNodeObjectInfo',-1112,-739,'Reduced mesh')
  dec.inputs['Object'].default_value=tiny;dec.inputs['As Instance'].default_value=True
  viewport=add('GeometryNodeIsViewport',-1112,-51,'Viewport only')
  toggle=add('FunctionNodeInputBool',-1112,-167,'Viewport • enabled')
  toggle.boolean=True
  and0=add('FunctionNodeBooleanMath',-812,-90,'Use lightweight mesh');and0.operation='AND'
  sw=add('GeometryNodeSwitch',-553,-191,'Editing quality')
  sw.input_type='GEOMETRY'
  for a,i,b,j in [(viewport,0,and0,0),(toggle,0,and0,1),(and0,0,sw,'Switch'),(srcinfo,'Geometry',sw,'False'),(dec,'Geometry',sw,'True'),(sw,0,inst,'Instance')]:
   tree.links.new(a.outputs[i],b.inputs[j])
  tree['London preview']=True
 S['Quick view']=True
 for screen in B.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    area.spaces.active.shading.show_cavity=False
    area.spaces.active.shading.light='STUDIO'
    area.spaces.active.shading.show_object_outline=False
 count['seconds']=round(time.perf_counter()-t0,2)
 print('VIEWPORT',dict(count),flush=True)
 (ROOT/'logs/viewport.json').write_text(json.dumps(dict(count),indent=2),encoding='utf-8')
 S.frame_set(1);bpy.context.view_layer.update()
if __name__=='__main__':
 viewport()
 if '--out' in sys.argv:
  bpy.context.preferences.filepaths.save_version=0
  bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/sys.argv[sys.argv.index('--out')+1]),compress=True,relative_remap=True)
