"""Session-only local asset browser for the accompanying ThamesAssets.blend."""
import bpy,time,sys,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
if not bpy.app.background:
 bpy.context.preferences.view.show_splash=False
 time0=time.monotonic();status={'ready':False,'area':None}
 def open_assets():
  if time.monotonic()-time0>14:return None
  try:
   win=bpy.context.window_manager.windows[0];s=win.screen
   if not status['area']:
    original=next(q for q in s.areas if q.type=='VIEW_3D')
    region=next(r for r in original.regions if r.type=='WINDOW')
    with bpy.context.temp_override(window=win,screen=s,area=original,region=region):
     if original.width>910:bpy.ops.screen.area_split(direction='VERTICAL',factor=.678)
    status['area']=min((a for a in s.areas if a.type=='VIEW_3D'),key=lambda a:a.x)
    area=status['area'];area.type='FILE_BROWSER';area.ui_type='ASSETS'
    area.tag_redraw()
    return .32
   a=status['area'];space=a.spaces.active
   if space.type!='FILE_BROWSER':return None
   if space.params is None:return .25
   p=space.params
   p.asset_library_reference='LOCAL';space.show_region_ui=False
   if hasattr(space,'show_region_tool_props'):space.show_region_tool_props=True
   if hasattr(p,'display_size'):
    try:p.display_size='NORMAL'
    except (ValueError,TypeError):pass
   a.tag_redraw()
   status['ready']=True
   print('KIT UI',a.ui_type,p.asset_library_reference,len([o for o in bpy.data.objects if o.asset_data]),flush=True)
   return None
  except Exception:
   traceback.print_exc()
   return None
 bpy.app.timers.register(open_assets,first_interval=.62)
 if '--ui-proof' in sys.argv:
  def verify():
   try:
    bpy.ops.screen.screenshot(filepath=str(ROOT/'tests/UI_library.png'))
    print('LIBRARY_READY',status['ready'],flush=True)
   finally:bpy.ops.wm.quit_blender()
  bpy.app.timers.register(verify,first_interval=8.432)

