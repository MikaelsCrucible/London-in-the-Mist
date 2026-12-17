"""Integration test for the launcher, self-contained text, animation markers and independent switches."""
from pathlib import Path
import bpy,sys,math,traceback,json
from mathutils import Vector
B=bpy.data;S=bpy.context.scene;root=Path(__file__).resolve().parents[1]
def paneltest():
 src=(root/'scripts/panel.py').read_text(encoding='utf-8-sig') if '--source' in sys.argv else B.texts['London.py'].as_string()
 print('PANEL',len(src),B.filepath,flush=True)
 for i in range(2):
  exec(compile(src,'London.py','exec'),{'__name__':'__main__'})
  handlers=[h for h in bpy.app.handlers.frame_change_pre if h.__name__=='tp_frame']
  assert len(handlers)==1,handlers
 ns=bpy.app.driver_namespace
 api=ns['thames_tools']
 iconkeys=set(bpy.types.UILayout.bl_rna.functions['label'].parameters['icon'].enum_items.keys())
 from re import findall
 bad_icons=[n for n in findall("icon='([A-Z_0-9]+)'",src) if n not in iconkeys]
 print('ICONS',bad_icons,flush=True);assert not bad_icons
 op=lambda cmd:bpy.ops.thames.quality(mode=cmd)
 tests={'views':{},'cuts':[], 'tools':{}}
 assert len(api['paths']())==14
 for n,route in enumerate(api['paths'](),1):
  for d in (0.,route[0][-1]*.61,route[0][-1]):
   p,a,b=api['track'](route,d,-1)
   assert math.isfinite(a) and math.isfinite(b)
   assert api['nearest'](p,n)[0]<.28
  S.thames.path=str(n)
  S.thames.reverse=True
  assert S.thames.fraction==100.
  S.thames.reverse=False
  assert S.thames.fraction==0.
 for view in ('01','02','03'):
  assert op('AT_'+view)=={'FINISHED'}
  assert S.camera.name.startswith(view+' |')
  p=S.camera.matrix_world.translation.copy();p.z-=S.thames.height
  gap,num,d=api['nearest'](p)
  tests['views'][view]=dict(m=round(gap,3),route=num,d=round(d,2))
  assert gap<1,(view,gap,num)
 print('CLOSE',tests['views'],flush=True)
 if S.get('Landmark pass',0)>=13:
  def gate():return S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage
  orig=gate()
  refs=json.loads(B.texts['Survey cameras.json'].as_string())
  accepted=[r for r in refs if r['accepted']]
  assert len(accepted)==7 and len([o for o in S.objects if o.type=='CAMERA' and o.get('Reference')])==7
  tests['registered']={}
  for r in accepted:
   assert bpy.ops.thames.match(source=r['key'])=={'FINISHED'}
   assert S.camera['Reference']==r['key'] and gate()==(*r['size'],100)
   assert (S.camera.matrix_world.translation-Vector(r['origin'])).length<.001
   tests['registered'][r['key']]=[S.camera.name,gate(),S.camera.data.lens]
  op('AT_03');assert gate()==orig and 'thames_gate' not in S
  bpy.ops.thames.match(source='Lon9');op('STREET')
  assert gate()==orig and S.frame_end==240
  bpy.ops.thames.match(source='Sight05')
  assert S.frame_end==1584 and gate()==(960,720,100)
  bpy.ops.thames.match(source='RESTORE');assert gate()==orig
  op('AT_01')
  print('GATES',len(tests['registered']),'OK',flush=True)
 rng=(S.frame_start,S.frame_end)
 assert op('CLIP')=={'FINISHED'}
 cam=S.camera;assert S.frame_end==1584
 cuts=json.loads(cam['shots'])
 for a,b,w,title in cuts:
  for f in (a,b):
   S.frame_set(f)
   sky=S.get('Weather')
   assert sky==w and str(w)==S.thames.sky and S.world.name.startswith(str(w)+'  •'),(f,sky,w,S.thames.sky)
  tests['cuts'].append([a,b,S.world.name])
 print('CUTS',len(tests['cuts']),flush=True)
 S.thames.sky='2';S.frame_set(1);assert S['Weather']==2 and not S.thames.follow_sky
 S.thames.follow_sky=True;assert S['Weather']==1
 op('PREV');assert S.frame_current==1441 and S['Weather']==5
 op('NEXT');assert S.frame_current==1 and S['Weather']==1
 op('STREET');assert S.frame_end==240 and S['Weather']==1
 S.frame_set(213);assert api['section'](S)[0]==13
 op('AT_02');assert (S.frame_start,S.frame_end)==rng
 S.thames.sky='6';S.frame_set(1500);assert S['Weather']==6
 op('CLIP');assert S.frame_current==1 and S['Weather']==1
 op('AT_01')
 for w in (1,2,3,4,5,6,1):
  S.thames.sky=str(w)
  assert S['Weather']==w
  assert S.world.name.startswith(str(w)+'  •')
  tests['tools'][w]=[S.world.name,round(S.view_settings.exposure,5)]
 for k in ('QUICK','FULL','QUICK','DRAFT','PRINT'):
  op(k)
  targets=[o for o in S.objects if o.get('LOD field')]
  assert all(o.hide_viewport==bool(S['Quick view']) for o in targets)
  assert all(not o.hide_render for o in targets)
 for k in ('EYE','DIAL','WIND','WATER','RAIL','BOAT','BUS','WALK','PEDAL','FLAG','BIRD','RAIN','70r ','71 ','72 ','73 ','74 ','75 ','76 ','77 ','78 ','79 ','80 ','82 '):
  assert bpy.ops.thames.layer(key=k)=={'FINISHED'}
  assert bpy.ops.thames.layer(key=k)=={'FINISHED'}
 assert bpy.ops.thames.add_part(pick='K6 • telephone kiosk')=={'FINISHED'}
 extra=bpy.context.view_layer.objects.active
 original=bpy.data.objects['K6 • telephone kiosk']
 assert extra!=original and extra.data!=original.data
 assert extra.users_collection[0].name.startswith('96 ')
 assert tuple(extra.location)==tuple(S.cursor.location)
 bpy.ops.mesh.primitive_cube_add(size=2)
 cube=bpy.context.view_layer.objects.active
 cube.data.materials.append(B.materials['Brick red'])
 assert not cube.data.uv_layers.get('Metres')
 assert bpy.ops.thames.metres()=={'FINISHED'}
 assert bpy.ops.thames.metres()=={'FINISHED'}
 assert len([u for u in cube.data.uv_layers if u.name.startswith('Metres')])==1
 m=cube.data.uv_layers['Metres'].data
 assert max(e.uv.x for e in m)-min(e.uv.x for e in m)==2
 if B.images.get('kloppenheim_07_puresky_8k.hdr'):
  S.thames.sky='4'
  def skyfile():return next(n.image for n in S.world.node_tree.nodes if n.type=='TEX_ENVIRONMENT')
  S.thames.hires_sky=True;assert skyfile().size[0]==8192 and skyfile().packed_file
  S.thames.hires_sky=False;assert skyfile().size[0]==4096 and skyfile().packed_file
  tests['Sky4']=[4096,8192]
  S.thames.sky='1'
 tests['added']=[extra.name,cube.data.uv_layers[-1].name]
 assert S.render.resolution_x==3840
 assert S.render.image_settings.color_depth=='16'
 print('LAUNCHER OK',flush=True)
 tests['source']='development script' if '--source' in sys.argv else 'packed London.py'
 tests['version']=Path(B.filepath).name
 (root/('logs/panel13.json' if S.get('Landmark pass',0)>=13 else 'logs/panel.json')).write_text(json.dumps(tests,ensure_ascii=False,indent=2),encoding='utf8')
 ns['thames_unload']()
 assert not hasattr(bpy.types.Scene,'thames')
 assert not [h for h in bpy.app.handlers.frame_change_pre if h.__name__=='tp_frame']
 print('UNLOAD OK',flush=True)
paneltest()

