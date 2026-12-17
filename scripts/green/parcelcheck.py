import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Read only the contributing geometry for a proposed street correction."""
from threshold_survey import visible_boxes,mat,Counter
from scalpel import *
from doorframe import profiles
from types import SimpleNamespace
from functools import lru_cache
from scout import geo,Transformer

def field(h,q,lo,hi,types=None):
    return visible_boxes(SimpleNamespace(door=h),q,lo,hi,types)
@lru_cache(4)
def refs(q):return Counter(r[10] for r in q.raw)
def scan(q,h,lo,hi,layers=None,min_count=1,filtered=None):
    ans=Counter()
    for rec,d,a,ii in field(h,q,lo,hi,layers):
        g=rec[4];n=refs(q)[g]
        if filtered and not filtered(rec,d,a,ii):continue
        tag=Counter(mat(d)[ii]).most_common(4)
        p=a.reshape(-1,3)
        key=g[2:8]
        if n>1 or len(ii)<min_count:
            ans[(key,rec[1],tag[0][0])]+=1;continue
        print(key,rec[1],len(a),p.min(0).round(2),p.max(0).round(2),','.join(str(s)+'/'+str(k)for s,k in tag[:3]))
    if ans:print('shared',ans.most_common(14))
def loc(lat,lon):
    p=Transformer.from_crs(4326,27700,always_xy=True)
    x,y=p.transform(lon,lat)
    v=np.array((x-530500,y-180000,5.1))
    print(lat,lon,v.round(2),COUNTY.local(v).round(2))
if __name__=='__main__':
    for e in (COUNTY.child('old',-1.32,5.89),COUNTY.child('sea',-5.179,78.11),COUNTY.child('dungeon',-5.179,148.03),COUNTY.child('north',-1.32,219.58),list(profiles())[13].h):
        print(e.name,geo(e.p),COUNTY.local(e.p).round(2))
    for point in [(51.5011113,-.1199586),(51.501636,-.1197541),(51.5018189,-.1197357),(51.5019052,-.1197404),(51.5020072,-.1197546)]:loc(*point)
