import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Attach the alternate render data to the existing playable launch track only.
Population entries outside the two participating slots are left untouched."""
def fit(new,dyn,db,group,report):
    g=group['excursionRefit'];replace=g['replace']
    assert 'excursion'in new
    members=[e for e in new['instances'] if e['track']==44]
    assert set(e['id']for e in members)==set(replace) and len(members)==2
    def register(uid):
        assert uid in db and not db[uid]['collision']
        if uid not in dyn['meshes']:dyn['meshes'].append(uid)
        return uid
    for row in members:
        assert row['family']=='71' and row['role']=='follow'
        row['id']=register(replace[row['id']])
    for uid in g['mount']:
        new['instances'].append(dict(members[0],id=register(uid),name='Excursion / shell seats, ventilation and service gate'))
    for door in g.get('doors',[]):
        new['instances'].append(dict(members[0],id=register(door['id']),name='Excursion / sliding gangway leaf',family='green',local=door['leaf']))
    for cast in g['passengers']:
        uid=cast['id']
        assert db[uid]['materials'][0][0]=='Crowd'
        new['instances'].append(dict(members[0],id=register(uid),at=cast['at'],passenger=cast['phase'],family='onboard',name='Excursion / river observer',distance=160))
    report['CityLaunch']={'track':44,'hull':2,'additions':len(g['mount']),'travellers':len(g['passengers'])}
