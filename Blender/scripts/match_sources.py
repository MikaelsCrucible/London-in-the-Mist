"""Supplemental Commons street-level references for the three camera checks.
Inputs are unaltered photographs from pages that carry suitable photo licences.
"""
import os,sys,time,hashlib,json,requests,re,html,shutil
from pathlib import Path
from urllib.parse import quote,unquote
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
DEST=Path('build/matches');DEST.mkdir(parents=True,exist_ok=True)
TITLES=[
 "View of the London Eye and Houses of Parliament from the Golden Jubilee Bridge - geograph.org.uk - 6105419.jpg",
 "View of the London Eye and Houses of Parliament from the Golden Jubilee Bridge ^2 - geograph.org.uk - 5515111.jpg",
 "View of Westminster Bridge from Golden Jubilee Bridge - geograph.org.uk - 4384634.jpg",
 "County Hall and the London Eye from Westminster Bridge - geograph.org.uk - 2019725.jpg",
 "London Cityscape , London Eye And County Hall Seen From Westminster Bridge - geograph.org.uk - 4193832.jpg",
 "London Eye with rain clouds 2024-09-11.jpg",
 "London Houses of Parliament and Westminster Bridge.jpg",
 "Palace of Westminster - 01.jpg",
 "Palace of Westminster 5883.jpg",
 "Westminster Bridge & Palace of Westminster.jpg"
]
COURT='--court' in sys.argv
CODE='Court' if COURT else 'Sight'
if COURT:TITLES=["Detail of Whitehall Court and National Liberal Club, Victoria Embankment (1) - geograph.org.uk - 4771412.jpg","Detail of Whitehall Court and National Liberal Club, Victoria Embankment (2) - geograph.org.uk - 4771419.jpg","Whitehall Court - 01.jpg","Looking up at One Whitehall Place from Whitehall Gardens - geograph.org.uk - 6105332.jpg","Whitehall Court and National Liberal Club, Victoria Embankment - geograph.org.uk - 4771399.jpg","Whitehall Court Mars 2014 01.jpg","Thames Clipper, Whitehall Court by Victoria Embankment Gardens.jpg","Whitehall Court, Whitehall Court - geograph.org.uk - 4771403.jpg","Whitehall Court Mars 2014.jpg","Sculptural Detail on the Southern Side of Whitehall Court.jpg"]
def plain(s):return ' '.join(re.sub('<[^>]+>',' ',html.unescape(s)).split())
def extract(h,field):
 return [plain(v) for v in re.findall(field+'[^>]*>(.*?)</(?:span|div|td)>',h,re.S)]
def page(i,client):
 name=TITLES[i].replace(' ','_')
 k=(CODE+'%02d')%(i+1);meta=DEST/(k+'.json')
 if meta.exists():return json.loads(meta.read_text(encoding='utf8'))
 url='https://commons.wikimedia.org/wiki/File:'+quote(name,safe='(),:')
 f=DEST/(k+'.html')
 if not f.exists():
  ret=client.get(url,timeout=30);ret.raise_for_status();f.write_bytes(ret.content)
 h=html.unescape(f.read_text(encoding='utf8'))
 t=re.search('id="fileinfotpl_aut[^>]+>.*?</td>.*?<td[^>]*>(.*?)</td>',h,re.S)
 creator=plain(t[1]) if t else ''
 lic=extract(h,'licensetpl_short');attrib=extract(h,'licensetpl_attr')
 assert any(v.startswith(('CC BY','CC0','Public domain')) for v in lic),lic
 content=re.search(r'<div class="fullImageLink"[^>]*>.*?href="(https://upload.wikimedia.org/wikipedia/commons/[^"]+)"',h,re.S)
 if not content:content=re.search(r'href="(https://upload.wikimedia.org/wikipedia/commons/[a-f0-9]/[a-f0-9]{2}/[^"]+\.jpg)"',h,re.I)
 assert content
 remote=content[1].split('?')[0];path=remote.split('/commons/')[-1]
 assert path.split('/')[0]!='thumb' and remote.lower().endswith('.jpg')
 p=DEST/(k+'.jpg')
 if not p.exists():
  preview=re.search('class="fullImageLink".*?src="(.*?)"',h,re.S)[1]
  assert preview.startswith(('https://upload.wikimedia.org/','https://thumb.wikimedia.org/'))
  resp=client.get(preview,timeout=50)
  if resp.status_code==429:
   raise InterruptedError('Server requested slower access. Retry interval '+resp.headers.get('Retry-After','unknown')+' s')
  if resp.ok and resp.content[:2]==b'\xff\xd8':
   p.write_bytes(resp.content)
  if not p.exists():raise ValueError(('No JPEG',resp.status_code))
 im=Image.open(p)
 assert im.format=='JPEG';width,height=im.size
 exif=im.getexif()
 desc=exif.get_ifd(34665);gps=exif.get_ifd(34853)
 if exif.get(274,1)!=1:print('EXIF orientation',exif[274])
 im.load()
 result=dict(key=k,title=TITLES[i],creator=creator,licences=lic,attribute=attrib,credit=url,url=remote,path=path,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),width=width,height=height,mm=str(desc.get(37386)),eq=str(desc.get(41989)),gps=str(gps),date=desc.get(36867))
 meta.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
 return result
def collect():
 client=requests.Session();client.headers['User-Agent']='ThamesStudy/1.0 (local Blender project, published Commons source photography)'
 for i in range(len(TITLES)):
  if (DEST/((CODE+'%02d.json')%(i+1))).exists():continue
  try:
   data=page(i,client);print(data['key'],data['creator'][:76],data['licences'],data['width'],data['mm'],data['eq'],flush=True)
  except InterruptedError as exc:
   print(str(exc),flush=True);break
  except Exception as exc:print('SOURCE',i+1,repr(exc),flush=True);__import__('traceback').print_exc()
  time.sleep(7)
def publish(keys):
 rows={}
 for k in keys:
  row=json.loads((DEST/(k+'.json')).read_text(encoding='utf8'))
  assert row['key']==k
  for f,g in [(DEST/(k+'.jpg'),Path('refs')/(k+'.jpg')),(DEST/(k+'.html'),Path('source')/('credit_'+k+'.html'))]:
   if not g.exists():shutil.copy2(f,g)
   else:assert f.read_bytes()==g.read_bytes()
  rows[k]=row['path']
 Path('refs/court.json' if COURT else 'refs/sightlines.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1),encoding='utf8')
if __name__=='__main__':
 if '--publish' in sys.argv:publish(sys.argv[sys.argv.index('--publish')+1:])
 else:collect()
