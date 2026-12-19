"""Geometry and data checks independent of Blender."""
import json
import math
import unittest

import shapely as sh

from build import OUT
from detail import TOWER, ARCADE, IC, MUSEUMS
from forms import tower, station, facade, COLORS


class Architecture(unittest.TestCase):
    def test_tower(self):
        models = list(tower((0,0), 0))
        self.assertAlmostEqual(max(v[2] for m in models for v in m.v), 287*.3048)
        self.assertEqual(sum('belfry' in m.name for m in models), 8)
        for m in models:
            self.assertEqual(len(m.f), len(m.m))
            self.assertTrue(set(m.m) <= COLORS.keys())

    @unittest.skipUnless((OUT/'walk/streets.json').is_file(), 'Build detail.py first')
    def test_streets(self):
        folder = OUT/'walk'
        data = json.loads((folder/'streets.json').read_text())
        manifest = json.loads((folder/'manifest.json').read_text())
        self.assertEqual(set(manifest['custom_models']), {TOWER, ARCADE})
        walls = data['walls']
        self.assertTrue(set(IC) | set(MUSEUMS) <= {r['id'] for r in walls})
        self.assertTrue(all(r['id'] not in (TOWER, ARCADE) for r in walls))
        for row in walls:
            model = facade(row)
            if model:
                self.assertEqual(len(model.f), len(model.m))
                self.assertTrue(set(model.m) <= COLORS.keys())
        self.assertEqual(len(data['doors']), 2)
        self.assertTrue(36 < math.dist(*(d['xy'] for d in data['doors'])) < 38)
        buildings = list(station(data['doors'], 0, data['arcade']))
        self.assertEqual(sum(m.name=='Arcade • bay' for m in buildings), 13)
        if (folder/'route.json').exists():
            tour = json.loads((folder/'route.json').read_text())
            path = sh.LineString(tour['path'])
            self.assertAlmostEqual(path.length, tour['length'])
            for f in data['fixtures']:
                self.assertGreater(sh.Point(f['xy']).distance(path), .55)


if __name__ == '__main__':
    unittest.main()
