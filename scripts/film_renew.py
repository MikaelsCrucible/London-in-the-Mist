"""Move *only* a particular instance between reusable architecture recipes.
No modification of the shared geometry, of neighbouring instances, or of the input.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_zone import *
from film_recut import mesh,shelf
from film_add import Package
import pack as pk
from functools import lru_cache
from scipy.spatial.transform import Rotation
from collections import defaultdict
import copy
@lru_cache(None)
def roles():
    return {tuple(x['recipe']):x['meshes'] for x in read(BASE/'architecture.json')['roles'] if x['recipe'][0].startswith('House')}
@lru_cache(None)
def verts(g):return mesh(g)['p']
def target(h,a,old,new,source):
    a1=roles()[tuple(old)];a2=roles()[tuple(new)]
    assert len(a1)==1 and len(a2)==1
    co,si=np.cos(h.yaw),np.sin(h.yaw)
    x=a[1]*co+a[3]*si+h.org[0];y=a[1]*si-a[3]*co+h.org[1]
    return dict(previous=a1[0],replacement=a2[0],location=[round(float(v)*100,3) for v in [y,x,a[2]]],
                wall=h.i,record=h.name,fromRecipe=old,toRecipe=new,source=source)
def present(t,g):
    v=verts(g)
    p=Rotation.from_quat(t[3:7]).apply(v[:,[1,0,2]]*t[7:])[:,[1,0]]+np.array(t[:2])[::-1]*.01
    return bool(permitted(p).all())
def attach(file,changes):
    j=read(file);j['instanceReplacements']=changes;pk.write(file,j)
def apply(parts,tmp,docs,db,data,report):
    log=[item for piece in parts for item in piece.get('instanceReplacements',[])]
    if not log:return []
    targets=defaultdict(list)
    # Per-address finish variants live in the assembled geometry registry.
    # The BASE index is kept immutable on disk; load the descriptors in memory
    # so that the identical world-space scope check can run on both meshes.
    src=shelf()
    for item in log:
        m=item['replacement']
        if m not in src:
            assert m in db and db[m]['id']==m
            src[m]=db[m]
    for i,o in enumerate(log):
        assert o['replacement']in db
        targets[o['previous']].append((i,np.asarray(o['location'])))
    count=0;deltas=defaultdict(int)
    def update(ls,first):
        tagged=[];objects=[]
        for actor in ls:
            patch=[];edits=False
            for c in actor['components']:
                if c['mesh']not in targets:continue
                old=c['mesh'];by=targets[old];query=np.array([q for _,q in by])
                keep=[]
                for t in c['items']:
                    close=np.nonzero((np.abs(query-t[:3])<.023).all(1))[0]
                    if not len(close):
                        keep.append(t);continue
                    assert len(close)==1 and not c.get('proxy')
                    idx=by[close[0]][0];spec=log[idx];target=spec['replacement']
                    if first:
                        assert present(t,target) and present(t,old),spec
                        spec.update(actor=actor['label'],transform=t)
                        deltas[actor['tier']]+=db[target]['triangles']-db[old]['triangles']
                    else:assert actor['label']==spec['actor'] and t==spec['transform']
                    patch.append(dict(c,mesh=target,items=[t]));edits=True;tagged.append(idx)
                c['items']=keep
            if edits:
                n=len(actor['components'])
                for new in patch:
                    match=next((k for k in actor['components']if k['mesh']==new['mesh']and k['kind']==new['kind']and k['proxy']==new['proxy']),None)
                    if match is None:actor['components'].append(new)
                    else:match['items']+=new['items']
                actor['components']=[k for k in actor['components']if k['items']]
                if first:report['tiers'][actor['tier']]['components']+=len(actor['components'])-n
                objects.append(actor)
        return tagged,objects
    found,fresh=update(data['actors'],True)
    assert sorted(found)==list(range(len(log))),('incomplete instance lookup',len(found),len(log),[log[i]['record']for i in set(range(len(log)))-set(found)])
    pk.write(tmp/'map.json',data);audited=[]
    new={a['label']:a for a in fresh}
    for f in read(tmp/'pages.json')['pages']:
        path=tmp/f
        binary=path.read_bytes()
        if not any(n.encode()in binary for n in targets):continue
        doc=json.loads(binary.decode('utf-8-sig'))
        hits,actors=update(doc['actors'],False)
        if not hits:continue
        assert all(a==new[a['label']]for a in actors)
        audited+=hits;pk.write(path,doc);docs.pop(f,None)
    assert sorted(audited)==sorted(found)
    for tier,d in deltas.items():report['tiers'][tier]['triangles']+=d
    pk.write(tmp/'restorations.json',dict(records=log,note='Final per-instance substitutions supersede original crosswalk counts at these exact transforms only.'))
    pk.log(len(log),'survey-corrected instances')
    return log
