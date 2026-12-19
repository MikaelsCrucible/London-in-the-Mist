"""The local and portable galleries reference only their intended studio views."""
import json
import unittest
from review import BASE,SECTIONS,KEEP,assets


class Plates(unittest.TestCase):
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
