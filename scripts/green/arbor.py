import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Regenerate only a small cached index of the final City_30 tree transforms."""
from streets import *
from surgery import refs,placements,places
from scipy.spatial import cKDTree
def index():
    data=read(ROOT/'build/green/registry.json')
    tag={str(n):t for n,t,*_ in data['nodes'] if t.get('natural')=='tree'}
    observed=[(str(n),*xy)for n,t,*xy in data['nodes'] if t.get('natural')=='tree'and (t.get('species')or t.get('genus'))]
    nids=[t[0] for t in observed];xy=cKDTree([v[1:]for v in observed])
    db=list(csv.DictReader((FROZEN/'trees.csv').open(encoding='utf-8-sig')))
    reg=cKDTree(np.array([[v['east'],v['north']]for v in db],float))
    moves={(q['actor'],q['mesh'],tuple(q['transform'])):q['destination']for file in LAYER.glob('*.json') for q in read(file).get('retiredInstances',[]) if q.get('destination')and q.get('tree')}
    found=[]
    for k in np.flatnonzero(permitted(places())):
        a,c,t=placements()[k];g=c['mesh']
        if a['tier']!='Foliage' or not c.get('proxy'):continue
        txt=refs()[g][0][4]
        if not txt.startswith('Platanus'):continue
        q=np.array([t[1],t[0]])*.01
        d,l=reg.query(q);d2,l2=xy.query(q)
        v=db[l];idx=v['Source node']; tags=tag.get(idx,{})
        if d2<1.05 and not (tags.get('genus')or tags.get('species')):tags=tag[nids[l2]]
        tt=moves.get((a['label'],g,tuple(t)),t)
        found.append(dict(t=tt,id=idx,species=tags.get('species',tags.get('genus','')),name=txt,profile=v['profile'],nearest=round(d,3)))
    assert len(found)>276
    pk.write(ROOT/'build/green/arbor.json',found)
    print(len(found),Counter(t['species']for t in found),Counter(t['name']for t in found),max(t['nearest']for t in found))
if __name__=='__main__':index()
