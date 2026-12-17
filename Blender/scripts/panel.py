# Use the launchers, or run the packed Text in Blender's Scripting workspace.
# No registration on file load. Nothing saved to the user's preferences.
import bpy, json, math, bisect, time, bmesh
from mathutils import Vector, Quaternion
from mathutils.bvhtree import BVHTree
from bpy.props import EnumProperty,FloatProperty,BoolProperty,StringProperty
from bpy.types import Operator, Panel, Menu, PropertyGroup
if 'weather' not in globals():exec(bpy.data.texts['Weather.py'].as_string(),globals())
TP_WEATHER=[('1','雨后  /  After rain','Luminous overcast'),('2','晨雾  /  Mist','Dawn'),('3','落日  /  Sunset','Last sun'),('4','蓝调  /  Blue','Blue hour'),('5','雨夜  /  Rain','Wet night'),('6','晴日  /  Sun','Daylight')]
TP_ROUTES=[('1','01   伦敦眼 → 议会广场','Eye to Parliament'),('2','02   南岸 → 南岸中心','South Bank walk'),('3','03   金禧桥 → 西敏桥','Thames crossing'),('4','04   大本钟 → 白厅','Westminster and Whitehall')]
TP_ROUTES.extend([('5','05   伦敦眼码头','Waterloo Pier'),('6','06   西敏寺码头','Westminster Pier'),('7','07   西门与院廊','Westminster Abbey west')])
TP_ROUTES.extend([('8','08   骑兵卫队拱廊','Horse Guards Parade'),('9','09   国王查理街','King Charles Street'),('10','10   白厅街东侧','Banqueting House')])
TP_ROUTES.append(('11','11   地铁站与议会街','Westminster station & Parliament Street'))
TP_ROUTES.extend([('12','12   餐船甲板与舷梯','Tattershall Castle deck'),('13','13   泰伯恩亲水平台','Tyburn Quay and steps')])
TP_ROUTES.append(('14','14   串游三大机位','17A.2 → Westminster Bridge → The Queen’s Walk'))
TP_MODES=[('FREE','从当前视角行走','Enter walk mode'),('START','从路线起点行走','Position at the selected route'),('FOLLOW','沿路线自动漫游','Follow, with optional free look'),('FLY','自由飞行','Free flight')]
TP_GROUPS=[('70r ','通勤列车'),('71 ','船只 / 尾流'),('72 ','道路车流'),('73 ','街区静态车辆'),('74 ','游人'),('75 ','步行者'),('76 ','骑行者'),('77 ','旗帜'),('78 ','水鸟'),('79 ','雨丝'),('80 ','树木'),('82 ','花园细节'),('02 ','建筑泛光')]
TP_ANIM=[('EYE','轮体与座舱'),('WATER','水波与漂移'),('WIND','树木风摆'),('DIAL','时钟指针')]
TP_MORE=[('RAIL','列车','70r '),('BOAT','船舶','71 '),('BUS','车辆','72 '),('WALK','行人','75 '),('PEDAL','单车','76 '),('FLAG','旗帜','77 '),('BIRD','水鸟','78 '),('RAIN','降雨','79 ')]
TP_ANIM.extend((k,n) for k,n,_ in TP_MORE)
TP_CACHE={}
def tp_paths():
 src=bpy.data.texts['Walk paths.json'];key=('route',src.as_pointer())
 if key not in TP_CACHE:
  routes=json.loads(src.as_string())
  TP_CACHE[key]=[([r[0] for r in path], [Vector(r[1:4]) for r in path]) for path in routes.values()]
 return TP_CACHE[key]
def tp_collider():
 src=bpy.data.objects.get('Walk | proxy')
 if src is None:return None
 key=('collider',src.data.as_pointer())
 if key not in TP_CACHE:
  bm=bmesh.new()
  try:
   bm.from_mesh(src.data)
   TP_CACHE[key]=BVHTree.FromBMesh(bm)
  finally:bm.free()
 return TP_CACHE[key]
def tp_coords(route,d):
 distances,pts=route
 d=min(distances[-1],max(0,d))
 idx=max(1,min(len(distances)-1,bisect.bisect_left(distances,d)))
 return pts[idx-1].lerp(pts[idx],(d-distances[idx-1])/max(.00001,distances[idx]-distances[idx-1]))
def tp_track(route,d,sign=1):
 p=tp_coords(route,d)
 p.z=sum(tp_coords(route,d+a).z*w for a,w in [(-.301,.1),(-.156,.219),(0,.362),(.156,.219),(.301,.1)])
 q=tp_coords(route,d+sign*1.603)-tp_coords(route,d-sign*.331)
 return p,math.atan2(q.y,q.x),math.atan2(q.z,q.xy.length)
def tp_floor(bvh,p,deep=False):
 if bvh is None:return p.copy()
 for xy in [(0,0),(.089,0),(-.089,0),(0,.089),(0,-.089)]:
  q=p+Vector((xy[0],xy[1],.284))
  floor,normal,_,_=bvh.ray_cast(q,Vector((0,0,-1)),14.22 if deep else .631)
  if floor!=None and abs(normal.z)>.591:
   return Vector((p.x,p.y,floor.z))
 return None
def tp_step(bvh,p,d,head=1.682):
 # swept shoulder and body checks before snapping feet to an allowed floor
 if not bvh:return p+d
 if d.length<.0001:return p
 unit=d.normalized()
 for h in (.307,.709,1.077,head):
  for off in (-.145,.145):
   q=p+Vector((-off*unit.y,off*unit.x,h))
   if bvh.ray_cast(q,unit,d.length+(.017 if h<.42 else .17))[0]!=None:return p
 new=tp_floor(bvh,p+d)
 if new is None:return p
 if abs(new.z-p.z)>.28:return p
 if bvh.ray_cast(new+Vector((0,0,.319)),Vector((0,0,1)),head-.122)[0]!=None:return p
 return new
