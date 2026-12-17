"""Wikimedia Commons catalogue of geolocated references. No coordinates are
identifications. A view is a candidate until subject & address are verified.
"""
import sys,re,html
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from street_sources import *
import numpy as np
import pyproj
pyproj.datadir.append_data_dir(str(SRC/'source/geo'))
LOCAL=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
WSG=pyproj.Transformer.from_crs(27700,4326,always_xy=True)
def loc(e,n):
    return WSG.transform(e+530500,n+180000)
def en(lon,lat):
    e,n=LOCAL.transform(lon,lat);return e-530500,n-180000
def wiki(q,target,delay=1.63):
    args=dict(action='query',format='json',formatversion=2,maxlag=5)
    args.update(q)
    return pull('https://commons.wikimedia.org/w/api.php',args,target,delay)
def enumerate_places():
    catalog=D/'commons';catalog.mkdir(exist_ok=True)
    coords=np.load(R/'build'/'fabric'/'walls.npy')[:,:4].reshape(-1,2)
    # Prioritise central ordinary neighbourhoods, then all populated cells.
    groups=set(map(tuple,(np.floor(coords/300).astype('i'))))
    cells=sorted(groups,key=lambda a: ((a[0]+1)**2+(a[1]+1)**2,a[0],a[1]))
    print('Study squares',len(cells),flush=True)
    bundle={}
    missing=[]
    for i,(a,b)in enumerate(cells):
        x0=a*300;y0=b*300
        x,y=loc(np.array([x0,x0+300]*2),np.array([y0,y0,y0+300,y0+300]))
        box='|'.join('%.6f'%v for v in(y.max(),x.min(),y.min(),x.max()))
        slug='E%+03d_N%+03d'%(a,b)
        js=wiki(dict(list='geosearch',gsnamespace='6',gsbbox=box,gslimit=500),catalog/(slug+'.json'))
        if js:
            items=js.get('query',{}).get('geosearch',[])
            for raw in items:
                if raw['title'].lower().endswith(('.jpg','.jpeg','.png','.tif','.tiff','.webp')):
                    bundle[raw['pageid']]=raw
        else:missing.append(slug)
        if i%10==0:
            print(i,slug,'titles',len(bundle),'missing',len(missing),flush=True)
            save(D/'commons.json',bundle)
        if len(missing)>5:break
    save(D/'commons.json',bundle)
    print('Indexed',len(bundle),'missing',missing,flush=True)
def facts(pages,kind='research'):
    target=D/'descriptions';target.mkdir(exist_ok=True)
    cache=D/('media_'+kind+'.json')
    bank=load(cache)if cache.exists()else {}
    keys=sorted({int(k) for k in pages if str(k)not in bank})
    for j in range(0,len(keys),41):
        query='|'.join(map(str,keys[j:j+41]))
        slug=hashlib.sha256(query.encode('ascii')).hexdigest()[:18]
        js=wiki(dict(pageids=query,prop='imageinfo',iiprop='timestamp|url|size|extmetadata',iiextmetadatalanguage='en',iiextmetadatafilter='DateTimeOriginal|Artist|LicenseShortName|LicenseUrl|ImageDescription|GPSImgDirection|ObjectName|Credit|Attribution|Restrictions|UsageTerms|GPSLatitude|GPSLongitude',iiurlwidth=960),target/(slug+'.json'))
        if not js:continue
        for p in js.get('query',{}).get('pages',[]):
            if not p.get('imageinfo'):continue
            q=p['imageinfo'][0]
            ext={k:html.unescape(re.sub('<[^>]+>',' ',str(v0.get('value','')))).strip() for k,v0 in q.get('extmetadata',{}).items()}
            bank[str(p['pageid'])]=dict(title=p['title'],link=q['descriptionurl'],w=q['width'],h=q['height'],uploaded=q['timestamp'],thumb=q.get('thumburl'),photo=q['url'],meta=ext)
        print(kind,j,len(bank),'of',len(keys),flush=True)
        save(cache,bank)
    return bank
if __name__=='__main__':
    if 'search'in sys.argv:enumerate_places()
    if 'facts'in sys.argv:facts(load(D/sys.argv[-1]),Path(sys.argv[-1]).stem)
