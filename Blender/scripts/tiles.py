from pathlib import Path
import requests,zipfile,time
for kind in ['last_return_dsm','dtm']:
 for tile in ['TQ3075','TQ3080','TQ2575','TQ2580']:
  url=f'https://environment.data.gov.uk/tiles/collections/survey/lidar_composite_{kind}/2022/1/{tile}'
  path=Path('source/geo/'+kind[-3:]+tile+'.zip')
  if not path.exists():
   r=requests.get(url,timeout=240)
   print(url,r.status_code,len(r.content),r.content[:16],flush=True)
   if not r.content.startswith(b'PK'):print(r.content[:200]);break
   path.write_bytes(r.content)
   time.sleep(3)
  with zipfile.ZipFile(path) as z:
   print(z.namelist()[:4])
   for f in z.namelist():
    if f.lower().endswith('.tif'):path.with_suffix('.tif').write_bytes(z.read(f))
