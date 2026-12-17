"""Street life / read the local ODbL snapshot once. Independent of the art packages."""
from pathlib import Path
import sys,os,math,collections,hashlib
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
sys.path.insert(0,str(Path(__file__).resolve().parent))
if not any(a.startswith('--set=') for a in sys.argv):sys.argv.append('--set=tavern')
from film_zone import ROOT,BASE,read,permitted,rows,domain,source,sh
import numpy as np
import pack as pk
OUT=ROOT/'build/streetlife'
OUT.mkdir(exist_ok=True)

import osmium as osm
from pyproj import Transformer
SRC=Path('D:/伦敦复刻/source/geo/London.osm.pbf')
def run():
    cv=Transformer.from_crs(4326,27700,always_xy=True)
    nodes=[]
    match=osm.filter.TagFilter(('emergency','fire_hydrant'),('emergency','water_tank'),('man_made','manhole'),('utility','hydrant'),('man_made','monitoring_station'),('amenity','waste_basket'),('amenity','waste_disposal'),('man_made','street_cabinet'),('amenity','recycling'),('man_made','drain'),('man_made','water_tap'),('waterway','drain'),('highway','traffic_signals'),('highway','crossing'),('barrier','kerb'),('highway','street_lamp'),('natural','tree'),('amenity','bench'),('barrier','bollard'),('man_made','hydrant'),('emergency','fire_service_inlet'),('amenity','drinking_water'),('highway','traffic_signals:pedestrian_crossing'))
    for n in osm.FileProcessor(str(SRC),osm.osm.NODE).with_filter(match):
        if -.165<n.lon<-.085 and 51.475<n.lat<51.535:nodes.append([n.id,dict(n.tags),n.lon,n.lat])
    xy=np.asarray(cv.transform(*np.asarray([v[2:]for v in nodes]).T)).T-[530500.,180000.]
    pts=[[v[0],v[1],*p.round(4)]for v,p,ok in zip(nodes,xy,permitted(xy))if ok]
    pk.write(OUT/'nodes.json',dict(nodes=pts,credit='© OpenStreetMap contributors (ODbL 1.0), '+SRC.name,crs='EPSG:27700 metres minus East 530500, North 180000',sha=hashlib.sha256(SRC.read_bytes()).hexdigest()))
    print(len(pts),collections.Counter(next((t[k]for k in ('emergency','amenity','man_made','highway','barrier','natural','waterway','utility')if k in t),'')for _,t,*_ in pts))
if __name__=='__main__':run()
