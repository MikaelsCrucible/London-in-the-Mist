from fetch import *
from urllib.parse import unquote
files=json.loads(Path('refs/files.json').read_text())
for k,v in files.items():
 if not Path('refs/'+k+'.jpg').is_file():continue
 url='https://commons.wikimedia.org/wiki/File:'+v.split('/')[-1]
 page=Path('source/credit_'+k+'.html')
 if not page.is_file():
  r=requests.get(url,timeout=50,headers={'User-Agent':'ThamesStudy/1.0 (local Blender project; https://www.blender.org/) python-requests'})
  if r.ok:page.write_bytes(r.content)
  else:print(k,r.status_code);continue
  time.sleep(4)
 import html
 h=html.unescape(page.read_text(encoding='utf8'))
 t=re.search('id="fileinfotpl_aut[^>]+>.*?</td>.*?<td[^>]*>(.*?)</td>',h,re.S)
 print(k,unquote(v.split('/')[-1]),re.sub('<[^<]+?>',' ',t[1]).strip().replace('\n',' ')[:135] if t else 'unknown',list(set(re.findall('creativecommons.org/(?:licenses|publicdomain)/[^"<> ]{2,20}',h)))[:4])
