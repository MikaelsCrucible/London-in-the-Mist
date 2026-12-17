"""The user's green and purple scope, derived from the same geometry as
the progress diagram. Capsule loading and movement are never fenced."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

import numpy as np,shapely as sh,json,csv
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'build/tavern'
LAYER=ROOT/'build/first'
LAYER.mkdir(exist_ok=True)
def read(p):return json.loads(p.read_bytes().decode('utf-8-sig'))
def rows(n):return list(csv.DictReader((BASE/(n+'.csv')).open(encoding='utf-8-sig')))
@lru_cache(None)
def walls():return np.load(ROOT/'build/tenements/frontages.npz')
def line(i,a=0.,b=None):
    q=walls();i=int(i)
    return q['p'][i]+np.array([[float(a)],[q['L'][i] if b is None else float(b)]])*q['t'][i]
def houses():return [r for r in rows('residential_fronts')if r['method']in('documented','street photo')]
def special():return read(BASE/'photographed.json')['sites']
def source():
    green=[np.asarray(q['waypoints'])[:,[2,1]]*.01 for q in read(BASE/'Survey/Survey.json')['routes']]
    shops=[line(f['wall'],f['start'],f['end'])for f in special()]
    homes=[line(f['wall']) for f in houses()]
    assert (len(green),len(shops),len(homes))==(14,22,213)
    return [(green,48.),(shops,68.),(homes,39.)]
@lru_cache(None)
def domain():
    shape=sh.union_all([sh.union_all(sh.buffer([sh.LineString(c)for c in curves],b,quad_segs=6))for curves,b in source()])
    sh.prepare(shape)
    return shape
def permitted(p):
    return sh.intersects_xy(domain(),p[...,0],p[...,1])
def stats():
    from collections import Counter
    print('scope',round(domain().area),'m2',Counter(r['method']for r in houses()))
    for xy in [[-320.593,-209.934],[0,0],[-2130.,-1371.]]:print(xy,permitted(np.array(xy)))
if __name__=='__main__':stats()
