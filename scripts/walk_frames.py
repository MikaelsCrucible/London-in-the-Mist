"""Summarize offscreen 1080p walks, including Shipping builds without a UE log."""
import argparse
import csv
import json
import math
import sys
from pathlib import Path, PureWindowsPath


def summarize(folder, *, allow_unverified=False):
    launch = json.loads((folder / "launch.json").read_text(encoding="utf-8-sig"))
    result = json.loads((folder / "finish.json").read_text(encoding="utf-8-sig"))
    flags = launch["command"]
    required = {"-dx12", "-NoSound", "-NoVSync", "-THRes=2", "-RenderOffscreen", "-THInterface",
                "-THAA=0", "-THFG=0", "-THQuality=0", "-THSky=3", "-THWarm=5", "-THSeconds=0"}
    if not required.issubset(flags) or launch["exitCode"] != 0:
        raise ValueError("Wrong launch profile or process failure")
    args = {}
    for flag in flags:
        if flag.startswith("-TH"):
            key, _, value = flag.partition("=")
            if key in args:
                raise ValueError(f"Repeated argument {key}")
            args[key] = value
    route = int(args["-THRoute"])
    metres = float(args["-THMetres"])
    speed = float(args["-THVelocity"])
    start = float(args["-THAt"])
    turn = float(args["-THInterval"]) if "-THTurns" in args else 0
    if not (all(map(math.isfinite, (start, speed, metres, turn))) and start >= 0 and speed > 0
            and metres > 0 and (turn > 0 or "-THTurns" not in args)
            and result["ok"] and result["route"] == route and not result["free"] and not result["flight"]
            and metres <= result["walk_m"] <= metres + .5 and result["ground_checks"] > 0
            and not result["missing_floor"] and not result["blocked"]):
        raise ValueError(f"Incomplete or obstructed walk: {result}")

    with (folder / "frames.csv").open(encoding="utf-8-sig", newline="") as fp:
        frames = list(csv.DictReader(fp))
    if len(frames) != result["frames"] or any(int(r["frame"]) != i for i, r in enumerate(frames, 1)):
        raise ValueError("Incomplete frame capture")
    rows = [r for r in frames if r["phase"] == "1"]
    if not rows or int(rows[-1]["frame"]) - int(rows[0]["frame"]) + 1 != len(rows):
        raise ValueError("Missing or interrupted measurement")
    if "-THBack" in args and (rows[0]["leg"] != "0" or rows[-1]["leg"] != "1"):
        raise ValueError("Missing return leg")
    events = {"levels_added", "levels_removed", "gc_count", "gc_ms", "dx12", "dlss_on"}
    verified = events.issubset(rows[0])
    if not verified and (not allow_unverified or events.intersection(rows[0])):
        raise ValueError("Missing runtime instrumentation")
    expected = dict(out_x="1920", out_y="1080", internal_x="1281", internal_y="721",
                    quality="0", aa="0", weather="3", fg_request="0", fg_active="0")
    if verified:
        expected.update(dx12="1", dlss_on="1")
    for i, r in enumerate(rows):
        if any(r[k] != v for k, v in expected.items()):
            raise ValueError(f"Unexpected rendering profile at frame {r['frame']}")
        if None in r or any(v is None or not math.isfinite(float(v)) for v in r.values()) or float(r["ms"]) <= 0:
            raise ValueError("Invalid sample")
        if i and abs(1000 * (float(r["t"]) - float(rows[i-1]["t"])) - float(r["ms"])) > .002:
            raise ValueError("Timestamp mismatch")

    ms = sorted(float(r["ms"]) for r in rows)
    peak = max(rows, key=lambda r: float(r["ms"]))
    controls = sorted(f for f in flags if f.startswith("-TH") and f not in required
                      and f.partition("=")[0] not in {"-THFolder", "-THRoute", "-THMetres",
                                                       "-THVelocity", "-THAt", "-THTurns", "-THInterval"})
    data = dict(run=folder.name, binary=PureWindowsPath(launch["binary"]).name,
                sha256=launch.get("sha256", ""), render_check="runtime" if verified else "request-only",
                route=route, start_m=start, metres=metres, cm_s=speed, turn_s=turn, extra=" ".join(controls),
                frames=len(ms), seconds=round(sum(ms)/1000, 3), fps=round(1000*len(ms)/sum(ms), 2))
    for key, fraction in (("p99_ms", .99), ("p999_ms", .999), ("max_ms", 1)):
        data[key] = round(ms[math.ceil(len(ms)*fraction)-1], 2)
    for key, limit in (("gt16_67", 1000/60), ("gt33_33", 1000/30), ("gt50", 50), ("gt100", 100)):
        data[key] = sum(t > limit for t in ms)
    for key in ("gt_ms", "rt_ms", "rhi_ms", "gpu_ms", "draws", "local_mib", "ram_mib", "commit_mib"):
        data["mean_"+key] = round(sum(float(r[key]) for r in rows)/len(ms), 2)
    for key in ("local_mib", "nonlocal_mib", "ram_mib", "commit_mib", "over_mib"):
        data["max_"+key] = max(float(r[key]) for r in rows)
    data["peak_at_s"] = round(float(peak["t"]) - float(rows[0]["t"]), 3)
    for key in ("frame", "wp_busy", "gt_ms", "rt_ms", "gpu_ms", "levels_added", "levels_removed", "gc_ms"):
        data["peak_"+key] = peak.get(key, "")
    for key in ("levels_added", "levels_removed", "gc_count"):
        data["sum_"+key] = sum(int(r[key]) for r in rows) if verified else ""
    data["max_gc_ms"] = max(float(r["gc_ms"]) for r in rows) if verified else ""
    data["clip_bytes"] = result.get("clip_bytes", "")
    data["verified_keys"] = result.get("verified_keys", "")
    if "-THVerifyClips" in args and (result.get("verified_keys", 0) <= 0 or result.get("clip_bytes", 0) <= 0):
        raise ValueError("Missing clip verification")
    for key in ("driver_cache", "pso_log", "pso_save", "sky_texture", "parallel_gc"):
        data[key] = result.get(key, "")
    if "gc_pre_ms" in rows[0]:
        largest = max(rows, key=lambda r: float(r["gc_ms"]))
        data["largest_gc_frame"] = largest["frame"] if float(largest["gc_ms"]) else ""
        for key in ("gc_pre_ms", "gc_reach_ms", "gc_post_ms"):
            data["largest_"+key] = largest[key]
    else:
        for key in ("frame", "pre_ms", "reach_ms", "post_ms"):
            data["largest_gc_"+key] = ""
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", type=Path, nargs="+")
    parser.add_argument("--allow-unverified", action="store_true",
                        help="Allow older captures without DX12, DLSS and level/GC fields")
    opts = parser.parse_args()
    results = [summarize(p, allow_unverified=opts.allow_unverified) for p in opts.folders]
    writer = csv.DictWriter(sys.stdout, fieldnames=results[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)
