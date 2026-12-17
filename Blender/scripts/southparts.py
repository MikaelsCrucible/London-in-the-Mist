"""Retain OSM building:part footprints as well as the parent outlines. Run with the GIS Python."""
from pathlib import Path
import pickle,json
from shapely.geometry import mapping
ROOT=Path(__file__).resolve().parents[1]
parts={535308526,716813206,535308537,717129420,717129421,717129422,717129423}
areas=pickle.load(open(ROOT/'build/osm.bin','rb'))['area']
geo={i:[t,mapping(g)] for i,t,g in areas if i in parts}
assert set(geo)==parts
(ROOT/'build/southbank_parts.json').write_text(json.dumps(geo,ensure_ascii=False),encoding='utf8')
