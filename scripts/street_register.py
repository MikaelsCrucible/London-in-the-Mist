"""Architectural survey register. Relate inherited footprint edges to original
project OSM building use, street, entrance and frontage data in survey metres.
Derived register is attributed to OpenStreetMap contributors under ODbL 1.0.
"""
import sys,collections,json,math,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np,shapely as sh
from shapely.geometry import shape
from scipy.spatial import cKDTree
R=Path(__file__).resolve().parents[1]
D=R/'build'/'fabric'
OSM=Path('D:/伦敦复刻/source/geo/local.json')
FACADES=['building','building:use','building:levels','building:material','roof:shape','roof:material','addr:housenumber','addr:street','name','amenity','shop','office','tourism','historic','building:architecture','colour','building:colour']
def index():
    a=np.load(D/'frontages.npz')
    w,p,t,L,n,wing=a['w'],a['p'],a['t'],a['L'],a['norm'],a['wing']
    js=json.loads(OSM.read_text('utf-8'))
    area=[(osm,{k:v for k,v in tags.items()if k in FACADES},shape(g)) for osm,tags,g in js['area'] if tags.get('building') and tags.get('location')!='underground' and tags.get('building') not in ('roof','bridge','floating_home','ruins','construction')]
    shapes=np.asarray([g for _,_,g in area])
    ix=sh.STRtree(shapes)
    mid=p+t*L[:,None]*.5
    refs=sh.points(mid-n*.891)
    shell=sh.points(mid+n*.227)
    ids,geo=ix.query(refs,predicate='intersects')
    dist=sh.distance(sh.boundary(shapes[geo]),shell[ids])
    count=np.minimum(1.,.262*L[ids])/(.83+dist)
    combined=np.column_stack((wing[ids],geo))
    pairs,inv=np.unique(combined,axis=0,return_inverse=True)
    scores=np.bincount(inv.ravel(),weights=count)
    which=np.full(wing.max()+1,-1,'i')
    confidence=np.zeros(len(which))
    for (i,j),wt in zip(pairs,scores):
        if wt>confidence[i] and wt>.317:confidence[i]=wt;which[i]=j
    mi=which[wing]
    print('Source buildings matched',np.sum(which>=0),'/',len(which),'outer and inner',np.count_nonzero((mi>=0)&~a['central']),np.count_nonzero((mi>=0)&a['central']),flush=True)
    record=[]
    for i,k in enumerate(which):
        if k<0:record.append(dict(osm=0));continue
        osm,tags,_=area[k]
        record.append(dict(tags,osm=osm,weight=round(confidence[i],2)))
    # Match street doors to their own wall. Endpoints at a junction are
    # only candidates if a 75 cm half door fits with hinge room to spare.
    doors=[];shops=[];roads=[];roadnames=[];trees=[];lamps=[]
    def in_range(xy):return -2190<=xy[0]<=2190 and -2190<=xy[1]<=1640
    for oid,tags,xy in js['node']:
        if not in_range(xy):continue
        if tags.get('entrance') in ('yes','main','shop','home','staircase','public','residential','office','service'):
            doors.append([xy,tags.get('entrance'),oid,tags.get('addr:housenumber','')])
        if (tags.get('shop') or tags.get('amenity')in ['cafe','pub','bar','restaurant','fast_food','bank','pharmacy','bakery','library','post_office','community_centre','theatre','cinema','bookshop']):
            shops.append([xy,tags.get('shop',tags.get('amenity','')),oid,tags.get('name','')])
        if tags.get('natural')=='tree':trees.append([*xy,oid])
        if tags.get('highway')=='street_lamp':lamps.append([*xy,oid])
    for oid,tags,xy in js['way']:
        highway=tags.get('highway')
        if not highway or 'name' not in tags or not xy or not in_range(xy[0]):continue
        if tags.get('tunnel','no')!='no'or tags.get('area')=='yes'or tags.get('level','0')not in ('0','1'):continue
        if highway in ('secondary','trunk','primary','residential','unclassified','tertiary','pedestrian','living_street','service','footway','cycleway','secondary_link','primary_link') and len(xy)>1:
            roads.append(sh.LineString(xy));roadnames.append((oid,tags['name'],highway))
    ri=sh.STRtree(roads)
    close=ri.nearest(sh.points(mid+3.94*n))
    on=sh.get_coordinates(sh.shortest_line(sh.points(mid),np.asarray(roads)[close]))[1::2]
    assert len(on)==len(mid)
    street=on-mid
    gaps=np.linalg.norm(street,axis=1)
    parallel=(street*n).sum(axis=1)/np.maximum(gaps,.001)
    entry,nodes,occupancy,locality=[np.full(len(w),-1,'i')for k in range(4)]
    du=np.full(len(w),-1.,'d')
    for door,candidates in [(False,shops),(True,doors)]:
        tree=cKDTree([x[0]for x in candidates])
        pos=mid+(n*1.12 if door else -n*2.17)
        d,ii=tree.query(pos,8)
        origins=np.asarray([x[0]for x in candidates])
        v=origins[ii]-p[:,None,:]
        per=(n[:,None,:]*v).sum(2)
        u=(t[:,None,:]*v).sum(2)
        if door:
            valid=(u>=.637)&(u<L[:,None]-.637)&(per>-.933)&(per<1.668)
            loss=abs(per)+d*.00142
        else:
            valid=(u>=-1.947)&(u<L[:,None]+1.947)&(per>-9.2)&(per<2.1)&(parallel[:,None]>.28)&(gaps[:,None]<23.)
            loss=np.abs(per+3.261)+d*.275
        loss[~valid]=1.e8
        y=np.arange(len(w));j=np.argmin(loss,axis=1);sel=valid[y,j]
        if door:
            du[sel]=u[sel,j[sel]]
            entry[sel]=ii[sel,j[sel]]
        else:
            occupancy[sel]=ii[sel,j[sel]]
    print('Street names',len(set(r[1]for r in roadnames)),'entrances',sum(entry>=0),'services',sum(occupancy>=0),'trees',len(trees),'lamps',len(lamps),flush=True)
    data={'buildings':record,'doors':doors,'shops':shops,'streetNames':roadnames,
          'trees':trees,'lamps':lamps,'attribution':'© OpenStreetMap contributors, ODbL 1.0'}
    (D/'register.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    np.savez(D/'register.npz',entrance=entry,doorOffset=du,occupancy=occupancy,roadIndex=close,streetDist=gaps,alignment=parallel)
    for x in json.loads((D/'district_views.json').read_text('utf-8')):
        i=x['wall'];o=record[wing[i]]
        print(x['id'],i,'%.2f'%L[i],int(w[i,5]),o.get('building'),roadnames[close[i]][1],round(gaps[i],1),round(parallel[i],1),entry[i],occupancy[i])
if __name__=='__main__':index()
