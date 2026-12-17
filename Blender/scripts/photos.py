from fetch import *
from urllib.parse import unquote
groups={'London_Eye':[0,1,2,3,4,6,9],'Westminster_Bridge':[0,9,10,11,14,15],'Palace_of_Westminster':[0,3,4,6,7,8],'County_Hall,_London':[0,2],'Hungerford_Bridge_and_Golden_Jubilee_Bridges':[0,3,5],'Big_Ben':[3],'Westminster_Abbey':[0,12,15]}
files={}
for a,idx in groups.items():
 s=Path('source/'+a+'.html').read_text(encoding='utf8')
 urls=[u.split('?')[0] for u in re.findall('src="((?:https:)?//(?:upload|thumb).wikimedia.org/wikipedia/commons/thumb/[^"]+)"',s) if '.jpg/' in u.lower()]
 for i in idx:files[a[:3]+str(i)+('_B' if a=='Westminster_Bridge' else '')]=urls[i].split('/thumb/')[-1].rsplit('/',1)[0]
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

