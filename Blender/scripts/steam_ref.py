from fetch import *
from urllib.parse import quote
files=json.loads(Path('refs/files.json').read_text())
group=['Tattershall Castle on the Thames.jpg', 'Boats moored along the Thames - geograph.org.uk - 8107760.jpg', 'Thames River London.jpg', 'Floating Restaurant (31432578611).jpg', 'Victoria Embankment and the River Thames - geograph.org.uk - 8195086.jpg', 'The Thames from Victoria Embankment - geograph.org.uk - 5945399.jpg', 'Victoria Embankment from the London Eye - geograph.org.uk - 8205082.jpg', 'View from Hungerford Bridge, from the train 2025-09-06.jpg']
def courtreference(data):
 i,name=data
 k='Steam%d'%i;name=name.replace(' ','_')
 md=hashlib.md5(name.encode('utf-8')).hexdigest()
 path=md[:1]+'/'+md[:2]+'/'+quote(name)
 p=Path('refs/'+k+'.jpg')
 try:
  r=get('https://commons.wikimedia.org/wiki/File:'+quote(name),'source/credit_'+k+'.html')
  if not r or len(r)<4000:return
  if not p.is_file():
   from html import unescape
   for url in [unescape(re.search('class="fullImageLink".*?src="(.*?)"',r.decode('utf8'),re.S).group(1))]:
    req=requests.get(url,timeout=37,headers={'User-Agent':'ThamesStudy/1.0 (local Blender environment reference)'})
    if req.status_code==429:time.sleep(min(90,int(req.headers.get('Retry-After','20'))));return
    if req.content[:2]==b'\xff\xd8':
     p.write_bytes(req.content);break
  if p.is_file():files[k]=path
  print(k, path,p.exists(),flush=True)
  time.sleep(6)
 except Exception as e:print(k,e,flush=True)
with ThreadPoolExecutor(1) as pool:list(pool.map(courtreference,enumerate(group)))
Path('refs/files.json').write_text(json.dumps(files,indent=2))

