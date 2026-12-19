"""Independent extension north from the Kensington Gardens studio survey."""
import argparse
from collections import Counter
from math import atan2,cos,sin,dist
import shapely as sh

from build import OUT, dump, parts, unique_footprints
from detail import node_data
from gardens import REGION, FIRST, produce
from source import Survey, inputs, extract

NORTH=sh.box(-5248,512,-4096,1536)
DISTRICT=REGION.union(NORTH)
BAY='w684375166'
QUEENS='w107060419'
WHITELEYS='w41657430'
SOPHIA='w121375101'
PORCHESTER='w79107418'
SPECIAL={BAY,QUEENS,WHITELEYS,SOPHIA,PORCHESTER}
CORRIDOR={'Queensway','Bayswater Road','Westbourne Grove','Porchester Road',
          'Queensborough Terrace','Inverness Terrace','Inverness Place','Leinster Gardens',
          'Inverness Mews','Moscow Road','Queensway Place','Westbourne Gardens','Westbourne Terrace',
          'Pembridge Square','Prince’s Square','Princes Square','Kensington Gardens Square',
          'Palace Court','Hereford Road','Porchester Gardens','Westbourne Park Road'}


def frontages(items,nodes):
    buildings=[(g,p) for g,p in items if p['layer']=='building' and g.intersects(NORTH)]
    footprints=sh.STRtree([g for g,_ in buildings])
    anchors={p['id']:g for g,p in buildings if p['id'] in SPECIAL}
    if set(anchors)!=SPECIAL:
        raise ValueError(f'Review changed OSM buildings {SPECIAL-anchors.keys()}')
    from north_models import ANCHORS
    for key,xy in ANCHORS.items():
        footprint=anchors[key]
        if footprint.distance(sh.Point(xy))>.85:
            raise ValueError(f'Check landmark placement for {key}')
    roads=[(g,p) for g,p in items if p['layer']=='road' and p['name'] in CORRIDOR
           and g.intersects(NORTH)]
    street=sh.STRtree([g for g,p in roads])
    walls=[]
    for g,p in buildings:
        key=p['id']
        if p['height']<4 or key in SPECIAL:
            continue
        for poly in parts(sh.orient_polygons(g.simplify(.24)),'Polygon'):
            ring=list(poly.exterior.coords)
            for a,b in zip(ring,ring[1:]):
                w=dist(a,b)
                if w<3.17:
                    continue
                angle=atan2(b[1]-a[1],b[0]-a[0])
                x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
                if not NORTH.buffer(-2).contains(sh.Point(x,y)):
                    continue
                nx,ny=sin(angle),-cos(angle)
                ray=sh.LineString([(x+.43*nx,y+.43*ny),(x+29*nx,y+29*ny)])
                if len(footprints.query(sh.Point(ray.coords[0]),predicate='within')):
                    continue
                hit=street.query(ray,predicate='intersects')
                if not len(hit):
                    continue
                d,i=min((sh.Point(x,y).distance(roads[i][0].intersection(ray)),int(i)) for i in hit)
                if d<2.2 or len(footprints.query(sh.LineString([ray.coords[0],(x+nx*d,y+ny*d)]),
                                                predicate='intersects')):
                    continue
                name=roads[i][1]['name']
                walls.append(dict(id=key,street=name,xy=[x,y],length=w,angle=angle,
                                  height=p['height'],base=p['ground'],offset=d,shops=[]))
    for shop in nodes:
        if shop['kind']!='shop':
            continue
        matches=[]
        for i,row in enumerate(walls):
            a=row['angle']
            x,y=[u-v for u,v in zip(shop['xy'],row['xy'])]
            t=x*cos(a)+y*sin(a)
            v=-x*sin(a)+y*cos(a)
            if -.92<=v<13 and abs(t)<row['length']*.5:
                matches.append((abs(v),i,t))
        if matches:
            _,i,t=min(matches)
            walls[i]['shops'].append([round(t,2),shop['name'],shop['id']])
    return dict(walls=walls,anchors={k:sh.geometry.mapping(g) for k,g in anchors.items()},
                streets=[dict(id=p['id'],name=p['name'],xy=list(g.coords),width=p['width'])
                         for g,p in roads if g.geom_type=='LineString'],
                fixtures=[f for f in nodes if f['kind']!='shop'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    args=parser.parse_args()
    folder=OUT/'source'
    output=OUT/'bayswater'
    output.mkdir(exist_ok=True,parents=True)
    info=inputs(folder,args.fetch,FIRST)
    survey=Survey(folder,2176,True,west_col=0)
    items=list(unique_footprints(extract(folder,survey,DISTRICT)))
    print('Expanded survey',len(items))
    nodes=node_data(folder,NORTH)
    data=frontages(items,nodes)
    dump(output/'north.json',data)
    print('Street elevations',Counter(w['street'] for w in data['walls']))
    produce(items,survey,folder,info,output,studio=True,domain=DISTRICT)


if __name__=='__main__':
    main()
