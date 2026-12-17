"""Exercise each motion family in isolation in the authoring scene.
Read evaluated RNA values, then freeze the family and advance time again.
"""
import bpy,sys,math,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
src=(ROOT/'scripts/panel.py').read_text(encoding='utf-8-sig') if '--source' in sys.argv else B.texts['London.py'].as_string()
exec(compile(src,'London.py','exec'),{'__name__':'__main__'})
api=bpy.app.driver_namespace['thames_tools']
records={};S.thames.sky='5'
def inspect(key):
 sources=api['sources'](key)
 ids=[]
 for item in sources:
  a=item.animation_data
  if a is None:continue
  fc=list(a.drivers)
  if a.action:fc.extend(a.action.fcurves)
  for ch in fc:
   if ch.data_path:ids.append((item,ch.data_path,ch.array_index,ch))
 def get(f):
  S.frame_set(f)
  state=[]
  for ob,path,i,ch in ids:
   v=ob.path_resolve(path)
   state.append(float(v[i]) if hasattr(v,'__len__') else float(v))
  return state
 def diff(a,b):return sum(int(abs(u-v)>1.e-6) for u,v in zip(a,b))
 a=get(97);b=get(141)
 api['play'](bpy.context,key,False)
 frozen=get(141)
 assert all(ch.mute for _,_,_,ch in ids),key
 c=get(246)
 api['play'](bpy.context,key,True)
 assert all(not ch.mute for _,_,_,ch in ids),key
 resume=get(97)
 details=dict(sources=len(sources),curves=len(ids),motion=diff(a,b),pause_shift=diff(b,frozen),while_paused=diff(frozen,c),resume_mismatch=diff(a,resume))
 print('FAMILY',key,details,flush=True)
 return details
for key in ['EYE','DIAL','WIND','WATER','RAIL','BOAT','BUS','WALK','PEDAL','FLAG','BIRD','RAIN']:records[key]=inspect(key)
(ROOT/'logs'/'motionstate.json').write_text(json.dumps(records,indent=2))

