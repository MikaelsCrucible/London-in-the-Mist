"""Connect real commercial units and portals to measured walls.
Projection uses door nodes and the intersection of actual tenancies with
facade planes. A POI's point is often at the counter or inside a shopping
centre. It can never by itself establish the width or side of a street door.
Factual sources, assumptions, conflicts and exclusions remain inspectable.
"""
import sys,collections,math,unicodedata,re,itertools,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from address_book import *
import pack as pk
import shapely as sh
from difflib import SequenceMatcher
from scipy.spatial import cKDTree
F=R/'build/fabric'
FLAG={'n':'node','w':'way','r':'relation'}
FOOD={'pub','cafe','bar','restaurant','biergarten','ice_cream','pastry','bakery','deli','chocolate','fast_food','tea','coffee','convenience','greengrocer','health_food','food','supermarket','alcohol','wine','cheese','confectionery','butcher','seafood','sandwich','beverages','ice_cream','noodle','food_court','nightclub'}
RETAIL_EXCEPT={'courthouse','marketplace','hotel','hostel','guest_house','music_venue','museum','place_of_worship','clinic','dentist','doctors','information','gallery','theatre','arts_centre','social_centre','events_venue','community_centre','library','mall','department_store','fuel','car','car_repair','car_parts','kiosk','vending_machine','mall;no','storage_rental','parking','atm'}
def normtext(x):
    return ''.join(c for c in unicodedata.normalize('NFKD',x.casefold()).replace('&','and') if c in 'abcdefghijklmnopqrstuvwxyz0123456789')
def normal_name(x):
    remove=('restaurant','london','shop','ukltd','ltd','publichouse','limited','uk','andbar','cafe','bar','kitchen')
    x=normtext(x)
    if x.startswith('the')and len(x)>5:x=x[3:]
    for suffix in remove:
        if x.endswith(suffix) and len(x)>len(suffix)+3:x=x[:-len(suffix)]
    return x
def streetname(x):return normtext(x.replace('Saint ','St ').replace('St. ','St '))
def stamp(row):
    tags=row['tags']
    return max((tags[k][:10]for k in ('survey:date','check_date:name','check_date','check_date:amenity','check_date:shop','source:date') if k in tags and re.match('20[012]\\d',tags[k])),default='')
def number_and_road(t):
    return normtext(t.get('addr:housenumber','')),streetname(t.get('addr:street',''))
def keys0(r):
    return list(dict.fromkeys(normal_name(r['tags'][k]) for k in ['name','brand','name:en','short_name','official_name','alt_name']if r['tags'].get(k)))
def similarity(a,b):
    if not(a and b):return 0.
    if a==b:return 1.
    if min(len(a),len(b))>=4 and a[:3]==b[:3] and (a in b or b in a):return .925
    if min(len(a),len(b))>=6 and (a in b or b in a):return .89
    return SequenceMatcher(a=a,b=b,autojunk=False).ratio()
