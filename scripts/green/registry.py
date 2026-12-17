import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Local OSM tags for the green district, separate from all presentation code."""
from core import *
import osmium as osm
from pyproj import Transformer
from scout import faces
REG=ROOT/'build/green/registry.json'
def run():
    src=Path('D:/伦敦复刻/source/geo/London.osm.pbf')
    keys=set(int(q['osm'])for q in faces().values())
    cv=Transformer.from_crs(4326,27700,always_xy=True)
    ways=[];nodes=[]
    only=('name','amenity','tourism','building','attraction','shop','leisure','natural','man_made','barrier','public_transport','historic','highway','artwork_type','service','entrance')
    for n in osm.FileProcessor(str(src),osm.osm.NODE).with_filter(osm.filter.KeyFilter(*only)):
        if -0.131<n.lon<-.112 and 51.498<n.lat<51.508:
            xy=np.array(cv.transform(n.lon,n.lat))-[530500.,180000.]
            if permitted(xy):nodes.append([n.id,dict(n.tags),*xy.round(4)])
    for w in osm.FileProcessor(str(src),osm.osm.WAY|osm.osm.NODE).with_locations('flex_mem').with_filter(osm.filter.EntityFilter(osm.osm.WAY)).with_filter(osm.filter.KeyFilter(*only)):
        if not len(w.nodes)or not w.nodes[0].location.valid():continue
        x=w.nodes[0]
        if w.id not in keys and not (-.135<x.lon<-.110 and 51.496<x.lat<51.511):continue
        if not all(u.location.valid()for u in w.nodes):continue
        xy=np.array(cv.transform(*np.array([[u.lon,u.lat]for u in w.nodes]).T)).T-[530500.,180000.]
        if w.id in keys or permitted(xy).any():ways.append([w.id,dict(w.tags),xy.round(3).tolist()])
    pk.write(REG,dict(nodes=nodes,ways=ways,source='© OpenStreetMap contributors, ODbL 1.0. Local snapshot '+src.name))
    print(len(ways),len(nodes))
def local(h,d=20):
    x=read(REG)
    for k,t,*v in x['nodes']:
        if np.linalg.norm(h.p[:2]-v)<d:
            if any(i in t for i in ('name','shop','amenity','tourism','attraction','leisure')):
                print(k,str(t.get('name',t.get('amenity',t.get('tourism',t.get('attraction')))))[:36],h.local([*v,h.p[2]])[:2].round(2))
    for k,t,v in x['ways']:
        if any(i in t for i in ('name','building','shop','amenity','tourism','attraction','leisure')) and np.linalg.norm(h.p[:2]-np.mean(v,axis=0))<d:
            print('way',k,str(t.get('name',t.get('building',t.get('amenity',t.get('attraction')))))[:39],h.local([*np.mean(v,0),h.p[2]])[:2].round(2))
if __name__=='__main__':run()
