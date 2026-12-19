"""Render the saved, packed studio scene without changing the blend on disk."""
import argparse
from pathlib import Path
import sys
import time
import bpy

sys.path.insert(0,str(Path(__file__).resolve().parent))
from surfaces import daylight


def options():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--views',nargs='+',required=True)
    p.add_argument('--weather',nargs='+',choices=['sun','cloud','dusk'],default=['cloud'])
    p.add_argument('--samples',type=int,default=32)
    p.add_argument('--width',type=int,default=1920)
    p.add_argument('--output',default='plates')
    return p.parse_args(sys.argv[sys.argv.index('--')+1:])


def main():
    args=options()
    s=bpy.context.scene
    folder=Path(bpy.data.filepath).parent/args.output
    s.render.resolution_x=args.width
    s.render.resolution_y=round(args.width*.625)
    s.render.resolution_percentage=100
    s.cycles.samples=args.samples
    s.render.image_settings.file_format='PNG'
    markers={m.camera.name:m for m in s.timeline_markers if m.camera}
    unknown=set(args.views)-markers.keys()
    if unknown:
        raise ValueError(f'Unknown view(s) {sorted(unknown)}. Available: {sorted(markers)}')
    for mode in args.weather:
        daylight(s,mode)
        for name in args.views:
            marker=markers[name]
            s.frame_set(marker.frame)
            assert s.camera.name==name
            s.render.filepath=str(folder/f'{name}-{mode}.png')
            start=time.monotonic()
            bpy.ops.render.render(write_still=True)
            print(name,mode,round(time.monotonic()-start,2),flush=True)


if __name__=='__main__':
    main()
