"""The local and portable galleries reference only their intended studio views."""
import json
import unittest
from review import BASE,SECTIONS,KEEP,assets,map_paths


class Plates(unittest.TestCase):
    @unittest.skipUnless((BASE/'bayswater/transit.json').exists(),'Build Bayswater first')
    def test_route_metadata(self):
        route=json.loads((BASE/'bayswater/route.json').read_text())
        rail=json.loads((BASE/'bayswater/transit.json').read_text())
        paths=map_paths(route,rail)
        self.assertEqual(len(paths),9)
        for path in paths:
            distances=path['metres']
            self.assertEqual(distances[0],0)
            self.assertEqual(len(distances),len(path['points']))
            self.assertTrue(all(b>a for a,b in zip(distances,distances[1:])))
            if 'first' in path:
                speed=1.46 if path['rail'] else 1.65
                self.assertEqual(path['last']-path['first'],round(distances[-1]*24/speed))
        self.assertEqual(sum('first' in p for p in paths),6)
        self.assertEqual({e['id'] for p in paths for e in p['edges']},set(rail['platforms']))
        self.assertAlmostEqual(paths[3]['metres'][-1],route['bayswater']['length'])
        self.assertAlmostEqual(paths[7]['metres'][-1],rail['paths']['Piccadilly east']['length_m'],places=3)

    def test_queensway_lighting(self):
        for name in ('Queensway','Bayswater','Whiteleys','Parade'):
            self.assertEqual(set(assets('north',name,True)),{'sun','cloud','dusk'})
        self.assertEqual(set(assets('north','Porchester')),{'cloud','sun'})

    def test_view_sets(self):
        names=[name for _,_,views in SECTIONS.values() for name,_ in views]
        self.assertEqual(len(names),len(set(names)))
        self.assertLessEqual(KEEP,set(names))
        for group,(_,_,views) in SECTIONS.items():
            for name,_ in views:
                all_images=assets(group,name)
                self.assertTrue(all_images)
                self.assertLessEqual(assets(group,name,True).items(),all_images.items())
                for path in all_images.values():
                    self.assertTrue(path.is_relative_to(BASE))

    @unittest.skipUnless((BASE/'bayswater/route.json').exists(),'Reopen extended scene first')
    def test_frames(self):
        def frames(folder):
            path=BASE/folder/'route.json'
            data=json.loads(path.read_text())
            return {v['name']:v['frame'] for v in data['views']}
        north=frames('bayswater')
        for _,_,entries in SECTIONS.values():
            for name,_ in entries:
                self.assertIn(name,north)
        if (BASE/'studio/route.json').exists():
            self.assertLessEqual(frames('studio').items(),north.items())


if __name__=='__main__':
    unittest.main()
