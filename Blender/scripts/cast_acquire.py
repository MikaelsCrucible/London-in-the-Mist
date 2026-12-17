from pathlib import Path
import struct,json,hashlib,requests,concurrent.futures,re
root=Path(__file__).resolve().parents[1]
src=root/'assets'/'cast';src.mkdir(exist_ok=True)
actors='man-in-winter-coat woman-in-winter-coat tourist-with-camera walking-pedestrian-man walking-pedestrian-woman man-in-raincoat woman-in-raincoat young-man-in-leather-jacket woman-with-shopping-bags realistic-young-man-in-hoodie realistic-young-woman-in-hoodie woman-in-hijab person-in-wheelchair japanese-woman-in-casual-clothes korean-man-in-casual-clothes hiker-with-backpack'.split()
def fetch(k):
 url='https://mint.gg/free-3d-models/'
 f=src/(k+'.glb')
 h=src/(k+'.html')
 if not h.is_file():
  r=requests.get(url+k,timeout=35);r.raise_for_status();h.write_bytes(r.content)
 page=h.read_text('utf8')
 if 'CC0' not in page or not k in page: raise Exception('License check: '+k)
 if not f.is_file():
  r=requests.get(url+'download/'+k,timeout=40)
  if r.content[:4]!=b'glTF':raise Exception((r.status_code,k))
  f.write_bytes(r.content)
 b=f.read_bytes()
 gl=json.loads(b[20:20+struct.unpack('<I',b[12:16])[0]])
 print(k,len(b),len(gl['meshes']),len(gl.get('skins',[])),len(gl.get('images',[])),flush=True)
 return dict(name=k,url=url+k,license='CC0 1.0',creator='Mint',hash=hashlib.sha256(b).hexdigest())
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(4) as p:
  (src/'cast.json').write_text(json.dumps(list(p.map(fetch,actors)),indent=1),'utf8')

