from fetch import *
from urllib.parse import quote
files=json.loads(Path('refs/files.json').read_text())
group=['Westminster Scholars War Memorial and Broad Sanctuary.jpg', '4 The Sanctuary London.jpeg', "Scholar's Memorial - geograph.org.uk - 913293.jpg", "London - Storey's Gate, view of the Westminster Abbey, through Broad Sanctuary.jpg"]
def courtreference(data):
 i,name=data
 k='Front%d'%i;name=name.replace(' ','_')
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
    if req.status_code==429:print('Please wait',req.headers.get('Retry-After','1h'));return
    if req.content[:2]==b'\xff\xd8':
     p.write_bytes(req.content);break
  if p.is_file():files[k]=path
  print(k, path,p.exists(),flush=True)
  time.sleep(3)
 except Exception as e:print(k,e,flush=True)
with ThreadPoolExecutor(1) as pool:list(pool.map(courtreference,enumerate(group)))
Path('refs/files.json').write_text(json.dumps(files,indent=2))

