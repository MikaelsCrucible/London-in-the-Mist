"""Patch selected transforms only. Restore by switching to the intact City_30 build."""
from core import *
from collections import Counter,defaultdict
def attach(part,ls):
    f=LAYER/(part+'.json')
    j=read(f);j['retiredInstances']=ls;pk.write(f,j)
def apply(parts,tmp,docs,db,data,report):
    from surgery import rc,position
    audits=[e for mod in parts for e in mod.get('retiredInstances',[])]
    lookup={(e['actor'],e['mesh'],tuple(e['transform'])):e for e in audits}
    assert len(lookup)==len(audits)
    if not lookup:return
    # A subsequent layer can retire a set piece already shifted by an entrance pass.
    # Compose the two operations before the pristine source is visited. Preserve
    # the original transform for exact matches and the intermediate step for audit.
    visited=set()
    for k in list(lookup):
        if k in visited:continue
        record=lookup[k]
        while record.get('destination'):
            nxt=(*k[:2],tuple(record['destination']))
            if nxt not in lookup:break
            assert nxt!=k and nxt not in visited and 'tree' not in record and 'personAnchor' not in record,(k,nxt)
            visited.add(nxt)
            step=lookup.pop(nxt)
            old=record
            record=dict(step,transform=old['transform'],after=old)
            lookup[k]=record
    audits=list(lookup.values())
    actorids=set(e['actor']for e in audits)
    matches=[];saved={}
    @lru_cache(None)
    def vertices(g):
        # Animated outfits use a third UV channel. Only the position pool is needed here.
        import struct
        with (pk.dm/(g+'.bin')).open('rb')as f:
            tag,n,k,uv=struct.unpack('<4sIII',f.read(16))
            assert tag==b'TMS4' and n==db[g]['verts'] and k==db[g]['triangles'] and ((uv==0 and db[g]['collision'])or (uv in (2,3)and not db[g]['collision'])),(g,n,uv)
            return np.fromfile(f,'<f4',n*3).reshape(-1,3)[:,[1,0,2]].astype('d')*.01
    for a in data['actors']:
        name=a['label']
        if name not in actorids:continue
        t=report['tiers'][a['tier']]
        for c in a['components']:
            keep=[];g=c['mesh']
            for x in c['items']:
                k=(name,g,tuple(x))
                if k not in lookup:keep.append(x);continue
                if db[g]['collision']:
                    # A street tree may be resited on the pavement with its original
                    # matched one-to-one capsule. Other navigation instances and
                    # deletions are still forbidden; preserve scale and rotation below.
                    item=lookup[k]
                    assert a['tier']=='Walk' and name.startswith('Footing_')
                    assert g=='W_55104e86eb62a47f4d7c4e' and not c.get('proxy')
                    stem,=[m for m in audits if m.get('tree')==item['treeContact'] and m.get('resurveyed')]
                    assert stem['actor'].startswith('Foliage_') and not db[stem['mesh']]['collision']
                    assert x[:3]==stem['transform'][:3] and item['destination'][:3]==stem['destination'][:3]
                    assert np.linalg.norm(np.array(x[:2])-item['destination'][:2])<400.
                else:
                    assert not lookup[k].get('treeContact')
                if c.get('proxy'):
                    assert not db[c['proxy']]['collision']
                    assert permitted(position(x,vertices(c['proxy']))).all(),lookup[k]
                if lookup[k].get('personAnchor'):
                    # A person is assigned as a whole to their standing position.
                    # One seated figure has a coat hem over the survey boundary.
                    origin=np.array(x[:2][::-1])*.01
                    assert a['tier']=='Crowd' and permitted(origin)
                    assert np.max(np.linalg.norm(position(x,vertices(g))[:,:2]-origin,axis=1))<1.4
                    assert not lookup[k].get('destination')
                else:
                    assert permitted(position(x,vertices(g))).all(),lookup[k]
                matches.append(k)
                new=lookup[k].get('destination')
                if new:
                    assert len(new)==10 and new[3:]==x[3:]
                    assert permitted(position(new,vertices(g))).all()
                    if c.get('proxy'):assert permitted(position(new,vertices(c['proxy']))).all()
                    keep.append(new);continue
                t['placements']-=1;t['triangles']-=db[g]['triangles']
            c['items']=keep
            if not keep:t['components']-=1
        a['components']=[c for c in a['components']if c['items']]
        if not a['components']:
            t['actors']-=1
            report['streamingActors']-=1
        saved[name]=a
    assert set(matches)==set(lookup) and len(matches)==len(lookup)
    updated=[]
    removed={k for k,v in saved.items()if not v['components']}
    pages=read(tmp/'pages.json')
    for path in pages['pages']:
        src=(tmp/path).read_bytes()
        if not any(name.encode()in src for name in saved):continue
        j=json.loads(src.decode('utf-8-sig'))
        for i,actor in enumerate(j['actors']):
            if actor['label']in saved:
                updated.append(actor['label'])
                j['actors'][i]=saved[actor['label']]
        j['actors']=[v for v in j['actors']if v['label']not in removed]
        assert j['actors']
        pk.write(tmp/path,j);docs.pop(path,None)
    assert set(updated)==actorids and len(updated)==len(actorids)
    data['actors']=[v for v in data['actors']if v['label']not in removed]
    pages['actorCount']-=len(removed)
    assert len(data['actors'])==pages['actorCount']==report['streamingActors']
    report['emptyGreenCells']=sorted(removed)
    pk.write(tmp/'pages.json',pages)
    pk.write(tmp/'map.json',data)
    moved=[e for e in audits if e.get('destination')]
    fixed={str(e['tree']):e['destination']for e in moved if 'tree'in e}
    if fixed:
        file=tmp/'trees.csv';rows=list(csv.reader(file.open(encoding='utf-8-sig')))
        before=file.read_bytes()
        graded={str(e['tree']) for e in moved if e.get('resurveyed') and 'tree'in e}
        for key,dst in fixed.items():
            row,=[row for row in rows if row[0]==key]
            old=','.join(row[:3]).encode();new=(','.join([key,str(round(dst[1]*.01,4)),str(round(dst[0]*.01,4))])).encode()
            if key in graded:
                old+=(','+row[3]).encode()
                new+=(','+str(round(dst[2]*.01,4))).encode()
            assert before.count(old)==1
            before=before.replace(old,new)
        file.write_bytes(before);docs.pop('trees.csv',None)
    pk.write(tmp/'green_retired.json',dict(placements=audits,note='Only these original instance transforms have been retired or relocated at destination. List supersedes source crosswalk.'))
    report['movedGreen']=dict(Counter(e['reason']for e in moved))
    report['retiredGreen']=dict(Counter(e['reason']for e in audits if not e.get('destination')))
    print(len(lookup),'local placements replaced')