def tp_orient(reg,pos,yaw,pitch):
 fwd=Vector((math.cos(yaw)*math.cos(pitch),math.sin(yaw)*math.cos(pitch),math.sin(pitch)))
 reg.view_perspective='PERSP'
 reg.view_rotation=fwd.to_track_quat('-Z','Y')
 reg.view_distance=.012
 reg.view_location=pos+fwd*.012
def tp_area(context):
 if context.area and context.area.type=='VIEW_3D':return context.area
 return next((a for a in context.screen.areas if a.type=='VIEW_3D'),None)
def tp_cameras():
 return sorted([o for o in bpy.context.scene.objects if o.type=='CAMERA' and o.name[:2].isdigit()],key=lambda o:int(o.name.split(' ')[0]) if o.name.split(' ')[0].isdigit() else 999)
TP_FILM='Film • After the rain'
TP_LOCAL='Walk • Parliament Street'
def tp_takes(cam):
 source=cam.get('shots','[]') if cam else '[]'
 key=('shot',source)
 if key not in TP_CACHE:TP_CACHE[key]=json.loads(source)
 return TP_CACHE[key]
def tp_section(s):
 if not s.camera:return None
 if s.camera.name==TP_LOCAL:return 13,1,240,1,'Parliament Street'
 if s.camera.name!=TP_FILM:return None
 return next(((i,*c) for i,c in enumerate(tp_takes(s.camera),1) if c[0]<=s.frame_current<=c[1]),None)
def tp_frame(s,*extra):
 # Registered only by the local launcher or by running the packed text.
 # Ordinary still cameras and unrelated files never inherit the film weather.
 if not hasattr(s,'thames') or not s.thames.follow_sky or s!=bpy.context.scene:return
 if 'Grid' not in s:return
 shot=tp_section(s)
 if shot and shot[3]!=s.get('Weather'):weather(shot[3])
def tp_follow(self,ctx):
 if self.follow_sky and ctx:tp_frame(ctx.scene)
def tp_skyres(self,ctx):
 key='kloppenheim_07_puresky_'+('8k' if self.hires_sky else 'hdri')+'.hdr'
 image=bpy.data.images.get(key)
 w=next((w for w in bpy.data.worlds if w.name.startswith('4  •')),None)
 if image and w:
  env=next((n for n in w.node_tree.nodes if n.type=='TEX_ENVIRONMENT'),None)
  if env:env.image=image
def tp_getsky(self):return max(0,min(5,int(self.id_data.get('Weather',1))-1))
def tp_setsky(self,n):
 if self.follow_sky:self.follow_sky=False
 weather(int(n)+1)
def tp_leave_takes(s):
 if not s.get('thames_range'):return
 lo,hi=s['thames_range']
 del s['thames_range']
 s.frame_start=lo;s.frame_end=hi
 if s.frame_current>hi or s.frame_current<lo:s.frame_set(lo)
def tp_restore_gate(s):
 if 'thames_gate' not in s:return
 r=s.render
 r.resolution_x,r.resolution_y,r.resolution_percentage=s['thames_gate']
 del s['thames_gate']
def tp_open_take(ctx,name,frame=1):
 s=ctx.scene;cam=bpy.data.objects.get(name)
 if not cam:return False
 tp_restore_gate(s)
 if not s.get('thames_range'):s['thames_range']=[s.frame_start,s.frame_end]
 s.camera=cam;s.frame_start=1;s.frame_end=240 if name==TP_LOCAL else 1584
 s.thames.follow_sky=True
 s.frame_set(max(1,min(s.frame_end,frame)));tp_frame(s)
 a=tp_area(ctx)
 if a:a.spaces.active.region_3d.view_perspective='CAMERA';a.tag_redraw()
 return True
def tp_select_path(self,ctx):
 self.fraction=100 if self.reverse else 0
def tp_nearest(p,chosen=None):
 tracks=tp_paths()
 best=(float('inf'),0,0)
 for i,(d,v) in enumerate(tracks):
  if chosen and i!=chosen-1:continue
  if i==13 and not chosen:continue
  j=min(range(len(v)),key=lambda k:(v[k]-p).length_squared)
  best=min(best,((v[j]-p).length,i+1,d[j]))
 return best
def tp_landmark(n,d):
 points=TP_MARKS[n-1]
 return next((text for m,text in reversed(points) if m<=d),points[0][1])
TP_MARKS=[
 [(0,'伦敦眼'),(85,'女王步道'),(141,'郡政厅'),(278,'东岸石阶'),(303,'西敏桥'),(541,'西岸桥头'),(616,'伊丽莎白塔'),(680,'桥街'),(747,'议会广场')],
 [(0,'西敏桥'),(193,'南岸石阶'),(230,'郡政厅'),(353,'女王步道'),(453,'伦敦眼'),(525,'禧年花园'),(749,'金禧桥南阶'),(837,'南岸中心'),(901,'皇家节日音乐厅')],
 [(0,'南岸步道'),(36,'金禧桥'),(263,'17A.2 观景处'),(357,'北岸石阶'),(393,'堤岸站'),(453,'维多利亚堤岸'),(563,'泰伯恩码头'),(640,'餐船泊位'),(786,'白厅花园'),(937,'西敏码头'),(1052,'桥头石阶'),(1088,'西敏桥')],
 [(0,'伊丽莎白塔'),(49,'桥街'),(100,'议会广场'),(223,'西敏寺北廊'),(335,'广场西侧'),(433,'广场北侧'),(497,'议会街'),(613,'国王查理街口'),(706,'白厅大街')],
 [(0,'登船入口'),(36,'西行栈桥'),(92,'滑铁卢浮码头'),(168,'回岸栈桥'),(237,'花园入口')],
 [(0,'西敏桥北阶'),(61,'售票处'),(97,'西敏浮码头'),(145,'堤岸步道')],
 [(0,'西敏寺北门'),(72,'布罗德圣殿街'),(158,'西敏寺西门')],
 [(0,'白厅西侧'),(111,'骑兵卫队拱廊'),(163,'阅兵场')],
 [(0,'议会街口'),(37,'国王查理街'),(177,'圣詹姆斯公园一侧')],
 [(0,'白厅东侧'),(57,'宴会厅'),(107,'骑兵卫队街口')],
 [(0,'地铁入口'),(43,'桥街拱廊'),(130,'议会街东侧'),(207,'德比门街角'),(310,'白厅东侧')],
 [(0,'餐船入口'),(22,'露天甲板'),(61,'北侧跳板')],
 [(0,'泰伯恩石阶'),(29,'河畔平台'),(57,'上层平台')],
 [(0,'01  金禧桥 17A.2'),(62,'北岸石阶'),(99,'堤岸站'),(156,'维多利亚堤岸'),(259,'泰伯恩码头'),(339,'餐船泊位'),(487,'白厅花园'),(644,'西敏码头'),(750,'桥头石阶'),(791,'西敏桥'),(825,'02  西敏桥观景处'),(889,'西敏桥'),(1038,'南岸石阶'),(1084,'郡政厅'),(1195,'03  女王步道'),(1288,'伦敦眼')]]