class Index:
    def __init__(self):
        self.Q=load(A/'subjects.json');self.tr=load(A/'trades.json')
        self.shops={r['id']:r for r in self.tr['shops']}
        self.door={r['id']:r for r in self.tr['doors']}
        self.shopPolys={k:sh.from_geojson(v) for k,v in self.tr['polygons'].items()}
        self.fsa=load(D/'fsa.json')['listings']
        self.food={r['key']:r for r in self.fsa}
        self.fi=cKDTree([r['xy']for r in self.fsa])
        for key in ['frontages','register']:
            with np.load(F/(key+'.npz')) as q:self.__dict__.update({k:v for k,v in q.items()})
        self.m=len(self.w)
        self.rs=load(F/'register.json')['streetNames']
        self.reverse={v['id']:k for k,v in pk.palette.items()}
        self.tag=np.asarray([self.reverse[k]for k in self.w[:,5]])
        self.static=np.asarray([j for j in range(self.m)if not self.central[j]or self.tag[j]==pk.objs[int(self.w[j,6])]['materials'][0]],'i')
        self.active=np.zeros(self.m,'?');self.active[self.static]=True
        self.open=(self.roof<self.road+.24)&(self.clearance>1.04)
        self.heights=self.w[:,4]-np.median(self.road,axis=1)
        self.ok=self.active&(self.L>1.09)&(self.heights>2.51)&np.any(self.open,axis=1)
        self.legal=np.flatnonzero(self.ok)
        self.traces=sh.linestrings(np.stack((self.p,self.w[:,2:4]),axis=1))
        self.edges=sh.STRtree(self.traces[self.legal])
        self.boundaries=[make_building(self,k)for k in range(len(self.Q))]
        self.bounds=np.asarray(self.boundaries)
        self.parcels=sh.STRtree(self.bounds)
        self.tradeids=collections.defaultdict(list)
        self.portals=collections.defaultdict(list)
        self.reject=collections.defaultdict(list);self.match={}
        self.addresses=collections.defaultdict(list)
        self.guide=[]
        self.streetlookup=None
        self.numbers={}
    def road_labels(self):
        # Keep streets distinct even where one long wall lies on two of them.
        # Reuse the original OSM street IDs and reject perpendicular returns.
        cache=A/'street_sightlines.json'
        sig=[len(self.w),int(self.ok.sum()),len(self.rs)]
        if cache.is_file():
            data=load(cache)
            if data['stamp']==sig:
                self.streetlookup={int(k):v for k,v in data['roads'].items()};return
        print('Computing perpendicular street sightlines',flush=True)
        js=load(SRC/'source/geo/local.json')
        codes={int(x[0]):i for i,x in enumerate(self.rs)}
        paths=[None]*len(self.rs)
        for k,tag,coords in js['way']:
            if k in codes:paths[codes[k]]=sh.LineString(coords)
        assert all(a is not None for a in paths)
        paths=np.asarray(paths)
        tree=sh.STRtree(paths)
        ids=self.legal
        ar=np.repeat(ids,3)
        u=np.tile([.175,.5,.825],len(ids))*self.L[ar]
        pt=self.p[ar]+self.t[ar]*u[:,None]
        dist=np.minimum(self.clearance[ar,np.tile([0,2,4],len(ids))]-.125,32.)
        end=pt+self.norm[ar]*dist[:,None]
        rays=sh.linestrings(np.stack((pt,end),axis=1))
        a,b=tree.query(rays,predicate='intersects')
        xx=sh.intersection(rays[a],paths[b])
        dd=sh.distance(sh.points(pt[a]),xx)
        found=collections.defaultdict(dict)
        for row,k,d in zip(a,b,dd):
            ix=int(ar[row])
            if not self.open[ix,(row%3)*2]:continue
            # Each keyed entry belongs to a real way. Even the nearest
            # perpendicular route does not determine a tenancy by itself.
            code=self.rs[k][1];v=found[ix].get(code)
            if not v or v[1]>d:found[ix][code]=[int(k),float(round(d,3))]
        self.streetlookup={k:sorted(v.values(),key=lambda p:p[1]) for k,v in found.items()}
        save(cache,dict(stamp=sig,roads=self.streetlookup))
    def pos(self,i,s,d=0.):return self.p[i]+self.t[i]*s+self.norm[i]*d
    def infront(self,i,s):
        j=min(4,max(0,int(5*s/self.L[i])))
        return bool(self.open[i,j])
    def labels(self,i):
        ans=[(streetname(self.rs[k][1]),d) for k,d in self.streetlookup.get(int(i),())]
        if self.alignment[i]>.45 and self.streetDist[i]<19.5:
            street=streetname(self.rs[self.roadIndex[i]][1])
            if street not in (x for x,d in ans):ans.append((street,self.streetDist[i]+2.26))
        return ans
    def recheck(self,r):
        tags=r['tags'];fhrs=tags.get('fhrs:id','')
        hn,street=number_and_road(tags)
        names=keys0(r)
        names2=[normal_name(v)for v in [tags.get('name',''),tags.get('name:en','')]if v]
        ids={self.fsa[int(u)]['key']for u in self.fi.query_ball_point(r['xy'],37.)}
        ids.update(k for k in fhrs.split(';')if k in self.food)
        best=None;value=-1
        for k in sorted(ids):
            v=self.food[k]
            dist=float(np.linalg.norm(np.subtract(r['xy'],v['xy'])))
            if dist>68:continue
            location=normtext(' '.join(v['address']))
            loc=street and street in location
            unit=bool(hn and loc and hn+street in location)
            if unit and re.search('[0-9]'+hn+street,location):unit=False
            nm=normal_name(v['name'])
            sim=max([similarity(n,nm)for n in names2]+[0.])
            # Shared operators/addresses with a changed branch name are
            # not enough to put the former shop name on the new tenant.
            linked=k in fhrs.split(';')
            if linked and sim<.5:
                self.reject['fsa_conflict'].append((r['id'],k,round(sim,3),tags.get('name'),v['name']))
            if not ((linked and sim>=.572)or(sim>=.826 and unit)or(sim>=.913 and dist<16.9 and (not street or loc))or(sim>=.945 and loc and dist<28.)):continue
            score=sim+.237*unit+.312*linked-.0032*dist
            if score>value:
                value=score
                best=dict(key=k,name=v['name'],metres=round(dist,2),sameUnit=bool(unit),explicit=linked,nameScore=round(sim,3))
        return best
    def food_check(self):
        for v in self.shops.values():
            if 'fhrs:id'in v['tags']or v['type']in FOOD:
                data=self.recheck(v)
                if data:self.match[v['id']]=data
        print('Two sources for identity',len(self.match),'FSA changed-name candidates',len(self.reject['fsa_conflict']),flush=True)
    def door_map(self):
        for kind,data in [('door',self.door.values()),('address',self.tr['addressNodes'])]:
            for row in data:
                tags=row['tags'];xy=np.array(row['xy'])
                if kind=='door'and tags.get('entrance') in ('exit','no','disused','emergency','construction'):continue
                if tags.get('location')=='underground'or tags.get('indoor')=='yes':continue
                hnum,addr=number_and_road(tags)
                pp=sh.Point(xy);best=None;minscore=1.e4
                for ix in self.edges.query(pp,predicate='dwithin',distance=.894 if kind=='door'else 1.825):
                    i=int(self.legal[ix]);block=self.Q[self.wing[i]];dxy=xy-self.p[i]
                    u=float(dxy@self.t[i]);depth=float(dxy@self.norm[i])
                    if u<.17 or u>self.L[i]-.17 or not self.infront(i,u):continue
                    if abs(depth)>.899 and kind=='door':continue
                    hp,st=number_and_road(block['osmTags'])
                    penalty=(.416 if addr and st and addr!=st else 0.)+(.298 if hnum and hp and hp!=hnum else 0.)
                    under=max(.0,.71-min(u,self.L[i]-u))
                    score=abs(depth)+penalty+under+.057*(not self.labels(i))
                    if minscore>score:
                        minscore=score
                        best=dict(id=row['id'],i=i,u=round(float(np.clip(u,.526,self.L[i]-.526)),3),projection=round(u,3),signedError=round(depth,3),
                            kind=tags.get('entrance')or tags.get('door','yes'),tags=tags)
                if best:
                    (self.portals if kind=='door'else self.addresses)[best['i']].append(best)
                else:self.reject[kind+'_unlocated'].append(row['id'])
        print('Mapped street door projections',sum(map(len,self.portals.values())),'on',len(self.portals),'walls. Address markers (not doors)',sum(map(len,self.addresses.values())),flush=True)
