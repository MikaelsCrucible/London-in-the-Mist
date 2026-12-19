"""Read the same public inputs as Blender/scripts/{extract,prepare}.py without bpy."""
from collections import Counter
import csv
import hashlib
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile

import numpy as np
import osmium as osm
import pyproj
import rasterio
import shapely as sh

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = (530500, 180000)
GRID = 'uk_os_OSTN15_NTv2_OSGBtoETRS.tif'
PBF = 'London.osm.pbf'
# South Kensington and the approach to Hyde Park Corner. Stop at the old base.
DOMAIN = sh.union_all([sh.box(-4480, -1536, -3072, 0), sh.box(-3072, -896, -2150, 0)])
CREDIT = ('© OpenStreetMap contributors, ODbL 1.0 (Geofabrik). '
          '© Environment Agency copyright and/or database right 2022. '
          'Contains public sector information licensed under the Open Government Licence v3.0. '
          'OSTN15 derived from work by Ordnance Survey.')


def inputs(folder, fetch, first_return=None):
    with (ROOT / 'Blender/docs/地理原件.csv').open(encoding='utf-8-sig') as f:
        catalog = {Path(row['file']).name: row for row in csv.DictReader(f)}
    info = {}
    names = [GRID, PBF, 'dtmTQ2575.tif', 'dsmTQ2575.tif', 'dtmTQ2580.tif', 'dsmTQ2580.tif']
    for tile, digest in (first_return or {}).items():
        name = f'first{tile}.tif'
        names.append(name)
        catalog[name] = dict(sha256=digest, license='OGL 3.0', url=(
            f'https://environment.data.gov.uk/tiles/collections/survey/lidar_composite_first_return_dsm/2022/1/{tile}'))
    for name in names:
        row = catalog[name]
        raster = name.startswith(('dtm', 'dsm', 'first'))
        path = folder / (name.replace('.tif', '.zip') if raster else name)
        if fetch and not path.exists():
            folder.mkdir(parents=True, exist_ok=True)
            part = path.with_suffix('.partial')
            subprocess.run(['curl', '--http1.1', '-fsSL', '--max-time', '300', '--retry', '3',
                            '--retry-all-errors', row['url'], '-o', str(part)], check=True)
            part.replace(path)
        if raster:
            # EA repacks the ZIP on request. Only the inner GeoTIFF is stable.
            with ZipFile(path) as archive:
                tif, = [n for n in archive.namelist() if n.endswith('.tif')]
                digest = hashlib.sha256(archive.read(tif)).hexdigest()
        else:
            with path.open('rb') as f:
                digest = hashlib.file_digest(f, 'sha256').hexdigest()
        if name != PBF and digest != row['sha256']:
            raise ValueError(f'Unexpected survey input: {name}')
        info[name] = dict(url=row['url'], sha256=digest, license=row['license'])
    with osm.io.Reader(str(folder / PBF)) as reader:
        info[PBF]['timestamp'] = reader.header().get('osmosis_replication_timestamp')
    return info


class Survey:
    """Read a 1 m window with a collar for full-footprint roof samples."""
    def __init__(self, folder, north=256, first_return=False, *, west_col=512):
        self.data = {}
        for kind in (('dtm', 'dsm', 'first') if first_return else ('dtm', 'dsm')):
            layers = []
            for tile in ('TQ2580', 'TQ2575'):
                with ZipFile(folder / f'{kind}{tile}.zip') as archive:
                    tif, = [n for n in archive.namelist() if n.endswith('.tif')]
                    with rasterio.MemoryFile(archive.read(tif)) as data, data.open() as ds:
                        top = 185000 if tile == 'TQ2580' else 180000
                        if ds.crs.to_epsg() != 27700 or ds.res != (1, 1) or ds.bounds != (
                                525000, top - 5000, 530000, top):
                            raise ValueError(tif)
                        rows = (5000-north, 5000) if tile == 'TQ2580' else (0, 2048)
                        layers.append(ds.read(1, window=(rows, (west_col, 4096)), masked=True).filled(np.nan))
            self.data[kind] = np.vstack(layers)
        self.first = self.data.pop('first', None)
        self.west, self.north = 525000 + west_col - ORIGIN[0], north

    def samples(self, g):
        x0, y0, x1, y1 = g.bounds
        left = max(0, int(x0 - self.west))
        top = max(0, int(self.north - y1))
        view = np.s_[top:int(self.north - y0) + 1, left:int(x1 - self.west) + 1]
        y, x = np.indices(self.data['dtm'][view].shape)
        inside = sh.contains_xy(g, x + left + self.west + .5, self.north - top - y - .5)
        return [a[view][inside & np.isfinite(a[view])] for a in self.data.values()]

    def grade(self, xy):
        # Smooth local noise at street level. Neighbouring tiles sample identical posts.
        x, y = np.asarray(xy).T
        i, j = np.rint(x - self.west).astype(int), np.rint(self.north - y).astype(int)
        return np.nanmedian([self.data['dtm'][j + v, i + u]
                             for v in (-4, -2, 0, 2, 4) for u in (-4, -2, 0, 2, 4)], axis=0)

    def height(self, g, tags):
        dtm, dsm = self.samples(g)
        ground = float(np.median(dtm)) if len(dtm) else float(self.grade([g.representative_point().coords[0]])[0])
        height = float(np.percentile(dsm, 62)) - ground if len(dsm) >= 4 else 0
        method = 'DSM62'
        if not 2 <= height <= 270:
            if value := metres(tags.get('height')):
                height, method = value, 'height'
            elif value := metres(tags.get('building:levels')):
                height, method = value * 3.44, 'levels'
            else:
                height, method = max(3, min(19, g.area ** .4 * 1.5)), 'area'
        return dict(ground=round(ground, 2), height=round(height, 2), method=method)