def tp_pass(route,d,sign,focus=False):
 p,yaw,pitch=tp_track(route,d,sign)
 pitch=.055+pitch*.612
 if focus and sign==1:
  for station,target,radius in [(0.,(-236.75,-505.75,30.),10.63),(843.6314,(112,-139,31),21.634),(1220.7543,(-196,-404,21),26.41),(1342.60,(102.31,-56.93,75.18),13.48)]:
   t=min(1.,abs(d-station)/radius)
   if t>=1:continue
   w=1-t*t*(3-2*t)
   x,y,z=Vector(target)-p;z-=1.68
   angle=math.atan2(y,x)
   yaw+=w*((angle-yaw+math.pi)%(2*math.pi)-math.pi)
   pitch+=w*(math.atan2(z,math.hypot(x,y))+.054-pitch)
 return p,yaw,pitch
def tp_setcamera(self,ctx):
 cam=next((o for o in tp_cameras() if o.name==self.cam),None)
 if cam:
  tp_restore_gate(ctx.scene)
  ctx.scene.camera=cam;tp_leave_takes(ctx.scene)
  a=tp_area(ctx)
  if a:
   view=a.spaces.active;view.region_3d.view_perspective='CAMERA';view.region_3d.view_camera_zoom=7
   if view.show_region_ui:
    sidebar=next((r for r in a.regions if r.type=='UI'),None)
    view.region_3d.view_camera_offset=(min(.161,.401*sidebar.width/max(a.width,1)),0) if sidebar else (0,0)
   a.tag_redraw()
CAMERAS=[(o.name,o.name,'') for o in tp_cameras()]
class THAMES_PG_controls(PropertyGroup):
 sky:EnumProperty(items=TP_WEATHER,name='天空',get=tp_getsky,set=tp_setsky)
 hires_sky:BoolProperty(name='蓝调 8K 天空',default=False,update=tp_skyres,description='更清楚的星点和云层，会额外占用显存。关闭恢复 4K 天空')
 follow_sky:BoolProperty(name='随分镜切换天气',default=True,update=tp_follow)
 path:EnumProperty(items=TP_ROUTES,name='路线',update=tp_select_path)
 reverse:BoolProperty(name='反向',default=False,description='从选定里程向起点走，勾选时先定位至终点',update=tp_select_path)
 cam:EnumProperty(items=CAMERAS,name='镜头',update=tp_setcamera)
 pace:FloatProperty(name='速度 m/s',default=1.56,min=.3,max=31)
 height:FloatProperty(name='视线 m',default=1.682,min=1,max=2.15)
 fraction:FloatProperty(name='出发位置 %',default=0,min=0,max=100,precision=1)
 animate:BoolProperty(name='漫游时播放动画',default=False)
