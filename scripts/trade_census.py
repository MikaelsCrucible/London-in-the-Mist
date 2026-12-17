"""Project the dated OSM commercial-use records and entrances into survey
space. Include mapped retail/restaurant polygons, not just label nodes.
All database outputs here are © OpenStreetMap contributors under ODbL 1.0.
"""
import sys,collections,datetime,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from address_book import *
import osmium as osm
PBF=SRC/'source/geo/London.osm.pbf'
VENUES={'restaurant','pub','cafe','bar','fast_food','ice_cream','food_court','biergarten','nightclub','pharmacy','bank','post_office','library','theatre','cinema','arts_centre','social_centre','music_venue','marketplace','community_centre','bureau_de_change','clinic','dentist','doctors','veterinary','courthouse','place_of_worship','events_venue','casino'}
EXCLUDED={'no','vacant','disused','construction','closed','former','demolished','abandoned','yes;no','derelict','proposed','kiosk;no','ruins'}
CLOSED={'vacant','closed','disused','abandoned'}
PUBLIC={'name','name:en','official_name','alt_name','short_name','shop','amenity','building','craft','building:part','building:levels','tourism','level','layer','indoor','location','floor','entrance','door','door:type','door:material','door:colour','door:width','door:height','width','height','automatic_door','entrance:width','entrance:step_count','entrance:step_height','entrance:height','entrance:colour','step_count','access','wheelchair','addr:housenumber','addr:street','addr:unit','addr:place','addr:postcode','addr:housename','addr:floor','addr:flats','addr:city','addr:country','brand','brand:wikidata','wikidata','website','brand:website','contact:website','cuisine','outdoor_seating','takeaway','fhrs:id','check_date','survey:date','source:date','opening_date','check_date:name','check_date:shop','check_date:amenity','image','wikimedia_commons','building:colour','building:material','building:facade:colour','material','colour','historic','automatic_door:button','ref','operator:wikidata','brand:en','covered','entrance:location','entrance:type','destination','building:use'}
def category(t):
    if 'shop'in t and t['shop']not in EXCLUDED:return t['shop']
    if t.get('amenity')in VENUES:return t['amenity']
    if t.get('craft')in {'bakery','dressmaker','tailor','shoemaker','watchmaker','photographer','jeweller','bookbinder','carpenter','printer','locksmith'}:return t['craft']
    if t.get('tourism')in ('museum','gallery','hotel','hostel','information','guest_house'):return t['tourism']
    return None
def street_level(t):
    if any(k.startswith(('demolished:','disused:','abandoned:')) and k.split(':')[-1]in ('building','shop','amenity')and not category(t)for k in t):return False
    if t.get('location')in ('underground','rooftop','roof','indoor')or t.get('indoor')not in ('no','false',None)or t.get('access')in ('no','military'):return False
    if 'level'in t and not set(t['level'].lower().split(';')).intersection({'0','0.0','ground','g','0-1','0-2','0-3'}):return False
    return True
def inside(xy):return -2170.<xy[0]<2170. and -2170.<xy[1]<1620.
def extract():
    db=load(SRC/'source/geo/local.json')
    nodes={};ways={};rels={};blocks={};closed=[];pois=[];doors=[];addresses=[]
    roadways={o for o,_,_ in db['way']}
    def add(kind,o,t,xy,g=None,role='shop',cat=None):
        key=kind+str(o)
        row={'id':key,'tags':{k:v for k,v in t.items()if k in PUBLIC},'xy':np.round(xy,3).tolist(),'size':0 if g is None else round(g.area,2)}
        if cat:row['type']=cat
        if g is not None:blocks[key]=sh.to_geojson(g)
        dest={'n':nodes,'w':ways,'r':rels}[kind]
        dest.setdefault(o,[]).append(row)
        {'shop':pois,'door':doors,'closed':closed,'address':addresses}[role].append(row)
    for kind in ['node','area']:
        for o,t,obj in db[kind]:
            which=category(t)
            door=kind=='node' and (t.get('entrance') not in (None,'no','emergency','exit','emergency_exit','garage','parking','loading','loading_dock','refuse','construction','entrance')or t.get('door')not in (None,'no','emergency','garage','loading','overhead','trapdoor'))
            shut=(t.get('shop')in CLOSED or 'disused:shop'in t or 'disused:amenity'in t)and not which
            if not (door or which or shut):continue
            if not street_level(t):continue
            g=None
            if kind=='node':xy=obj;code='n'
            else:
                g=shape(obj)
                if not g.is_valid:g=g.buffer(0)
                if g.is_empty or g.area<1.3:continue
                xy=list(g.representative_point().coords[0]);code='w'if o in roadways else 'r'
            if not inside(xy):continue
            if door:add(code,o,t,xy,role='door')
            if which:add(code,o,t,xy,g,cat=which)
            elif shut:add(code,o,t,xy,g,role='closed')
    del db
    print('Sites, portals, vacancies, mapped shop polygons',len(pois),len(doors),len(closed),len(blocks),flush=True)
    # Objects updated recently are not necessarily recently surveyed.
    # Dates of revisions and explicit survey dates stay separate.
    for ids,kind in [(nodes,osm.osm.NODE),(ways,osm.osm.WAY),(rels,osm.osm.RELATION)]:
        if not ids:continue
        for item in osm.FileProcessor(str(PBF),kind).with_filter(osm.filter.IdFilter(ids.keys())):
            for r in ids.get(item.id,()):
                r['edited']=item.timestamp.strftime('%Y-%m-%d')
                r['version']=item.version
    print('Records dated',sum('edited'in r for r in pois),'of',len(pois),flush=True)
    # Previously ignored unlabelled, ground-level address nodes are useful
    # for distinguishing adjacent units. They are not automatically doors.
    seen=set(nodes)
    nw=[]
    for item in osm.FileProcessor(str(PBF),osm.osm.NODE).with_filter(osm.filter.KeyFilter('addr:housenumber','entrance','door')):
        if item.id in seen or not(-.158<item.lon<-.085 and 51.479<item.lat<51.525):continue
        nw.append((item.id,dict(item.tags),item.lon,item.lat,item.timestamp.strftime('%Y-%m-%d')))
    e,n=en(np.array([a[2]for a in nw]),np.array([a[3]for a in nw]))
    for j,(o,t,x,y,rev) in enumerate(nw):
        xy=[e[j],n[j]]
        if not inside(xy)or not street_level(t):continue
        if 'door'in t and t['door']not in ('no','emergency','garage','loading','overhead','trapdoor'):
            add('n',o,t,xy,role='door');doors[-1]['edited']=rev
        elif 'addr:housenumber'in t:
            add('n',o,t,xy,role='address');addresses[-1]['edited']=rev
    save(A/'trades.json',dict(shops=pois,doors=doors,closed=closed,addressNodes=addresses,polygons=blocks,attribution='© OpenStreetMap contributors, ODbL 1.0',timestamp='2026-12-14T21:21:21Z'))
    print('Door candidates',len(doors),'extra address candidates',len(addresses))
    print('Door tags',collections.Counter(r['tags'].get('entrance') for r in doors))
    print('Linked food establishments',sum('fhrs:id'in r['tags']for r in pois), 'street land parcels',len(pois))
    print('Modified',collections.Counter(r.get('edited','?')[:4] for r in pois))
    print('2026 explicit site/name/amenity checks',sum(any(v.startswith('2026')for k,v in r['tags'].items()if 'date'in k and k!='opening_date')for r in pois))
if __name__=='__main__':extract()