def make_building(idx,k):
    a=idx.Q[k]
    if not a['closed'] or a['area']<.3:return sh.Polygon()
    x=sh.Polygon(idx.p[a['first']:a['end']])
    return x if x.is_valid else x.buffer(0)
def intervals(x,i,g):
    """Portions of a ground-floor tenancy lying immediately behind this face.
    Fit along the unbuffered footprint as well, retaining real unit boundaries.
    """
    line=x.traces[i]
    if g.distance(line)>.42:return []
    d=x.norm[i]
    def ext(a):
        v=(sh.get_coordinates(a)-x.p[i])@x.t[i]
        return float(v.min()),float(v.max())
    candidates=[]
    # OSM unit and building walls may differ by centimetres, notably at
    # the junction of 41 and 43 Whitehall. Prefer the projected surveyed
    # unit edge over the length of a grazing intersection.
    for ring in sh.get_parts(g):
        if ring.geom_type!='Polygon':continue
        coords=np.asarray(ring.exterior.coords)[:,:2]-x.p[i]
        chain=coords@x.t[i];plumb=coords@d
        ok=(np.abs(plumb[1:]-plumb[:-1])<=np.abs(np.diff(chain))*.19)&(np.maximum(np.abs(plumb[1:]),np.abs(plumb[:-1]))<.481)
        for k in np.flatnonzero(ok):
            a,b=sorted(chain[k:k+2])
            if b<.05 or a>x.L[i]-.05:continue
            lo=max(0.,a);hi=min(x.L[i],b)
            u=(lo+hi)*.5
            if hi-lo<.24 or g.contains(sh.Point(x.pos(i,u,.58)))or not g.contains(sh.Point(x.pos(i,u,-.58))):continue
            if lo<.116:lo=0.
            if x.L[i]-hi<.116:hi=float(x.L[i])
            candidates.append((float(lo),float(hi),float(np.abs(plumb[k:k+2]).max())))
    if candidates:
        merged=[]
        for a,b,z in sorted(candidates):
            if merged and a<=merged[-1][1]+.235:
                merged[-1][1]=max(b,merged[-1][1])
                merged[-1][2]=max(z,merged[-1][2])
            else:merged.append([a,b,z])
        res=[(a,b,round(z,4))for a,b,z in merged if b-a>=1.76 and x.infront(i,(a+b)*.5)]
        if res:return res
    candidates=[]
    for z in (.281,.478,.039,.566):
        ray=sh.LineString([x.p[i]-d*z,x.w[i,2:4]-d*z])
        for part in sh.get_parts(ray.intersection(g)):
            if part.length<1.72:continue
            a,b=ext(part)
            if g.contains(sh.Point(x.pos(i,(a+b)/2,.621))):continue
            if not x.infront(i,(a+b)/2.):continue
            lo=max(0.,a);hi=min(x.L[i],b)
            if lo<.16:lo=0.
            if x.L[i]-hi<.16:hi=float(x.L[i])
            if hi-lo<1.76:continue
            candidates.append((lo,hi,z))
        if candidates:break
    return candidates
