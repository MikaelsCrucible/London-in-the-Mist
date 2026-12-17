"""Survey reusable prototypes and moving assets. No geometry or render changes."""
import bpy, json, csv, math, sys, os
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data
rows=[]
for c in B.collections:
 if not c.name.startswith(('98 ','21 ','23 ','42 ','43 ','51 ','52 ','70r ','71 ','72 ','75 ','76 ','77 ','78 ','80 ')):continue
 for o in c.objects:
  if o.type!='MESH' or not o.data.polygons:continue
  bb=[Vector(x) for x in o.bound_box]
  centre=sum(bb,Vector())/8.
  def vals(v):return tuple(round(k,4) for k in v)
  rows.append(dict(group=c.name,id=o.name,mesh=o.data.name,parent=o.parent.name if o.parent else '',loc=vals(o.location),rotation=vals(o.rotation_euler),scale=vals(o.scale),centre=vals(centre),extent=vals(o.dimensions),bottom=round(min(x.z for x in bb),4),faces=len(o.data.polygons),uses=o.data.users,keys=bool(o.data.shape_keys),materials=[m.name for m in o.data.materials if m]))
report={'assets':rows,'fonts':[(f.name,f.filepath,int(bool(f.packed_file))) for f in B.fonts],'images':[(i.name,i.source,i.filepath,bool(i.packed_file),len(i.packed_files)) for i in B.images if i.source=='FILE'],'materials':[m.name for m in B.materials]}
(ROOT/'build/kitinfo.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf8')
print('KIT',len(rows),report['fonts'],flush=True)

