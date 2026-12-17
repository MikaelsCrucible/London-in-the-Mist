import osmium as o,pyproj,json,os,collections
from shapely.geometry import shape, mapping,box
import shapely as sh
pyproj.datadir.append_data_dir(os.path.abspath('source/geo'))
p=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
def xy(x,y):
 X,Y=p.transform(x,y);return (round(X-530500,3),round(Y-180000,3))
def near(x,y):return -.158<x<-.085 and 51.479<y<51.525
db=collections.defaultdict(list)
a=o.geom.WKBFactory()
def area(item):
 if len(item.tags)==0:return
 try:
  n=next(iter(next(iter(item.outer_rings()))))
  if not near(n.lon,n.lat) and not item.tags.get('water'):return
  geom=sh.from_wkb(a.create_multipolygon(item))
  if not geom.intersects(boundary):return
  geom=sh.transform(geom,lambda x,y:tuple(__import__('numpy').round(j-offset,3) for j,offset in zip(p.transform(x,y),(530500,180000))),interleaved=False)
  db['area'].append((item.orig_id(),dict(item.tags),mapping(geom)))
 except Exception as e:
  if not isinstance(e,StopIteration) and len(errors)<4:errors.append(str(e))
boundary=box(-.153,51.482,-.087,51.522)
errors=[]
class Read(o.SimpleHandler):
 def node(self,n):
  if len(n.tags)>0 and near(n.lon,n.lat) and any(k in n.tags for k in ('natural','highway','amenity','man_made','historic','railway','public_transport','tourism','entrance','barrier','name','shop','bridge:support')):
   db['node'].append((n.id,dict(n.tags),xy(n.lon,n.lat)))
 def way(self,w):
  if not len(w.tags) or not len(w.nodes):return
  try:
   n=w.nodes[0]
   if not near(n.lon,n.lat) and 'water' not in w.tags and 'waterway' not in w.tags:return
   db['way'].append((w.id,dict(w.tags),[xy(l.lon,l.lat) for l in w.nodes]))
  except o.InvalidLocationError:pass
 def area(self,item):area(item)
Read().apply_file('source/geo/London.osm.pbf',locations=True,idx='flex_mem')
print({k:len(v) for k,v in db.items()},errors,p.get_last_used_operation())
json.dump(db,open('source/geo/local.json','w'),separators=(',',':'))
