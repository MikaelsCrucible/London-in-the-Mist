"""Rebuild the original registration plus high-detail architecture in a new
World Partition dataset. No write targets in the Blender source or baseline.
"""
import sys,csv,shutil,json,collections,math,time,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
from joinery import R,D,np,casement,hash32
read=pk.read
base=R/'build'/'basin'
counts=collections.Counter()
def dump(f,data):
    path=f.with_suffix('.part')
    with path.open('w',encoding='utf8')as fp:json.dump(data,fp,separators=(',',':'),ensure_ascii=False,allow_nan=False)
    path.replace(f)

def graded_core(a,library):
    if a['tier']!='Walk' or not a['label'].startswith('Walk_'):return True
    n,e=np.array(a['at'][:2])*.01
    if -809.<e<671. and -918.<n<569.:return True
    # Only perimeter TMS plates of the old, level walking mesh.
    # The new sloped layer overlaps the old floor by > ninety metres.
    if any(library[v['mesh']]['span'][2]>.27 for v in a['components']):return True
    return False
def horizontal_stage(key):
    return key in ('streets','riverbank','boroughs','boroughsA')
def has_infill(key):
    return key not in ('boroughs','boroughsA','boroughsB','streets','riverbank','mayfair','chinatown')
def open_city(key):
    assert key in ('boroughs','boroughsA','boroughsB','mayfair','chinatown','avenue','parkland','theatre','southwark','arcade','terrace','oxford','tavern','regent','george','georgian','soho','borough','capital','fitzrovia','greatportland','waterloo','southbank','saville','bank','thameswalk','strand2','victoria','meridian','britannia','portland','voyage','streets','riverbank')
    pk.stage=key
    pk.root=R/'build'/key
    pk.root.mkdir(exist_ok=True)
    shutil.copytree(base/'Survey',pk.root/'Survey',dirs_exist_ok=True)
    for filename in ['dynamic','circulation','light_map','new_traffic']:
        shutil.copy2(base/(filename+'.json'),pk.root/(filename+'.json'))
    with (base/'crosswalk.csv').open(encoding='utf-8-sig',newline='') as fp:
        rows=csv.reader(fp)
        global HEADER
        HEADER=next(rows)
        copied=set();gone=set()
        for row in rows:
            code=tuple(row[:3]);source=row[3]
            if source.startswith(('Windows','Trees')):
                gone.add(code)
                counts['originalWindowPlacements' if source.startswith('Windows') else 'originalTreeComponents']+=int(row[7])
            else:
                pk.indexes.append(row);copied.add(code)
        assert not gone&copied
    found=set()
    profile=not horizontal_stage(key)
    source={m['id']:m for m in read('build/basin/geometry.json')['meshes']}
    tossed=set()
    for a in read('build/basin/map.json')['actors']:
        if profile and not graded_core(a,source):
            tossed.add(a['label'])
            continue
        label=a['label'];comps={}
        for comp in a['components']:
            key0=(label,comp['mesh'],comp['proxy'])
            if key0 in gone:found.add(key0);continue
            k=comp['mesh']+'|'+comp['proxy']+'|'+str(comp['kind'])
            assert k not in comps
            comps[k]=comp
        if comps:
            a['components']=comps
            pk.actors[label]=a
    assert gone==found and counts['originalWindowPlacements']==112816
    if tossed:
        pk.indexes[:]=[row for row in pk.indexes if row[0]not in tossed]
        used={r for a in pk.actors.values() for c in a['components'].values() for r in (c['mesh'],c['proxy'])}
        source={m:q for m,q in source.items() if not q['collision'] or m in used}
        counts['supersededFlatWalkTiles']=len(tossed)
    pk.all_meshes.update(source)
    import quay_patch
    import street_trees
    urban=street_trees.active(key)
    foot=read('build/fabric/extendedFootings.json'if street_trees.extended(key)else 'build/fabric/urbanFootings.json'if urban else 'build/fabric/quayFootings.json'if quay_patch.new(key)else 'build/fabric/infillFootings.json'if has_infill(key)else 'build/fabric/hostFootings.json'if profile and key!='boroughsB'else 'build/fabric/highFootings.json'if profile else 'build/fabric/footings.json')
    for a in foot['actors']:
        assert a['label']not in pk.actors
        for c in a['components']:
            pk.indexes.append([a['label'],c['mesh'],'','Street grade','Outer walk surface','fabric/extendedCoverage.json'if street_trees.extended(key)else 'fabric/urbanCoverage.json'if urban else 'fabric/quayCoverage.json'if quay_patch.new(key)else 'fabric/infillCoverage.json'if has_infill(key)else 'fabric/hostCoverage.json'if profile and key!='boroughsB'else 'fabric/highCoverage.json'if profile else 'fabric/coverage.json',0,len(c['items'])])
        pk.actors[a['label']]=a
    pk.all_meshes.update({m['id']:m for m in foot['meshes']})
    pk.log('Base ready',len(pk.actors),len(pk.all_meshes))
