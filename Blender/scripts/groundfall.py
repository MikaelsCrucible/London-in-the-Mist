"""Seat windrows, gutter litter and garden leaves on actual finished paving.
Uses the walking BVH without the leaf layer, so second passes cannot accumulate vertical drift.
"""
from pathlib import Path
import bpy,bmesh,math,json
import numpy as np
from mathutils import Vector
def settle(ray):
 root=Path(__file__).resolve().parents[1]
 names=('Leaf fall • windrows','Leaf fall and root wells','Autumn • collected plane litter')
 leaf_mats={'Umber','Ochre','Loam','Goldleaf','Olive','Acid','Litter','Bud'}
 report={};up=Vector((0,0,1));down=-up
 for name in names:
  obj=bpy.data.objects.get(name);assert obj,name
  mesh=obj.data
  assert mesh.users==1
  w=obj.matrix_world.copy();inv=w.inverted_safe()
  bm=bmesh.new();bm.from_mesh(mesh);bm.verts.ensure_lookup_table()
  valid={j for j,m in enumerate(mesh.materials) if m.name in leaf_mats}
  assert valid
  visited=set();leaves=[];drop=[];delta=[];gaps=[];height=[];dist=[]
  # Follow connectivity, since wells and guards share a mesh with some litter.
  for f in bm.faces:
   if f.material_index not in valid or f.verts[0].index in visited:continue
   seed=f.verts[0];todo=[seed];points=[]
   while todo:
    v=todo.pop()
    if v.index in visited:continue
    visited.add(v.index);points.append(v)
    todo.extend(e.other_vert(v) for e in v.link_edges if e.other_vert(v).index not in visited)
   assert 5<=len(points)<=15,(name,len(points))
   leaves.append(points)
  for j,leaf in enumerate(leaves):
   orig=[w@u.co for u in leaf]
   z0=min(p.z for p in orig)
   xmid=sum(p.x for p in orig)/len(orig);ymid=sum(p.y for p in orig)/len(orig)
   def floor(x,y):
    hit,n,tag,d=ray(Vector((x,y,z0+.241)),down,.596)
    if hit is not None and abs(n.z)>.58:return hit.z
    return None
   target=None
   # A leaf crossing a kerb is shifted a few centimetres onto one of the two planes.
   for rad,ang in [(0.,0.)]+[(.126,j*.17453+i*math.pi/2) for i in range(4)]:
    dx,dy=rad*math.cos(ang),rad*math.sin(ang)
    probe=floor(xmid+dx,ymid+dy)
    if probe is None:continue
    zs=[floor(p.x+dx,p.y+dy) for p in orig]
    if None in zs:continue
    if max(zs+[probe])-min(zs+[probe])>.036:continue
    if not rad:gaps.append(min(p.z-z for p,z in zip(orig,zs)))
    target=zs;break
   if target is None:drop.extend(leaf);continue
   dist.append(rad)
   # Subtract only the local slope, retaining the asymmetric curling of each blade.
   rise=[min(.038,p.z-z0) for p in orig]
   gap=.00128+.000819*((j*53)%19)/18
   for v,p,z,h in zip(leaf,orig,target,rise):
    final=Vector((p.x+dx,p.y+dy,z+gap+h))
    delta.append(final.z-p.z)
    v.co=inv@final
   height.append(min((w@v.co).z-z for v,z in zip(leaf,target)))
  if drop:bmesh.ops.delete(bm,geom=drop,context='VERTS')
  bm.to_mesh(mesh);bm.free();mesh.update()
  quant=lambda data:[float(round(v,6)) for v in np.percentile(data,[0,5,50,95,100])]
  report[name]=dict(initial=len(leaves),retained=len(height),moved_xy=sum(bool(x) for x in dist),omitted=len(leaves)-len(height),start_gap_samples=len(gaps),start_gap_m=quant(gaps),start_over_4cm=sum(g>.04 for g in gaps),new_gap_m=quant(height),vertex_dz=quant(delta))
  assert min(height)>.001 and max(height)<.0022
  print('AUTUMN',name,report[name],flush=True)
 (root/'logs/fall13.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf8')
 bpy.context.view_layer.update()
