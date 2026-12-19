"""Extend the same build north. Canopy peaks are visual estimates, never surveyed trunks."""
from math import floor, hypot
import argparse

import numpy as np
import shapely as sh

from build import DOMAIN, OUT, build, dump, unique_footprints
from detail import ARCADE, TOWER, STUDY, node_data, prepare
from source import Survey, inputs, extract

NORTH = sh.union_all([sh.box(-4864,0,-2688,896), sh.box(-4864,-384,-4480,0)])
REGION = DOMAIN.union(NORTH)
PARKS = sh.box(-4820,-367,-2690,870)
MEMORIAL = (-3921.3,-261.4)
BRIDGE = (-3579.51,167.94)
PLINTHS = {f'w{i}' for i in range(372965957,372965962)}
FIRST = {
    'TQ2575':'77ba68377dc699c2a5283e96391f9a0e05d4df2d080e9f3ba56aabd18df9d6c0',
    'TQ2580':'5828fc22d79cfd2ace84649b45f6fb55eada57dcb1778333e0a526fac1d55416',
}


def canopy(items, nodes, survey):
    parks = sh.union_all([g for g,p in items if p['id'] in ('w3986346','w372975520')]).intersection(PARKS)
    avoid = [sh.Point(MEMORIAL).buffer(35), sh.Point(BRIDGE).buffer(64)]
    for g,p in items:
        if not g.intersects(PARKS):
            continue
        if 'width' in p:
            avoid.append(g.buffer(p['width']*.5+.8))
        elif p['layer'] in ('water','building','plaza'):
            avoid.append(g.buffer(1.6))
    blocked = sh.STRtree(avoid)
    sh.prepare(parks)
    occupied = {}
    trees = []
    def plant(x,y,h,osm_id=None):
        if not sh.contains_xy(parks,x,y) or len(blocked.query(sh.Point(x,y),predicate='within')):
            return
        a,b=floor(x/12),floor(y/12)
        sep=4 if osm_id else min(13,max(8,h*.62))
        for i in range(a-2,a+3):
            for j in range(b-2,b+3):
                if any(hypot(x-u,y-v)<sep for u,v in occupied.get((i,j),())):
                    return
        occupied.setdefault((a,b),[]).append((x,y))
        trees.append([float(x),float(y),round(float(np.clip(h,6,31)),1),osm_id])

    height=survey.first-survey.data['dtm']
    for f in nodes:
        if f['kind']=='tree':
            x,y=f['xy']
            i,j=int(x-survey.west),int(survey.north-y)
            h=float(np.nanpercentile(height[j-4:j+5,i-4:i+5],90))
            plant(x,y,h if np.isfinite(h) and h>3 else 9,f['id'])
    # Local maxima cross-checked against the neighbouring canopy cover.
    candidates=[]
    for j in range(survey.north-870,survey.north+360,10):
        # Keep the park sampling lattice fixed when a wider survey starts farther west.
        for i in range(-4818-survey.west,-2698-survey.west,10):
            sample=height[j:j+10,i:i+10]
            if (sample>5).sum()<35:
                continue
            a,b=np.unravel_index(np.nanargmax(sample),sample.shape)
            h=sample[a,b]
            if 7<h<40:
                candidates.append((float(h),survey.west+i+b+.5,survey.north-j-a-.5))
    for h,x,y in sorted(candidates,reverse=True):
        plant(x,y,h)
    return trees


def studio_footprints(items):
    """The business school is also mapped as part of the older City & Guilds block."""
    business, = [g for g, p in items if p['id'] == 'w110085223']
    for g, p in items:
        if p['id'] == 'w110085228':
            g = g.difference(business)
            if g.is_empty or not g.is_valid:
                raise ValueError("Check the surveyed City & Guilds outline")
        yield g, p


def produce(items, survey, folder, info, output, *, studio=False, domain=REGION):
    extra = set()
    if studio:
        items = list(studio_footprints(items))
        extra = {'w110085216', 'w110085223', 'w101322161', 'w867652117'}
    build(items, survey, info, output, replacements={ARCADE,TOWER} | PLINTHS | extra, domain=domain)
    if studio:
        from rail_layout import check_survey, cut_ground
        check_survey(folder,output)
        cut_ground(output)
    prepare(items, output, node_data(folder, STUDY))
    nodes=node_data(folder,PARKS)
    trees=canopy(items,nodes,survey)
    seats=[f for f in nodes if f['kind']=='bench' and REGION.contains(sh.Point(f['xy']))]
    dump(output/'park.json',dict(trees=trees,benches=seats,memorial=MEMORIAL,bridge=BRIDGE))
    print(len(trees), 'park trees including', sum(bool(t[3]) for t in trees), 'OSM trees,',len(seats),'benches')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true', help='fetch missing EA first returns and base data')
    parser.add_argument('--studio', action='store_true', help='reserve the atrium and entrance for bespoke meshes')
    args=parser.parse_args()
    folder=OUT/'source'
    info=inputs(folder,args.fetch,FIRST)
    survey=Survey(folder,1536,True)
    items=list(unique_footprints(extract(folder,survey,REGION)))
    produce(items,survey,folder,info,OUT/('studio' if args.studio else 'gardens'), studio=args.studio)
