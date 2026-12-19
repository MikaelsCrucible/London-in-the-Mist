"""Run in Blender on a saved studio file. Sample support, body clearance and camera binding."""
import bpy
import sys
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from rail_paths import sample


scene=bpy.context.scene
root=Path(bpy.data.filepath).parent
meta=json.loads((root/'transit.json').read_text())
tracks=json.loads((root/'route.json').read_text())['rail']
for camera in tracks:
    for frame in (camera['first'],camera['last']):
        scene.frame_set(frame)
        assert scene.camera.name==camera['name']
        path=meta['paths'][camera['path']]['points_m']
        p=path[0 if frame==camera['first'] else -1]
        assert (Vector(p)+Vector((0,0,1.59))-scene.camera.location).length<.01
deps=bpy.context.evaluated_depsgraph_get()
# One world-space BVH for the station and its neighbours, including original terrain
# and building shells. Repeated scene ray casts rebuild an unnecessarily wide index.
vertices=[]
triangles=[]
owners=[]
for ob in scene.objects:
    if ob.type not in ('MESH','FONT') or ob.hide_render:
        continue
    obj=ob.evaluated_get(deps)
    mat=obj.matrix_world
    bounds=[mat@Vector(p) for p in obj.bound_box]
    if min(v.x for v in bounds)>-3506 or max(v.x for v in bounds)<-3658:
        continue
    if min(v.y for v in bounds)>-1150 or max(v.y for v in bounds)<-1211:
        continue
    mesh=obj.to_mesh()
    base=len(vertices)
    vertices.extend(mat@v.co for v in mesh.vertices)
    mesh.calc_loop_triangles()
    for t in mesh.loop_triangles:
        triangles.append(tuple(base+i for i in t.vertices))
        owners.append(ob.name)
    obj.to_mesh_clear()

tree=BVHTree.FromPolygons(vertices,triangles,all_triangles=True)
print('Station test index:',len(triangles),'triangles')
def hit(p,d,length):
    pos,_,index,dist=tree.ray_cast(p,d,length)
    return None if pos is None else (owners[index],round(dist,3))


total=0
errors=[]
for name,item in meta['paths'].items():
    bad=[]
    count=0
    for p in sample(item['points_m'],.139):
        count+=1
        p=Vector(p)
        below=hit(p+Vector((0,0,.31)),(0,0,-1),.615)
        if not below:
            bad.append(('gap',tuple(round(v,2) for v in p)))
        for height,d,radius in [(.245,(0,0,1),1.586)]+[(h,d,.224) for h in (.41,1.37)
              for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0))]:
            obs=hit(p+Vector((0,0,height)),d,radius)
            if obs:
                bad.append((obs[0],tuple(round(v,2) for v in p)))
                break
    total+=count
    print(name,count,'positions',len(bad),'failed',Counter(k for k,_ in bad),bad[:3])
    if bad:
        from rail_layout import local
        print('By obstacle, local metres:', {k:tuple(round(v,2) for v in (*local(*p[:2]),p[2]))
            for k,p in bad})
    errors.extend(bad)
print('Station path samples:',total)
assert not errors, 'Check stair/slab openings and overhead clearance'
