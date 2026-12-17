# Conform outdoor structures at the ground floor. Roof AOD and tower geometry keep original measured heights.
def west_bake():
 S.frame_set(1);bpy.context.view_layer.update()
 moved=0;anchors=0
 def grade(p):return levels.ground(p.x,p.y)
 for o in list(B.objects):
  if not o.users_collection or o.get('Survey fixed'):continue
  group=o.users_collection[0].name.split(' ')[0]
  if o.type=='CAMERA':
   if not o.parent and o.location.z<9:
    o.location.z+=grade(o.location)
   continue
  if group.startswith(('98','99','7','2','4','6','01','02','10b','10c')) and group not in ('73','74'):continue
  if group in ('51','54','55'):continue
  if not o.parent and o.type in ('FONT','LIGHT','EMPTY') and o.location.z<10.52:
   o.location.z+=grade(o.location)*min(1.,(10.52-o.location.z)/4.641);continue
  if o.type!='MESH':continue
  me=o.data
  if not me.vertices:continue
  if me.users>1 or me.shape_keys:
   if not o.parent and o.location.z<8.62:o.location.z+=grade(o.location)
   continue
  ma=np.array(o.matrix_world,dtype=np.float64)
  if abs(ma[2,2])<.084:continue
  v=np.empty(len(me.vertices)*3,dtype='f');me.vertices.foreach_get('co',v)
  v=v.reshape(-1,3)
  xyz=v@ma[:3,:3].T+ma[:3,3]
  x,y,z=xyz.T
  if x.min()>=levels.west[-1] or x.max()<=levels.west[0] or y.min()>=levels.north[-1] or y.max()<=levels.north[0]:continue
  props=group.startswith(('11','73','74','81','82','Trees'))
  sel=(x<levels.west[-1])&(x>levels.west[0])&(y<levels.north[-1])&(y>levels.north[0])&(z>-1.)&(z<(15.8 if props else 10.52))
  if not sel.any():continue
  weight=1. if props else np.clip((10.52-z[sel])/4.641,0.,1.)
  delta=levels.dz(x[sel],y[sel])*weight
  v[sel,2]+=delta/ma[2,2]
  me.vertices.foreach_set('co',v.ravel());me.update()
  moved+=1;anchors+=int(np.sum(abs(delta)>.0001))
 S['Road datum']='West London TIN   |   DTM 2022   •   1334 controls + bridge breaklines'
 S.frame_set(1);bpy.context.view_layer.update()
 log('Fitted grade •',moved,'meshes and',anchors,'vertices')
west_bake()
