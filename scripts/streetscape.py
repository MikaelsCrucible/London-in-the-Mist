"""Current, attributed public-realm evidence. Centre-lines remain distinct
from digitised road/sidewalk polygons. Avoid creating pavement along bridges
and avoid guessing a crossing, amenity or new road that is not in the extract.
"""
import sys,re,math,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from address_book import *
import osmium as osm
STREET=A/'public_realm.json'
SOURCE=SRC/'source/geo/London.osm.pbf'
CATS={
   'highway':{'crossing','traffic_signals','bus_stop','street_lamp','traffic_mirror','mini_roundabout','turning_circle','elevator','motorway_junction','milestone'},
   'public_transport':{'platform'},
   'natural':{'tree','tree_row'},
   'amenity':{'bicycle_parking','bench','post_box','waste_basket','telephone','drinking_water','bicycle_rental','parcel_locker','fountain','clock'},
   'barrier':{'bollard','cycle_barrier','block','fence','wall','kerb','chain','hedge','railing','planter'},
   'man_made':{'street_cabinet','planter','flagpole','lamp','drinking_fountain'},
   'advertising':{'board','column','poster_box'},
   'tourism':{'information','artwork'},
   'information':{'map','board','guidepost'},
   'leisure':{'park','garden','playground','pitch','common','square'},
   'landuse':{'grass','flowerbed','village_green'},
   'place':{'square'},
}
FILTER={'level','layer','surface','operator','colour','width','maxwidth','species','species:en','genus','height','circumference','landcover','diameter_crown','diameter','leaf_type','name','ref','local_ref','naptan:AtcoCode','direction','material','crossing','crossing:markings','crossing_ref','crossing:signals','button_operated','traffic_signals:direction','bicycle_parking','kerb','bench','bollard','bridge','tunnel','covered','location','footway','fence_type','religion','shelter','tree:ref','service','cycleway','cycleway:both','foot','bus','railway','railway:track_ref','parking','oneway','lanes','area','area:highway','lit','oneway:bicycle','sidewalk','access','name:en','building','building:material','building:levels','shop','survey:date','check_date','traffic_signals','manufacturer','model'}
BBOX=(-2350.,-2350.,2350.,1800.)
def relevant(t,point):
    if t.get('location') in ('underwater','indoor','underground') or t.get('layer','0').startswith('-'):return False
    return (not point and ('highway'in t or'area:highway'in t))or any(t.get(k)in v for k,v in CATS.items())
def cut(t):
    return {k:v for k,v in t.items()if k in CATS or k in FILTER}
def survey():
    nodes=[];ways=[]
    lon,lat=loc(np.array([-2370.,2370.]),np.array([-2370.,1820.]))
    def keep(x,y):return lon[0]-.002<x<lon[1]+.002 and lat[0]-.002<y<lat[1]+.002
    class Read(osm.SimpleHandler):
        def node(self,n):
            if not len(n.tags):return
            if not n.location.valid():return
            x0=n.location.lon;y0=n.location.lat
            if not keep(x0,y0):return
            t=dict(n.tags)
            if relevant(t,True):nodes.append((int(n.id),cut(t),x0,y0))
        def way(self,w):
            if not len(w.tags):return
            t=dict(w.tags)
            if not relevant(t,False):return
            points=[(n.lon,n.lat)for n in w.nodes if n.location.valid()]
            if len(points)<2 or not any(keep(x,y)for x,y in points):return
            ways.append((w.id,cut(t),points))
    Read().apply_file(str(SOURCE),locations=True,idx='flex_mem')
    e,n=en(np.array([v[2] for v in nodes]),np.array([v[3] for v in nodes]))
    points=[]
    for j,(key,t,_,_)in enumerate(nodes):
        if BBOX[0]<e[j]<BBOX[2]and BBOX[1]<n[j]<BBOX[3]:points.append([key,t,round(e[j],3),round(n[j],3)])
    lens=np.array([len(v)for k,t,v in ways])
    lon,lat=np.asarray([p for k,t,rows in ways for p in rows]).T
    e,n=en(lon,lat)
    pos=np.column_stack((e,n)).round(3)
    trims=[]
    for g,(k,t,_) in zip(np.split(pos,np.cumsum(lens)[:-1]),ways):
        if not np.any((g[:,0]>BBOX[0])&(g[:,0]<BBOX[2])&(g[:,1]>BBOX[1])&(g[:,1]<BBOX[3])):continue
        trims.append([k,t,g.tolist()])
    print('Features',len(points),len(trims),flush=True)
    for group in ('highway','amenity','natural','tourism','public_transport','barrier'):print(group,collections.Counter(t[group]for k,t,*_ in points if group in t).most_common(12))
    print(collections.Counter(t.get('highway','')for k,t,z in trims).most_common(23))
    save(STREET,dict(credit='© OpenStreetMap contributors, ODbL 1.0',clip=BBOX,crs='EPSG:27700 minus [530500,180000] (m)',node=points,way=trims))
if __name__=='__main__':survey()
