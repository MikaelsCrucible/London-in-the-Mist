"""Procedural geometry tests for the independent northern extension."""
import json
import unittest
from math import isfinite

from build import OUT
from bayswater import SPECIAL
from park_models import CROSSING
from queensway import axis,route,bays,street
from north_models import landmarks,ANCHORS
from north_props import props
from queensway import point
import forms,imperial,arcade,campus,metro,park_edge,albert


def grade(x,y):
    return .001*x+.002*y+27


class North(unittest.TestCase):
    def check_mesh(self,m):
        names=set()
        for mod in (forms,imperial,arcade,campus,metro,park_edge,albert):
            names.update(mod.COLORS)
        self.assertEqual(len(m.f),len(m.m))
        self.assertTrue(m.f)
        self.assertFalse(set(m.m)-names)
        self.assertTrue(all(isfinite(k) for v in m.v for k in v))
        self.assertTrue(all(len(set(f))>=3 and 0<=min(f) and max(f)<len(m.v) for f in m.f))

    def test_anchors(self):
        self.assertEqual(set(ANCHORS),SPECIAL)
        for m in landmarks(grade):
            self.check_mesh(m)

    @unittest.skipUnless((OUT/'bayswater/north.json').exists(),'Build the Bayswater survey first')
    def test_street(self):
        data=json.loads((OUT/'bayswater/north.json').read_text())
        curve=axis(data)
        walk=route(data)
        self.assertEqual(walk[0],CROSSING[0])
        self.assertGreater(walk[-1][1],1100)
        self.assertLess(max(abs(point(curve,y,0)[0]-x) for x,y in walk if y>=602),7)
        for m in street(data,grade):
            self.check_mesh(m)
        for m in props(grade,curve,point):
            self.check_mesh(m)
        for w in data['walls']:
            if w['street']=='Queensway':
                self.check_mesh(bays(w,lambda x,y: w['base']))
        data['streets']=[s for s in data['streets'] if s['id']!='w822364724']
        with self.assertRaises(KeyError):
            axis(data)


if __name__=='__main__':
    unittest.main()