class THAMES_OT_explore(Operator):
 bl_idname='thames.explore';bl_label='泰晤士河漫游';bl_options={'BLOCKING'}
 mode:EnumProperty(items=TP_MODES)
 def invoke(self,ctx,event):
  a=tp_area(ctx)
  if a is None:self.report({'ERROR'},'请在三维视图中启动');return {'CANCELLED'}
  reg=next(r for r in a.regions if r.type=='WINDOW')
  self.area=a;self.region=reg;self.view=a.spaces.active;self.rv=self.view.region_3d
  self.win=ctx.window;self.sc=ctx.scene
  self.ui_state=(self.view.show_region_ui,self.view.show_region_toolbar,self.view.show_gizmo)
  self.view.show_region_ui=False;self.view.show_region_toolbar=False;self.view.show_gizmo=False
  self.opt=self.sc.thames;self.eyes=self.opt.height;self.rate=self.opt.pace
  self.down=set();self.pause=False;self.fly=self.mode=='FLY';self.guide=self.mode=='FOLLOW';self.look=False;self.hold=False
  self.sign=-1 if self.opt.reverse else 1;self.focus=self.opt.path=='14'
  self.route=tp_paths()[int(self.opt.path)-1];self.d=self.opt.fraction*.01*self.route[0][-1]
  self.bvh=tp_collider() if not self.guide else None
  if self.mode in ('START','FOLLOW'):
   self.p,self.yaw,self.pitch=tp_pass(self.route,self.d,self.sign,self.focus)
  else:
   if self.rv.view_perspective=='CAMERA':
    mat=self.sc.camera.matrix_world;rot=mat.to_quaternion();point=mat.translation
   else:
    rot=self.rv.view_rotation;point=self.rv.view_location+rot@Vector((0,0,self.rv.view_distance))
   self.p=point-Vector((0,0,self.eyes));q=rot@Vector((0,0,-1))
   self.yaw=math.atan2(q.y,q.x);self.pitch=math.asin(max(-1,min(1,q.z)))
   if not self.fly:
    ground=tp_floor(self.bvh,self.p,True)
    if ground is None:self.fly=True
    else:self.p=ground
  self.view.lens=28.;self.view.clip_start=.046;self.view.clip_end=32000.
  self.cz=self.p.z;self.last=time.monotonic();self.epoch=self.last;self.running_time=0;self.firstframe=self.sc.frame_current
  self.timer=ctx.window_manager.event_timer_add(1/45,window=ctx.window)
  self.cx=reg.x+reg.width//2;self.cy=reg.y+reg.height//2
  self.simulated=bpy.app.driver_namespace.get("TP_SIMULATED",False)
  if not self.simulated:self.win.cursor_modal_set('NONE');self.win.cursor_warp(self.cx,self.cy)
  ctx.window_manager.modal_handler_add(self);self.apply_view();return {'RUNNING_MODAL'}
 def apply_view(self):
  tp_orient(self.rv,self.p.xy.to_3d()+Vector((0,0,self.cz+self.eyes)),self.yaw,self.pitch)
  detail=('路线 %s   %s  %.0f / %.0f m'%(self.opt.path,tp_landmark(int(self.opt.path),self.d),self.d,self.route[0][-1]) if self.guide else '飞行' if self.fly else '步行')
  detail+='    %03d°   %.1f m/s'%(round((90-math.degrees(self.yaw))%360)%360,self.rate*(3.61 if self.fly else 1))
  self.area.header_text_set('  THAMES   '+detail+('  • 暂停' if self.pause else '')+'     WASD  移动   Shift 加速   空格 暂停   鼠标 环视   R 回正   F 飞行   Q/E 高度   1–6 天气   Esc 退出')
  self.area.tag_redraw()
 def finish_walk(self,ctx):
  if not self.simulated:self.win.cursor_modal_restore()
  try:
   self.view.show_region_ui,self.view.show_region_toolbar,self.view.show_gizmo=self.ui_state
   self.area.header_text_set(None);self.area.tag_redraw()
  except ReferenceError:pass
  if self.timer:ctx.window_manager.event_timer_remove(self.timer);self.timer=None
  if self.guide:
   end=self.d>=self.route[0][-1]-.1 if self.sign>0 else self.d<.1
   self.opt.fraction=(0 if self.sign>0 else 100) if end else 100*self.d/self.route[0][-1]
  return {'FINISHED'}
 def cancel(self,ctx):self.finish_walk(ctx)
 def detach(self):
  if self.guide:self.guide=False;self.bvh=tp_collider()
 def modal(self,ctx,event):
  k=event.type
  if k in {'ESC','RET','NUMPAD_ENTER','RIGHTMOUSE','WINDOW_DEACTIVATE'}:return self.finish_walk(ctx)
  if event.value=='PRESS':
   self.down.add(k)
   if k=='SPACE':self.pause=not self.pause
   if k=='R':self.look=False
   if k in ('ONE','TWO','THREE','FOUR','FIVE','SIX'):self.opt.sky=str(1+('ONE','TWO','THREE','FOUR','FIVE','SIX').index(k))
   if k in ('W','A','S','D'):self.detach();self.pause=False
   if k=='F':
    self.detach();self.fly=not self.fly
    if not self.fly:
     q=tp_floor(self.bvh,self.p,True)
     if q is None:self.fly=True
     else:self.p=q
   if k in ('WHEELUPMOUSE','WHEELDOWNMOUSE'):self.rate=min(37,max(.27,self.rate*(1.23 if k=='WHEELUPMOUSE' else .813)))
  elif event.value=='RELEASE':self.down.discard(k)
  if k=='MOUSEMOVE':
   dx=event.mouse_x-self.cx;dy=event.mouse_y-self.cy
   if not self.simulated and abs(dx)+abs(dy)>0 and time.monotonic()-self.epoch>.185:
    self.look=True;self.yaw-=dx*.00282;self.pitch=min(1.536,max(-1.536,self.pitch+dy*.00282))
    self.win.cursor_warp(self.cx,self.cy)
  if k=='TIMER':
   t=time.monotonic();dt=min(.136,t-self.last);self.last=t
   speed=self.rate*(3.5 if 'LEFT_SHIFT' in self.down or 'RIGHT_SHIFT' in self.down else 1)
   if self.guide:
    if not self.pause:self.d=min(self.route[0][-1],max(0.,self.d+self.sign*dt*speed))
    self.p,yaw,pitch=tp_pass(self.route,self.d,self.sign,self.focus)
    if not self.look:
     delta=(yaw-self.yaw+math.pi)%(2*math.pi)-math.pi
     self.yaw+=delta*(1-math.exp(-dt*5.61))
     self.pitch+=(pitch-self.pitch)*(1-math.exp(-dt*4.936))
    if (self.d>=self.route[0][-1] and self.sign==1) or (self.d<=0 and self.sign==-1):self.pause=True
   elif not self.pause:
    f=Vector((math.cos(self.yaw),math.sin(self.yaw),0))
    r=Vector((f.y,-f.x,0))
    d=(('W' in self.down)-('S' in self.down))*f+(('D' in self.down)-('A' in self.down))*r
    if self.fly:
     d.z=('E' in self.down)-('Q' in self.down)+math.sin(self.pitch)*(('W' in self.down)-('S' in self.down))
     self.p+=d.normalized()*speed*dt*3.61
    elif d.length>.01:
     n=max(1,math.ceil(speed*dt/.113));d=d.normalized()*speed*dt/n
     for j in range(n):self.p=tp_step(self.bvh,self.p,d,self.eyes)
   self.cz+=(self.p.z-self.cz)*(1-math.exp(-dt*12.481))
   if self.opt.animate and not self.pause:
    self.running_time+=dt
    fr=(self.firstframe-self.sc.frame_start+int(self.running_time*self.sc.render.fps/self.sc.render.fps_base))%max(1,self.sc.frame_end-self.sc.frame_start+1)+self.sc.frame_start
    if fr!=self.sc.frame_current:self.sc.frame_set(fr)
   self.apply_view()
  return {'RUNNING_MODAL'}

