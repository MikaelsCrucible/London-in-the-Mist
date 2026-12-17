"""Assemble verified additive modules. City_21 is the unchanged input."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_zone import *
import pack as pk
import hashlib,shutil,os,collections,re
def checksum(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def overlay(keys,name,prefix='First',on_stage=None):
    assert re.fullmatch('[a-z][a-z0-9_]{2,26}',name)
    out=ROOT/'build'/name
    if out.exists():raise SystemExit('Use an unused build identifier to keep previous assets.')
    parts=[read(LAYER/(k+'.json'))for k in keys]
    actors=[a for g in parts for a in g['actors']]
    ids=[a['label']for a in actors]
    assert len(ids)==len(set(ids)) and actors
    data=read(BASE/'map.json')
    assert not set(ids)&{a['label']for a in data['actors']}
    meshes=read(BASE/'geometry.json')['meshes'];db={d['id']:d for d in meshes}
    for g in parts:
        for m in g['meshes']:
            assert (ROOT/'build/mesh'/(m['id']+'.bin')).is_file()
            if m['id']in db:assert db[m['id']]['hash']==m['hash']
            else:db[m['id']]=m
    # Copy pages and binary traffic as-is. Add one or more independent map
    # pages so the original spatial stream and other districts are preserved.
    tmp=out.parent/(name+'_assembling')
    if tmp.exists():raise SystemExit('Unfinished assembly '+str(tmp))
    shutil.copytree(BASE,tmp)
    pages=read(tmp/'pages.json')
    frozen=[*pages['pages'],'Survey/Survey.json','Survey/Population.json','Survey/Life.bytes','Survey/Pavement.bin','entrances.csv','tenants.csv','trees.csv','residential_fronts.csv']
    docs={p:checksum(BASE/p)for p in frozen}
    for idx in range(0,len(actors),184):
        page='Pages/'+prefix+'%04d.json'%(idx//184)
        assert not (tmp/page).exists(),page
        pk.write(tmp/page,dict(actors=actors[idx:idx+184]))
        pages['pages'].append(page)
    assert pages['actorCount']==len(data['actors'])
    pages['actorCount']+=len(actors)
    assert pages['actorCount']==sum(len(read(tmp/p)['actors'])for p in pages['pages'])
    pk.write(tmp/'pages.json',pages)
    prior=len(data['actors'])
    data['actors']+=actors;data['stage']=name
    pk.write(tmp/'map.json',data)
    pk.write(tmp/'geometry.json',dict(meshes=list(db.values())))
    with (tmp/'crosswalk.csv').open('a',encoding='utf-8',newline='')as f:
        for g in parts:csv.writer(f).writerows(g['crosswalk'])
    lights=[l for g in parts for l in g['lamps']]
    if lights:
        q=read(tmp/'Survey/Lights.json');q['fixtures'].extend(lights);pk.write(tmp/'Survey/Lights.json',q)
    report=read(BASE/'report.json');report.update(stage=name,meshes=len(db),uniqueTriangles=sum(x['triangles']for x in db.values()),streamingActors=prior+len(actors),
        nanite=sum(x['nanite']for x in db.values()),colliders=sum(x['collision']for x in db.values()))
    for a in actors:
        t=report['tiers'][a['tier']];t['actors']+=1
        for c in a['components']:
            t['components']+=1;t['placements']+=len(c['items'])
            t['triangles']+=len(c['items'])*db[c['mesh']]['triangles']
    from film_motion import install
    swaps=install(parts,tmp,docs,db)
    from film_recut import apply
    cuts=apply(parts,tmp,docs,db,data,report)
    from film_renew import apply as placements
    made=placements(parts,tmp,docs,db,data,report)
    if on_stage:
        on_stage(parts,tmp,docs,db,data,report)
        prior-=len(report.get('emptyGreenCells',[]))
    details=[dict(name=g['name'],notes=g['notes'],source=g['source'],testShots=len(g['tests']),cells=len(g['actors']),triangles=g['triangles'])for g in parts]
    report['details']['firstEdition' if prefix=='First' else prefix]=details
    pk.write(tmp/'report.json',report,True)
    assert all(checksum(tmp/k)==v for k,v in docs.items())
    pk.write(tmp/'frozen.json',dict(source=BASE.name,retained=prior,files=docs,layer=details,swissOverlays=swaps,refits=cuts,restorations=len(made)),True)
    tmp.rename(out)
    pk.log('Kept',prior,'actors and',len(docs),'files byte-identical. New',len(actors),'cells',len(db)-len(meshes),'meshes',name)
if __name__=='__main__':overlay(sys.argv[2:],sys.argv[1])
