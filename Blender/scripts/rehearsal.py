"""Collect occupying volumes for camera rehearsal. Do not move buildings to favour a viewpoint."""
import sys,bpy,json,numpy as np
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from conflicts import mk
B=bpy.data
moving=[r for o in B.objects if o.parent is None and o.users_collection if (r:=mk(o))]
info=[];coords=[]
for mode,name,pts in moving:
 info.append([mode,name]);coords.append(pts)
fixed=[];props=[]
for o in B.objects:
 if o.type!='MESH' or not o.users_collection:continue
 co=o.users_collection[0].name
 if co[:3] not in ['73 ','74 ']:continue
 if not o.modifiers or o.modifiers[0].type!='NODES':continue
 src=next(n for n in o.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value
 m=o.data
 for j,v in enumerate(m.vertices):
  base=m.attributes['size_m'].data[j].vector
  a=m.attributes['bearing'].data[j].vector[2];x,y,z=v.co
  w,h,z1,z2=(5.72,1.34,.01,4.55) if src.name.startswith('New') else (2.494,1.211,0.,1.879) if co[:2]=='73' else (.652,.652,.35,.98) if src.name.startswith('Umbrella') else (.321,.375,.021,1.842)
  fixed.append([x,y,z+z1*base.z,z+z2*base.z,np.cos(a),np.sin(a),w*base.x,h*base.y,np.hypot(w*base.x,h*base.y),1.])
  props.append([co[:2],src.name])
suffix='13' if bpy.context.scene.get('Landmark pass',0)>=13 else ''
if suffix:
 import bakedshot
 bakedshot.record()
np.savez_compressed(ROOT/f'build/extras{suffix}.npz',a=np.stack(coords),b=np.array(fixed))
(ROOT/f'build/extras{suffix}.json').write_text(json.dumps([info,props],ensure_ascii=False),encoding='utf-8')
print('MOTION',len(info),len(props))
