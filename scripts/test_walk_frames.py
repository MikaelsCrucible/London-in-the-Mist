import csv
import json
import tempfile
import unittest
from pathlib import Path

from walk_frames import summarize


class WalkFramesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.start = dict(binary=r"D:\Test\Thames-Win64-Shipping.exe", exitCode=0, command=(
            "-dx12 -NoSound -NoVSync -THRes=2 -RenderOffscreen -THInterface -THAA=0 -THFG=0 "
            "-THQuality=0 -THSky=3 -THWarm=5 -THSeconds=0 -THRoute=15 -THMetres=109 "
            "-THVelocity=300 -THAt=270 -THFolder=private -THBufferedClips").split())
        self.finish = dict(ok=True, frames=4, route=15, walk_m=109.1, ground_checks=3,
                           missing_floor=0, blocked=0, free=0, flight=0)
        common = dict(out_x=1920, out_y=1080, internal_x=1281, internal_y=721, dx12=1, dlss_on=1,
                      quality=0, aa=0, weather=3, fg_request=0, fg_active=0, levels_added=0,
                      levels_removed=0, gc_count=0, gc_ms=0, wp_busy=0, local_mib=4000,
                      nonlocal_mib=150, ram_mib=2600, commit_mib=6300, over_mib=0, draws=700,
                      gt_ms=1, rt_ms=2, rhi_ms=1, gpu_ms=7)
        self.rows = [dict(common, frame=i, ms=ms, t=t, phase=int(i > 1)) for i, (ms, t) in
                     enumerate(((1000, 1), (50, 1.05), (100, 1.15), (110, 1.26)), 1)]
        self.rows[0].update(local_mib=6000, gc_count=1, gc_ms=21, dlss_on=0)
        self.rows[3].update(gc_ms=2.5, gc_count=1, levels_removed=4)

    def measure(self, **opts):
        for name, value in (("launch", self.start), ("finish", self.finish)):
            (self.folder / f"{name}.json").write_text(json.dumps(value))
        with (self.folder / "frames.csv").open("w", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=self.rows[0])
            writer.writeheader()
            writer.writerows(self.rows)
        return summarize(self.folder, **opts)

    def test_walk_only(self):
        d = self.measure()
        self.assertEqual((d["frames"], d["gt50"], d["gt100"]), (3, 2, 1))
        self.assertEqual((d["fps"], d["p99_ms"], d["peak_at_s"]), (11.54, 110, .21))
        self.assertEqual((d["max_local_mib"], d["sum_gc_count"], d["max_gc_ms"]), (4000, 1, 2.5))
        self.assertEqual((d["sum_levels_removed"], d["extra"]), (4, "-THBufferedClips"))

    def test_incomplete_and_bad_profiles(self):
        for key, value in (("dx12", 0), ("dlss_on", 0), ("fg_active", 1), ("internal_x", 1280),
                           ("frame", 5), ("t", 1.3), ("ms", 0), ("gpu_ms", "nan"), ("phase", 0)):
            with self.subTest(key=key):
                old = self.rows[2][key]
                self.rows[2][key] = value
                with self.assertRaises(ValueError):
                    self.measure(allow_unverified=True)
                self.rows[2][key] = old

    def test_ground_and_profile(self):
        self.finish["missing_floor"] = 1
        with self.assertRaises(ValueError):
            self.measure()
        self.finish["missing_floor"] = 0
        self.start["command"].append("-THRoute=11")
        with self.assertRaises(ValueError):
            self.measure()

    def test_older_build_requires_explicit_opt_in(self):
        for r in self.rows:
            for key in ("dx12", "dlss_on", "gc_count", "gc_ms", "levels_added", "levels_removed"):
                del r[key]
        with self.assertRaises(ValueError):
            self.measure()
        d = self.measure(allow_unverified=True)
        self.assertEqual((d["render_check"], d["max_gc_ms"]), ("request-only", ""))

    def test_compact_storage_validation(self):
        self.start["command"].remove("-THBufferedClips")
        self.start["command"].append("-THVerifyClips")
        with self.assertRaises(ValueError):
            self.measure()
        self.finish.update(verified_keys=42, clip_bytes=412)
        self.assertEqual(self.measure()["verified_keys"], 42)

    def test_return_leg(self):
        self.start["command"].append("-THBack=350")
        for row in self.rows:
            row["leg"] = 0
        with self.assertRaises(ValueError):
            self.measure()
        self.rows[3]["leg"] = 1
        self.assertIn("-THBack=350", self.measure()["extra"])

    def test_gc_stages_are_from_one_collection_interval(self):
        for row in self.rows:
            row.update(gc_pre_ms=0, gc_reach_ms=0, gc_post_ms=0)
        self.rows[1].update(gc_count=1, gc_ms=2.8, gc_pre_ms=.2, gc_reach_ms=2.5, gc_post_ms=.1)
        self.rows[3].update(gc_pre_ms=1, gc_reach_ms=1.5)
        data = self.measure()
        self.assertEqual(data["largest_gc_frame"], "2")
        self.assertEqual(float(data["largest_gc_pre_ms"]), .2)
        self.assertEqual(float(data["peak_gc_ms"]), 2.5)


if __name__ == "__main__":
    unittest.main()
