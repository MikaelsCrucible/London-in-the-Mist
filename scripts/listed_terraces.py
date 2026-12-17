"""Conservative address join (historical list to present-day street walls).
Most NHLE features in this download are tiny cartographic triangles.
Never treat a map centroid as a precise facade, or a nearby memorial,
rail, fence or lamp as a record for the whole building.
"""
from pathlib import Path
import re,sys,csv,collections,json,math,unicodedata
sys.path.insert(0,str(Path(__file__).resolve().parent))
from address_book import load,save,D,R
import numpy as np
T=R/'build/tenements'
def clean(s):
    s=unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower()
    s=s.replace("'",'').replace('.','')
    s=re.sub(r'\bsaint\b','st',s)
    return re.sub('[^a-z0-9]+',' ',s).strip()
def houseno(s):
    s=s.upper().replace('–','-').replace('—','-')
    m=re.fullmatch(r'([0-9]{1,4})([A-Z]?)(?:\s*[-/]\s*([0-9]{1,4})[A-Z]?)?',s.strip())
    if not m:return
    return int(m[1]),m[2],int(m[3] or m[1])
def ranges(left):
    left=re.sub('(?i)\\((ODD|EVEN|CONSEC)[^)]*\\)',' ',left)
    left=re.sub('(?i)\\b(NOS|NUMBERS|NO|NUMBER)\\.?',' ',left)
    left=left.strip(' .,')
    if re.search('[^0-9 ./,a-zA-Z&−–—-]',left):return []
    if re.match('(?i).*(?:RAILING|GATE|STATUE|KIOSK|PILLAR|OUTSIDE|OPPOSITE|ADJOINING|LAMP|BOLLARD|BOUNDARY|WALL|PUMP|MEMORIAL|GARAGE|PLAQUE|BOX|FENCE|POST|FOUNTAIN|MONUMENT|STE[PZ]S|ENTRANCE)',left):return []
    m=re.search(r'(?i)((?:\b\d{1,4}[A-Z]?\b|\s|,|&|\bAND\b|\bTO\b|\bOR\b|[-/–—])+)$',left)
    if not m:return []
    if left[:m.start()].strip() and not (','in left[:m.start()]or re.search(r'(?i)^(?:including|incorporating)\b',left[:m.start()])):return []
    part=re.sub(r'(?i)\s*\bTO\b\s*','-',m.group())
    out=[]
    for a in re.split(r'(?i)\b(?:AND|OR)\b|[,;&]',part):
        k=houseno(a)
        if k:out.append(k)
    return out
def onstreet(name,key):
    parts=key.split()
    name=name.replace('’',"'").replace("'",'').replace('.','')
    kw='[ \\-]+'.join(map(re.escape,parts))
    m=re.search(r'(?i)\b'+kw+r'\b',name)
    if not m:return []
    prefix=name[:m.start()].strip()
    return ranges(prefix)
# Explicit numbering in verified list descriptions supersedes a street-name
# heuristic. A point on an odd row cannot be used for the even houses opposite.
NUMBERING={1066858:'odd',1066488:'odd',1358266:'odd',1064955:'odd',1066340:'odd',1263532:'odd',
           1265008:'odd',1385855:'odd',1211247:'odd',1080447:'even',1080387:'even',
           1358211:'consec',1066852:'consec',1066851:'consec',1222102:'consec',
           1219297:'consec',1292018:'consec',1292022:'consec',1080480:'consec',
           1356961:'consec'}
def match(door,groups,square,listing,rule=''):
    if rule in ('odd','even') and (door[0]%2!=int(rule=='odd') or door[2]%2!=int(rule=='odd')):return
    if rule=='consec':square=True
    h,letter,end=door
    found=False;size=0
    for a,b,c in groups:
        if c==a:
            if (h,letter,end)==(a,b,a):return (1,'exact number')
            if h<=a<=end and h!=end:found=True
        elif a<=h<=end<=c:
            if b and letter!=b:continue
            if not square and (c-a)%2==0 and not re.search(r'(?i)consec|inclusive',listing) and (h-a)%2:continue
            if re.search(r'(?i)\bodd',listing)and not h%2:continue
            if re.search(r'(?i)\beven',listing)and h%2:continue
            return (c-a+1,'street range')
        size+=1
    if found and size==end-h+1:return(size,'aggregate numbers')
