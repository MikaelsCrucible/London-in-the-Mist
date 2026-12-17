import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Specific refit for track 44 alone. Other traffic keeps its original trimmings,
hull and material IDs. Transform relative to the berth, X at bow, -Y to shore."""
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gangport import fittings,oldrows,slide
from moving import MotionPack,transform
from cruise import trackdata,HOME
from scalpel import Slice,buf,mat
from scipy.spatial import cKDTree
from types import SimpleNamespace
SHIP=Facing('South Bank sightseeing vessel',HOME.p,HOME.a+pi/2)
REFS=['Original riverliner geometry, circulation clip 44 and Pier9.jpg used as construction reference. Port profile and boarding details are interpreted, not a replica of a named vessel.',
    'https://www.cityexperiences.com/london/city-cruises/london-eye-pier/',
    'https://www.cityexperiences.com/london/city-cruises/river-thames-sightseeing/']
def built():
    pop,track=trackdata()
    orig=[r for r in pop['instances']if r['track']==44]
    assert len(orig)==2 and all(r['family']=='71' and r['role']=='follow' for r in orig)
    db={g['id']:g for g in read(FROZEN/'geometry.json')['meshes']}
    cut=Slice(SimpleNamespace(db=db))
    tt=transform(SHIP)
    assert np.linalg.norm(np.array(tt[:2])-track(44)[0,:2])<.004
    states=np.asarray([p for k,j,p in oldrows()])
    def olddeck(xyz,d,attrs):
        r=xyz.mean(1)
        nearest=cKDTree(states[:,:2]+[.064,0.]).query(r[:,:2])[1]
        a,b,h=(r-states[nearest]).T
        sel=(abs(a-.064)<.477)&(abs(b)<.251)&(h>.001)&(h<1.405)&(mat(d)!='Walkway')
        hardware=sel&(mat(d)=='Steel')
        assert np.all(np.bincount(nearest[hardware])==32)
        assert sel.sum()==22344,sel.sum()
        return sel
    for i,r in enumerate(orig):
        source=r['id']
        rec=('Berth44','Live',i,0,source,'',1,tt)
        if not i:
            cut.cut(rec,SHIP,(-11.81,-3.81,4.012),(4.24,3.81,5.681),'Remove old deck seating and static passengers',only=olddeck)
        cut.cut(rec,SHIP,(7.567,-4.499,1.414),(9.581,-2.428,4.044),'Clear starboard boarding aperture only')
        cut.transform(source)
    assert len(cut.results)==2
    p=MotionPack('Shipyard',REFS)
    m=fittings()
    vertices=m.block()['p']
    assert permitted(vertices@rotate(SHIP.a,'z').T+SHIP.p).all()
    p.define('Shell seats and gangway',m)
    add=list(p.meshes)
    doors=[]
    for j in range(2):
        key='Gangway door '+str(j)
        mesh=slide(j)
        assert permitted(mesh.block()['p']@rotate(SHIP.a,'z').T+SHIP.p).all()
        p.define(key,mesh)
        doors.extend(dict(id=uid,leaf=616+j) for uid in p.protos[key][0])
    hull={}
    for val in cut.results:
        k=val['new']
        hull[val['original']]=k
        p.meshes[k]=val['mesh'];p.titles[k]='Landing cut'
    cast=[]
    for j,(seat,x,y,a)in enumerate([(757,-5.832,-3.286,-1.38),(760,-1.173,-3.277,-1.83),(771,-.304,3.33,1.116)]):
        old=pop['instances'][seat]
        assert old['family']=='74'and 'Observer'in old['name']
        f=Facing('Passenger %d'%j,(x,y,4.205),a)
        cast.append(dict(id=old['id'],at=transform(f),phase=33+15*j))
        t=transform(f)
        assert permitted((buf(old['id'])['p']@rotate(a,'z').T+f.p)@rotate(SHIP.a,'z').T+SHIP.p).all()
    ledger=[['Follow_Shipyard',g,'','Green / Shipyard',p.titles[g],'green/Shipyard.json',0,1]for g in p.meshes]
    rec=dict(name=p.name,source=p.sources,actors=[],meshes=list(p.meshes.values()),triangles={},crosswalk=ledger,tests=[],lamps=[],live=[],
        notes=['One playable launch. Upper deck fittings, 117 moulded chair shells, three open bays and three moving passengers.','Original hull and glass panel cuts for starboard boarding alongside the live gangway, other ships unaffected.'],
        excursionRefit=dict(replace=hull,mount=add,doors=doors,passengers=cast))
    pk.write(LAYER/(p.name+'.json'),rec)
    print(p.name,len(p.meshes),sum(m['triangles']for m in p.meshes.values()),'faces')
if __name__=='__main__':built()
