"""Verify every thumbnail, local index link, compressed inspection mesh and numeric payload."""
import base64,json,re,hashlib,sys,csv,zlib
from pathlib import Path
from PIL import Image
import numpy as np
ROOT=Path(__file__).resolve().parents[1];LIB=ROOT/'library'
book=json.loads((LIB/'index.json').read_text(encoding='utf8'))
models={r['id']:r for r in json.loads((ROOT/'logs/modelviews.json').read_text(encoding='utf8'))}
data=(LIB/'summary.js').read_text(encoding='utf-8-sig')
assert json.loads(data.split('window.THAMES_KIT=')[1].split(';\nwindow.THAMES_COUNTS=')[0])==book
cats=(LIB/'blender_assets.cats.txt').read_text(encoding='utf8')
ids={};rank=[]
for i,r in enumerate(book,1):
 assert r['n']==i and r['catalog']+':Thames/'+r['group']+':' in cats
 with Image.open(LIB/r['path']) as im:
  im.load();assert im.size==(320,320) and im.mode=='RGBA'
  box=im.getbbox()
  assert box is not None,(i,box)
  rank.append((max(box[2]-box[0],box[3]-box[1]),i))
 if r['kind']=='material':continue
 p=(LIB/'meshes'/('%03d.js'%i)).read_text(encoding='utf8')
 m=re.fullmatch(r'window\.THAMES_MESH\((\{.+?\}),"([a-zA-Z0-9+/=]+)"\);\s*',p)
 assert m,i
 a=json.loads(m.group(1));binary=zlib.decompress(base64.b64decode(m.group(2),validate=True))
 n=a['vertices'];t=a['triangles'];size=a['size']
 assert a['id']==i and a['bytes']==len(binary) and models[i]['sha256']==hashlib.sha256(binary).hexdigest()
 assert np.max(np.abs(np.array(a['extent'])-r['extent']))<.0011,(i,a['extent'],r['extent'])
 assert len(binary)==6*n+t*(3*size+11)
 assert np.frombuffer(binary,dtype='<u2' if size==2 else '<u4',count=3*t,offset=6*n).max()<n
 assert len(a['palette'])==len(r['materials']) or not r['materials']
 assert max(binary[-t:])<=7 and max(binary[-2*t:-t])<len(a['palette'])
 ids[i]=(n,t)
assert len(ids)==379 and len(book)==450
report={'entries':len(book),'unique_name':len({r['name'] for r in book}),'materials':len(book)-len(ids),'objects':len(ids),'triangles':sum(q[1] for q in ids.values()),'vertices':sum(q[0] for q in ids.values()),'smallest_px_and_id':sorted(rank)[:8],'categories':len({r['catalog'] for r in book})}
(ROOT/'logs/kitqa.json').write_text(json.dumps(report,indent=1),encoding='utf8')
print(report)