def tp_col(prefix):return next((c for c in bpy.data.collections if c.name.startswith(prefix)),None)
def tp_motion_sources(key):
 # Freeze motion by class, including dependencies outside the 3D object's collection.
 sources=[]
 if key in ('EYE','DIAL'):
  c=tp_col('42 ' if key=='EYE' else '51 ')
  sources=list(c.objects) if c else []
  if key=='EYE' and tp_col('43 '):sources+=list(tp_col('43 ').objects)
 if key in ('WIND','WATER'):
  for o in bpy.data.objects:
   if o.type!='MESH':continue
   ks=o.data.shape_keys
   if ks and ks.key_blocks[0].name==('Still tide' if key=='WATER' else 'Calm'):sources.append(ks)
   if key=='WATER' and o.name.startswith('Shear curls'):sources.append(o)
  if key=='WATER':sources.append(bpy.data.materials['Water'].node_tree)
 for name,_,prefix in TP_MORE:
  if key!=name:continue
  c=tp_col(prefix)
  if c:
   for ob in c.all_objects:
    sources.append(ob)
    if ob.type=='MESH' and ob.data.shape_keys:sources.append(ob.data.shape_keys)
 return set(sources)
def tp_play(ctx,key,wanted):
 for src in tp_motion_sources(key):
  ad=src.animation_data
  if not ad:continue
  for fc in ad.drivers:fc.mute=not wanted
  if ad.action:
   for fc in ad.action.fcurves:fc.mute=not wanted
  src.update_tag()
 ctx.scene['motion_'+key]=wanted
 ctx.scene.frame_set(ctx.scene.frame_current)
class THAMES_OT_layer(Operator):
 bl_idname='thames.layer';bl_label='独立显示或暂停';bl_options={'UNDO'}
 key:StringProperty()
 def execute(self,ctx):
  if self.key in {k for k,n in TP_ANIM}:tp_play(ctx,self.key,not ctx.scene.get('motion_'+self.key,True))
  else:
   c=tp_col(self.key)
   if c:
    hidden=not c.hide_render;c.hide_viewport=hidden;c.hide_render=hidden
    if self.key in ('80 ','82 ') and tp_col('97 '):
     stub='Preview • '+('plane' if self.key=='80 ' else 'garden')
     for ob in tp_col('97 ').objects:
      if ob.name.startswith(stub):ob.hide_viewport=hidden
  return {'FINISHED'}
def tp_optix(scene):
 pr=bpy.context.preferences.addons.get('cycles')
 if not pr:return
 devices=pr.preferences
 for backend in ['OPTIX','CUDA','HIP','METAL','ONEAPI']:
  try:
   devices.compute_device_type=backend;devices.refresh_devices()
   if any(d.type==backend for d in devices.devices):
    for d in devices.devices:d.use=(d.type==backend)
    scene.cycles.device='GPU';return
  except (AttributeError,TypeError,RuntimeError):continue
 scene.cycles.device='CPU'
def tp_preview(ctx,quick):
 if ctx.scene.get('Preview batches'):
  tp_col('97 ').hide_viewport=not quick
  for ob in bpy.data.objects:
   if ob.get('LOD field') and ob.hide_viewport!=quick:ob.hide_viewport=quick
 for tree in bpy.data.node_groups:
  if tree.get('London preview'):
   toggle=tree.nodes.get('Viewport • enabled')
   if toggle and toggle.boolean!=quick:toggle.boolean=quick
 a=tp_area(ctx)
 if a:a.spaces.active.shading.type='SOLID';a.spaces.active.shading.color_type='MATERIAL';a.spaces.active.overlay.show_overlays=False
 if a:
  a.spaces.active.shading.show_cavity=not quick
 if not any(tree.get('London preview') for tree in bpy.data.node_groups):
  for c in bpy.data.collections:
   if c.name.startswith(('30f ','Trees • L2','30e ','Window L1','Ground scatter','32   Distant')):c.hide_viewport=quick
 ctx.scene['Quick view']=quick
class THAMES_OT_find(Operator):
 bl_label='搜索机位   /   编号或英文地名';bl_idname='thames.find'
 bl_property='pick'
 pick:EnumProperty(items=CAMERAS,name='镜头')
 def invoke(self,ctx,event):
  ctx.window_manager.invoke_search_popup(self)
  return {'RUNNING_MODAL'}
 def execute(self,ctx):
  ctx.scene.thames.cam=self.pick
  return {'FINISHED'}
class THAMES_OT_bookmark(Operator):
 bl_idname='thames.bookmark';bl_label='保存当前透视到漫游相机';bl_options={'UNDO'}
 def execute(self,ctx):
  a=tp_area(ctx)
  if not a:return {'CANCELLED'}
  view=a.spaces.active;r=view.region_3d
  if r.view_perspective!='PERSP':
   self.report({'INFO'},'请先在三维视图漫游，按 Esc 后再点取景')
   return {'CANCELLED'}
  s=ctx.scene
  title='Walk • Personal viewpoint'
  cam=bpy.data.objects.get(title)
  if cam is None:
   cam=bpy.data.objects.new(title,bpy.data.cameras.new(title))
   collection=tp_col('00 ') or s.collection
   collection.objects.link(cam)
  cam.matrix_world=r.view_matrix.inverted()
  cam.data.lens=max(8.,view.lens*.503);cam.data.clip_start=.046;cam.data.clip_end=32000
  tp_restore_gate(s)
  s.camera=cam;tp_leave_takes(s);r.view_perspective='CAMERA';r.view_camera_zoom=4
  self.report({'INFO'},'视角保存在 Walk • Personal viewpoint，可按 F12 出图')
  return {'FINISHED'}
