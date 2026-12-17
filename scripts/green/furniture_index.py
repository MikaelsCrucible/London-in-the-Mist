import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Snapshot filter for original placed furniture and tagged points in the green belt."""
from streets import *
from surgery import refs,placements,places
def main():
    results=defaultdict(list)
    old=set((r['actor'],r['mesh'],tuple(r['transform']))for path in LAYER.glob('*.json') if path.stem not in ['Streetware','Passage']for r in read(path).get('retiredInstances',[]))
    labels={pk.anchors[k]['prototype']:str(k) for k in [10,12,13,14,15,16,23,26,27]}
    for k in np.flatnonzero(permitted(places())):
        a,c,t=placements()[k];g=c['mesh']
        if a['tier']not in ('Street','Blocks','Detail','Monument','Extras'):continue
        if (a['label'],g,tuple(t))in old:continue
        for tag in sorted(set(u[4].split('   ×')[0]for u in refs()[g])):
            if tag in labels:
                results[labels[tag]].append(dict(actor=a['label'],mesh=g,proxy=c.get('proxy',''),transform=t))
                break
    print({i:(len(v),len(set(tuple(q['transform'])for q in v)))for i,v in results.items()})
    nodes=read(ROOT/'build/streetlife/nodes.json')['nodes']
    results['nodes']=[q for q,inside in zip(nodes,permitted(np.asarray([q[2:]for q in nodes]))) if inside]
    pk.write(ROOT/'build/green/furnish.json',dict(results))
if __name__=='__main__':main()
