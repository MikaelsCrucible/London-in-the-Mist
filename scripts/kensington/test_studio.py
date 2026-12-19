"""Geometry regression checks that do not need a Blender installation."""
import json
import unittest
from math import dist, isfinite
from pathlib import Path

from forms import COLORS
from imperial import COLORS as EXTRA, entrance
from boulevard import ground, spine
from stock import CACHE, LOCK, verify


class Frontage(unittest.TestCase):
    def valid(self, m):
        self.assertEqual(len(m.m), len(m.f))
        self.assertFalse(set(m.m)-COLORS.keys()-EXTRA.keys())
        self.assertTrue(all(isfinite(x) for p in m.v for x in p))
        self.assertTrue(all(len(set(f)) >= 3 and min(f)>=0 and max(f)<len(m.v) for f in m.f))

    def test_entrance(self):
        rows=[dict(style='gate',xy=(-3689,-627.56),angle=1.71)]
        parts=list(entrance(rows,lambda x,y:12))
        self.assertEqual(len({m.name for m in parts}),len(parts))
        for m in parts:
            self.valid(m)
            self.assertEqual(m.z,12)
        portal,= [m for m in parts if m.name.endswith('Portal')]
        self.assertIn('float',portal.m)
        self.assertEqual(sum(label[0]=='MAIN ENTRANCE' for label in portal.labels),2)

    def test_road(self):
        self.assertAlmostEqual(dist(spine(0,25),spine(0,0)),25)
        parts=list(ground(lambda x,y: x*.003 + y*.017))
        for m in parts:
            self.valid(m)
        slabs=[m for m in parts if m.name.endswith('setts')]
        for a,b in zip(slabs,slabs[1:]):
            self.assertEqual({(u,h) for u,v,h in a.v if v==40},
                             {(u,h) for u,v,h in b.v if v==0})

    def test_planting(self):
        from campus import COLORS as PLANTS
        from planting import crown, garden_plant
        for m in (crown(1),garden_plant(1)):
            self.assertEqual(len(m.m),len(m.f))
            self.assertFalse(set(m.m)-COLORS.keys()-PLANTS.keys())
            self.assertTrue(all(isfinite(x) for p in m.v for x in p))

    def test_registry(self):
        files=json.loads(LOCK.read_text())
        self.assertEqual(len({f['path'] for f in files}),len(files))
        for row in files:
            self.assertTrue(row['file'].startswith(('Textures/', 'HDRIs/')))
            self.assertFalse(Path(row['path']).is_absolute())
        if all((CACHE/f['path']).is_file() for f in files):
            verify()


if __name__=='__main__':
    unittest.main()