class THAMES_OT_quality(Operator):
 bl_idname='thames.quality';bl_label='视口与出图配置'
 mode:StringProperty()
 def execute(self,ctx):
  s=ctx.scene
  if self.mode in ('QUICK','FULL'):tp_preview(ctx,self.mode=='QUICK')
  elif self.mode.startswith('AT_'):
   s.thames.cam=next(c.name for c in tp_cameras() if c.name.startswith(self.mode[3:]+' |'))
  elif self.mode=='LENS':
   a=tp_area(ctx)
   if a:a.spaces.active.region_3d.view_perspective='CAMERA'
  elif self.mode=='NEAR':
   a=tp_area(ctx)
   if not a:return {'CANCELLED'}
   r=a.spaces.active.region_3d
   q=s.camera.matrix_world.translation.copy() if r.view_perspective=='CAMERA' and s.camera else r.view_location+r.view_rotation@Vector((0.,0.,r.view_distance))
   q.z-=s.thames.height
   gap,num,d=tp_nearest(q)
   s.thames.path=str(num);s.thames.fraction=100.*d/tp_paths()[num-1][0][-1]
   self.report({'INFO'},'已定位至路线 %02d  ·  %.1f m  ·  相距 %.1f m，点从此处走或自动沿线'%(num,d,gap))
  elif self.mode in ('CLIP','STREET','PREV','NEXT'):
   frame=1;cam=TP_LOCAL if self.mode=='STREET' else TP_FILM
   if self.mode in ('PREV','NEXT'):
    takes=tp_takes(bpy.data.objects.get(cam))
    shot=tp_section(s)
    if takes and shot:frame=takes[(shot[0]+(-2 if self.mode=='PREV' else 0))%len(takes)][0]
   if not tp_open_take(ctx,cam,frame):self.report({'WARNING'},'当前文件没有此动画相机');return {'CANCELLED'}
  else:
   tp_restore_gate(s);tp_optix(s)
   s.render.engine='CYCLES';quality=self.mode=='PRINT'
   s.render.resolution_x=3840 if quality else 1280;s.render.resolution_y=2160 if quality else 720;s.render.resolution_percentage=100
   s.cycles.samples=192 if quality else 12;s.cycles.use_denoising=True;s.cycles.max_bounces=7 if quality else 4
   s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.0115 if quality else .056
   s.cycles.adaptive_min_samples=12 if quality else 6
   s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16' if quality else '8'
   s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=False
   s.cycles.use_auto_tile=quality
   if quality:s.cycles.tile_size=2048
   self.report({'INFO'},'按 F12 渲染  /  '+('3840 × 2160' if quality else '1280 × 720'))
  return {'FINISHED'}
class THAMES_PT_base(Panel):
 bl_label='THAMES   /   伦敦';bl_idname='THAMES_PT_base'
 bl_space_type='VIEW_3D';bl_region_type='UI';bl_category='London'
 def draw(self,ctx):
  l=self.layout;s=ctx.scene;props=s.thames
  l.prop(props,'sky',text='')
  if props.sky=='4' and bpy.data.images.get('kloppenheim_07_puresky_8k.hdr'):l.prop(props,'hires_sky',text='高分辨率天空  ·  8K')
  r=l.row(align=True)
  for n,t in [('01','金禧桥'),('02','西敏桥'),('03','女王步道')]:r.operator('thames.quality',text=t).mode='AT_'+n
  l.operator('thames.find',text=s.camera.name if s.camera else '搜索镜头',icon='VIEWZOOM')
  r=l.row(align=True);r.operator('thames.quality',text='回相机',icon='CAMERA_DATA').mode='LENS';r.operator('thames.quality',text='主片 66s').mode='CLIP';r.operator('thames.quality',text='街角 10s').mode='STREET'
  l.separator()
  if s.camera and s.camera.name in (TP_FILM,TP_LOCAL):
   part=tp_section(s)
   r=l.row(align=True)
   if s.camera.name==TP_FILM:r.operator('thames.quality',text='',icon='TRIA_LEFT').mode='PREV'
   if part:r.label(text='%02d   %s'%(part[0],part[4].replace('    ',' ')))
   if s.camera.name==TP_FILM:r.operator('thames.quality',text='',icon='TRIA_RIGHT').mode='NEXT'
   l.prop(props,'follow_sky',text='随分镜切换天气')
  num=int(props.path)
  if bpy.data.texts.get('Walk paths.json'):
   total=tp_paths()[num-1][0][-1];d=total*props.fraction*.01
   r=l.row(align=True);r.prop(props,'path',text='');r.operator('thames.quality',text='',icon='PIVOT_CURSOR').mode='NEAR'
   r=l.row(align=True);r.prop(props,'fraction',text='里程 %',slider=True);r.prop(props,'reverse',toggle=True)
   l.label(text='%s   ·   %.0f / %.0f m'%(tp_landmark(num,d),d,total),icon='TRACKING')
  else:l.label(text='请从最终版本打开漫游路径')
  l.prop(props,'pace');l.prop(props,'height')
  l.prop(props,'animate')
  r=l.row(align=True);r.operator('thames.explore',text='从此处走',icon='ORIENTATION_LOCAL').mode='START';r.operator('thames.explore',text='自动沿线',icon='PLAY').mode='FOLLOW'
  r=l.row(align=True);r.operator('thames.explore',text='当前视角步行').mode='FREE';r.operator('thames.explore',text='自由飞行').mode='FLY'
  l.label(text='WASD  •  鼠标环视  •  Shift 加速')
  l.label(text='空格暂停  •  R 回正  •  Esc 退出')
  l.label(text='1–6 天气  •  F 飞行  •  Q / E 升降')
  l.operator('thames.bookmark',text='漫游后用当前视角取景',icon='VIEW_CAMERA')
  l.separator()
  r=l.row(align=True)
  for key,name in [('QUICK','轻量视口'),('FULL','完整视口')]:r.operator('thames.quality',text=name).mode=key
  r=l.row(align=True)
  for key,name in [('DRAFT','720p 试拍'),('PRINT','4K 出图')]:r.operator('thames.quality',text=name).mode=key
  l.label(text='F12  /  Cycles  ·  AgX')