def choose_candidates(x,r):
    tags=r['tags'];key=r['id'];point=np.asarray(r['xy']);pt=sh.Point(point)
    addr,street=number_and_road(tags)
    g=x.shopPolys.get(key);out=[]
    match=x.match.get(key)
    if g is not None:
        if g.area>21000:return []
        nearby=x.edges.query(g,predicate='dwithin',distance=.45)
    else:nearby=x.edges.query(pt,predicate='dwithin',distance=14.6)
    for ix in nearby:
        i=int(x.legal[ix]);b=x.Q[x.wing[i]]
        if x.L[i]<1.886 or x.heights[i]<2.785:continue
        btags=b['osmTags']
        ban,bstr=number_and_road(btags)
        roads=x.labels(i)
        streetOK=bool(street and any(road==street for road,_ in roads))
        sameStreet=bool(street and bstr==street)
        sameNo=bool(addr and ban==addr and sameStreet)
        onway=bool(x.streetlookup.get(i))
        if streetOK:gap=min(d for a,d in roads if a==street)
        else:gap=min([d for a,d in roads]+[45.])
        sv=1.37*onway+3.525*streetOK+1.623*sameNo+.38*sameStreet
        # Use the primary entrance only if it falls on this actual frontage.
        # Areas with address conflicts, no street exposure, only loading
        # access or an obstructing neighbour are kept in the audit file.
        if not roads and not x.portals.get(i) and not x.addresses.get(i):continue
        if g is not None:
            limits=intervals(x,i,g)
            for a,z,offset in limits:
                u=(a+z)*.5
                doors=[row for row in x.portals.get(i,())if a+.25<row['u']<z-.25 and row['kind']not in ('service','staircase','home','residential')]
                door=next((row for row in doors if row['kind']in ('main','shop','restaurant')),doors[0]if doors else None)
                width=z-a
                conf=sv+(1.22 if door else 0.)+min(10.,width)*.104-gap*.053-.346*offset
                if street and not streetOK and not door and gap>16.8:continue
                if not onway and not streetOK and not door:continue
                out.append((float(conf),dict(i=i,s=round(a,3),e=round(z,3),u=round(u,3),shape='unit_edge',matchStreet=streetOK,depth=offset,door=door and door['id'])))
        else:
            v=point-x.p[i];u=float(v@x.t[i]);depth=-float(v@x.norm[i])
            if depth<-.643 or depth>11.45 or u<-.177 or u>x.L[i]+.177:continue
            if street and not streetOK and (not sameNo or depth>3.96):continue
            if not x.infront(i,u):continue
            if not (onway or streetOK or sameNo):continue
            own=x.bounds[x.wing[i]]
            inside=not own.is_empty and own.distance(pt)<.417
            if not inside and depth>.624:continue
            if depth>=2. and not own.covers(sh.LineString([x.pos(i,min(x.L[i]-.11,max(.11,u)),.0-.15),pt])):continue
            # A point deep inside a shopping centre is not evidence of a
            # storefront. Use only near-edge or address-consistent records.
            if depth>5.56 and not streetOK and not sameNo:continue
            if ban and addr and ban!=addr and bstr==street and b['area']<135 and '-'not in btags.get('addr:housenumber',''):continue
            near=[row for row in x.portals.get(i,()) if abs(row['u']-u)<3.46 and row['kind']not in ('service','staircase','home','residential')]
            door=min(near,key=lambda a:abs(a['u']-u),default=None)
            if not door and (depth>7.69 and not sameNo and not streetOK):continue
            if not door and not streetOK and depth>2.79 and x.L[i]>23. and b['area']>460:continue
            conf=sv+.66*inside+(1.22 if door else 0.)+min(10.,x.L[i])*.055-gap*.045-.245*abs(depth-1.3)
            u=float(np.clip(u,.75,x.L[i]-.75))
            out.append((float(conf),dict(i=i,u=round(u,3),shape='point_in_footprint' if inside else 'point_on_edge',matchStreet=streetOK,depth=round(depth,3),door=door and door['id'])))
    return sorted(out,key=lambda a:(-a[0],a[1]['i']))
