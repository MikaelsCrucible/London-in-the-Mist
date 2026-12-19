"""Check studio assembly primitives without importing Blender."""
from math import isfinite
import unittest

from albert import models, COLORS
from forms import COLORS as BASE
from lakes import Banks, POND, LAKE, level, swan
from imperial import COLORS as FRAME
from planting import crown


class KensingtonGardens(unittest.TestCase):
    def test_canopy(self):
        parts=list(models((-3921.3,-261.4)))
        self.assertEqual(len(parts),10)
        for part in parts:
            self.assertFalse(set(part.m)-BASE.keys()-FRAME.keys()-COLORS.keys())
            self.assertEqual(len(part.m),len(part.f))
            self.assertTrue(all(isfinite(a) for p in part.v for a in p))
            self.assertTrue(all(0 <= min(f) and max(f) < len(part.v) for f in part.f))
        self.assertGreater(max(p[2] for p in parts[-1].v),53)
        self.assertEqual(sum(len(m.labels) for m in parts),4)

    def test_bank_edges(self):
        bank=Banks()
        a,b,c,d=[-4300,110,24.53],[-4301,110,24.56],[-4300,111,24.58],[-4301,111,24.61]
        for shape in ([a,b,c],[b,d,c]):
            ground=dict(vertices=list(shape),faces=[[0,1,2]],materials=['water'])
            bank.flatten(ground)
            self.assertEqual(ground['vertices'][:3],shape)
            self.assertEqual({ground['vertices'][i][2] for i in ground['faces'][0]},{POND})
        self.assertEqual(len(bank.edges),4)
        self.assertNotIn(tuple(sorted((tuple(b[:2]),tuple(c[:2])))),bank.edges)
        self.assertEqual(level(-3550,160),LAKE)
        self.assertIsNone(level(-3700,-1110))

    def test_park_frontages(self):
        from park_edge import palace, promenade, skyline, COLORS as EDGE
        grade=lambda x,y:23.
        parts=[*palace(grade),promenade((-3579.51,167.94),grade)]
        for part in parts:
            self.assertTrue(all(isfinite(a) for p in part.v for a in p))
            self.assertFalse(set(part.m)-BASE.keys()-FRAME.keys()-COLORS.keys()-EDGE.keys())
        self.assertIsNone(skyline(dict(bounds=[-4096,-1024,-3968,-896],features=[])))

    def test_planting(self):
        tree=crown(117,park=True)
        self.assertLess(len(tree.f),len(crown(117).f)/2)
        self.assertGreater(max(p[2] for p in tree.v),8)
        bird=swan((-4219,115),POND,.3,.25)
        self.assertLess(min(p[2] for p in bird.v),0)
        self.assertGreater(max(p[2] for p in bird.v),.6)


if __name__=='__main__':
    unittest.main()