TP_REF_NAMES={'Lon9':'金禧桥','Sight05':'西敏桥','Sight10':'河岸 Ⅰ','Sight08':'河岸 Ⅱ','Sight07':'河岸 Ⅲ','Sight09':'水上视角','Court06':'白厅宫苑'}
class THAMES_OT_match(Operator):
 bl_idname='thames.match';bl_label='匹配实景相机'
 bl_description='载入实景估算视角并按照片的像素尺寸取景。回到编号镜头时恢复原输出尺寸'
 source:StringProperty()
 def execute(self,ctx):
  s=ctx.scene;r=s.render
  if self.source=='RESTORE':
   tp_restore_gate(s)
   return {'FINISHED'}
  cam=next((o for o in s.objects if o.type=='CAMERA' and o.get('Reference')==self.source),None)
  if not cam:return {'CANCELLED'}
  if 'thames_gate' not in s:s['thames_gate']=[r.resolution_x,r.resolution_y,r.resolution_percentage]
  r.resolution_x,r.resolution_y=cam['Source pixels'];r.resolution_percentage=100
  s.camera=cam;tp_leave_takes(s)
  a=tp_area(ctx)
  if a:
   view=a.spaces.active
   view.region_3d.view_perspective='CAMERA';view.region_3d.view_camera_zoom=3
   if view.show_region_ui:
    sidebar=next((w for w in a.regions if w.type=='UI'),None)
    view.region_3d.view_camera_offset=(min(.161,.401*sidebar.width/max(a.width,1)),0) if sidebar else (0,0)
   a.tag_redraw()
  self.report({'INFO'},'refs/'+self.source+'.jpg   ·   %d × %d'%(r.resolution_x,r.resolution_y))
  return {'FINISHED'}
class THAMES_PT_photos(Panel):
 bl_label='实景机位 / Field';bl_idname='THAMES_PT_photos'
 bl_parent_id='THAMES_PT_base';bl_space_type='VIEW_3D';bl_region_type='UI';bl_category='London';bl_options={'DEFAULT_CLOSED'}
 @classmethod
 def poll(cls,ctx):return bool(ctx.scene.get('Landmark pass',0)>=13)
 def draw(self,ctx):
  l=self.layout;s=ctx.scene;cam=s.camera
  selected=cam.get('Reference','') if cam else ''
  for i,(k,n) in enumerate(TP_REF_NAMES.items()):
   if not i%2:r=l.row(align=True)
   r.operator('thames.match',text=n,depress=selected==k).source=k
  if selected:
   l.label(text='refs/'+selected+'.jpg   ·  %.2f mm'%cam.data.lens)
   l.label(text='拟合 %.1f px   ·  附加点 %.1f px'%(cam['Fit px'],cam['Additional points px']))
  if 'thames_gate' in s:l.operator('thames.match',text='恢复输出尺寸',icon='BACK').source='RESTORE'
  l.label(text='按原图比例取景，切回编号镜头复原')
  l.label(text='离线对照   docs / 视线校核.html')
class THAMES_PT_layers(Panel):
 bl_options={'DEFAULT_CLOSED'}
 bl_label='动态 / 分层控制';bl_idname='THAMES_PT_layers'
 bl_parent_id='THAMES_PT_base';bl_space_type='VIEW_3D';bl_region_type='UI';bl_category='London'
 def draw(self,ctx):
  l=self.layout
  l.label(text='视口和最终渲染同步')
  grid=l.grid_flow(columns=2,align=True)
  for key,n in TP_GROUPS:
   c=tp_col(key)
   if c:grid.operator('thames.layer',text=n,icon='HIDE_ON' if c.hide_render else 'HIDE_OFF',depress=not c.hide_render).key=key
  l.label(text='保留模型 · 暂停运动')
  grid=l.grid_flow(columns=2,align=True)
  for key,n in TP_ANIM:
   running=ctx.scene.get('motion_'+key,True)
   grid.operator('thames.layer',text=n,icon='PAUSE' if running else 'PLAY',depress=running).key=key
def tp_material_uv(me,replace=False):
 import numpy as np
 if not me or not len(me.polygons):return False
 layer=me.uv_layers.get('Metres')
 if layer and not replace:return False
 xyz=np.empty(len(me.vertices)*3,'f');ids=np.empty(len(me.loops),'i')
 norm=np.empty(len(me.polygons)*3,'f');ns=np.empty(len(me.polygons),'i')
 me.vertices.foreach_get('co',xyz);me.loops.foreach_get('vertex_index',ids)
 me.polygons.foreach_get('normal',norm);me.polygons.foreach_get('loop_total',ns)
 p=xyz.reshape(-1,3)[ids];n=np.repeat(norm.reshape(-1,3),ns,axis=0)
 side=np.abs(n[:,2])<.69;length=np.maximum(.00001,np.hypot(n[:,0],n[:,1]))
 u=np.where(side,(p[:,1]*n[:,0]-p[:,0]*n[:,1])/length,p[:,0])
 v=np.where(side,p[:,2],p[:,1])
 if layer is None:layer=me.uv_layers.new(name='Metres',do_init=False)
 if layer is None:return False
 layer.data.foreach_set('uv',np.column_stack([u,v]).ravel())
 me.update()
 return True
class THAMES_OT_uv(Operator):
 bl_label='为所选新网格添加米制 UV';bl_idname='thames.metres';bl_options={'REGISTER','UNDO'}
 bl_description='按本地米制坐标投射到 Metres，保留已有的 UV 层。请先应用物体缩放'
 def execute(self,ctx):
  if ctx.mode!='OBJECT':self.report({'INFO'},'请先回到物体模式');return {'CANCELLED'}
  seen=set();count=0;scales=0
  for o in ctx.selected_objects:
   if o.type!='MESH' or o.data in seen or o.data.library or o.library or o.data.uv_layers.get('Metres'):continue
   if any(abs(abs(s)-1.)>.0001 for s in o.matrix_world.to_scale()):scales+=1;continue
   if o.modifiers and o.modifiers[0].type=='NODES':continue
   seen.add(o.data)
   if tp_material_uv(o.data):count+=1
  self.report({'INFO'},'新增 %d 个 Metres 展开   ·   %d 个物体需要先应用缩放'%(count,scales))
  return {'FINISHED'}
def tp_parts():
 c=tp_col('98 ')
 if not c:return []
 return [(ob.name,ob.name,'在三维游标处生成副本') for ob in sorted(c.objects,key=lambda q:q.name) if ob.type=='MESH' and ob.data.polygons]