def placement(x):
    # Which records conflict with the same-day business register?
    conflict=set(a[0]for a in x.reject.get('fsa_conflict',()))
    byId={};reserved=collections.defaultdict(list);counters=collections.Counter()
    keyorder=lambda r: (r['size']==0,r['size'],r['id'])
    for r in sorted(x.shops.values(),key=keyorder):
        typ=r['type'];tag=r['tags'];key=r['id']
        if typ in RETAIL_EXCEPT or typ in ('yes','vacant','vacuum_cleaner;repair','business','no'):
            x.reject['special_use'].append(key);continue
        if r['size']>3300 or tag.get('access')in ('private','employees','students') or tag.get('location')in ('underground','kiosk','platform'):
            x.reject['internal_or_multilevel'].append(key);continue
        stamp0=stamp(r)
        name=tag.get('name')or tag.get('name:en','')
        if name and (name.lower() in ('shop','closed','vacant','coffee','convenience','newsagent','no name','cafe','restaurant','café')or name.startswith(('Former ', 'Old site of ', 'Formerly '))):name=''
        # Do not show guessed or defunct fascia lettering. A positive
        # current registry match, explicit survey or dated retail outline
        # grounds the tenant name. A mere edit date is recorded separately.
        reasons=[]
        if key in x.match:reasons.append('FSA_OSM')
        if stamp0>='2024':reasons.append('survey_'+stamp0)
        if r.get('edited','')>='2025' and (r['size']or tag.get('addr:housenumber')) and typ not in FOOD:reasons.append('OSM_retail')
        if tag.get('website')and tag.get('addr:housenumber')and not typ in FOOD:reasons.append('OSM_address_site')
        if not reasons or (key in conflict and not key in x.match):name=''
        if typ in FOOD and key in conflict and not key in x.match:
            x.reject['renamed_or_mismatch'].append(key);continue
        options=choose_candidates(x,r)
        if not options:
            x.reject['not_at_visible_street'].append(key);continue
        first,record=options[0];i=record['i']
        if not r['size'] and first<.91 and not record['door']:
            x.reject['uncertain_point'].append(key);continue
        if tag.get('addr:street')and not record['matchStreet'] and any(p[1]['matchStreet'] for p in options):
            first,record=next(p for p in options if p[1]['matchStreet']);i=record['i']
        if len(options)>1 and not r['size']and not record['matchStreet']and first-options[1][0]<.426 and not record['door']:
            x.reject['ambiguous_point'].append(key);continue
        if not r['size']:
            if any(a-.137<record['u']<b+.137 for a,b,oid in reserved.get(i,())):
                x.reject['point_behind_unit'].append(key);continue
        else:
            if any(min(record['e'],b)-max(record['s'],a)>.217 for a,b,oid in reserved.get(i,())):
                x.reject['overlapping_unit'].append(key);continue
            reserved[i].append((record['s'],record['e'],key))
        record.update(id=key,type=typ,score=round(first,3),sign=name,evidence=reasons,address=address(tag),checked=stamp0,revision=r.get('edited',''),cuisine=tag.get('cuisine',''),seating=tag.get('outdoor_seating',''),
                      fsa=x.match[key]['key'] if key in x.match else '',frontCount=len(options))
        byId[key]=record
        x.tradeids[i].append(record)
    rows=[]
    for i,items in sorted(x.tradeids.items()):
        taken=[]
        for v in sorted([v for v in items if 'e'in v],key=lambda a:a['s']):
            a,b=v['s'],v['e']
            if taken and taken[-1][1]>a:a=taken[-1][1];v['s']=a
            if b-a>33 or (b-a>23 and v['type'] not in ('supermarket','pub','pharmacy','department_store')):
                x.reject['very_wide_unit'].append(v['id']);continue
            if b-a<1.825:continue
            taken.append((a,b))
            rows.append(v)
        sections=sorted(taken+[(-.54,.0),(float(x.L[i]),float(x.L[i]+.54))])
        for (_,a),(b,_) in zip(sections,sections[1:]):
            if b-a<1.88:continue
            group=[]
            for cand in sorted([v for v in items if 'e' not in v and a<=v['u']<=b],key=lambda c:-(c['score']+.7*bool(c['sign']))):
                if all(abs(v['u']-cand['u'])>1.874 for v in group):group.append(cand)
                else:x.reject['coincident_points'].append(cand['id'])
            group.sort(key=lambda v:v['u'])
            for j,v in enumerate(group):
                lo=a if j==0 else (group[j-1]['u']+v['u'])*.5
                hi=b if j==len(group)-1 else (group[j+1]['u']+v['u'])*.5
                # For an unmeasured shopfront limit the opening to the
                # local unit, keep the rest of the Blender wall intact.
                if hi-lo>9.6 or not v['matchStreet'] and hi-lo>7.:
                    lo=max(lo,v['u']-3.087);hi=min(hi,v['u']+3.087)
                if hi-lo<1.88:
                    x.reject['short_unit'].append(v['id']);continue
                v['s']=round(float(lo),3);v['e']=round(float(hi),3)
                rows.append(v)
    for row in rows:
        i=row['i'];g=int(x.wing[i]);row.update(wing=g,primary=x.Q[g]['osm'],links=['https://www.openstreetmap.org/'+FLAG[row['id'][0]]+'/'+row['id'][1:]])
        if row['fsa']:row['links'].append('https://ratings.food.gov.uk/business/'+row['fsa'])
        a,b=row['s'],row['e'];u=(a+b)*.5
        doors=[h for h in x.portals.get(i,())if a+.419<h['u']<b-.419 and h['kind']not in ('service','home','staircase','residential')]
        prefer=next((h for h in doors if h['id']==row['door']),None)
        door=prefer or min(doors,key=lambda d:abs(d['u']-u),default=None)
        row['door']=door['id']if door else ''
        row['du']=door['u']if door else None
        counters[row['shape']]+=1
        counters['sign' if row['sign']else 'noSign']+=1
        if row['fsa']:counters['FSA']+=1
        if door:counters['measuredDoor']+=1
        if row['matchStreet']:counters['matchStreet']+=1
        if x.central[i]:counters['central']+=1
        counters['food' if row['type']in FOOD else 'retailAndService']+=1
    print(len(rows),'commercial units',dict(counters),flush=True)
    print('Audit buckets',{k:len(v) for k,v in x.reject.items()},flush=True)
    print(collections.Counter(r['type']for r in rows).most_common(22),flush=True)
    return rows,counters
