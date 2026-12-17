from fetch import *
from urllib.parse import quote
files=json.loads(Path('refs/files.json').read_text())
group=['Banqueting House Whitehall.jpg', 'Banqueting House, Whitehall, London, UK - 20130629.jpg', 'Scotland Office, Dover House, Whitehall 01.jpg', 'Gwydyr House, Whitehall (geograph 5590927).jpg', 'Cabinet Office, 70 Whitehall, London.jpg', 'RUSI Building.jpg', 'Treasury Building, Great George Street, Whitehall - geograph.org.uk - 263214.jpg', 'Treasury.london.arp.jpg', 'Foreign & Commonwealth Office main building.jpg', 'Foreign Office and Cenotaph, Whitehall.jpg', 'Old War Office, Whitehall, London 01.jpg', 'Horse Guards, from Whitehall.jpg', 'Horse Guards, Whitehall, London 1.jpg']
def courtreference(data):
 i,name=data
 k='Hall%d'%i;name=name.replace(' ','_')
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

