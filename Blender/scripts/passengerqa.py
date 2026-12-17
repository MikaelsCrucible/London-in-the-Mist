"""Intersections of the dedicated skin, cloth, hair and collar triangles with vehicle glazing.
This is a mesh-surface test on the shared vehicle masters, independent of their positions.
"""
import bpy,json,numpy as np
from mathutils.bvhtree import BVHTree
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
result={}
for m in bpy.data.meshes:
 if not m.polygons:continue
 materials=[ma.name if ma else '' for ma in m.materials]
 def filt(choices):return [j for j,ma in enumerate(materials) if ma.startswith(tuple(choices))]
 glass=filt(['Triplex','Upper deck','Coach glazing'])
 actor=filt(['Skin ','Hair •','Coat collar','Commuter •','Occupant'])
 if not glass or not actor:continue
 v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v);v=v.reshape(-1,3)
 t=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',t);t=t.reshape(-1,3)
 faces=np.empty(len(t),'i');m.loop_triangles.foreach_get('polygon_index',faces)
 mats=np.empty(len(m.polygons),'i');m.polygons.foreach_get('material_index',mats)
 ids=mats[faces]
 verts=v.tolist()
 def hull(ii):return BVHTree.FromPolygons(verts,t[ii].tolist(),all_triangles=True)
 g=np.isin(ids,glass);a=np.isin(ids,actor);pairs=hull(g).overlap(hull(a))
 out=dict(glazing=int(g.sum()),rider=int(a.sum()),pairs=len(pairs),example=[])
 for gi,ai in pairs[:4]:
  out['example'].append([materials[ids[a][ai]],v[t[a][ai]].mean(axis=0).round(3).tolist()])
 print('SEAT',m.name,out['pairs'],out['example'][:1],flush=True)
 result[m.name]=out
assert result
(ROOT/'logs/seated.json').write_text(json.dumps(result,ensure_ascii=False,indent=1),encoding='utf8')
