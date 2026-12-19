"""Unit tests plus a full pass over local tile outputs when available."""
import json
import unittest

import numpy as np
import shapely as sh

from build import DOMAIN, LANDMARKS, OUT, building, cells, unique_footprints
from source import kind, width


class Rules(unittest.TestCase):
    def test_widths_and_grade_separation(self):
        t = dict(highway='residential')
        self.assertEqual(width(t), 5.64)
        self.assertEqual(width(dict(t, lanes='2')), 6.96)
        self.assertEqual(width(dict(t, lanes='2', width='4.5 m')), 4.5)
        for update in [dict(layer='-1'), dict(bridge='yes'), dict(tunnel='yes'), dict(indoor='yes')]:
            self.assertIsNone(kind(dict(t, **update), True))

    def test_courtyard(self):
        block = sh.box(-10, -10, 10, 10)
        courtyard = block.difference(sh.box(-3, -3, 3, 3))
        pairs = [(block, dict(layer='building', id='w5')), (courtyard, dict(layer='building', id='r5'))]
        self.assertEqual(list(unique_footprints(pairs)), pairs[1:])
        box = sh.box(0, -20, 20, 20)
        mesh = dict(vertices=[], faces=[], materials=[])
        building(mesh, courtyard, courtyard.intersection(box), box,
                 dict(ground=4, height=10, style='roof'), set(), None)
        area = 0
        for f in mesh['faces']:
            v = np.array(mesh['vertices'])[f]
            if len(f) == 3:
                area += sh.Polygon(v).area
            else:
                self.assertFalse((v[:, 0] == 0).all(), 'Fictitious wall on the tile cut')
        self.assertAlmostEqual(area, courtyard.area / 2)

    def test_extent(self):
        blocks = [box for _, box in cells()]
        self.assertEqual(sum(p.area for p in blocks), DOMAIN.area)
        self.assertTrue(sh.union_all(blocks).equals(DOMAIN))
        self.assertEqual(DOMAIN.intersection(sh.box(-2150, -2150, 2150, 1600)).area, 0)


@unittest.skipUnless((OUT / 'tiles/manifest.json').exists(), 'Run build.py for the survey checks')
class LocalBuild(unittest.TestCase):
    def test_tiles(self):
        self.check_tiles(OUT / 'tiles', DOMAIN, 345)

    @unittest.skipUnless((OUT / 'gardens/manifest.json').exists(), 'Run gardens.py first')
    def test_gardens(self):
        from gardens import REGION, PLINTHS
        directory = OUT / 'gardens'
        self.check_tiles(directory, REGION, 591)
        meta = json.loads((directory/'manifest.json').read_text())
        self.assertTrue(PLINTHS.issubset(meta['custom_models']))
        self.assertEqual(len(meta['tiles']), 316)
        park = json.loads((directory/'park.json').read_text())
        for x,y,height,_ in park['trees']:
            self.assertTrue(REGION.contains(sh.Point(x,y)))
            self.assertTrue(6 <= height <= 31)
        if (directory/'route.json').exists():
            route = json.loads((directory/'route.json').read_text())
            self.assertEqual(route['last']+1, route['park']['first'])
            self.assertEqual(len(route['views']), 13)
            walk = sh.LineString(route['park']['path'])
            self.assertAlmostEqual(walk.length, route['park']['length'])
            self.assertTrue(REGION.covers(walk))
            self.assertGreater(min(walk.distance(sh.Point(x,y)) for x,y,_,_ in park['trees']), .8)

    @unittest.skipUnless((OUT/'bayswater/manifest.json').exists(),'Run bayswater.py first')
    def test_bayswater(self):
        from bayswater import DISTRICT, SPECIAL
        folder=OUT/'bayswater'
        self.check_tiles(folder,DISTRICT,691)
        north=json.loads((folder/'north.json').read_text())
        self.assertEqual(set(north['anchors']),SPECIAL)
        self.assertTrue({'Queensway','Westbourne Grove','Porchester Road'}<=set(w['street'] for w in north['walls']))
        if (OUT/'studio/park.json').exists():
            self.assertEqual(json.loads((folder/'park.json').read_text()),
                             json.loads((OUT/'studio/park.json').read_text()))

    def check_tiles(self, directory, domain, expected_seams):
        index = json.loads((directory / 'manifest.json').read_text('utf-8'))
        boxes = dict(cells(domain))
        self.assertEqual([r['tile'] for r in index['tiles']], list(boxes))
        edges = {}
        seams = 0
        buildings, roads, landmarks = set(), set(), set()
        for row in index['tiles']:
            tile = row['tile']
            box = boxes[tile]
            data = json.loads((directory / (tile + '.json')).read_text('utf-8'))
            self.assertEqual(row['bounds'], list(box.bounds))
            self.assertEqual(row['ue_center_cm'], [100 * box.centroid.y, 100 * box.centroid.x, 0])
            for feature in data['features']:
                if feature['layer'] == 'building':
                    buildings.add(feature['id'])
                    if feature['style'] == 'landmark':
                        landmarks.add(feature['id'])
                if feature['layer'] == 'road':
                    roads.add(feature['name'])
            for layer in ('ground', 'buildings'):
                mesh = data[layer]
                self.assertEqual(len(mesh['materials']), len(mesh['faces']))
                if not mesh['faces']:
                    self.assertEqual(layer, 'buildings')
                    continue
                v = np.array(mesh['vertices'])
                self.assertTrue(np.isfinite(v).all())
                self.assertTrue((v[:, :2] >= box.bounds[:2]).all() and (v[:, :2] <= box.bounds[2:]).all())
                tris = np.array([f for f in mesh['faces'] if len(f) == 3])
                a, b, c = v[tris].transpose(1, 0, 2)
                areas = np.cross(b-a, c-a)[:, 2] / 2
                self.assertTrue((areas > 0).all(), tile)
                if layer == 'ground':
                    self.assertAlmostEqual(areas.sum(), box.area, places=3)
                    for axis in (0, 1):
                        for val in box.bounds[axis::2]:
                            key = (axis, val, box.bounds[1-axis])
                            pts = set(map(tuple, v[v[:, axis] == val]))
                            if key in edges:
                                self.assertEqual(edges[key], pts, key)
                                seams += 1
                            edges[key] = pts
        self.assertEqual(seams, expected_seams)
        self.assertEqual(len(buildings), index['counts']['building'])
        self.assertEqual(landmarks, LANDMARKS)
        self.assertTrue({'w110085216', 'w101322161', 'w6143074'}.issubset(buildings))
        self.assertTrue({'Exhibition Road', 'Cromwell Road', 'Knightsbridge'}.issubset(roads))


if __name__ == '__main__':
    unittest.main()
