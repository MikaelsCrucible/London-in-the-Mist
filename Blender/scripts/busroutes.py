import osmium,json,pickle,collections
from pathlib import Path
geo=pickle.load(open('build/city.bin','rb'))
ids={i for i,t,p,z in geo["nodes"] if t.get("highway")=="bus_stop"}
stops=collections.defaultdict(set)
class BusRelation(osmium.SimpleHandler):
 def relation(self,r):
  ref=r.tags.get('ref')
  if not ref or r.tags.get('route') not in ('bus','trolleybus'):return
  for m in r.members:
   if m.type=='n' and m.ref in ids:stops[m.ref].add(ref)
BusRelation().apply_file('source/geo/London.osm.pbf')
data={k:sorted(v,key=lambda s:(not s.isdigit(),int(s) if s.isdigit() else s)) for k,v in stops.items()}
Path('build/stops.json').write_text(json.dumps(data,indent=1,ensure_ascii=False),'utf8')
for i,t,p,z in geo['nodes']:
 if i in ids and -297<p[0]<178 and -358<p[1]<-314: print(i,t.get('name'),data.get(i))
