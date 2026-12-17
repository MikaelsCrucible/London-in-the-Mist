from fetch import *
from urllib.parse import quote
files=json.loads(Path('refs/files.json').read_text())
group=['Department.of.health.london.arp.jpg', 'Cenotaph and Richmond House - geograph.org.uk - 5711733.jpg', '1 Parliament Street - 17 May 2026.jpg', '45-47 Parliament Street (geograph 5346021).jpg', '43-44 Parliament Street (geograph 5346045).jpg', '37 Parliament Street (geograph 5346050).jpg', "34–36 Parliament Street and St Stephen's Tavern.jpg", "St Stephen's Tavern, Westminster - 2025-08-26.jpg", '1 Bridge - Parliament Street London (2).jpg', '1 Derby Gate, London-10368709166.jpg', 'View along Derby Gate from Parliament Street - geograph.org.uk - 6105106.jpg', 'Parliament Street, London (August 2023) 01.jpg', 'Parliament Street, London (August 2023) 02.jpg']
def courtreference(data):
 i,name=data
 k='Gate%d'%i;name=name.replace(' ','_')
 md=hashlib.md5(name.encode('utf-8')).hexdigest()
 path=md[:1]+'/'+md[:2]+'/'+quote(name)
 p=Path('refs/'+k+'.jpg')
 try:
  r=get('https://commons.wikimedia.org/wiki/File:'+quote(name),'source/credit_'+k+'.html')
  if not r or len(r)<4000:return
  if not p.is_file():
   from html import unescape
   for url in [unescape(re.search('class="fullImageLink".*?src="(.*?)"',r.decode('utf8'),re.S).group(1))]:
    req=requests.get(url.split("?")[0],timeout=37,headers={'User-Agent':'ThamesStudy/1.0 (local Blender environment reference)'})
    if req.status_code==429:time.sleep(min(90,int(req.headers.get('Retry-After','20'))));return
    if req.content[:2]==b'\xff\xd8':
     p.write_bytes(req.content);break
  if p.is_file():files[k]=path
  print(k, path,p.exists(),flush=True)
  time.sleep(6)
 except Exception as e:print(k,e,flush=True)
with ThreadPoolExecutor(1) as pool:list(pool.map(courtreference,[(k,n) for k,n in enumerate(group) if k in (3,5)]))
Path('refs/files.json').write_text(json.dumps(files,indent=2))

