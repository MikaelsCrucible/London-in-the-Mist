from fetch import *
from urllib.parse import quote
files=json.loads(Path('refs/files.json').read_text())
group=['Red Lion, Whitehall, London-geograph-4321508.jpg', 'The Red Lion Parliament St.jpg', 'Parliament St (east side).jpg', 'London - Parliament Street.jpg', 'Entrance to Richmond House, 79 Whitehall, London - geograph.org.uk - 306901.jpg', 'The Old War Office Building, Whitehall.jpg', 'Ministry of Defence from Horse Guards Avenue (off Whitehall).jpg', 'London - Whitehall - View East into Horse Guards Avenue.jpg', 'Whitehall Court and National Liberal Club, Victoria Embankment - geograph.org.uk - 4771399.jpg', 'Thames Clipper, Whitehall Court by Victoria Embankment Gardens.jpg', 'Whitehall Court - 01.jpg', 'Norman Shaw Buildings (New Scotland Yard) 2012 02.jpg', 'Norman Shaw Buildings (New Scotland Yard) 2012 08.jpg', 'Norman Shaw Buildings (New Scotland Yard) 2012 10.jpg', 'Norman Shaw building South - geograph.org.uk - 5320183.jpg']
def courtreference(data):
 i,name=data
 k='District%d'%i;name=name.replace(' ','_')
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