TP_PARTS=tp_parts()
class THAMES_OT_add(Operator):
 bl_label='查找并插入构件';bl_idname='thames.add_part'
 bl_options={'UNDO'}
 bl_description='从 98 构件库生成网格副本，材质仍共享。放在三维游标，加入 96 集合'
 bl_property='pick'
 pick:EnumProperty(items=TP_PARTS,name='构件')
 def invoke(self,ctx,event):
  ctx.window_manager.invoke_search_popup(self)
  return {'RUNNING_MODAL'}
 def execute(self,ctx):
  if ctx.mode!='OBJECT':self.report({'INFO'},'请先回到物体模式');return {'CANCELLED'}
  s=ctx.scene;src=bpy.data.objects.get(self.pick)
  if not src or src.type!='MESH':return {'CANCELLED'}
  c=tp_col('96 ')
  if c is None:
   c=bpy.data.collections.new('96   Additions • custom');s.collection.children.link(c)
  o=src.copy();o.name='Edit • '+src.name;o.data=src.data.copy()
  o.parent=None;o.hide_render=False;o.hide_viewport=False;o.hide_select=False
  o.animation_data_clear();o.location=s.cursor.location
  c.objects.link(o);o['Library original']=src.name
  for q in ctx.selected_objects:q.select_set(False)
  o.select_set(True);ctx.view_layer.objects.active=o
  self.report({'INFO'},'已在游标处添加  '+o.name)
  return {'FINISHED'}
class THAMES_PT_extend(Panel):
 bl_label='街区扩建 / Edit';bl_idname='THAMES_PT_extend'
 bl_parent_id='THAMES_PT_base';bl_space_type='VIEW_3D';bl_region_type='UI';bl_category='London';bl_options={'DEFAULT_CLOSED'}
 def draw(self,ctx):
  l=self.layout;s=ctx.scene
  l.operator('thames.add_part',text='在游标处插入构件  ·  %d'%len(TP_PARTS),icon='ADD')
  l.operator('thames.metres',text='添加米制 UV  ·  Metres',icon='UV')
  l.label(text='先应用缩放  ·  已有展开会保留')
  l.label(text='分区 96 存放自定义构件')
  l.label(text='游标坐标  ·  英国国家格网')
  p=s.cursor.location
  l.label(text='E %.2f   N %.2f'%(530500+p.x,180000+p.y))
  l.label(text='AOD   %.3f m'%p.z)
class THAMES_MT_menu(Menu):
 bl_label='London  /  泰晤士河';bl_idname='THAMES_MT_menu'
 def draw(self,ctx):
  l=self.layout
  for key,name,desc in TP_MODES:l.operator('thames.explore',text=name).mode=key
  l.separator()
  l.prop(ctx.scene.thames,'path',text='');l.prop(ctx.scene.thames,'sky',text='')
  l.operator('thames.find',text='搜索机位',icon='VIEWZOOM')
  l.separator()
  for key,name in [('QUICK','轻量视口'),('FULL','完整视口'),('PRINT','4K  /  192 采样')]:l.operator('thames.quality',text=name).mode=key
def tp_header(self,ctx):
 if hasattr(ctx.scene,'thames') and 'Grid' in ctx.scene:
  self.layout.menu('THAMES_MT_menu',text='London',icon='WORLD')
TP_CLASSES=(THAMES_PG_controls,THAMES_OT_explore,THAMES_OT_layer,THAMES_OT_find,THAMES_OT_bookmark,THAMES_OT_quality,THAMES_PT_base,THAMES_PT_layers,THAMES_OT_match,THAMES_PT_photos,THAMES_OT_uv,THAMES_OT_add,THAMES_PT_extend,THAMES_MT_menu)
def tp_unregister():
 if tp_frame in bpy.app.handlers.frame_change_pre:bpy.app.handlers.frame_change_pre.remove(tp_frame)
 bpy.types.VIEW3D_HT_header.remove(tp_header)
 if hasattr(bpy.types.Scene,'thames'):del bpy.types.Scene.thames
 for c in reversed(TP_CLASSES):bpy.utils.unregister_class(c)
def tp_register():
 ns=bpy.app.driver_namespace
 if ns.get('thames_unload'):
  try:ns['thames_unload']()
  except Exception:pass
 for c in TP_CLASSES:bpy.utils.register_class(c)
 bpy.types.Scene.thames=bpy.props.PointerProperty(type=THAMES_PG_controls)
 bpy.types.VIEW3D_HT_header.prepend(tp_header)
 if tp_frame not in bpy.app.handlers.frame_change_pre:bpy.app.handlers.frame_change_pre.append(tp_frame)
 ns['thames_unload']=tp_unregister
 ns['thames_tools']={'track':tp_track,'paths':tp_paths,'collider':tp_collider,'floor':tp_floor,'step':tp_step,'pose':tp_orient,'preview':tp_preview,'weather':weather,'play':tp_play,'nearest':tp_nearest,'frame':tp_frame,'section':tp_section,'pass':tp_pass,'uv':tp_material_uv,'sources':tp_motion_sources}
 tp_optix(bpy.context.scene)
 if not bpy.app.background:
  bpy.context.preferences.view.show_splash=False
  attempts=[0]
  def open_london():
   attempts[0]+=1
   for win in bpy.context.window_manager.windows:
    for area in win.screen.areas:
     if area.type=='VIEW_3D':
      view=area.spaces.active
      view.show_region_ui=True;view.show_region_toolbar=False;view.show_gizmo=False
      view.shading.background_type='VIEWPORT';view.shading.background_color=(.254,.311,.39)
      view.shading.show_object_outline=False;view.shading.show_specular_highlight=True
      view.shading.cavity_ridge_factor=.591;view.shading.cavity_valley_factor=.682
      area.tag_redraw()
      r=next((r for r in area.regions if r.type=='UI'),None)
      if r and r.width>10:
       view.region_3d.view_camera_offset=(min(.173,.417*r.width/max(area.width,1)),0)
       view.region_3d.view_camera_zoom=5
      if r and (r.width<10 or r.active_panel_category!='London'):
       try:
        with bpy.context.temp_override(window=win,area=area,region=r):r.active_panel_category='London'
       except (AttributeError,TypeError,RuntimeError):pass
       if attempts[0]<9:return .46
   return None
  bpy.app.timers.register(open_london,first_interval=.46)
 print('THAMES   /  London tools ready',flush=True)
tp_register()

