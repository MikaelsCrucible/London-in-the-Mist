import requests,os,re,hashlib,time,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def get(url,file,md5=None):
 p=Path(file)
 if p.exists() and (not md5 or hashlib.md5(p.read_bytes()).hexdigest()==md5):return p.read_bytes()
 print(file,flush=True)
 for i in range(4):
  try:
   r=requests.get(url,timeout=100,headers={'User-Agent':'ThamesEnvironment/1.0 (local 3D environment art project)'})
   r.raise_for_status()
   if md5:assert hashlib.md5(r.content).hexdigest()==md5
   p.write_bytes(r.content)
   return r.content
  except Exception as ex:print(ex,flush=True);time.sleep(2**i)
 return b'{}'
def poly(asset):
 data=json.loads(get('https://api.polyhaven.com/files/'+asset,'source/'+asset+'.json'))
 for key,res,types in [('hdri','4k',['hdr','exr']),('Diffuse','2k',['jpg','png']),('Rough','2k',['jpg','png']),('Displacement','2k',['jpg','png']),('nor_gl','2k',['jpg','png'])]:
  for tp in types:
   v=data.get(key,{}).get(res,{}).get(tp)
   if v:
    get(v['url'],'assets/'+asset+'_'+key+'.'+tp,v.get('md5'));break
def lidar(t):
 ds='9ba4d5ac-d596-445a-9056-dae3ddec0178' if t=='dsm' else '13787b9a-26a4-4775-8523-806d13af58fc'
 url='https://environment.data.gov.uk/spatialdata/lidar-composite-digital-'+('surface-model-last-return-dsm' if t=='dsm' else 'terrain-model-dtm')+'-1m/wcs?service=WCS&version=2.0.1&'
 xml=get(url+'request=GetCapabilities','source/geo/'+t+'.xml')
 id=re.findall('<wcs:CoverageId>([^<]*Elevation[^<]*)</wcs:CoverageId>',xml.decode())[0]
 print(id)
 for x in [529000,530500]:
  u=url+'request=GetCoverage&coverageId='+id+f'&format=image/tiff&subset=E({x},{x+1500})&subset=N(178500,181500)'
  content=get(u,'source/geo/'+t+str(x)+'.tif');print(content[:250])
def wiki(article):
 h=get('https://en.wikipedia.org/wiki/'+article,'source/'+article+'.html').decode('utf-8')
 urls=re.findall('src="((?:https:)?//(?:upload|thumb).wikimedia.org/wikipedia/commons/thumb/[^"]+)"',h)
 print(article,[u.split('/')[-2] for u in urls if '.jpg/' in u.lower()][:18])
if __name__=='__main__':
 import sys
 with ThreadPoolExecutor(4) as p:
  list(p.map(globals()[sys.argv[1]],sys.argv[2:]))

