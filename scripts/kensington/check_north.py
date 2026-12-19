"""Reopen the Bayswater blend and probe both sides of the inspection path at two heights."""
from collections import defaultdict
import json
from math import ceil,floor
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

scene=bpy.context.scene
folder=Path(bpy.data.filepath).parent
route=json.loads((folder/'route.json').read_text())['bayswater']
scene.frame_set(route['first'])
deps=bpy.context.evaluated_depsgraph_get()
assert scene.camera.name==route['name']
samples=[]
neighbours=defaultdict(list)
for start,end in zip(route['path'],route['path'][1:]):
    a,b=Vector(start),Vector(end)
    steps=ceil((b-a).length/.16)
    for j in range(steps):
        samples.append(a.lerp(b,j/steps))
samples.append(Vector(route['path'][-1]))
for i,xy in enumerate(samples):
    neighbours[floor(xy.x/8),floor(xy.y/8)].append(i)
objects=defaultdict(list)
for obj in scene.objects:
    if obj.type not in ('MESH','FONT') or obj.hide_render:
        continue
    ob=obj.evaluated_get(deps)
    corners=[ob.matrix_world@Vector(q) for q in ob.bound_box]
    xs,ys,_=zip(*corners)
    for x in range(floor((min(xs)-.36)/8),floor((max(xs)+.36)/8)+1):
        for y in range(floor((min(ys)-.36)/8),floor((max(ys)+.36)/8)+1):
            if (x,y) in neighbours:
                objects[x,y].append(ob)

index={}
def hits(obj,point,direction,length):
    if obj.name not in index:
        index[obj.name]=(obj.matrix_world.inverted(),BVHTree.FromObject(obj,deps))
    inv,bvh=index[obj.name]
    # Apply inverse scale to the displacement as well as the test origin.
    delta=inv.to_3x3()@Vector(direction)*length
    return bvh.ray_cast(inv@point,delta.normalized(),delta.length)[0] is not None


bad={}
tests=[(.26,(0,0,1),1.595)]
for h in (.38,1.414):
    tests.extend((h,d,.31) for d in ((0,1,0),(0,-1,0),(1,0,0),(-1,0,0)))
for key,indices in neighbours.items():
    for i in indices:
        xy=samples[i]
        ground=scene.objects['SK_%d_%d_ground'%(floor(xy.x/128),floor(xy.y/128))].evaluated_get(deps)
        point=ground.matrix_world.inverted()@Vector((*xy,80))
        found,p,_,_=ground.ray_cast(point,(0,0,-1),distance=120)
        assert found,xy
        origin=ground.matrix_world@p
        for obj in objects[key]:
            if any(hits(obj,origin+Vector((0,0,h)),direction,d) for h,direction,d in tests):
                bad.setdefault(obj.name,[]).append(tuple(round(c,2) for c in xy))
for name,points in bad.items():
    print(name,len(points),points[0],points[-1])
print('Bayswater:',len(samples),'samples,',len(index),'nearby meshes and lettering')
assert not bad,'Review pedestrian clearances'
