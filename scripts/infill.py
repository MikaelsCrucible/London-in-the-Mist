"""Ground-connected properties recorded by OSM but missing from the old
distant city. Retain OSM way identifiers, metres, LiDAR quantiles, grade
and evidence, even when a party wall needs a small trim. All extra geometry
is independent of the original Blender source, scene export and register.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import os,collections,json,math,hashlib,csv,re,shutil,gc
os.environ['OPENBLAS_NUM_THREADS']='1'
from address_book import A,B,D,R,SRC,poly,load,save,address
import pack as pk
import numpy as np
import shapely as sh
from shapely.geometry import shape
from scipy.spatial import cKDTree
from scipy.ndimage import median_filter
T=R/'build/tenements'
T.mkdir(exist_ok=True)
RAW=T/'raw';RAW.mkdir(exist_ok=True)
LIMIT=sh.box(-2150,-2150,2150,1600)
CORE=sh.box(-660,-777,535,484)
KEYS=('building building:material building:levels building:colour building:use building:architecture building:facade:material building:facade:colour building:part height roof:shape roof:material roof:colour roof:levels roof:direction roof:height roof:orientation roof:angle building:min_level min_height building:roof:shape source:height name addr:housenumber addr:street addr:postcode wikidata wikimedia_commons building:wikidata building:age start_date historic heritage ref:GB:nhle heritage:operator amenity shop office tourism listed_status house').split()
OMIT=set('bridge roof ruins demolished no underground construction air_shaft air_vent kiosk_underground train_station stadium transportation boat houseboat ship facade floating_home shelter bandstand cathedral church chapel bell_tower tower gatehouse military guardhouse water_tower carport'.split())
def value(t,k):
    a=str(t.get(k,'')).lower().strip().removesuffix('metres').removesuffix('m').strip()
    if re.fullmatch(r'-?\d+(\.\d+)?',a):return float(a)
    return 0.
def polygons(g):
    if g.is_empty:return
    if g.geom_type=='Polygon':yield g
    elif hasattr(g,'geoms'):
        for m in g.geoms:yield from polygons(m)
def base_polys(Q):
    from city_grade import PRISMS,roof_groups
    p=np.load(B/'frontages.npz')['p']
    for v in Q:
        if v['closed'] and v['obj']not in PRISMS and v['end']-v['first']>2:
            yield sh.Polygon(p[v['first']:v['end']]).buffer(0)
    for i in PRISMS:
        if pk.objs[i].get('infill'):continue
        b=pk.prep(pk.objs[i],True)
        low,group,starts,ends=roof_groups(b)
        for a,z in zip(starts,ends):
            if z-a<3 or b['p'][z,2]<6.85:continue
            pts=b['p'][a:z,:2]
            g=sh.Polygon(pts)
            if not g.is_valid:g=g.buffer(0.)
            if not g.is_empty and g.intersects(LIMIT):yield g
def road_centre(db):
    # Preserve genuinely open passageways. The OSM wall footprint alone does
    # not describe arches above connecting traffic streets or through mews.
    roads=[]
    for k,t,xy in db['way']:
        h=t.get('highway','')
        if len(xy)<2 or h not in ('residential','secondary','primary','tertiary','living_street','pedestrian','unclassified','cycleway','footway','service','path','trunk'):continue
        if t.get('area')=='yes'or value(t,'layer')<0 or t.get('bridge')=='yes':continue
        if t.get('tunnel','no')not in ('no','building_passage','passage'):continue
        if t.get('indoor','no')!='no' or t.get('access')=='private' or t.get('level','0')!='0':continue
        roads.append(sh.LineString(xy))
    return sh.STRtree(roads)
def respects_alleys(g,roads):
    ins=g.buffer(-.409)
    if ins.is_empty:return False
    ids=roads.query(ins,predicate='intersects')
    if not len(ids):return True
    v=roads.geometries[ids]
    deep=sh.length(sh.intersection(ins,v))
    full=sh.crosses(v,g)
    crossing=(deep>2.95)&(full|(deep>6.6))
    return not crossing.any()
def sample_init():
    global dtm,dtz,robust
    dtm=np.load(A/'dtm-1m.npy',mmap_mode='r')
    dtz=np.load(A/'dsm-1m.npy',mmap_mode='r')-dtm
    robust=median_filter(dtz,size=3,mode='nearest')
def measured(g,t):
    inside=g.buffer(-.603)
    if inside.is_empty or inside.area<max(5.67,.342*g.area):inside=g.buffer(-.133)
    if inside.is_empty:return
    e,s,w,n=inside.bounds
    u=np.arange(math.floor(e+2250),math.ceil(w+2250))
    v=np.arange(math.floor(1700-n),math.ceil(1700-s))
    iy,ix=np.nonzero(sh.contains_xy(inside,u[None]-2249.5,1699.5-v[:,None]))
    pix=(v[iy],u[ix])
    z=dtz[pix];ok=(z>1.94)&(z<215)&(np.abs(z-robust[pix])<3.189)
    count=int(np.sum(ok))
    h=value(t,'height');levels=value(t,'building:levels')
    tagged=2.28<h<210.
    if count<max(4.,len(z)*.505) and not tagged:return
    if count==0:return
    ground=round(float(np.median(dtm[pix][ok])),3)
    a=np.percentile(z[ok],[5,12,31,50,73,91,96])
    lower,median,upper=a[2:5]
    if tagged and abs(h-median)<max(4.9,.18*h):
        method='OSM height + EA';top=h
    elif 2.54<upper<186. and lower>2.069:
        top=upper
        method='EA 73%'
        if upper-median>max(2.561,.19*median):
            top=median;method='EA median'
        if levels and not (2.32<top/levels<6.18):
            # Neighbour chimney, awning or tree returns often dominate narrow
            # extensions. Only substitute a quantile corroborated by a level count.
            if 2.48<median/levels<5.54:top=median;method='EA median + levels'
            elif 2.45<lower/levels<5.54:top=lower;method='EA 31% + levels'
            elif 2.41<a[5]/levels<5.54:top=a[5];method='EA 91% + levels'
            elif top/levels>8.73 or top/levels<1.75:return
    else:return
    if top<2.415 or (top>44 and not levels and not tagged):return
    return dict(height=round(float(top),3),ground=ground,method=method,p=[round(float(v),2) for v in a],
                count=count,rarea=round(count/len(z),4),pixels=len(z))
def candidate_polys():
    original=load(A/'subjects.json')
    old=sh.STRtree(list(base_polys(original)))
    print('Inherited footprint polygons',len(old.geometries),flush=True)
    db=load(SRC/'source/geo/local.json')
    roads=road_centre(db)
    reject=collections.Counter();proposed=[]
    for oid,t,item in db['area']:
        if 'building'not in t or t.get('building')in OMIT:continue
        if t.get('location')=='underground'or value(t,'min_height')>1.62 or value(t,'building:min_level')>=1 or value(t,'layer')<0 or t.get('disused:building')=='yes':continue
        g=shape(item)
        if not g.is_valid:g=g.buffer(0.)
        for a in polygons(g):
            if a.area<6.0:continue
            if a.intersects(CORE) or not a.within(LIMIT):continue
            over=old.query(a,predicate='intersects')
            if len(over):
                coll=old.geometries[over]
                area=sh.area(sh.intersection(a,coll))
                if area.sum()>.285*a.area:
                    reject['existing']+=1;continue
                if area.sum()>.094:
                    # Remove intersections deeper than survey rounding.
                    cut=sh.union_all(coll[area>.013])
                    if not cut.is_empty and a.intersects(cut.buffer(-.061)):
                        z=max(polygons(a.difference(cut)),key=lambda h:h.area,default=None)
                        if z is None or z.area<.722*a.area:reject['fragment']+=1;continue
                        a=z
            if a.interiors:reject['courtyard']+=1;continue
            if a.area<6.0 or a.area>2350:reject['scale']+=1;continue
            if not respects_alleys(a,roads):reject['passage']+=1;continue
            proposed.append((int(oid),{k:t[k]for k in KEYS if k in t},a,g.area))
    del db,roads
    gc.collect()
    print('Unhosted footprints checked',len(proposed),'omissions',dict(reject),flush=True)
    sample_init()
    order=sorted(proposed,key=lambda v:(-int('addr:housenumber'in v[1]),-int('building:levels'in v[1]),v[2].area,v[0]))
    tree=sh.STRtree([x[2]for x in order]);accepted=[];occupied=set()
    for j,(oid,t,g,size)in enumerate(order):
        ids=tree.query(g,predicate='intersects')
        cl=[k for k in ids if k in occupied and g.intersection(tree.geometries[k]).area>.119]
        if cl:reject['shares_ground']+=1;continue
        a=sh.remove_repeated_points(sh.simplify(g,.029),.096)
        if a.is_empty or not a.is_valid or len(a.exterior.coords)<4 or a.area<6.:reject['invalid']+=1;continue
        a=sh.orient_polygons(a)
        xyz=np.asarray(a.exterior.coords)
        if np.min(np.linalg.norm(np.diff(xyz,axis=0),axis=1))<.088:reject['sliver']+=1;continue
        h=measured(a,t)
        if not h:reject['inconclusive_height']+=1;continue
        row=dict(osm=oid,t=t,xy=xyz[:-1].round(5).tolist(),area=round(a.area,4),original=round(size,4),
            centre=list(np.round(a.centroid.coords[0],3)),elevation=h)
        occupied.add(j);accepted.append(row)
    accepted.sort(key=lambda a:(math.floor(a['centre'][0]/240),math.floor(a['centre'][1]/240),a['osm'],tuple(a['centre'])))
    print(len(accepted),'measured parcels',sum('addr:housenumber'in a['t']for a in accepted),'numbered',dict(reject),flush=True)
    save(T/'infill_geometry.json',dict(features=accepted,omitted=reject,attribution=load(A/'mapping.json')))

BASE=4634
PAINT=['Beyond • Clay','Beyond • Fawn','Beyond • Ivory','Beyond • Lead','Beyond • Milk','Beyond • Pier','Beyond • Sky','Beyond • Stone','Slate','Roof lead','Marl']
CAT=[pk.palette[k]['id']for k in PAINT]
def direct(t):
    f=t.get('building:material',t.get('building:facade:material','')).split(';')[0]
    c=t.get('building:colour',t.get('building:facade:colour','')).lower()
    if f in ('stone','sandstone','limestone'):return 7
    if f in ('concrete','cement_block','metal'):return 3
    if f=='glass':return 6
    if f in ('stucco','plaster','render'):return 2 if c in ('cream','beige','yellow')else 4
    if c in ('cream','beige','white','ivory'):return 4
    if c in ('darkred','red','reddish_brown','brown','dark_red','#ab4939'):return 0
    if f in ('brick','brickwork'):return 1
def finishes(Q,added):
    rows=[(v['centre'],v['osmTags'],v['osm'])for v in Q]+[(v['centre'],v['t'],v['osm'])for v in added]
    truth=[(p,t.get('addr:street'),direct(t),oid,t['building'])for p,t,oid in rows if t.get('building')and direct(t)!=None]
    xy=np.array([k[0]for k in truth])
    tree=cKDTree(xy)
    for r in added:
        t=r['t'];m=direct(t)
        if m!=None:r['finish']=[m,'building tag',r['osm']];continue
        d,keys=tree.query(r['centre'],k=22)
        name=t.get('addr:street')
        choices=[(cost+.54*d0,idx)for d0,idx in zip(d,keys)
              if d0<131. for cost in [(0. if name and truth[idx][1]==name else 37.)+(0. if truth[idx][4]==t['building']else 8.)]]
        if choices:
            _,s,m,oid,typ=truth[min(choices)[1]]
            r['finish']=[m,'same street estimate'if name and name==s else 'nearby estimate',oid]
        else:r['finish']=[1,'stock brick estimate',0]
def historic(g,tree,rec):
    hits=tree.query(g,predicate='intersects')
    if not len(hits):return []
    h=tree.geometries[hits];a=sh.area(sh.intersection(h,g))
    cover=a/g.area;share=a/np.maximum(sh.area(h),1.e-5)
    r=[]
    for k in np.argsort(-(cover+share)):
        if cover[k]<.156 or a[k]<5.2:continue
        m=rec[hits[k]]['attributes']
        r.append([int(m['ListEntry']),m['Name'],round(float(cover[k]),3),round(float(share[k]),3)])
    return r
def triangulate(xy):
    pts=sh.get_coordinates(sh.constrained_delaunay_triangles(sh.Polygon(xy))).reshape(-1,4,2)[:,:3]
    assert len(pts)==len(xy)-2
    ix=np.argmin(((pts[:,:,None]-xy[None,None])**2).sum(3),axis=2)
    u=pts[:,1]-pts[:,0];v=pts[:,2]-pts[:,0]
    rev=u[:,0]*v[:,1]-v[:,0]*u[:,1]<0
    ix[rev]=ix[rev,::-1]
    return ix
def prisms():
    assert len(pk.objs)==BASE
    added=load(T/'infill_geometry.json')['features']
    Q=load(A/'subjects.json')
    rec=load(D/'listings.json')['features']
    hist=sh.STRtree([poly(a)for a in rec])
    roof=load(A/'roof_ledger.json')
    old=np.load(B/'walls.npy')
    cells=collections.defaultdict(list)
    finishes(Q,added)
    for a in added:cells[tuple(np.floor(np.asarray(a['centre'])/240).astype('i'))].append(a)
    hulls=[];sources=[]
    for j,(grid,items)in enumerate(sorted(cells.items())):
        obj=BASE+j
        name='London • skyline measured %d / %d'%grid
        geometry='ex_%04d'%j
        vs=[];fs=[];tex=[];mat=[];fv=0;ft=0
        for r in items:
            tags=r['t']
            wing=len(Q)
            xy=np.array(r['xy'],'f')
            g=sh.Polygon(xy)
            k=len(xy)
            z=round(5.12+r['elevation']['height'],3)
            bottom=-.39
            vbase=np.column_stack((xy,np.full(k,bottom,'f')))
            vtop=vbase.copy();vtop[:,2]=z
            vs.extend([vbase,vtop])
            a=np.arange(k);b=np.roll(a,-1);c=a+k;d=b+k
            side=np.stack((a,b,d,a,d,c),axis=1).reshape(-1,3)
            cap=triangulate(xy)+k
            fs.extend([fv+side,fv+cap])
            uv=np.zeros((k,6,2),'f')
            L=np.linalg.norm(xy[b]-xy[a],axis=1)
            uv[:,(1,2,4),0]=L[:,None]
            uv[:,(2,4,5),1]=z-bottom
            tex.extend([uv.reshape(-1,3,2),xy[cap-k]-xy[0]])
            material=r['finish'][0]
            mat.extend([np.full(len(side),material,'u1'),np.full(len(cap),9 if tags.get('roof:material')in ('lead','metal','zinc')else 8,'u1')])
            start=len(old)+len(hulls)
            for m in a:
                hulls.append([*xy[m],*xy[b[m]],z,CAT[material],obj,0,ft+m*2])
            fv+=k*2;ft+=len(cap)+len(side)
            agreement=min(1.,r['area']/max(.001,r['original']))
            Q.append(dict(wing=wing,first=start,end=start+k,obj=obj,original=name,layer='30f   Skyline',
                        central=False,closed=True,area=r['area'],centre=r['centre'],aod=z,method='measured outline',
                        osm=r['osm'],intersectionOverUnion=round(agreement,5),coverage=1.,recall=round(agreement,5),
                        osmTags=tags,address=address(tags),nhle=historic(g,hist,rec),infill=True,finish=r['finish']))
            roof['entries'].append(dict(wing=wing,osm=r['osm'],**r['elevation']))
        p=np.concatenate(vs);f=np.concatenate(fs).astype('i');uv=np.concatenate(tex);m=np.concatenate(mat)
        v=p[f].astype('d')
        n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
        mag=np.linalg.norm(n,axis=-1)
        assert np.min(mag)>1.e-8
        norm=np.repeat(np.rint(n[:,None]*32767/mag[:,None,None]).astype('i2'),3,axis=1)
        file=RAW/(geometry+'.npz')
        np.savez(file,p=p,f=f,n=norm,uv=uv,m=m)
        attr=dict(mesh=name,kind='MESH',source=name,file=str(file),hash=hashlib.sha256(file.read_bytes()).hexdigest(),
              vertices=len(p),triangles=len(f),uv='Metres',shapes=[],min=p.min(0).tolist(),max=p.max(0).tolist(),text='')
        eye=np.eye(4)[:3].ravel().tolist()
        desc=dict(name=name,layer='30f   Skyline',parent='',root=name,world=eye,basis=eye,materials=PAINT,geometry=geometry,track=-1,hidden=False,infill=True)
        sources.append(dict(id=obj,a=desc,g=attr))
    w=np.concatenate((old,np.asarray(hulls,'d')))
    np.save(T/'walls.npy',w)
    save(T/'sources.json',sources)
    save(T/'subjects.json',Q)
    save(T/'roof_ledger.json',roof)
    print(len(sources),'tiles',len(Q),'including',len(added),'new',len(hulls),'walls',collections.Counter(r['finish'][1]for r in added),flush=True)
def mount():
    if len(pk.objs)>BASE:
        assert pk.objs[BASE].get('infill')
        return T
    assert len(pk.objs)==BASE
    for src in load(T/'sources.json'):
        assert src['id']==len(pk.objs)
        a=src['a']
        code=a['geometry']
        pk.objs.append(a);pk.assets[code]=src['g']
        pk.uses[(code,tuple(a['materials']))]+=1
    if 'city_grade'in sys.modules:
        import city_grade
        city_grade.PRISMS=tuple(city_grade.PRISMS)+tuple(j for j in range(BASE,len(pk.objs))if j not in city_grade.PRISMS)
    return T

def index_walls():
    import frontages as f
    mount()
    f.main(T)
def register_walls():
    import street_register as r
    r.D=T
    shutil.copyfile(B/'district_views.json',T/'district_views.json')
    r.index()
    a=load(T/'register.json')
    q=load(T/'subjects.json')
    old=load(B/'register.json')
    for k in ('doors','shops','streetNames'):assert old[k]==a[k]
    a['buildings'][:len(old['buildings'])]=old['buildings']
    for v in q[len(old['buildings']):]:
        assert v.get('infill')
        a['buildings'][v['wing']]=dict(v['osmTags'],osm=v['osm'],weight=100.)
    save(T/'register.json',a)
    print('Database',len(a['buildings']),'street',len(a['streetNames']),flush=True)
def locate():
    import locate_units as a
    mount()
    a.A=a.F=a.REF=T
    shutil.copyfile(A/'trades.json',T/'trades.json')
    a.exercise(True)
    shutil.copyfile(T/'units.json',T/'all_proposals.json')

def reviewed():
    import hosted as h
    before=load(A/'units.json')
    upd=load(T/'all_proposals.json')
    wing=np.load(T/'frontages.npz')['wing']
    vx={r['id']for r in before['entries']if r['wing']in h.LINK}
    use=[r for r in upd['entries']if r['id']not in vx and r['wing']not in h.LINK]
    use.extend([r for r in before['entries']if r['id']in vx])
    upd['entries']=sorted(use,key=lambda r:(r['i'],r['s']))
    for key in ('portals','addressHints'):
        new={k:v for k,v in upd[key].items()if wing[int(k)]not in h.LINK}
        new.update({k:v for k,v in before[key].items()if wing[int(k)]in h.LINK})
        upd[key]=new
    assert len(set(r['id']for r in use))==len(use)
    print('Reconciled',len(use),'entries',sum(bool(r['sign']) for r in use),'names')
    save(T/'units.json',upd)
if __name__=='__main__':
    for fn in [candidate_polys,prisms,index_walls,register_walls,locate,reviewed]:
        if len(sys.argv)==1 or fn.__name__ in sys.argv:fn()
