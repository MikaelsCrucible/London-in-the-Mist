import os,sys,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
os.environ['OPENBLAS_NUM_THREADS']='1'
from pack import *
from address_book import *
import osmium as osm
reader=osm.FileProcessor(str(SRC/'source/geo/London.osm.pbf'),osm.osm.NODE).with_filter(osm.filter.KeyFilter('disused:amenity','abandoned:amenity','amenity','historic','heritage','man_made','tourism','telephone','building'))
lon,lat=loc(np.array([-2270.,2270.]),np.array([-2290.,1680.]))
results={}
for node in reader:
 if not node.location.valid():continue
 x=node.location.lon;y=node.location.lat
 if not(lon[0]-.002<x<lon[1]+.002 and lat[0]-.002<y<lat[1]+.002):continue
 t={k:v for k,v in node.tags if k not in ('phone','contact:phone','email','contact:email')}
 if 'telephone' in str(t) or t.get('amenity')=='post_box':
    e,n=en(x,y)
    if abs(e)<2266 and -2289<n<1704:results[str(node.id)]=[t,round(float(e),3),round(float(n),3)]
print(len(results))
save(A/'kiosks_and_post.json',results)
