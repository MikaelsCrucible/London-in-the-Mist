"""Controlled UI test. Landmarks are off axis at the four street-level samples.
Count completed viewport redraws on an identical 4.67 m animated view path in solid shading.
Does not include loading, building clicks, output screenshots or CPU collision overhead.
"""
import bpy,json,time,sys,traceback,math,statistics
from pathlib import Path
from mathutils import Vector as V
ROOT=Path(__file__).resolve().parents[1]
tag=sys.argv[sys.argv.index('--tag')+1]
routes=json.loads((ROOT/'build/tracks.json').read_text(encoding='utf8'))
points=[V((119.431,-191.117,10.278)),V((247.12,234.16,5.818)),V((-184.422,156.873,10.336)),V((-368.82,-261.233,9.684))]
lengths=[170.5107,942.8928,642.7798,587.334]
api=bpy.app.driver_namespace['thames_tools']
opts=[(i,mode) for mode in ([True] if '--quickonly' in sys.argv else [True,False]) for i in range(4)]
stats=[];tick=[];active=False;counter=-1;phase=-1
def ping():
 if active:tick.append(time.perf_counter())
h=bpy.types.SpaceView3D.draw_handler_add(ping,(),'WINDOW','POST_PIXEL')
def job():
 global active,counter,view,phase,tick,start
 try:
  ctx=bpy.context;w=ctx.window_manager.windows[0]
  a=next(x for x in w.screen.areas if x.type=='VIEW_3D')
  r=next(q for q in a.regions if q.type=='WINDOW')
  with ctx.temp_override(window=w,area=a,region=r):
   if phase==-1:
    view=a.spaces.active;view.show_region_ui=False;view.show_gizmo=False
    view.lens=28.;view.clip_start=.046;view.clip_end=32000.
    phase=0
   if phase==0:
    counter+=1
    if counter>=len(opts):
     bpy.types.SpaceView3D.draw_handler_remove(h,'WINDOW')
     bpy.ops.wm.quit_blender();return None
    i,quick=opts[counter]
    if i==0:
     bpy.ops.thames.quality(mode='QUICK' if quick else 'FULL')
     if '--windowtest' in sys.argv:
      for col in bpy.data.collections:
       if col.name.startswith(('Windows','82 ','Trees • L3')):col.hide_viewport=True
     if '--minimal' in sys.argv:
      for col in bpy.data.collections:
       if col.name.startswith(('74 ','73 ','75 ','11f ','Trees • L1','Trees • L2','11d   Drainage','11c ','30h ','30f ','00 ','01 ')):col.hide_viewport=True
     if '--aa' in sys.argv:
      ctx.preferences.system.viewport_aa='OFF'
    phase=1
   i,quick=opts[counter];rt=list(routes.values())[i]
   if phase==1:dt=0.
   elif phase==2:start=time.perf_counter();dt=0.;tick=[];active=True;phase=3
   else:dt=time.perf_counter()-start
   if dt>3.01:
    active=False
    steps=[b-a for a,b in zip(tick,tick[1:])]
    row={'route':i+1,'quick':quick,'viewport':[r.width,r.height],'seconds':round(dt,3),'draws':len(tick),'fps':round(len(tick)/dt,2),'median_ms':round(statistics.median(steps)*1000,2) if steps else None,'p95_ms':round(sorted(steps)[int((len(steps)-1)*.95)]*1000,2) if steps else None}
    stats.append(row);print('SPEED',row,flush=True)
    (ROOT/'logs'/(tag+'.json')).write_text(json.dumps(stats,indent=2))
    phase=0;return .071
   d=lengths[i]+1.55*dt
   row=min(rt,key=lambda q:abs(q[0]-d))
   delta=d-row[0]
   p=V((row[1]+row[4]*delta,row[2]+row[5]*delta,row[3]+1.682))
   target=points[i]-p
   api['pose'](view.region_3d,p,math.atan2(target.y,target.x)+.138*math.sin(dt*1.6),math.atan2(target.z,target.xy.length))
   a.tag_redraw()
   if phase==1:phase=2;return .981 if i else 1.691
   return .0025
 except Exception:
  traceback.print_exc()
  bpy.ops.wm.quit_blender();return None
bpy.app.timers.register(job,first_interval=2.55)
