"""Derive stop-level route numbers from the same dated regional OSM dataset.
Only direct stop and platform relations can populate the sign face.
"""
from pathlib import Path
import sys,collections,re
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
import osmium as osm
from address_book import A,SRC,load,save
def main():
    lines=collections.defaultdict(set)
    stations={q[0]for q in load(A/'public_realm.json')['node']if q[1].get('highway')=='bus_stop'}
    path=SRC/'source/geo/London.osm.pbf'
    for r in osm.FileProcessor(str(path),osm.osm.RELATION).with_filter(osm.filter.TagFilter(('route','bus'))):
        num=r.tags.get('ref','')
        if not num or not re.fullmatch(r'[a-zA-Z]?[0-9]{1,3}[a-zA-Z]?',num):continue
        for k in r.members:
            if k.type=='n' and k.ref in stations and (k.role.startswith(('stop','platform'))or not k.role):
                lines[str(k.ref)].add(num)
    ordered={k:sorted(v,key=lambda n:(n[0].isalpha(),len(n),n))for k,v in sorted(lines.items())}
    save(A/'service_flags.json',ordered)
    print(len(stations),'stations,',len(ordered),'with directly associated routes, total',sum(map(len,ordered.values())))
    print(list(ordered.items())[:4])
if __name__=='__main__':main()
