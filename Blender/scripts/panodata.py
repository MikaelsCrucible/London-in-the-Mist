"""Validate the spherical negative and its Blender JPEG, then pack scripts for offline WebGL.
Portable viewers use a local data URI to avoid file:// origin restrictions. No site or CDN.
"""
from pathlib import Path
import os,json,base64,hashlib,sys,io,math
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
VIEWS=[
 ('01','金禧步行桥','Golden Jubilee','17A.2 · 向上游','14'),
 ('02','西敏桥','Westminster Bridge','下游人行道','14'),
 ('03','女王步道','The Queen’s Walk','南岸回望','14'),
 ('313','郡政厅河岸','County Hall','商铺门前','01'),
 ('314','音乐厅露台','Festival Hall','滨河咖啡座','02'),
 ('315','堤岸花园','Embankment','路树与石墙','03'),
 ('316','议会街','Parliament Street','电话亭与车站','04'),
 ('308','红狮酒馆','The Red Lion','德比巷转角','11')]
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def uri(data,mime):return 'data:image/'+mime+';base64,'+base64.b64encode(data).decode('ascii')
def sha(buf):return hashlib.sha256(buf).hexdigest()
def atomic(path,s):
 path.parent.mkdir(parents=True,exist_ok=True)
 p=path.with_suffix('.part');p.write_text(s,encoding='utf8');os.replace(p,path)
def calibration():
 data=Path('tests/compass.png').read_bytes()
 with Image.open(io.BytesIO(data)) as src:
  image=src.convert('RGB')
  w,h=src.size
  loc=[(.5,.5),(.75,.5),(.0,.5),(.25,.5),(.5,.01),(.5,.99)]
  colors=['ff0000','00ff00','0000ff','ffff00','ffffff','ff00ff']
  for i,(x,y) in enumerate(loc):
   v=image.getpixel((int(w*x),int(h*y)))
   assert all(abs(a-b)<2 for a,b in zip(v,bytes.fromhex(colors[i]))),v
 atomic(Path('tests/web/compass.js'),'window.sphereTest='+json.dumps(uri(data,'png'))+';\n')
 print('Grid directions: +Y red, +X green, -Y blue, -X yellow, +Z white, -Z magenta')
def main():
 test='--compass' in sys.argv
 base=Path('panoramas');web=base/'web'
 poses={r['camera']:r for r in read('docs/poses.json')}
 if test:calibration()
 records='logs/pano.jsonl'
 saved={r['camera']:r for r in map(json.loads,Path(records).read_text(encoding='utf8').splitlines())} if Path(records).is_file() else {}
 qa=[];catalog=[]
 for key,title,en,note,line in VIEWS:
  row=dict(key=key,title=title,en=en,note=note,route=line)
  if not test:
   if key not in saved:continue
   m=saved[key];jpg=(base/m['jpeg']).read_bytes();png=(base/m['png']).read_bytes()
   assert sha(jpg)==m['jpg_sha256'] and sha(png)==m['sha256']
   assert math.dist(m['xyz'],[poses[key][k] for k in ('x','y','aod')])<.002
   assert m['width']==4096 and m['height']==2048 and png[24]==16
   assert m['sky']==1 and m['projection']=='EQUIRECTANGULAR'
   with Image.open(io.BytesIO(png)) as im:
    assert im.mode=='RGB' and im.size==(m['width'],m['height'])
    src=np.array(im,dtype=np.float32)
   with Image.open(io.BytesIO(jpg)) as im:
    assert im.size==(m['width'],m['height'])
    show=np.array(im,dtype=np.float32)
   assert np.isfinite(src).all()
   # Differences are measured at the left/right wrap and at ordinary adjacent columns.
   diff=np.mean(np.abs(src[:,1:]-src[:,:-1]),axis=(0,2));edge=np.mean(np.abs(src[:,0]-src[:,-1]))
   metrics=dict(camera=key,resolution=list(src.shape[1::-1]),jpeg_mean_abs=round(float(np.mean(np.abs(show-src))),4),
      mean=round(float(src.mean()),3),deviation=round(float(src.std()),3),seam_abs=round(float(edge),3),
      ordinary_median=round(float(np.median(diff)),3),ordinary_99=round(float(np.percentile(diff,99)),3),
      seam_percentile=round(float(np.mean(diff<=edge))*100.,2),bottom=round(float(src[-60:].mean()),4))
   assert metrics['jpeg_mean_abs']<5.0 and metrics['deviation']>7,metrics
   qa.append(metrics)
   print('VIEW',metrics)
   atomic(web/(key+'.js'),'window.sphereSource("'+key+'","'+uri(jpg,'jpeg')+'");\n')
   row.update(frame=m['frame'],png=m['png'],jpg=m['jpeg'])
   del src,show,png,jpg,diff
  catalog.append(row)
 target=Path('tests/web/compass_catalog.js') if test else web/'catalog.js'
 atomic(target,'window.sphereBook='+json.dumps(catalog,ensure_ascii=False,separators=(',',':'))+';\n')
 if not test:
  atomic(Path('logs/pano_qa.json'),json.dumps(qa,indent=1,ensure_ascii=False))
  if '--final' in sys.argv:assert len(qa)==len(VIEWS)
 print('PUBLISHED',len(catalog),target)
if __name__=='__main__':main()
