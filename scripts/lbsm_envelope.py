"""Greater London Authority LBSM v2. Read only house construction fields.
Use aggregation by building, never residents, energy, income or tenure.
Do not treat model estimates as measurements. Process the archive in memory.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import io,csv,collections,hashlib
from street_sources import *
from address_book import A,B
import numpy as np, shapely as sh
T=R/'build/tenements'
G=D/'stock';G.mkdir(exist_ok=True)
URL='https://data.london.gov.uk/dataset/london-building-stock-model-2-lbsm-2-2k55d'
SHEET='Contains public sector information licensed under the Open Government Licence v3.0. London Building Stock Model 2, Greater London Authority. Contains Ordnance Survey data © Crown copyright and database rights 2023.'
AREAS=('City_of_London','Westminster','Lambeth','Southwark','Camden','Islington')
def urls():
    file=G/'index.html'
    if not file.exists():
        r=session.get(URL,timeout=(8,54));r.raise_for_status();file.write_text(r.text,encoding='utf-8')
    page=file.read_text(encoding='utf8')
    allurls=set(re.findall(r'https://data.london.gov.uk/download/2k55d/[^"]{28,57}/LBSMv2_[A-Za-z_]+.csv',page.replace(chr(92)+'u002F','/')))
    return {a.split('LBSMv2_')[1].split('.csv')[0]:a for a in allurls}
def download(area,link):
    p=G/(area+'.json')
    if p.is_file():return
    local=G/(area+'.csv')
    if local.is_file():
        payload=local.read_bytes()
    else:
        r=session.get(link,timeout=(15,180));r.raise_for_status()
        payload=r.content
    print('Survey',area,len(payload),'bytes',flush=True)
    tab=csv.DictReader(io.TextIOWrapper(io.BytesIO(payload),encoding='utf-8-sig'))
    cols=('easting','northing','construction_age_band','built_form','roof_type','wall_type','glazing_type','listed_building_grade','building_use')
    assert set(cols)<=set(tab.fieldnames)
    out=collections.Counter()
    for v in tab:
        try:e=float(v['easting'])-530500;n=float(v['northing'])-180000
        except (ValueError,TypeError):continue
        if not -2220<e<2220 or not -2220<n<1669: continue
        a=[round(e,2),round(n,2)]
        for k in cols[2:]:
            z=v[k]
            if v.get(k+'_known','1')!='1' or z in ('NA','Unknown','another dwelling above','other'):z=''
            a.append(z)
        out[tuple(a)]+=1
    save(p,dict(url=link,attribution=SHEET,hash=hashlib.sha256(payload).hexdigest(),columns=[*cols,'count'],rows=[[*k,v]for k,v in out.items()]))
    print(area,len(out),'construction summaries',flush=True)
def census():
    sources=urls()
    for area in AREAS:
        if (G/(area+'.json')).exists():continue
        for attempt in range(3):
            try:
                download(area,sources[area]);break
            except requests.RequestException as e:
                print('read error',e,flush=True)
                time.sleep(6+attempt*3)
        time.sleep(1.42)
def match():
    files=[load(G/(area+'.json'))for area in AREAS if(G/(area+'.json')).exists()]
    Q=load(T/'subjects.json')
    pts=np.load(T/'frontages.npz')['p']
    polys=[sh.Polygon(pts[v['first']:v['end']]).buffer(0)if v['closed'] and v['end']-v['first']>2 and v['area']>6. else sh.Polygon()for v in Q]
    index=sh.STRtree(polys)
    rows=[r for data in files for r in data['rows']]
    keys=files[0]['columns'][2:-1]
    x,y=index.query(sh.points([row[:2]for row in rows]),predicate='covered_by')
    tallies=collections.defaultdict(lambda:collections.defaultdict(collections.Counter))
    for j,g in zip(x,y):
        for key,attr in zip(keys,rows[j][2:-1]):
            if attr:tallies[g][key][attr]+=rows[j][-1]
    out=[];data=collections.Counter()
    for j,v in enumerate(Q):
        row=dict(wing=j)
        if j in tallies:
            for name,counts in tallies[j].items():
                pick,num=counts.most_common(1)[0]
                if num>sum(counts.values())*.51:
                    row[name]=pick;data[name]+=1
                else:row[name+'_disputed']=list(counts.keys())
        out.append(row)
    save(T/'building_era.json',dict(url=URL,sources=[f['url']for f in files],attribution=SHEET,counts=data,entries=out))
    print('Matched LBSM',len(tallies),'sets',dict(data),collections.Counter(a.get('construction_age_band')for a in out))
if __name__=='__main__':
    if '--cached'not in sys.argv:census()
    match()
