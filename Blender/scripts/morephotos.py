from fetch import *
from urllib.parse import unquote
groups={'Portcullis_House':[0,1,4],'Westminster_tube_station':[0,4],'Southbank_Centre':[0,4],'Royal_Festival_Hall':[0,3,7],'Whitehall':[0,4],'HM_Treasury':[0],'The_Cenotaph':[0],'South_Bank_Lion':[0,1],'Victoria_Embankment':[0]}
files=json.loads(Path('refs/files.json').read_text())
for a,idx in groups.items():
 s=Path('source/'+a+'.html').read_text(encoding='utf8')
 urls=[u.split('?')[0] for u in re.findall('src="((?:https:)?//(?:upload|thumb).wikimedia.org/wikipedia/commons/thumb/[^"]+)"',s) if '.jpg/' in u.lower()]
 for i in idx:files['X'+a[:6]+str(i)+('_B' if a=='Westminster_Bridge' else '')]=urls[i].split('/thumb/')[-1].rsplit('/',1)[0]
def grab(k):
 path=files[k];fn=path.split('/')[-1];p=Path('refs/'+k+'.jpg')
 if p.exists():return
 for u in ['https://upload.wikimedia.org/wikipedia/commons/thumb/'+path+'/1280px-'+fn,'https://upload.wikimedia.org/wikipedia/commons/'+path]:
  try:
   r=requests.get(u,timeout=45,headers={'User-Agent':'ThamesStudy/1.0 (local Blender study; https://www.blender.org/) python-requests'});print(k,r.status_code,flush=True)
   if r.content[:2]==b'\xff\xd8':p.write_bytes(r.content);break
  except Exception as e:print(e)
 time.sleep(1)
Path('refs/files.json').write_text(json.dumps(files,indent=2))
with ThreadPoolExecutor(2) as pool:list(pool.map(grab,files))


