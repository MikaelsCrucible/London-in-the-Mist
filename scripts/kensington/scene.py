"""Run with Blender in background mode, with factory defaults and no input project."""
import json
from math import radians
from pathlib import Path
import sys

import bpy
from mathutils import Vector

PALETTE = {
    'ground': 'DCD2BD', 'green': '90AD8F', 'water': '568F9B', 'road': '717885',
    'walk': 'FFF4DB', 'plaza': 'EDDFCB', 'cycle': '86AFBC', 'roof': 'E3D8C7',
    'wall': 'FAF0E1', 'campus': '31858A', 'brick': '94CBC4', 'landmark': 'CA653E', 'stone': 'EFA374',
}


def main():
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError('Use a fresh background Blender process')
    folder = Path(__file__).resolve().parents[2] / 'build/kensington'
    studio = '--studio' in sys.argv
    north = '--bayswater' in sys.argv
    if north and not studio:
        raise ValueError('Use --studio --bayswater for the separate extended scene')
    gardens = '--gardens' in sys.argv or studio
    detailed = '--walk' in sys.argv or gardens
    directory = folder / ('bayswater' if north else 'studio' if studio else 'gardens' if gardens else 'walk' if detailed else 'tiles')
    if detailed:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from forms import COLORS
        import walk_scene
        PALETTE.update(COLORS)
        if studio:
            import imperial, campus, arcade, metro, albert, lakes, park_edge
            banks = lakes.Banks()
            PALETTE.update(albert.COLORS)
            PALETTE.update(park_edge.COLORS)
            PALETTE['ripple']='648282'
            PALETTE.update(imperial.COLORS)
            PALETTE.update(campus.COLORS)
            PALETTE.update(arcade.COLORS)
            PALETTE.update(metro.COLORS)
        grade = walk_scene.Terrain()
    info = json.loads((directory / 'manifest.json').read_text('utf-8'))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = 'South Kensington'
    scene['credits'] = info['credit']
    scene['origin_bng_m'] = info['origin']
    scene.unit_settings.system = 'METRIC'
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 6
    scene.cycles.max_bounces = 2
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = 1800, 1120
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = 'Standard'
    scene.world = bpy.data.worlds.new('Sky')
    if not scene.world.use_nodes:
        scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value = (.62, .74, .88, 1)
    bg.inputs[1].default_value = .62

    materials = {}
    for key, value in PALETTE.items():
        mat = bpy.data.materials.new(key)
        mat.diffuse_color = [pow(int(value[i:i+2], 16) / 255, 2.2) for i in (0, 2, 4)] + [1]
        if not mat.use_nodes:
            mat.use_nodes = True
        shader = mat.node_tree.nodes.get('Principled BSDF')
        shader.inputs['Base Color'].default_value = mat.diffuse_color
        shader.inputs['Roughness'].default_value = .83
        materials[key] = mat

    cuts = json.loads((directory/'excavation.json').read_text())['tiles'] if studio else {}
    exclude=set()
    if north:
        # Give the bespoke screens priority over the distant perimeter material.
        exclude=set(json.loads((directory/'north.json').read_text())['anchors'])
    for row in info['tiles']:
        key = row['tile']
        data = json.loads((directory / f'{key}.json').read_text('utf-8'))
        if studio:
            banks.flatten(data['ground'])
        if detailed:
            grade.add(data['ground'])
        if key in cuts:
            data['ground'] = cuts[key]
        group = bpy.data.collections.new(key)
        scene.collection.children.link(group)
        if studio:
            rim = park_edge.skyline(data,exclude)
            if rim:
                walk_scene.place(rim, materials)
        n, e, _ = row['ue_center_cm']
        for layer in ('ground', 'buildings'):
            m = data[layer]
            if not m['faces']:
                continue
            mesh = bpy.data.meshes.new(key + '_' + layer)
            # Reuse face corners within the tile while keeping sharp normals.
            verts = list(dict.fromkeys(map(tuple, m['vertices'])))
            lookup = {v: i for i, v in enumerate(verts)}
            faces = [[lookup[tuple(m['vertices'][i])] for i in face] for face in m['faces']]
            mesh.from_pydata([(x-e/100, y-n/100, z) for x, y, z in verts], [], faces)
            if mesh.validate():
                raise ValueError(f'Invalid mesh {mesh.name}')
            palette = sorted(set(m['materials']))
            for name in palette:
                mesh.materials.append(materials[name])
            mesh.polygons.foreach_set('material_index', [palette.index(k) for k in m['materials']])
            mesh.update()
            obj = bpy.data.objects.new(mesh.name, mesh)
            obj.location = (e/100, n/100, 0)
            group.objects.link(obj)

    if studio:
        for m in banks.models(grade):
            walk_scene.place(m, materials)
        for m in lakes.waterbirds(grade):
            bird = walk_scene.place(m, materials)
            bird.data.polygons.foreach_set('use_smooth', [True]*len(bird.data.polygons))
    sun = bpy.data.lights.new('Afternoon', 'SUN')
    sun.energy = 2.1
    sun.angle = radians(5)
    light = bpy.data.objects.new(sun.name, sun)
    light.rotation_euler = (radians(32), radians(-28), radians(-12))
    scene.collection.objects.link(light)
    camera = bpy.data.cameras.new('Exhibition Road')
    camera.type = 'ORTHO'
    camera.ortho_scale = 1160
    camera.clip_end = 8000
    obj = bpy.data.objects.new(camera.name, camera)
    scene.collection.objects.link(obj)
    scene.camera = obj
    target = Vector((-3765, -712, 15))
    obj.location = target + Vector((390, -1190, 1320))
    obj.rotation_euler = (target - obj.location).to_track_quat('-Z', 'Y').to_euler()
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                space = area.spaces.active
                space.clip_end = 12000
                space.overlay.show_floor = False
                space.shading.color_type = 'MATERIAL'
                view = space.region_3d
                view.view_distance = 790
                view.view_location = target
                view.view_rotation = obj.rotation_euler.to_quaternion()
                view.view_perspective = 'ORTHO'
    if detailed:
        walk_scene.assemble(directory, scene, materials, grade)
        folder = directory
        if studio:
            from surfaces import finish
            finish(scene, materials)
            for screen in bpy.context.screen.areas:
                if screen.type == 'VIEW_3D':
                    screen.spaces.active.region_3d.view_perspective='CAMERA'
                    screen.spaces.active.overlay.show_overlays=False
    scene.render.filepath = str(folder / 'SouthKen.png')
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(folder / 'SouthKen.blend'), compress=True)
    if detailed and '--preview' in sys.argv:
        walk_scene.plates(directory, scene)
    elif '--preview' in sys.argv:
        bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    main()