def restore(keep=None,window_factory=casement):
    # Re-index fields individually, as three of the L1 styles had identical
    # mesh hashes and were previously coalesced into a single ISM.
    changes=[]
    import street_trees
    urban=street_trees.active(pk.stage)
    if urban:street_trees.restore(changes,counts)
    for jsource,a in enumerate(pk.anchors):
        tree=a['layer'].startswith('Trees')
        if tree and urban:continue
        if not tree and not a['layer'].startswith('Windows'):continue
        arr=np.load(R/'raw'/a['file'])
        q=a['prototype'].split(' ')
        src=a['geometry'];scale=1.
        if not tree:
            style,var,old=int(q[1]),int(q[3]),int(q[5][1])
            if keep is not None:
                mask=keep[jsource]
                assert len(mask)==len(arr)
                counts['replacedOpenings']+=int(len(arr)-np.sum(mask))
                arr=arr[mask]
            b=window_factory(style,var)
            mesh=pk.binary(b,'Proto',True,False)
            meshes=[mesh]
            tier='Blocks'
            counts['originalL'+str(old)]+=len(arr)
            counts['highDetailSashes']+=len(arr)
            proxy=pk.proxy_for(a,'Blocks')
            reference=pk.fields[f'Fenestration {style} · {var} · L0']
        else:
            old=int(a['layer'][-1]);variant=(int(q[1])-1 if q[1].isdigit() else int(q[-1]))%5+1
            reference=pk.fields[f'Platanus {variant} • LOD 0']
            # Preserve measured crown height and the surveyed foot of the tree.
            if old:
                g0,g1=(pk.assets[x['geometry']] for x in (a,reference))
                scale=(g0['max'][2]-g0['min'][2])/(g1['max'][2]-g1['min'][2])
                arr=arr.copy()
                arr[:,2]+=arr[:,8]*(g0['min'][2]-scale*g1['min'][2])
                arr[:,6:9]*=scale
            if pk.stage not in ('streets','riverbank','boroughs','boroughsA'):
                import levels
                arr=arr.copy()
                arr[:,2]+=levels.grade(arr)
            tier='Foliage';meshes=pk.prototype(reference)
            proxy=pk.proxy_for(reference,tier)
            counts['treesL'+str(old)]+=len(arr)
            counts['botanicalTrees']+=len(arr)
        changes.append(dict(original=src,originalField=a['file'],prototype=reference['geometry'],models=meshes,proxy=proxy,
            scale=scale,instances=len(arr),was=old,role=tier,source=a['prototype']))
        poses=pk.placements(arr)
        xy=np.floor(arr[:,:2]/pk.sector_size(tier)).astype('i')
        for k,ix in pk.grid(xy):
            tf=poses[ix].tolist()
            for j,m in enumerate(meshes):
                pk.add(tier,k,a['name'],m,tf,a['layer'],proxy if not j else '',rawid=src)
    assert counts['highDetailSashes']+counts['replacedOpenings']==counts['originalWindowPlacements']
    pk.write(pk.root/'reinstated.json',changes,True)
    pk.log('Recovered',dict(counts))
def commit():
    A=pk.actors
    M=pk.all_meshes
    for key,a in A.items():
        if type(a['components'])is dict:a['components']=list(a['components'].values())
        a['builder']=any(x['proxy'] for x in a['components'])
        assert key==a['label']
    stats=collections.defaultdict(lambda:collections.Counter())
    for actor in A.values():
        s=stats[actor['tier']];s['actors']+=1
        for comp in actor['components']:
            mn=comp['mesh'];pr=comp['proxy']
            n=len(comp['items'])
            assert n>0,(actor['label'],mn)
            s['components']+=1;s['placements']+=n;s['triangles']+=M[mn]['triangles']*n
            if pr:s['proxy']+=M[pr]['triangles']*n
    geometry=sorted(M.values(),key=lambda a:a['id'])
    for i,m in enumerate(geometry):m['ordinal']=i
    pk.write(pk.root/'geometry.json',dict(meshes=geometry))
    with (pk.root/'crosswalk.csv').open('w',encoding='utf-8-sig',newline='') as out:
        f=csv.writer(out)
        f.writerow(HEADER);f.writerows(pk.indexes)
    record=read('build/basin/report.json')
    record.update(stage=pk.stage,meshes=len(M),uniqueTriangles=sum(m['triangles'] for m in geometry),nanite=sum(m['nanite']for m in geometry),
        proxies=sum(m['proxy']for m in geometry),colliders=sum(m['collision']for m in geometry),
        streamingActors=len(A),tiers=stats,details=counts)
    pk.write(pk.root/'report.json',record,True)
    pk.log('Writing',len(A),'district actors',sum(s['components']for s in stats.values()),'parts',sum(s['placements']for s in stats.values()),'instances')
    # The wide survey retains a complete manifest for measurement. Editor
    # import reads matching pages to bound memory used by temporary JSON.
    records=list(A.values())
    pages=[];rows=[];cost=0
    folder=pk.root/'Pages'
    folder.mkdir(exist_ok=True)
    def flush():
        key='Pages/%04d.json'%len(pages)
        pk.write(pk.root/key,dict(actors=rows))
        pages.append(key)
    for a in records:
        value=sum(len(c['items'])+5 for c in a['components'])
        if rows and cost+value>28500:
            flush()
            rows=[];cost=0
        rows.append(a);cost+=value
    if rows:flush()
    pk.log('Pages',len(pages))
    (pk.root/'map.part').write_bytes(b'')
    with (pk.root/'map.part').open('wb')as fp:
        fp.write(('{"stage":"'+pk.stage+'","actors":[').encode('ascii'))
        for idx,path in enumerate(pages):
            data=(pk.root/path).read_bytes()
            assert data.startswith(b'{"actors":[') and data.endswith(b']}')
            if idx:fp.write(b',')
            fp.write(data[11:-2])
        fp.write(b']}')
    (pk.root/'map.part').replace(pk.root/'map.json')
    pk.write(pk.root/'pages.json',dict(pages=pages,actorCount=len(A)))
    pk.log('READY',pk.root)
if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('key');arg.add_argument('--sashes',action='store_true')
    options=arg.parse_args()
    if options.sashes:
        open_city(options.key);restore();commit()
    else:
        import streets
        streets.build(options.key,options.key=='streets')
