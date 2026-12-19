"""The model datum is shared by the geometry, view paths and export."""
import json
import unittest
from math import dist
from tempfile import TemporaryDirectory
from pathlib import Path

from rail_layout import world, local, UPPER, DEEP, PLATFORMS, ISLAND
from rail_paths import routes, save, sample
from metro import models, COLORS
from imperial import COLORS as FRAME
from arcade import COLORS as SHOPS
from campus import COLORS as LAWN
from forms import COLORS as STOCK


class Underground(unittest.TestCase):
    def test_island(self):
        self.assertAlmostEqual(local(*ISLAND[0])[1], local(*ISLAND[1])[1])
        for x,y in ((0,0),(-8,4),(121,-37)):
            self.assertLess(dist(local(*world(x,y)),(x,y)),1e-8)
        self.assertEqual({item[2] for item in PLATFORMS.values()},{UPPER,DEEP})
        self.assertGreater(UPPER-DEEP,10)

    def test_model(self):
        parts=list(models(lambda x,y:7))
        self.assertEqual(len({m.name for m in parts}),9)
        for m in parts:
            self.assertEqual(len(m.f),len(m.m))
            self.assertFalse(set(m.m)-STOCK.keys()-FRAME.keys()-SHOPS.keys()-LAWN.keys()-COLORS.keys())
            for f in m.f:
                self.assertGreaterEqual(len(set(f)),3)
                self.assertLess(max(f),len(m.v))

    def test_paths(self):
        grade=lambda x,y:7
        paths=routes(grade)
        self.assertEqual(len(paths),5)
        for name,pts in paths.items():
            for a,b in zip(pts,pts[1:]):
                self.assertLess(abs(a[2]-b[2]),dist(a[:2],b[:2])*.6)
            self.assertEqual(list(sample(pts))[-1],pts[-1])
        with TemporaryDirectory() as t:
            save(Path(t),grade)
            network=json.loads((Path(t)/'transit.json').read_text())
            self.assertEqual(set(network['platforms']),{'1','2','3','4'})
            for platform in network['platforms'].values():
                a,b=platform['track_m']
                self.assertEqual(a[0]>b[0],platform['direction']=='Westbound')
                self.assertEqual(platform['track_ue_cm'][0],[round(v*100,2) for v in (a[1],a[0],a[2])])


if __name__=='__main__':
    unittest.main()
