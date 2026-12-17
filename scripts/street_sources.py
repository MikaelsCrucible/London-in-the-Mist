"""Online reference discovery for the project. Read-only public data.
No Google image tiles or derived measurements. Never require private keys.
Each provider is queried serially, cached and attributed separately.
"""
import sys,os,json,requests,time,hashlib,math,collections,datetime,pathlib,re,html
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=R/'data'/'evidence'
D.mkdir(parents=True,exist_ok=True)
SRC=Path('D:/伦敦复刻')
META=D/'catalogues'
META.mkdir(exist_ok=True)
session=requests.Session()
session.headers.update({'User-Agent':'ThamesSurvey/2.1 (London in the Mist; https://github.com/hyh-1107/London-in-the-Mist) python-requests/'+requests.__version__})
def load(path):
    return json.loads(path.read_text('utf-8-sig'))
def save(path,o):
    p=path.with_suffix('.partial')
    p.write_text(json.dumps(o,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    p.replace(path)
def pull(url,params,target,delay=1.25,timeout=35):
    if target.is_file():return load(target)
    for i in range(4):
        if i:time.sleep(4**i)
        try:
            time.sleep(delay)
            res=session.get(url,params=params,timeout=(7,timeout))
            if res.status_code in(429,503):
                val=res.headers.get('Retry-After') or '14'
                if val.isdigit():time.sleep(int(val))
                continue
            if res.status_code==403:
                print(target.name,'server not available',res.status_code,flush=True);return
            res.raise_for_status()
            j=res.json()
            if isinstance(j,dict)and j.get('error'):
                print(str(j['error'])[:192])
                if 'maxlag'in str(j['error']):continue
                return
            save(target,j)
            return j
        except (requests.RequestException,ValueError)as e:
            print(target.name,i,str(e)[:90],flush=True)
    return
def england():
    # © Historic England 2026. Contains Ordnance Survey data
    # © Crown copyright and database right 2026. OGL v3.
    desc=pull('https://www.arcgis.com/sharing/rest/content/items/767f279327a24845bf47dfe5eae9862b',{'f':'json'},D/'historic-base.json')
    info=desc['url']
    data=[]
    for i in range(10):
        query=dict(geometry='528260,177775,532740,181682',inSR=27700,outSR=27700,geometryType='esriGeometryEnvelope',spatialRel='esriSpatialRelIntersects',f='json',returnGeometry='true',outFields='*',orderByFields='OBJECTID ASC',resultOffset=i*900,resultRecordCount=900)
        js=pull(info+'/3/query',query,META/f'listed{i:02}.json')
        if not js:break
        data.extend(js['features'])
        print('listed buildings and structures',len(data),flush=True)
        if not js.get('exceededTransferLimit'):break
    print('List entry examples',[(o['attributes']['ListEntry'],o['attributes']['Name'][:44])for o in data[:3]])
    if data:save(D/'listings.json',{'source':info,'modified':desc['modified'],'licence':'OGL v3, © Historic England 2026. Contains Ordnance Survey data © Crown copyright and database right 2026.','features':data})
def panoramax():
    url='https://api.panoramax.xyz/api/search'
    queries=[(-.164,51.481,-.082,51.523)]
    coll={}
    def crawl(rect,n=0):
        name='panorama'+str(n)+'_'+'_'.join(map(str,rect))+'.json'
        r=pull(url,dict(bbox=','.join(map(str,rect)),limit=2000),META/name,1.35,80)
        if not r:return
        records=r['features']
        for a in records:
            p=a['properties'];s=a['assets']
            if p.get('geovisio:visibility')!='anyone' or p.get('license')not in ('CC-BY-SA-4.0','CC-BY-4.0','CC0-1.0'):continue
            coll[a['id']]=dict(lon=a['geometry']['coordinates'][0],lat=a['geometry']['coordinates'][1],
                taken=p.get('datetime',''),by=p.get('geovisio:producer'),license=p.get('license'),collection=a.get('collection'),direction=p.get('view:azimuth'),
                metadata='https://api.panoramax.xyz/api/collections/'+a['collection']+'/items/'+a['id'],
                hd=s.get('hd',{}).get('href'),sd=s.get('sd',{}).get('href'),thumb=s.get('thumb',{}).get('href'),
                dims=p.get('pers:interior_orientation',{}).get('sensor_array_dimensions'),model=p.get('pers:interior_orientation',{}).get('camera_model'),accuracy=p.get('quality:horizontal_accuracy'))
        print('Panoramax',n,len(records),len(coll),flush=True)
        if len(records)>=2000 and n<6:
            a,b,c,d=rect;u=round((a+c)/2.,7);v=round((b+d)/2.,7)
            for item in [(a,b,u,v),(u,b,c,v),(a,v,u,d),(u,v,c,d)]:crawl(item,n+1)
    for r in queries:crawl(r)
    print('Dated sources',collections.Counter(q['taken'][:4]for q in coll.values()))
    if coll:save(D/'panoramax.json',coll)
if __name__=='__main__':
    if 'listed' in sys.argv:england()
    if 'panorama' in sys.argv:panoramax()