def metres(value):
    match = re.fullmatch(r'(\d+(?:\.\d+)?)\s*m?', value or '')
    return float(match[1]) if match else None


# Width priority and defaults from Blender/scripts/paving.py.
WIDTH = dict(primary=8.5, primary_link=4.65, secondary=7.6, tertiary=6.771, service=3.227,
             unclassified=5.68, residential=5.64, cycleway=2.21, pedestrian=5.7,
             footway=2.536, path=1.81, trunk=9.94)
ROADS = {*WIDTH, 'trunk_link', 'secondary_link', 'tertiary_link', 'living_street', 'bridleway'}


def width(tags):
    if w := metres(tags.get('width')):
        return min(28, max(1, w))
    if tags.get('lanes', '').isdigit() and int(tags['lanes']) > 0:
        return round(int(tags['lanes']) * 3.21 + .54, 3)
    return WIDTH.get(tags['highway'], 3.73)


def kind(tags, line):
    if (tags.get('location') == 'underground' or tags.get('layer', '').startswith('-')
            or tags.get('indoor', 'no') != 'no' or tags.get('tunnel', 'no') != 'no'):
        return
    if line:
        h = tags.get('highway')
        if h in ROADS and tags.get('area') != 'yes' and tags.get('bridge', 'no') == 'no':
            if h == 'cycleway':
                return 'cycle'
            return 'walk' if h in ('footway', 'pedestrian', 'path', 'bridleway') else 'road'
    elif tags.get('building') not in (None, 'no', 'roof', 'construction', 'ruins', 'underground', 'bridge'):
        return 'building'
    elif tags.get('natural') == 'water':
        return 'water'
    elif (tags.get('leisure') in ('garden', 'park', 'pitch', 'playground')
          or tags.get('landuse') in ('grass', 'forest', 'meadow', 'flowerbed', 'recreation_ground')
          or tags.get('natural') in ('wood', 'grassland', 'scrub')):
        return 'green'
    elif tags.get('area:highway') in ('footway', 'pedestrian') or (
            tags.get('area') == 'yes' and tags.get('highway') in ('footway', 'pedestrian')):
        return 'plaza'
    elif tags.get('amenity') == 'university' and tags.get('name') == 'Imperial College London':
        return 'campus'


def extract(folder, survey, domain=DOMAIN):
    pyproj.datadir.append_data_dir(str(folder.resolve()))
    crs = pyproj.Transformer.from_crs(4326, 27700, always_xy=True, only_best=True)
    crs.transform(-.175, 51.5)
    if GRID not in crs.get_last_used_operation().definition:
        raise RuntimeError('OSTN15 grid unavailable')
    def project(x, y):
        e, n = crs.transform(x, y)
        return e - ORIGIN[0], n - ORIGIN[1]

    factory = osm.geom.WKBFactory()
    reader = (osm.FileProcessor(str(folder / PBF)).with_locations('flex_mem').with_areas()
              .with_filter(osm.filter.EntityFilter(osm.osm.WAY | osm.osm.AREA))
              .with_filter(osm.filter.KeyFilter('highway', 'building', 'landuse', 'leisure',
                                                'natural', 'area:highway', 'amenity')))
    skipped = Counter()
    # Reject by whole envelope, never by the first vertex of a cross-boundary street.
    w, s, e, n = domain.bounds
    west, south, east, north = pyproj.Transformer.from_crs(27700, 4326, always_xy=True).transform_bounds(
        ORIGIN[0]+w-70, ORIGIN[1]+s-64, ORIGIN[0]+e+50, ORIGIN[1]+n+50)
    collar = domain.buffer(32)
    sh.prepare(collar)
    items = []
    for obj in reader:
        line = obj.is_way()
        if line and 'highway' not in obj.tags:
            continue
        try:
            bounds = obj.nodes if line else next(iter(obj.outer_rings()))
            p = next(iter(bounds))
            if line or obj.from_way():
                if not (west < p.lon < east and south < p.lat < north):
                    if (all(q.lon < west for q in bounds) or all(q.lon > east for q in bounds)
                            or all(q.lat < south for q in bounds) or all(q.lat > north for q in bounds)):
                        continue
            tags = dict(obj.tags)
            layer = kind(tags, line)
            if not layer:
                continue
            raw = factory.create_linestring(obj) if line else factory.create_multipolygon(obj)
        except (StopIteration, RuntimeError, osm.InvalidLocationError) as err:
            skipped[type(err).__name__] += 1
            continue
        g = sh.transform(sh.from_wkb(raw), project, interleaved=False)
        if not sh.intersects(collar, g):
            continue
        if not g.is_valid:
            g = sh.make_valid(g)
        if not line:
            g = sh.union_all([p for p in sh.get_parts(g) if p.geom_type == 'Polygon'])
        g = sh.set_precision(g, .001)
        if g.is_empty or (layer == 'building' and g.area < 6):
            continue
        key = f'w{obj.id}' if line else ('w' if obj.from_way() else 'r') + str(obj.orig_id())
        props = dict(id=key, layer=layer, name=tags.get('name', ''))
        if line:
            props.update(highway=tags['highway'], width=width(tags), access=tags.get('access'))
        elif layer == 'building':
            props.update(building=tags['building'], **survey.height(g, tags))
        items.append((g, props))
    print('London-wide invalid source records:', dict(skipped), flush=True)
    return sorted(items, key=lambda item: (item[1]['layer'], item[1]['id']))
