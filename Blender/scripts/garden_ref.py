from fetch import *
from urllib.parse import quote
files=json.loads(Path('refs/files.json').read_text())
group=['Victoria Embankment Gardens (Whitehall Gardens) - geograph.org.uk - 456270.jpg', 'View of a colourful flowerbed in Whitehall Gardens ^2 - geograph.org.uk - 7831132.jpg', 'Thames Clipper, Whitehall Court by Victoria Embankment Gardens.jpg', 'RAF Memorial, Victoria Embankment - geograph.org.uk - 1576210.jpg', 'Royal Air Force Memorial - Embankment, London (51735485236).jpg', 'London - Vauxhall Skyline - geograph.org.uk - 7764051.jpg', 'River Thames with the Vauxhall and Nine Elms skyline, London (Tripyana).jpg', "View from Vauxhall Bridge - Victoria Tower, Millbank Tower, London Eye, Lambeth Bridge, St Thomas' Hospital, Lambeth Palace.jpg"]
def courtreference(data):
 i,name=data
 k='Garden%d'%i;name=name.replace(' ','_')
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

