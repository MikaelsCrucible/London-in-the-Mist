"""Extract current material, lane, stopping and crossing information.
Existing sources are read only. Positions in metres on the existing BNG origin.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from streetscape import *
from collections import Counter
OUT=R/'build/public/road_attributes.json'
def detail():
    original=load(STREET)
    keep=set(item[0]for item in original['way'])
    extra={};survey=Counter()
    class Sections(osm.SimpleHandler):
        def way(self,w):
            if w.id not in keep:return
            q={k:v for k,v in w.tags if k.startswith(('lane','turn:','cycleway','placement','parking','busway','divider','kerb', 'sidewalk','markings','width','tactile','bus:','cycle_barrier','crossing','maxspeed','lit','shoulder','oneway','bicycle','access','junction','motor_vehicle','foot','bicycle_road','smoothness','direction','service','area:highway','noname','traffic_calming','vehicle','taxi','surface','check_date','source:width','survey:date','access:','noexit','access','incline'))}
            if q:extra[w.id]=q
            survey.update(q.keys())
    Sections().apply_file(str(SOURCE))
    save(OUT,extra)
    print('Relevant roads',len(extra),'Widths and parking',[(k,n)for k,n in survey.most_common() if k.startswith(('parking','width','kerb'))][:41])
if __name__=='__main__':detail()
