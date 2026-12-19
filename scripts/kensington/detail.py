"""Prepare a standalone street-study dataset, leaving the first survey intact."""
from math import atan2, dist

import numpy as np
import osmium as osm
import pyproj
import shapely as sh

from build import OUT, build, dump, parts, unique_footprints
from source import GRID, ORIGIN, PBF, Survey, extract, inputs

TOWER, ARCADE = 'w788526940', 'w101322157'
IC = {
    'w110085216': 'gate', 'w110085221': 'sherfield', 'w110085233': 'library',
    'w110085234': 'eee', 'w6143074': 'blackett', 'w110085228': 'city',
    'w110085223': 'business', 'w110085215': 'mines',
}
MUSEUMS = {'r29795': 'va', 'w24436446': 'natural', 'w27765411': 'science'}
STREETS = sh.LineString([(-3655,-1155), (-3608,-1134), (-3622,-950), (-3686,-525), (-3702,-334)])
STUDY = sh.union_all([STREETS.buffer(79), sh.box(-4070,-830,-3480,-448),
                      sh.box(-3930,-1030,-3520,-846), sh.box(-3700,-1200,-3530,-1060)])


def node_data(folder, domain):
    pyproj.datadir.append_data_dir(str(folder.resolve()))
    proj = pyproj.Transformer.from_crs(4326, 27700, always_xy=True, only_best=True)
    proj.transform(-.175, 51.5)
    if GRID not in proj.get_last_used_operation().definition:
        raise RuntimeError('Missing OSTN15')
    w, s, e, n = domain.bounds
    west, south, east, north = pyproj.Transformer.from_crs(27700, 4326, always_xy=True).transform_bounds(
        w+ORIGIN[0]-10, s+ORIGIN[1]-10, e+ORIGIN[0]+10, n+ORIGIN[1]+10)
    keys = osm.filter.KeyFilter('natural', 'amenity', 'shop', 'railway', 'highway')
    nodes = []
    for node in osm.FileProcessor(str(folder / PBF), osm.osm.NODE).with_filter(keys):
        if not (west < node.lon < east and south < node.lat < north):
            continue
        x, y = proj.transform(node.lon, node.lat)
        xy = [round(x-ORIGIN[0], 2), round(y-ORIGIN[1], 2)]
        if not domain.contains(sh.Point(xy)):
            continue
        tags = node.tags
        if tags.get('natural') == 'tree':
            kind = 'tree'
        elif tags.get('amenity') == 'bench':
            kind = 'bench'
        elif tags.get('railway') == 'subway_entrance':
            kind = 'entrance'
        elif tags.get('highway') == 'street_lamp':
            kind = 'lamp'
        elif tags.get('name') and (tags.get('shop') or tags.get('amenity') in (
                'cafe', 'restaurant', 'fast_food', 'pub', 'ice_cream')):
            kind = 'shop'
        else:
            continue
        nodes.append(dict(id=node.id, xy=xy, kind=kind, name=tags.get('name', '')))
    return nodes


def frontages(items, nodes):
    blocks = [(g, p) for g, p in items if p['layer'] == 'building' and g.intersects(STUDY)]
    tree = sh.STRtree([g for g, _ in blocks])
    rows = []
    for geom, p in blocks:
        key = p['id']
        if key in (ARCADE, TOWER):
            continue
        style = IC.get(key) or MUSEUMS.get(key)
        if not style:
            if p['style'] == 'campus':
                style = 'campus'
            elif geom.intersects(sh.box(-3695,-1205,-3550,-1030)):
                style = 'terrace'
            elif geom.distance(STREETS) < 49 or geom.distance(sh.Point(-3860,-720)) < 110:
                style = 'brick'
            else:
                continue
        for poly in parts(sh.orient_polygons(geom.simplify(.28)), 'Polygon'):
            ring = list(poly.exterior.coords)
            for a, b in zip(ring, ring[1:]):
                length = dist(a, b)
                if length < 3.8:
                    continue
                # For a CCW exterior the right side faces outwards.
                t = (np.array(b) - a) / length
                mid = (np.array(a) + b) / 2
                outside = sh.Point(mid + [t[1]*.65, -t[0]*.65])
                if len(tree.query(outside, predicate='within')):
                    continue
                if style in ('terrace', 'brick') and outside.distance(STREETS) > 68:
                    continue
                rows.append(dict(id=key, name=p['name'], style=style, xy=mid.tolist(),
                                 angle=atan2(t[1], t[0]), length=length, base=p['ground'],
                                 height=p['height'], shops=[]))
    retail = [f for f in rows if f['style'] == 'terrace' and f['length'] >= 5]
    for node in nodes:
        if node['kind'] != 'shop':
            continue
        x, y = node['xy']
        if not (-3690 < x < -3550 and -1160 < y < -1030):
            continue
        choices = []
        for i, f in enumerate(retail):
            dx, dy = np.array(node['xy']) - f['xy']
            c, s = np.cos(f['angle']), np.sin(f['angle'])
            u, v = c*dx+s*dy, -s*dx+c*dy
            if -.65 <= v <= 12 and abs(u) <= f['length']/2:
                choices.append((v, i, float(u)))
        if choices:
            _, i, u = min(choices)
            retail[i]['shops'].append([u, node['name'], node['id']])
    return rows


def prepare(items, output, nodes):
    buildings = {p['id']: g for g, p in items if p['layer'] == 'building'}
    for key in (TOWER, ARCADE, *IC, *MUSEUMS):
        if key not in buildings:
            raise ValueError(f'OSM building changed: {key}')
    bank = buildings[ARCADE]
    doors = [n for n in nodes if n['kind'] == 'entrance' and bank.distance(sh.Point(n['xy'])) < 1]
    if len(doors) != 2:
        raise ValueError('Recheck station alignment')
    doors.sort(key=lambda n: n['xy'][1], reverse=True)
    rows = frontages(items, nodes)
    tower = buildings[TOWER].centroid.coords[0]
    fixtures = [n for n in nodes if n['kind'] in ('bench', 'tree', 'lamp') and
                sh.Point(n['xy']).distance(buildings[TOWER]) > .55]
    dump(output / 'streets.json', dict(tower=tower, doors=doors, fixtures=fixtures, walls=rows,
                                      arcade=sh.geometry.mapping(bank)))
    print('Street survey:', len(rows), 'facades,', len(fixtures), 'fixtures')


if __name__ == '__main__':
    folder = OUT / 'source'
    output = OUT / 'walk'
    info = inputs(folder, False)
    survey = Survey(folder)
    items = list(unique_footprints(extract(folder, survey)))
    build(items, survey, info, output, replacements={TOWER, ARCADE})
    prepare(items, output, node_data(folder, STUDY))
