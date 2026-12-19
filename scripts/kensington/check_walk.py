"""Reopen the saved blend with --disable-autoexec, then run this file."""
import bpy
from mathutils import Vector
from pathlib import Path
from math import floor
import json

scene = bpy.context.scene
folder = Path(bpy.data.filepath).parent
meta = json.loads((folder/'route.json').read_text())
tiles = json.loads((folder/'manifest.json').read_text())
assert len(scene.collection.children) == len(tiles['tiles'])
routes = [meta] + [meta[key] for key in ('park','imperial','bayswater') if key in meta]
if 'imperial' in meta:
    assert all(mesh.uv_layers.get('Metres') for mesh in bpy.data.meshes if mesh.polygons)
    assert all(im.packed_file for im in bpy.data.images if im.source=='FILE')
    assert {'Imperial • Solar screen','Imperial • Glass atrium','Imperial • Portal',
            'Abdus Salam • glass fins','Queen’s Lawn • blades'} <= set(bpy.data.objects.keys())
    assert sum(obj.type=='LIGHT' for obj in scene.objects)>30
    assert len({obj.data.name for obj in scene.objects if obj.name.startswith('London plane')})==5
    print('Studio mesh, lighting and packed texture checks passed.')
assert len(scene.timeline_markers) == len(meta['views']) + len(routes) + len(meta.get('rail',[]))
for route in routes:
    obj = bpy.data.objects[route.get('name','Station to Queen’s Lawn')]
    scene.frame_set(route['first'])
    assert scene.camera == obj
    deps = bpy.context.evaluated_depsgraph_get()
    bad = []
    for a, b in zip(route['path'], route['path'][1:]):
        n = max(1, round((Vector(a)-Vector(b)).length*2))
        for j in range(n):
            xy = Vector(a).lerp(Vector(b), j/n)
            # Query the owning terrain mesh directly. A step through the decorative
            # arcade floor can skip the underlying terrain where both skins approach.
            key='SK_%d_%d_ground' % (floor(xy.x/128),floor(xy.y/128))
            obj=bpy.data.objects[key].evaluated_get(deps)
            origin=obj.matrix_world.inverted() @ Vector((*xy,60))
            hit,local,_,_=obj.ray_cast(origin,(0,0,-1),distance=90)
            if not hit:
                raise ValueError((xy,key))
            pos=obj.matrix_world @ local
            for direction in [(0,0,1),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0)]:
                blocked, _, _, _, obstacle, _ = scene.ray_cast(
                    deps, pos+Vector((0,0,.28)), direction, distance=1.55 if direction[2] else .28)
                if blocked:
                    bad.append((list(xy),obstacle.name))
                    break
    print('Checked',len(tiles['tiles']),'cells and',route['length'],'m. Obstructions:',len(bad),bad[:10])
    assert not bad
for view in meta['views']:
    scene.frame_set(view['frame'])
    assert scene.camera.name == view['name']
    p=folder/(view['name']+'.png')
    if p.exists():
        assert p.stat().st_size>5000
print('Verified overview and walk camera bindings.')
