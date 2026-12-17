"""Geometry batches split into streaming cells. Collision never references the render material."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk,shutil
from pathlib import Path
ROOT=pk.R/'build/public/roads'
FILES=['Streets','Kerb']
def all_sheets(names=None):
    for name in names or FILES:
        q=pk.read(ROOT/'sheets'/(name+'.json'))
        yield name,q
def actor(row):
    return dict(tier=row['tier'],label=row['label'],at=row['at'],cell=row['cell'],builder=False,
        components=[dict(mesh=row['component'],proxy='',kind=0,items=[row['pose']])])
def walks():
    for key,q in all_sheets():
        for r in q['actors']:
            if r['tier']=='Walk':yield actor(r)
def bring(counts):
    report={}
    for key,q in all_sheets():
        family=q['actors']
        report[key]={k:q[k]for k in ('triangles','source','evidence')}
        pk.all_meshes.update({m['id']:m for m in q['meshes']})
        for r in family:
            prop=actor(r)
            # Bind extra blockers in the existing neighbourhood so every dynamic
            # streaming event loads the foundation and kerb as one unit.
            foot=r['label'].replace(key+'_Walk','Footing')
            target=foot if r['tier']=='Walk' and foot in pk.actors else r['label']
            if target in pk.actors:
                assert target==foot and r['tier']=='Walk' and pk.actors[target]['at']==r['at']
                pk.actors[target]['components'].extend(prop['components'])
            else:pk.actors[target]=prop
            pk.indexes.append([target,r['component'],'','Road network',key,'sections.csv',0,1])
        counts['streetSurfaces'+key]=len(family)
    pk.write(pk.root/'carriageways.json',report,True)
    shutil.copy2(ROOT/'sections.csv',pk.root/'sections.csv')
    pk.log('Paving ready',list(report))
