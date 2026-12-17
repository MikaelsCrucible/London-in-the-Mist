"""Transfer Blender's garment-only weights from matching vertex topology.
This keeps the authored hand, face and hair exactly on their original maps.
Seated, static and original animated characters keep their original colours.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
from pack import np
import re
TEMPLATES=(534,535,536,546,553,554,560,565,566,569,570,579)
def wardrobe(root):
    ledger=[]
    catalogue=pk.read(root/'Survey/Population.json')
    moving=pk.read(root/'dynamic.json')
    byTrack={item['track']:item for item in catalogue['instances'] if item['family']=='75'}
    replace={}
    for who in TEMPLATES:
        actor=next(a for a in pk.objs if a['track']==who)
        name=re.search(r'Londoner (\d+)',actor['name'])[1]
        source=next(a for a in pk.anchors if a['prototype']=='Londoner • '+name+'.0')
        geom=pk.raw(actor['geometry'])
        cloth=pk.raw(source['geometry'])
        assert np.array_equal(geom['f'],cloth['f'])and np.array_equal(geom['uv'],cloth['uv'])
        assert len(geom['p'])==len(cloth['fabric'])
        b=pk.prep(actor,False)
        assert 'motion'in b
        b['fabric']=cloth['fabric'].astype('f4')
        mu=pk.binary(b,'Proto',False,False)
        old=byTrack[who]['id']
        assert old in moving['meshes']
        replace[old]=mu
        ledger.append(dict(actor=who,source=source['geometry'],motion=actor['geometry'],faces=len(b['f']),
            mask=float(b['fabric'].mean()),mesh=mu,old=old))
    for item in catalogue['instances']:
        item['id']=replace.get(item['id'],item['id'])
    moving['meshes']=sorted(set(replace.get(stage,stage)for stage in moving['meshes']))
    poses={}
    for i in (535,536,553,554):
        buddy=next(a for a in pk.objs if a['track']==i)
        accessory=next(a for a in pk.objs if a['parent']==buddy['name']and 'Umbrella'in a['name'])
        pose=np.array(accessory['basis']).reshape(3,4)
        assert np.allclose(pose[:,:3],np.eye(3))
        poses[str(i)]=pk.xyz(pose[:,3])
    catalogue['umbrellaGrips']=poses
    pk.write(root/'Survey/Population.json',catalogue)
    pk.write(root/'dynamic.json',moving)
    pk.write(root/'wardrobe.json',ledger,True)
    pk.log('Transferred',len(replace),'garment masks; restored',len(poses),'umbrella positions')
