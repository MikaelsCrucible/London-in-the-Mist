"""Reopen the saved blend with --disable-autoexec, then run this file."""
import bpy
from mathutils import Vector
from pathlib import Path
import json

scene = bpy.context.scene
folder = Path(bpy.data.filepath).parent
meta = json.loads((folder/'route.json').read_text())
tiles = json.loads((folder/'manifest.json').read_text())
assert len(scene.collection.children) == len(tiles['tiles'])
routes = [meta] + ([meta['park']] if 'park' in meta else [])
assert len(scene.timeline_markers) == len(meta['views']) + len(routes)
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
            hit, pos, _, _, surface, _ = scene.ray_cast(deps, Vector((*xy, 60)), (0,0,-1), distance=90)
            if not hit:
                raise ValueError(xy)
            # Look for a real terrain triangle even under a sign, a canopy or the arcade roof.
            while not surface.name.endswith('_ground'):
                hit, pos, _, _, surface, _ = scene.ray_cast(deps, pos-Vector((0,0,.015)), (0,0,-1), distance=90)
                if not hit:
                    raise ValueError(xy)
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