def run():
    Q=load(T/'subjects.json');F=np.load(T/'frontages.npz')
    rec=load(D/'listings.json');refs={a['attributes']['ListEntry']:a['attributes']for a in rec['features']}
    c=collections.Counter();records=[];checks=[];unresolved=[]
    streets={clean(q['osmTags'].get('addr:street',''))for q in Q}
    streets.discard('')
    pairs=collections.defaultdict(set)
    for s in streets:
        for word in s.split():pairs[word].add(s)
    lookup=collections.defaultdict(list)
    for guid,a in refs.items():
        words=clean(a['Name']).split()
        candidates=set().union(*(pairs[v]for v in set(words)if v in pairs))
        for s in candidates:
            if clean(s)not in ' '.join(words):continue
            groups=onstreet(a['Name'],s)
            if groups:lookup[s].append((guid,groups))
    table=collections.defaultdict(list)
    for j,q in enumerate(Q):
        row=dict(wing=j)
        tags=q['osmTags']
        start,end=q['first'],q['end']
        def distance(g):
            e=refs[g];pt=(e['Easting']-530500,e['Northing']-180000)
            return round(float(np.linalg.norm(np.subtract(q['centre'],pt))),2)
        if not q['closed']or not q['osm']or q['method'] in ('review','unknown')or q['area']<10:
            records.append(row);continue
        found={}
        for g in re.findall(r'\b\d{7}\b',tags.get('ref:GB:nhle','')):
            k=int(g)
            if k in refs and distance(k)<410.:found[k]='linked reference'
        for v in q.get('nhle',[]):
            k=v[0]
            if v[2]>.683 and v[3]>.19 and k in refs and k not in found:found[k]='recorded outline'
        s=clean(tags.get('addr:street',''))
        h=tags.get('addr:housenumber','')
        num=houseno(h)
        if s and num:
            for k,groups in lookup[s]:
                if k in found:continue
                got=match(num,groups,any(t in s for t in ('square','crescent','place','gardens','circus','terrace','strand','court')),refs[k]['Name'],NUMBERING.get(k,''))
                if not got:continue
                size,source=got
                d=distance(k)
                limit=min(343.,36.+9.3*min(37,max([max(1,g[2]-g[0]+1)for g in groups]+[len(groups)])))
                if d>limit:
                    unresolved.append([j,h,s,k,refs[k]['Name'],d,'too far']);continue
                if any(re.search(r'(?i)\b(GATES|BOLLARDS|TELEPHONE|POST BOX|LAMP|MILESTONE|KIOSK|PUMP|RAILINGS TO|RAILINGS IN FRONT|STATUE|FOUNTAIN)\b',refs[k]['Name'][:6])for _ in [0]):continue
                found[k]=source
        if len(found)>1:
            linked={k:s for k,s in found.items()if s=='linked reference'}
            if len(linked)==1:found=linked
            else:
                for k in found:unresolved.append([j,h,s,k,refs[k]['Name'],distance(k),'ambiguous entries'])
                found={}
        if found:
            k,basis=next(iter(found.items()))
            a=refs[k];row.update(id=k,basis=basis,offset=distance(k),grade=a['Grade'])
            checks.append([j,q['osm'],h,tags.get('addr:street',''),q['address'],k,a['Name'],a['Grade'],basis,distance(k),a['hyperlink']])
            c[basis]+=1;table[k].append(j)
        records.append(row)
    save(T/'historic_matches.json',dict(source=rec['source'],date=rec['modified'],attribution=rec['licence'],regions=table,counts=c,entries=records))
    dest=R/'reports'/'evidence';dest.mkdir(exist_ok=True)
    for name,cols,rows in [('Listed_parcels','wing,osm,number,street,address,entry,name,grade,basis,distance_from_map_point_m,url',checks),
            ('Listed_candidates','wing,number,street,entry,name,distance_m,reason',unresolved),
            ('Listed_groups','entry,wings,name,grade,link',[[k,len(v),refs[k]['Name'],refs[k]['Grade'],refs[k]['hyperlink']]for k,v in sorted(table.items(),key=lambda a:-len(a[1]))])]:
        with (dest/(name+'.csv')).open('w',encoding='utf-8-sig',newline='')as fp:
            wr=csv.writer(fp);wr.writerow(cols.split(','));wr.writerows(rows)
    print('Accepted',c,len(checks),'unique',len(table),'deferred',len(unresolved))
if __name__=='__main__':run()