def exercise(reload=False):
    x=Index();x.road_labels()
    cache=A/'unit_candidates.json'
    if not cache.exists()or reload:
        x.food_check();x.door_map()
        save(cache,dict(food=x.match,portals=x.portals,addresses=x.addresses,reject=x.reject))
    else:
        data=load(cache)
        x.match=data['food']
        for entry in ['portals','addresses']:setattr(x,entry,{int(k):v for k,v in data[entry].items()})
        x.reject.update(data['reject'])
    trades,count=placement(x)
    rows=sorted(trades,key=lambda v:(v['i'],v['s']))
    for a,b in zip(rows,rows[1:]):
        if a['i']==b['i']:assert b['s']-a['e']>=-.002,(a,b)
    save(A/'units.json',dict(entries=rows,stats=count,excluded=x.reject,portals=x.portals,addressHints=x.addresses))
    with (REF/'临街商户定位.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        c=csv.writer(fp);c.writerow(['OSM','Wing','Wall','Place','Category','Name for review','Proposed fascia name','Tenancy locator','Start','End','Door node','Offset','OSM surveyed','OSM revision','FSA corroboration','Agreement','Source'])
        for j in rows:
            c.writerow([j['id'],j['wing'],j['i'],j['address'],j['type'],x.shops[j['id']]['tags'].get('name',''),j['sign'],j['shape'],j['s'],j['e'],j['door'],j['du'],j['checked'],j['revision'],j['fsa'],','.join(j['evidence']),'; '.join(j['links'])])
            if 'Whitehall' in j['address'] or j['i']in (3729,3737,3741,4915,4881,2978,3725):print(j['i'],j['s'],j['e'],j['sign'],j['id'],j['address'],j['fsa'])
if __name__=='__main__':exercise('--check' in sys.argv)
