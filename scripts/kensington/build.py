"""Build local metre-space vector and triangle tiles. Does not import pack.py or touch Survey."""
import argparse
from collections import Counter, defaultdict
import json
import math
from pathlib import Path

import numpy as np
import shapely as sh

from source import CREDIT, DOMAIN, ORIGIN, ROOT, Survey, extract, inputs

SIZE = 128
OUT = ROOT / 'build/kensington'
LAYERS = ('water', 'road', 'cycle', 'plaza', 'walk', 'green')
LANDMARKS = {'w24436446', 'w27765411', 'r29795', 'w372860405', 'w788526940'}


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(',', ':')), 'utf-8')


def cells(domain=DOMAIN):
    x0, y0, x1, y1 = domain.bounds
    for i in range(math.floor(x0 / SIZE), math.ceil(x1 / SIZE)):
        for j in range(math.floor(y0 / SIZE), math.ceil(y1 / SIZE)):
            box = sh.box(i * SIZE, j * SIZE, (i + 1) * SIZE, (j + 1) * SIZE)
            clip = domain.intersection(box)
            if clip.area:
                yield f'SK_{i}_{j}', sh.box(*clip.bounds)


def surfaces(items):
    # Buffer before clipping so adjacent tiles see the same width at junctions.
    layers = defaultdict(list)
    for g, p in items:
        k = p['layer']
        if k in LAYERS:
            if 'width' in p:
                g = g.buffer(p['width'] / 2, quad_segs=3)
            layers[k].append(g)
    fields = {}
    for k in LAYERS:
        if layers[k]:
            g = sh.union_all(layers[k], grid_size=.001)
            if g.area:
                fields[k] = sh.STRtree(list(parts(g, 'Polygon')))
    return fields


def terrain(index, box, survey):
    fields = {}
    for k, tree in index.items():
        nearby = tree.geometries.take(tree.query(box))
        if len(nearby):
            cut = sh.intersection(nearby, box, grid_size=.001)
            fields[k] = sh.MultiPolygon([p for g in cut for p in parts(g, 'Polygon')])
            sh.prepare(fields[k])
    # Node the grid and every surface together. One triangle belongs to one material.
    x0, y0, x1, y1 = box.bounds
    edges = [box.boundary] + [g.boundary for g in fields.values() if g.boundary is not None]
    edges += [sh.LineString([(x, y0), (x, y1)]) for x in np.arange(x0 + 8, x1, 8)]
    edges += [sh.LineString([(x0, y), (x1, y)]) for y in np.arange(y0 + 8, y1, 8)]
    network = sh.union_all(edges, grid_size=.001)
    polys = sh.get_parts(sh.polygonize(sh.get_parts(network)))
    points = sh.point_on_surface(polys)
    mats = np.full(len(polys), 'ground', dtype=object)
    for key in reversed(fields):
        mats[sh.contains(fields[key], points)] = key
    tris, indices = sh.get_parts(sh.constrained_delaunay_triangles(polys), return_index=True)
    if abs(sh.area(tris).sum() - box.area) > .001:
        raise ValueError(f'Incomplete ground mesh {box.bounds}')
    xy = sh.get_coordinates(sh.orient_polygons(tris)).reshape(-1, 4, 2)[:, :3]
    verts, faces = np.unique(xy.reshape(-1, 2), axis=0, return_inverse=True)
    xyz = np.column_stack((verts, survey.grade(verts))).round(3)
    return dict(vertices=xyz.tolist(), faces=faces.reshape(-1, 3).tolist(), materials=mats[indices].tolist())


def parts(g, geom_type):
    if not g.is_empty:
        if g.geom_type == geom_type:
            yield g
        elif hasattr(g, 'geoms'):
            for part in g.geoms:
                yield from parts(part, geom_type)


def relief(poly, box, props, survey, base, face):
    # Subdivide against fixed world posts. Every tile samples the same roof at its edge.
    step = 1 if props['id'] == 'w788526940' else 2
    x0, y0, x1, y1 = box.bounds
    edges = [poly.boundary]
    edges += [sh.LineString([(x, y0), (x, y1)]) for x in np.arange(x0 + step, x1, step)]
    edges += [sh.LineString([(x0, y), (x1, y)]) for y in np.arange(y0 + step, y1, step)]
    network = sh.union_all(edges, grid_size=.001)
    pieces = sh.get_parts(sh.polygonize(sh.get_parts(network)))
    inside = pieces[sh.contains(poly, sh.point_on_surface(pieces))]
    tris = sh.get_parts(sh.constrained_delaunay_triangles(inside))
    if abs(sh.area(tris).sum() - poly.area) > .1:
        raise ValueError(f'Incomplete roof {props["id"]}')
    points = sh.get_coordinates(sh.orient_polygons(tris)).reshape(-1, 4, 2)[:, :3]
    xy, index = np.unique(points.reshape(-1, 2), axis=0, return_inverse=True)
    i, j = np.floor(xy[:, 0] - survey.west).astype(int), np.floor(survey.north - xy[:, 1]).astype(int)
    # Upper quartile suppresses ground-level samples on eaves.
    values = [survey.data['dsm'][j + v, i + u] for v in (-1, 0, 1) for u in (-1, 0, 1)]
    z = np.maximum(np.nanpercentile(values, 75, axis=0), props['ground'] + 4)
    vertices = np.column_stack((xy, z)).round(3).tolist()
    perimeter = set()
    for a, b, c in index.reshape(-1, 3):
        face([vertices[a], vertices[b], vertices[c]], 'landmark')
        for u, v in ((a, b), (b, c), (c, a)):
            if (v, u) in perimeter:
                perimeter.remove((v, u))
            else:
                perimeter.add((u, v))
    for u, v in sorted(perimeter):
        a, b = vertices[u], vertices[v]
        if a[0] == b[0] and a[0] in (x0, x1) or a[1] == b[1] and a[1] in (y0, y1):
            continue
        face([[*a[:2], base], [*b[:2], base], b, a], 'stone')


