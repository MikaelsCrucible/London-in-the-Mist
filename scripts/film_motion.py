"""Patch the display meshes of exactly the Swiss clock's two moving parts.
The travel, timing, dial and all 1219 unrelated records are structurally
compared both before and after serialization. The source directory is read-only."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_zone import *
import pack as pk
def install(parts,tmp,docs,db):
    edits=[e for layer in parts for e in layer.get('swissOverlays',())]
    if not edits:return []
    assert len(edits)==2 and {a['dial']for a in edits}=={4,5}
    target='Survey/Population.json'
    dyn=read(tmp/'dynamic.json')
    q=read(tmp/target)
    reversals={}
    for change in edits:
        i=change['dial'];src=change['old'];dst=change['id']
        assert dst in db and src in db and dst!=src
        records=[(j,k)for j,k in enumerate(q['instances'])if k.get('id')==src]
        assert len(records)==1
        index,k=records[0]
        assert k['family']=='bells' and k['role']=='swiss' and k['part']==i
        assert 'Swiss Court'in k['name']
        xy=np.array(k['at'][:2][::-1])*.01
        # The entire swept horizontal disk and rod fit inside the agreed area.
        from shapely.geometry import Point
        assert domain().covers(Point(xy).buffer(1.72))
        k['id']=dst;reversals[index]=src
        if dst not in dyn['meshes']:dyn['meshes'].append(dst)
    pk.write(tmp/target,q);pk.write(tmp/'dynamic.json',dyn)
    backup=read(tmp/target)
    for j,src in reversals.items():backup['instances'][j]['id']=src
    assert backup==read(BASE/target)
    assert read(tmp/'dynamic.json')['meshes'][:-2]==read(BASE/'dynamic.json')['meshes']
    docs.pop(target)
    return edits
