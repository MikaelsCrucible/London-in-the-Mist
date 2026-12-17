"""Cache small licensed research copies for visual inspection. They are not
game assets, textures, or deliverable screenshots. Each copy has a sidecar.
"""
import sys,re,time,html,hashlib,json,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reference_index import *
DEST=D/'review'
DEST.mkdir(exist_ok=True)
VALID=re.compile('(?:^CC(?: |-)BY(?:-SA)?(?: |-)[1-4]\\.0$|^CC0|^Public domain|^PD |^PD$)',re.I)
def one(label,source):
    out=DEST/(label+'.jpg')
    if out.exists()and out.with_suffix('.json').is_file():return True
    if not VALID.search(source['license'].strip()):
        print('Check licence',label,source['license']);return False
    url=source['reviewURL']
    if not url or not url.startswith('https://'):return False
    for j in range(3):
        time.sleep(1.36+j*4.)
        try:
            q=session.get(url,timeout=(7,31))
            if q.status_code in (429,503):
                after=q.headers.get('Retry-After','30')
                time.sleep(max(9.,int(after)if after.isdigit()else 30.))
                continue
            if q.status_code in (404,400,403):
                print(label,q.status_code,flush=True);return False
            if q.status_code==200 and q.content[:2]==b'\xff\xd8':
                out.write_bytes(q.content)
                source['sha256']=hashlib.sha256(q.content).hexdigest()
                save(out.with_suffix('.json'),source)
                print(label,source['date'][:10],source['label'][:65],flush=True)
                return True
        except requests.RequestException as e:print(str(e)[:99])
    return False
def common(ids,data):
    todo=[str(i)for i in ids if str(i) not in data]
    if todo:data.update(facts(todo,'selection'))
    for i in ids:
        a=data.get(str(i))
        if not a:continue
        e=a['meta']
        one('C'+str(i),dict(provider='Wikimedia Commons',page=int(i),author=e.get('Artist',e.get('Attribution','')),
            license=e.get('LicenseShortName',''),licenseURL=e.get('LicenseUrl',''),restrictions=e.get('Restrictions',''),
            link=a['link'],date=e.get('DateTimeOriginal','undated'),uploaded=a['uploaded'],label=a['title'],reviewURL=a['thumb']or a['photo']))
def pano(sel):
    data=load(D/'panoramax.json')
    for i in sel:
        keys=[k for k in data if k.startswith(i)]
        if len(keys)!=1:print('ambiguous',i);continue
        key=keys[0];p=data[key]
        one('P'+key[:8],dict(provider='Panoramax',page=key,author=p.get('by')or '',license=p['license'],
            link=p['metadata'],date=p['taken'],label=p['by']or 'Panoramax',lon=p['lon'],lat=p['lat'],direction=p.get('direction'),
            licenseURL='https://creativecommons.org/licenses/by-sa/4.0/' if p['license']=='CC-BY-SA-4.0'else '',
            reviewURL=p.get('sd')or p['thumb']))
if __name__=='__main__':
    if sys.argv[1]=='pano':pano(sys.argv[2:])
    elif sys.argv[1]=='commons':
        refs={}
        for filepath in D.glob('media_*.json'):refs.update(load(filepath))
        common(sys.argv[2:],refs)
