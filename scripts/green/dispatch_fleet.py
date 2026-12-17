import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Stage a strictly mask-controlled, paired alternate for each original vehicle component."""
from core import *
def enlist(new,dyn,db,group,report):
    with open(FROZEN/'Survey/Circulation.bin','rb') as f:
        _,n=np.fromfile(f,'I',2)
        clips=np.fromfile(f,'<u4,<u4,<f4,<i4,<i4',int(n))
    delta=[];touched=set();roots=set()
    for row in new['instances']:
        if row['family'] not in ('72','73'):continue
        k=row['id']
        if k not in group['motors']:continue
        j=row['track'];assert 0<=j<len(clips)
        root=int(clips[j][3]);assert root>=0 and root==clips[root][3]
        row.update(greenFleet=-1,vehicleRoot=root)
        roots.add(root);touched.add(k)
        for uid in group['motors'][k]:
            assert uid in db
            delta.append(dict(row,id=uid,greenFleet=1))
            if uid not in dyn['meshes']:dyn['meshes'].append(uid)
    assert touched==set(group['motors'])
    new['instances'].extend(delta)
    report['Fleet']={'rootTracks':len(roots),'substitutions':len(touched),'newComponents':len(delta)}
