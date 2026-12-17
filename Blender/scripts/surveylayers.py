"""Defra survey downloads for cross-checking architectural roof elevations. British National Grid."""
from pathlib import Path
import requests,sys,time,zipfile,json,hashlib,os
os.chdir(Path(__file__).resolve().parents[1])
folder=Path('source/geo')
north='--north' in sys.argv;tile='TQ3080' if north else 'TQ3075'
index=folder/('embankment-tile.json' if north else 'westminster-tile.json')
host='https://environment.data.gov.uk'
if not index.exists():
 geo={'type':'Polygon','coordinates':[[[-.125,51.4992],[-.1245,51.4992],[-.1245,51.4996],[-.125,51.4996],[-.125,51.4992]]]}
 if north:
  geo={'type':'Polygon','coordinates':[[[-.124,51.5053],[-.1235,51.5053],[-.1235,51.5057],[-.124,51.5057],[-.124,51.5053]]]}
 res=requests.post(host+'/tiles/collections/survey/search',headers={'Content-Type':'application/geo+json'},json=geo,timeout=75)
 res.raise_for_status(); rows=res.json()['results']
 index.write_text(json.dumps(rows,ensure_ascii=False,indent=1),encoding='utf8')
rows=json.loads(index.read_text(encoding='utf8'))
for no,row in enumerate(rows):
 name=row['product']['id']
 if any(u in name.lower() for u in ('point','first','cloud','fz','dsm')):
  print(no,name,row['year']['label'],row['resolution']['label'],row['tile']['label'],row['uri'],flush=True)
if '--cloud' in sys.argv:
 for y in ['2020','2018']:
  if not any(r['product']['id']=='national_lidar_programme_point_cloud' and str(r['year']['label'])==y for r in rows):continue
  product=next(r for r in rows if r['product']['id']=='national_lidar_programme_point_cloud' and str(r['year']['label'])==y)
  assert product['uri'].split('/')[-1]==tile
  f=folder/('survey_'+y+'_'+tile+'.zip')
  if not f.exists():
   assert product['uri'].startswith(host+'/tiles/collections/survey/national_lidar_programme_point_cloud/')
   for i in range(3):
    try:
     with requests.get(product['uri'],stream=True,timeout=(30,450)) as r:
      r.raise_for_status();print(y,r.status_code,r.headers.get('Content-Length'),flush=True)
      if f.with_suffix('.partial').is_file() and i==0:print('Restarting download')
      with open(f.with_suffix('.partial'),'wb') as fp:
       for chunk in r.iter_content(256*1024):
        if fp.tell()==0:assert chunk.startswith(b'PK'),chunk[:32]
        fp.write(chunk)
     assert zipfile.is_zipfile(f.with_suffix('.partial'))
     f.with_suffix('.partial').rename(f);break
    except Exception as exc:
     print(exc,flush=True);time.sleep(6)
  if f.is_file():
   with zipfile.ZipFile(f) as z:
    print(y,f.stat().st_size,z.namelist()[:3],flush=True)
    for j,name in enumerate(filter(lambda p:p.lower().endswith('.laz'),z.namelist())):
     dst=folder/(tile+'_'+y+'_'+str(j).zfill(2)+'.laz')
     if not dst.exists():
      with z.open(name) as src,open(dst,'wb') as output:
       while True:
        chunk=src.read(1048576)
        if not chunk:break
        output.write(chunk)
     print(name,dst.stat().st_size,hashlib.file_digest(open(dst,'rb'),'sha256').hexdigest(),flush=True)