def building(mesh, original, clipped, box, props, seen, survey):
    z = round(props['ground'] + props['height'], 3)
    base = props['ground'] - 5
    top = props['style']
    wall = 'brick' if top == 'campus' else 'wall'
    def face(points, material):
        key = tuple(sorted(map(tuple, points)))
        if key in seen:
            return
        seen.add(key)
        start = len(mesh['vertices'])
        mesh['vertices'].extend(points)
        mesh['faces'].append(list(range(start, start + len(points))))
        mesh['materials'].append(material)

    if top == 'landmark':
        for poly in parts(clipped, 'Polygon'):
            relief(poly, box, props, survey, base, face)
        return
    for poly in parts(clipped, 'Polygon'):
        for tri in sh.get_parts(sh.constrained_delaunay_triangles(poly)):
            face([[x, y, z] for x, y in list(sh.orient_polygons(tri).exterior.coords)[:3]], top)
    # Only original edges form walls. A tile cut through a courtyard must stay open.
    for poly in parts(sh.orient_polygons(original), 'Polygon'):
        for ring in [poly.exterior, *poly.interiors]:
            for line in parts(ring.intersection(box, grid_size=.001), 'LineString'):
                for a, b in zip(line.coords, list(line.coords)[1:]):
                    face([[*a, base], [*b, base], [*b, z], [*a, z]], wall)


def vectors(items, box):
    for geom, props in items:
        if not geom.intersects(box):
            continue
        cut = geom.intersection(box, grid_size=.001)
        for piece in parts(cut, 'LineString' if 'width' in props else 'Polygon'):
            yield piece, props


def unique_footprints(items):
    # An OSM relation and its tagged outer way can both describe the same block.
    # Retain the relation so the inner courtyard does not become a second roof.
    def outer(polygon):
        return sh.normalize(sh.Polygon(polygon.exterior)).wkb
    exteriors = {outer(p) for g, meta in items if meta['layer'] == 'building'
                 and meta['id'].startswith('r') for p in parts(g, 'Polygon')}
    for g, meta in items:
        if meta['layer'] == 'building' and meta['id'].startswith('w'):
            if all(outer(p) in exteriors for p in parts(g, 'Polygon')):
                continue
        yield g, meta


def build(items, survey, info, out, *, replacements=(), domain=DOMAIN):
    items = list(unique_footprints(items))
    out.mkdir(parents=True, exist_ok=True)
    campus, = [g for g, p in items if p['layer'] == 'campus']
    for g, p in items:
        if p['layer'] == 'building':
            p['style'] = ('landmark' if p['id'] in LANDMARKS else
                          'campus' if campus.covers(g.representative_point()) else 'roof')
    tree = sh.STRtree([g for g, p in items])
    fields = surfaces(items)
    tiles = []
    for key, box in cells(domain):
        local = [items[i] for i in sorted(tree.query(box.buffer(32)))]
        ground = terrain(fields, box, survey)
        seen = set()
        shells = dict(vertices=[], faces=[], materials=[])
        for g, props in local:
            if props['layer'] == 'building' and props['id'] not in replacements and g.intersects(box):
                building(shells, g, g.intersection(box, grid_size=.001), box, props, seen, survey)
        features = [dict(p, geometry=sh.geometry.mapping(g)) for g, p in vectors(local, box)]
        x, y = box.centroid.coords[0]
        entry = dict(tile=key, bounds=box.bounds, ue_center_cm=[round(y * 100), round(x * 100), 0],
                     ground_faces=len(ground['faces']), building_faces=len(shells['faces']))
        dump(out / f'{key}.json', dict(**entry, credit=CREDIT, features=features, ground=ground, buildings=shells))
        tiles.append(entry)

    data = list(vectors(items, domain))
    features = {(p['layer'], p['id']): p for _, p in data}
    counts = Counter(p['layer'] for p in features.values())
    methods = Counter(p['method'] for p in features.values() if 'method' in p)
    lengths = Counter()
    for geom, p in data:
        if 'width' in p:
            lengths[p['layer']] += geom.length
    manifest = dict(credit=CREDIT, source=info, crs='EPSG:27700', origin=ORIGIN, axes='east,north,AOD metres',
                    area_m2=domain.area, boundary=list(domain.exterior.coords), size=SIZE,
                    counts=counts, heights=methods, lengths_m={k: round(v, 2) for k, v in lengths.items()}, tiles=tiles)
    if replacements:
        manifest['custom_models'] = sorted(replacements)
    dump(out / 'manifest.json', manifest)
    preview = []
    for g, p in data:
        coords = [g.coords] if 'width' in p else [g.exterior.coords, *(r.coords for r in g.interiors)]
        preview.append([p, [np.round(np.array(ring), 2).tolist() for ring in coords]])
    template = Path(__file__).with_name('map.html').read_text('utf-8')
    # OSM names are untrusted, even in an offline preview.
    payload = json.dumps([manifest, preview], ensure_ascii=False, allow_nan=False, separators=(',', ':'))
    (out / 'SouthKen.html').write_text(template.replace('__DATA__', payload.replace('<', r'\u003c')), 'utf-8')
    print(len(tiles), counts, methods, manifest['lengths_m'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true', help='download missing files from the project catalog')
    args = parser.parse_args()
    folder = OUT / 'source'
    info = inputs(folder, args.fetch)
    survey = Survey(folder)
    build(extract(folder, survey), survey, info, OUT / 'tiles')
