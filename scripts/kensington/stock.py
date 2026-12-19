"""Reproduce the selected Poly Haven CC0 channels. No API calls during scene creation."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import argparse

CACHE = Path(__file__).resolve().parents[2] / 'build/kensington/asset-study'
LOCK = Path(__file__).with_name('stock.json')
HOST = 'https://dl.polyhaven.org/file/ph-assets/'


def verify(fetch=False):
    rows = json.loads(LOCK.read_text())
    for row in rows:
        name = row['path']
        out = CACHE / name
        if CACHE.resolve() not in out.resolve().parents:
            raise ValueError(name)
        if out.exists() and sha256(out.read_bytes()).hexdigest() == row['sha256']:
            continue
        if not fetch:
            raise ValueError(f'Missing or changed {name}. Run stock.py --fetch')
        out.parent.mkdir(parents=True, exist_ok=True)
        raw = subprocess.check_output([
            'curl', '-fsSL', '--retry', '2', '--max-time', '100', '--proto', '=https',
            '-A', 'SouthKenMap/1.0 (London-in-the-Mist local Blender asset study)', HOST + row['file']])
        if sha256(raw).hexdigest() != row['sha256']:
            raise ValueError(f'Asset checksum changed for {name}')
        tmp = out.with_suffix('.partial')
        tmp.write_bytes(raw)
        tmp.replace(out)
    print(f'Poly Haven CC0: {len(rows)} verified images')
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    verify(parser.parse_args().fetch)
