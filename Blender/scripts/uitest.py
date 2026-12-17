# UI smoke test restricted to this Blender window and controlled timer
import bpy,time,sys,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
bpy.app.driver_namespace['TP_SIMULATED']=True
state=0
def shot(name):
 path=str(ROOT/'tests'/(('SurveyUI_' if bpy.context.scene.get('Landmark pass',0)>=13 else 'UI_')+name+'.png'))
 bpy.ops.screen.screenshot(filepath=path)
def runui():
 global state,init,t0
 try:
  ctx=bpy.context;w=ctx.window_manager.windows[0];a=next(a for a in w.screen.areas if a.type=='VIEW_3D')
  r=next(q for q in a.regions if q.type=='WINDOW');c=next(q for q in a.regions if q.type=='UI')
  with ctx.temp_override(window=w,area=a,region=r):
   def key(k,v='PRESS'):w.event_simulate(type=k,value=v,x=r.x+r.width//2,y=r.y+r.height//2)
   print('VIS',state,c.active_panel_category,a.spaces.active.region_3d.view_location[:],flush=True)
   rv=a.spaces.active.region_3d
   if state==0:
    a.spaces.active.show_region_ui=True
    a.tag_redraw()
   elif state==1:
    shot('open')
    bpy.ops.thames.quality(mode='QUICK')
    ctx.scene.thames.path='1';ctx.scene.thames.fraction=46
    print(bpy.ops.thames.explore('INVOKE_DEFAULT',mode='START'),flush=True)
   elif state==2:
    init=rv.view_location.copy();key('W');t0=time.monotonic()
   elif state==3:
    key('W','RELEASE')
    print('VIS WASD moved',round((rv.view_location-init).length,4),'metres in',round(time.monotonic()-t0,2),'s',flush=True)
    key('ESC')
   elif state==4:
    shot('walk');ctx.scene.thames.path='3';ctx.scene.thames.fraction=25
    print(bpy.ops.thames.explore('INVOKE_DEFAULT',mode='FOLLOW'),flush=True)
    init=rv.view_location.copy()
   elif state==5:
    print('VIS auto moved',round((rv.view_location-init).length,4),flush=True);key('SPACE')
   elif state==6:
    shot('route');key('ESC')
   elif state==7:
    ctx.scene.thames.cam=next(o.name for o in ctx.scene.objects if o.name.startswith('11 |'))
    ctx.scene.thames.sky='4';bpy.ops.thames.quality(mode='FULL')
   elif state==8:
    shot('switch')
    print('VIS active',ctx.scene.camera.name,ctx.scene.world.name,flush=True)
   elif ctx.scene.get('Landmark pass',0)>=13 and 9<=state<16:
    src=('Lon9','Sight05','Sight10','Sight08','Sight07','Sight09','Court06')[state-9]
    assert bpy.ops.thames.match(source=src)=={'FINISHED'}
    assert ctx.scene.camera.get('Reference')==src
    print('VIS',src,ctx.scene.render.resolution_x,ctx.scene.render.resolution_y,flush=True)
   elif state==16:
    shot('court')
    bpy.ops.thames.quality(mode='AT_01')
    assert ctx.scene.render.resolution_x==3840
    bpy.ops.thames.quality(mode='QUICK')
    ctx.scene.thames.path='14';ctx.scene.thames.reverse=True
    assert ctx.scene.thames.fraction==100
    ctx.scene.thames.fraction=90.923
    print('REVERSE',bpy.ops.thames.explore('INVOKE_DEFAULT',mode='FOLLOW'),flush=True)
    init=rv.view_location.copy()
   elif state==17:
    dist=(rv.view_location-init).length
    print('REVERSE MOVED',dist,flush=True)
    assert dist>.09
    key('ONE');key('SPACE')
   elif state==18:
    shot('reverse');key('ESC')
   elif state==19:
    assert ctx.scene.get('Weather')==1
    print('UI SURVEY OK',flush=True)
   elif state>=9:
    bpy.ops.wm.quit_blender();return None
   state+=1
   return 2.461 if state in (1,3,5) else 1.214
 except Exception:
  traceback.print_exc();bpy.ops.wm.quit_blender();return None
bpy.app.timers.register(runui,first_interval=3.141)

