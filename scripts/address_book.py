"""Concordance between the renderer, current OSM data, the UK list of
protected sites, and the raw lidar grid. Camera coordinates are never
sufficient proof of the subject of a photograph.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reference_index import *
import shapely as sh
from shapely.geometry import shape
from shapely.affinity import translate
from scipy.spatial import cKDTree
import csv,math,re
B=R/'build'/'fabric'
A=R/'data'/'addresses';A.mkdir(exist_ok=True)
REF=R/'reports'/'evidence'
REF.mkdir(exist_ok=True)
def clean(x):return re.sub(r'[^a-z0-9]','',str(x).lower())
def address(tags):
    return ' '.join(str(tags.get('addr:'+k,''))for k in ['housenumber','street','postcode']).strip()
def poly(feat):
    rings=feat['geometry'].get('rings',[])
    o=sh.Polygon()
    for ring in rings:
        if len(ring)<4:continue
        q=sh.Polygon(np.asarray(ring)[:,:2]-np.array([[530500,180000]]))
        if not q.is_valid:q=q.buffer(0)
        o=o.symmetric_difference(q)
    return o
def footprints():
    f=np.load(B/'frontages.npz')
    p=f['p'];w=f['w'];g=f['wing'];l=f['L'];n=f['norm'];central=f['central']
    rr=load(B/'register.json')
    listing=load(D/'listings.json')['features']
    info=[j['attributes']for j in listing]
    listed=np.asarray([poly(a)for a in listing])
    official=sh.STRtree(listed)
    objects=load(R/'raw'/'scene.json')['scene']
    db=load(SRC/'source/geo/local.json')
    names=collections.defaultdict(list);numbers=collections.defaultdict(list)
    candidates=[];osm=[];tags=[]
    outlines=[]
    for oid,t,o in db['area']:
        if 'building' not in t and 'building:part'not in t:continue
        if t.get('location')=='underground' or t.get('building')in('bridge','roof','demolished','ruins'):continue
        if 'name' in t:names[clean(t['name'])].append(len(candidates))
        numbers[int(oid)].append(len(candidates))
        candidates.append(oid);tags.append(t)
        a=shape(o)
        if not a.is_valid:a=a.buffer(0)
        outlines.append(a)
    outlines=np.asarray(outlines);index=sh.STRtree(outlines)
    subjects=[]
    print(len(listed),'NHLE elements',len(outlines),'OSM features',flush=True)
    first=np.r_[0,1+np.flatnonzero(g[1:]!=g[:-1])]
    end=np.r_[first[1:],len(g)]
    count=collections.Counter()
    # A high-confidence building relation uses the original OSM key or the
    # actual polygon overlap. It is not inferred from nearby business names.
    allgeom=[]
    for wing,(a,b) in enumerate(zip(first,end)):
        j=a+np.argmax(l[a:b]);obj=int(w[j,6]);source=objects[obj]['name'];material=objects[obj]['materials'][0]
        code=rr['buildings'][wing]['osm']
        pos=p[a:b]
        closed=np.linalg.norm(w[b-1,2:4]-pos[0])<.141
        if closed and len(pos)>2:
            geom=sh.Polygon(pos)
            if not geom.is_valid:geom=geom.buffer(0)
        else:geom=sh.Polygon()
        allgeom.append(geom)
        ids=[]
        if central[j]:
            if source.startswith('OSM ') and source[4:].isdigit():ids.extend(numbers.get(int(source[4:]),[]))
            if len(clean(source))>3:ids.extend(names.get(clean(source),[]))
        direct=set(ids)
        ids+=numbers.get(code,[])
        if not geom.is_empty:
            ids+=list(index.query(geom,predicate='intersects'))
        ids=sorted(set(ids))
        best=-1;chosen=-1;agreement=0;match='unknown';coverage=0.;recall0=0.
        if not geom.is_empty and geom.area>.17 and ids:
            size=geom.area
            geos=outlines[ids]
            sizes=sh.area(geos)
            measure=sh.area(sh.intersection(geos,geom))
            jaccard=measure/np.maximum(sizes+size-measure,1.e-5)
            overlap=measure/max(size,1.e-5)
            recall=measure/np.maximum(sizes,1.e-5)
            priority=jaccard+.086*np.isin(ids,list(direct))+.037*np.array(['building'in tags[int(x)]for x in ids])
            pos0=int(np.argmax(priority));chosen=ids[pos0]
            coverage=float(overlap[pos0]);recall0=float(recall[pos0])
            agreement=float(jaccard[pos0])
            if chosen in direct and coverage>.45:match='source_name_and_outline'
            elif agreement>.804 and coverage>.876:match='footprint'
            elif coverage>.927 and recall0>.181:match='wing_in_footprint'
            elif coverage>.61 and recall0>.61:match='review'
        if match=='unknown' and direct and geom.is_empty:
            near=sh.Point((p[j]+w[j,2:4])*.5-n[j]*.586)
            exact=[a for a in direct if outlines[a].distance(near)<.417]
            if len(exact)==1:
                chosen=exact[0];match='source_edge'
        keep=match in ('source_name_and_outline','source_edge','footprint','wing_in_footprint')
        t0=tags[chosen] if keep else {}
        oid=int(candidates[chosen]) if keep else 0
        safeKeys=['building','building:material','building:levels','building:colour','building:use','building:architecture','building:facade:material','building:facade:colour','building:part','height','roof:shape','roof:material','roof:colour','roof:levels','roof:direction','roof:height','roof:orientation','roof:angle','building:min_level','min_height','building:roof:shape','source:height','roof:levels','name','addr:housenumber','addr:street','addr:postcode','wikidata','wikimedia_commons','building:wikidata','building:age','building:part','start_date','historic','heritage','ref:GB:nhle','heritage:operator','amenity','shop','office','tourism','listed_status']
        record={k:t0[k]for k in safeKeys if k in t0}
        links=[]
        if not geom.is_empty and geom.area>.17:
            ix=official.query(geom,predicate='intersects')
            if len(ix):
                h=listed[ix]
                m=sh.area(sh.intersection(h,geom))
                cover=m/geom.area;share=m/np.maximum(sh.area(h),1.e-5)
                for u in np.argsort(-(cover+share)):
                    entry=info[ix[u]]
                    if cover[u]<.156 or m[u]<5.2:continue
                    links.append([int(entry['ListEntry']),entry['Name'],round(float(cover[u]),3),round(float(share[u]),3)])
        count['joined' if keep else 'pending']+=1
        count[match]+=1
        if keep:count['central' if central[j]else 'outer']+=1
        if links:count['nhle']+=1
        if t0.get('building:material'):count['material']+=1
        if t0.get('building:levels'):count['storeys']+=1
        if t0.get('roof:shape'):count['roof']+=1
        if t0.get('addr:housenumber'):count['address']+=1
        centre=(geom.representative_point().coords[0] if not geom.is_empty else p[j].tolist())
        subjects.append(dict(wing=wing,first=int(a),end=int(b),obj=obj,original=source,layer=objects[obj]['layer'],central=bool(central[j]),closed=bool(closed),
           area=round(geom.area,3),centre=np.round(centre,3).tolist(),aod=round(float(w[j,4]),3),method=match,osm=oid,intersectionOverUnion=round(agreement,4),coverage=round(coverage,4),recall=round(recall0,4),
           osmTags=record,address=address(record),nhle=links))
    save(A/'subjects.json',subjects)
    save(A/'mapping.json',dict(methods=count,osm='© OpenStreetMap contributors (ODbL 1.0), Geofabrik extract 2026-12-14T21:21:21Z',nhle='© Historic England 2026. Contains Ordnance Survey data © Crown copyright and database right 2026. OGL v3.',crs='EPSG:27700 minus (530500,180000)'))
    print('Match by footprint',dict(count),flush=True)
    # No personal contacts and no business metadata except public storefront
    # names for reference checks. Approximate way tags are not signage.
    source=[r['osm'] for r in subjects]
    joined=set(source)
    save(A/'surfaces.json',{str(candidates[i]):sh.to_geojson(g) for i,g in enumerate(outlines)if candidates[i]in joined})
    # Way ids and relation ids have distinct namespaces.
    wayids={j for j,t,_ in db['way']if 'building' in t or 'building:part'in t}
    save(A/'links.json',{str(v):'https://www.openstreetmap.org/'+('way'if v in wayids else 'relation')+'/'+str(v) for v in joined if v})
    with (REF/'建筑对应表.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        out=csv.writer(fp)
        out.writerow(['Wing','Source mesh','Blender layer','Blender name','wall start','wall end (exclusive)','easting','northing','source elevation','outline check','OSM','overlap IoU','matched name','address','occupation','levels','material','colour','roof shape','NHLE outline overlap only'])
        for v in subjects:
            tags0=v['osmTags']
            out.writerow([v['wing'],v['obj'],v['layer'],v['original'],v['first'],v['end'],*v['centre'],v['aod'],v['method'],v['osm'],v['intersectionOverUnion'],tags0.get('name'),v['address'],tags0.get('building'),tags0.get('building:levels'),tags0.get('building:material'),tags0.get('building:colour'),tags0.get('roof:shape'),' / '.join(str(a[0])for a in v['nhle'])])
    print('Panel candidates')
    for h in [1066104,1066105,1224053,1226437,1066100,1266894]:
        print(h, [(v['wing'],v['original'],v['address'],[a[2]for a in v['nhle']if a[0]==h])for v in subjects if h in [a[0]for a in v['nhle']]][:5])
if __name__=='__main__':footprints()
