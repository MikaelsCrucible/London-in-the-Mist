import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Site-specific doorway survey, generated once per geometry stage.
Stores small hit lists instead of repeatedly loading the entire project."""
from outlets import *
from scalpel import *
from collections import defaultdict
import json
from functools import lru_cache
@lru_cache(12)
def buffer(g):
    return buf(g)
def visible_boxes(s,q,lo=None,hi=None,types=None):
    h=s.door
    lo=np.array(lo if lo is not None else [-2.3,-.915,-.6])
    hi=np.array(hi if hi is not None else [2.3,s.depth+.32,3.05])
    for rec in q.touching(h,lo,hi):
        label,tier,j,k,g,proxy,n,t=rec
        if types and tier not in types:continue
        d=buffer(g)
        pp=h.local(position(t,d['p']))
        a=pp[d['f']]
        keep=(np.max(a,axis=1)>=lo).all(1)&(np.min(a,axis=1)<=hi).all(1)
        if keep.any():yield rec,d,a[keep],np.flatnonzero(keep)
def survey(s,q):
    actors=[]
    for rec,d,a,ii in visible_boxes(s,q):
        label,tier,j,k,g,proxy,n,t=rec
        p=a.reshape(-1,3);mn=p.min(0);mx=p.max(0)
        names=Counter(mat(d)[ii]).most_common(5)
        # Slice the centreline horizontally and vertically for a quick screen at the sill, torso and head.
        lines={}
        for y in [-.7,0.,.39,1.,1.65,2.8,4.]:
            floor=a[((a.min(1)[:,:2]<[.048,y+.06])&(a.max(1)[:,:2]>[-.048,y-.06])).all(1)]
            vals=floor[:,:,2]
            lines[str(y)]=list(set(np.round(vals.mean(1)[np.ptp(vals,axis=1)<.012],3).tolist()))[:10]
        span={}
        for z in [.36,1.03,1.56,2.09]:
            v=a[((a[:,:,[0,2]].min(1)<[.039,z])&(a[:,:,[0,2]].max(1)>[-.039,z])).all(1)]
            span[str(z)]=sorted(set(v[:,:,1].mean(1)[np.ptp(v[:,:,1],axis=1)<.297].round(3).tolist()))[:17]
        actors.append(dict(label=label,tier=tier,id=g,items=n,k=k,tri=len(ii),min=mn.round(3).tolist(),max=mx.round(3).tolist(),materials=names,surfaces=lines,planes=span))
    return actors
def brief(rows):
    for i,ls in rows.items():
        print(i,' '.join(f"{a['tier'][0]}{a['id'][2:7]}{('*'+str(a['items'])) if a['items']>1 else ''}:"+','.join(map(str,a['planes']['1.56'][:6]))for a in ls if a['tier']=='Walk'or a['planes']['1.56']))
if __name__=='__main__':
    stage=sys.argv[1]if len(sys.argv)>1 else 'skylark'
    q=StreetBook(stage)
    results={}
    for s in green_shops():
        results[str(s.idx)]=survey(s,q)
    pk.write(ROOT/'build/green'/('thresholds_'+stage+'.json'),results)
    brief(results)
