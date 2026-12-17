from pathlib import Path
import sys,html,json,re,csv,hashlib,os
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
def plain(s):
 s=re.sub(r'<(style|script)\b[^>]*>.*?</\1>','',s,flags=re.S)
 return ' '.join(re.sub(r'<[^>]*>',' ',html.unescape(s)).split())
def readpage(k):
 f=Path('source/credit_'+k+'.html')
 if not f.exists():return 'missing',[],[]
 h=html.unescape(f.read_text(encoding='utf8'))
 t=re.search('id="fileinfotpl_aut[^>]+>.*?</td>.*?<td[^>]*>(.*?)</td>',h,re.S)
 author=plain(t[1]) if t else '?'
 lic=[plain(v) for v in re.findall('licensetpl_short[^>]*>(.*?)</(?:span|div|td)>',h,re.S)]
 att=[plain(v) for v in re.findall('licensetpl_attr[^>]*>(.*?)</(?:span|div|td)>',h,re.S)]
 return author,lic,att
files=json.loads(Path('refs/files.json').read_text(encoding='utf-8-sig'))
sights=Path('refs/sightlines.json')
if sights.is_file():files.update(json.loads(sights.read_text(encoding='utf-8-sig')))
additional=Path('refs/court.json')
if additional.is_file():files.update(json.loads(additional.read_text(encoding='utf-8-sig')))
from PIL import Image
E=html.escape
overrides={'Lon1':'Diego Delso','Lon6':"Photo: LA(PHOT) PAUL A'BARROW/MOD · © Crown copyright 2011",'Hun0':'ChrisO','Hun3':'Prioryman','Front1':'Ron Clausen','Pal6':'Julian Herzog','Big3':'Julian Herzog','Wes14_B':'ed g2s','XWestmi4':'Edwin at English Wikipedia','XThe_Ce0':'Andrew Shiva / Wikipedia (Godot13)','Hall5':'Unknown author','Hall8':'UK Government · Foreign & Commonwealth Office · © Crown copyright','Hall1':'Smuconlaw','Pier2':'mattbuck','Pier5':'User: Africaspotter at Wikivoyage shared','Gate0':'Adrian Pingstone (Arpingstone)'}
def license_url(m,page):
 if m=='Public domain':return page+'#Licensing'
 if m=='CC0':return 'https://creativecommons.org/publicdomain/zero/1.0/'
 if m.startswith('CC BY'):
  tokens=m.split()
  return 'https://creativecommons.org/licenses/'+tokens[1].lower()+'/'+tokens[2]+'/'+('pl/' if tokens[-1]=='pl' else '')
 if 'OGL' in m:return 'https://www.nationalarchives.gov.uk/doc/open-government-licence/version/'+('2/' if '2' in m else '1/')
 raise ValueError(m)
def district(k):
 if k.startswith('Sight'):return '主机位补充'
 if k.startswith('Court'):return '白厅阁与俱乐部'
 if k.startswith('Lon'):return '伦敦眼'
 if k.startswith('Wes') and k.endswith('_B') or k.startswith(('Hun','XSouth_')):return '桥梁'
 if k.startswith(('Cou','Shell','Ward','XSouthb','XRoyal_')):return '南岸'
 if k.startswith(('Pal','Big','XPort','XWest','Yard')):return '议会区'
 if k.startswith(('Wes','Front')):return '西敏寺'
 if k.startswith(('Pier','Steam','Garden','XVictor')):return '码头与河岸'
 if k.startswith(('Coach','XNew')):return '城市交通'
 return '白厅街区'
def index():
 rows=[]
 for k,v in files.items():
  f=Path('refs/'+k+'.jpg')
  if not f.exists():continue
  url='https://commons.wikimedia.org/wiki/File:'+v.split('/')[-1]
  st=unquote(v.split('/')[-1]).replace('_',' ')
  author,lic,att=readpage(k)
  author=overrides.get(k,author)
  if author in ('?','missing','Own work',''):raise ValueError(k)
  if k=='Hall8':author+=' · Contains public sector information licensed under the Open Government Licence v2.0.'
  choice=next(s for s in lic if s.startswith(('CC','Public domain','OGL')))
  license=license_url(choice,url)
  with Image.open(f) as im:
   size=im.size
   fmt=im.format
   im.verify()
  rows.append(dict(id=k,group=district(k),title=st,author=author,terms=choice,license=license,source=url,local=f.as_posix(),width=size[0],height=size[1],format=fmt,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
 assert {r['id'] for r in rows}=={f.stem for f in Path('refs').glob('*.jpg')}
 Path('refs/index.json').write_text(json.dumps(rows,indent=1,ensure_ascii=False),encoding='utf8')
 with open('docs/照片署名.csv','w',encoding='utf-8-sig',newline='') as f:
  out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
 head="""<!doctype html><html lang="zh-Hans"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>伦敦沿河 · 参考照片与署名</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:0 5vw 100px;background:#f6f4ef;color:#222f31;font:15px/1.65 "Segoe UI","Microsoft YaHei",sans-serif;max-width:1920px}
header{border-top:5px solid #aa4a36;padding:56px 0 28px}a{color:#286464;text-decoration-color:#8aaba6;text-underline-offset:.18em}a:hover{color:#a3412a}
h1{font:normal clamp(30px,4vw,54px)/1.25 "STZhongsong","Songti SC",serif;letter-spacing:1px;margin:.52em 0 .35em}header p{max-width:62em;color:#526264;font-size:14px}
nav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 24px;padding:13px 0;position:sticky;top:0;z-index:2;background:#f6f4eff5;border-top:1px solid #b5c1bd;border-bottom:1px solid #b5c1bd}
input,select{background:transparent;min-width:126px;padding:9px 13px;font:inherit;border:1px solid #c4cdcb;color:inherit;border-radius:3px}input{flex:1}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(285px,100%),1fr));gap:32px 22px;align-items:start}
figure{padding:0 0 12px;margin:0;overflow:hidden;scroll-margin-top:115px}figure:target{outline:2px solid #ba6b4f;outline-offset:6px}
img{width:100%;aspect-ratio:1.56;object-fit:contain;display:block;background:#e6e4dd}figcaption{font-size:13px;overflow-wrap:anywhere}figcaption div{font:12px/1.5 Consolas,monospace;margin:.85em 0 .45em;color:#69716f}strong{letter-spacing:.5px;color:#ae4e33;font-weight:600}
b{font-weight:600}p{margin:6px 0}.small{font:12px/1.6 Consolas,monospace;color:#69716f;letter-spacing:1px}footer{margin-top:70px;border-top:1px solid #bec6c3;padding-top:20px}
</style><header><a href="../index.html">← 泰晤士河</a><h1>参考照片与署名</h1>
<p>此页列出制作时保存的 Wikimedia Commons 参考图。120 条索引对应 119 张独立照片。District9 与 Garden2 是 Kiruba Arumugam 同一张河景在两个调查区域中的登记。点击照片可查看本地尺寸，点击文件名可查看原始说明和授权。部分文件为 Commons 提供的缩略版本，画面未被裁切或合成到场景中。多重许可的文件在此列出选用的一种。公共领域的链接指向来源说明。</p>
<p><a href="照片署名.csv">作者、图像尺寸及 SHA-256 清单</a>　·　<a href="../refs/index.json">机器可读索引</a>　·　<a href="来源与许可.md">地理数据、模型及纹理</a></p></header>"""
 head=head.replace('120 条索引对应 119 张独立照片',f"{len(rows)} 条索引对应 {len(set(r['sha256'] for r in rows))} 张独立照片")
 opts=''.join(f'<option>{E(g)}</option>' for g in dict.fromkeys(r['group'] for r in rows))
 nav=f'<nav><select aria-label="地区" id="group"><option value="">全部 {len(rows)} 张</option>{opts}</select><input type="search" id="search" placeholder="照片编号、地名、摄影者或许可" aria-label="搜索"><span class="small" id="count" style="align-self:center"></span></nav>'
 content=[]
 for r in rows:
  k,g,st,a,t,license,url,f=(E(str(r[j])) for j in ('id','group','title','author','terms','license','source','local'))
  content.append(f'<figure id="{k}" data-group="{g}"><a href="../{f}"><img loading="lazy" src="../{f}" alt="{st}"></a><figcaption><div><strong>{k}</strong>　{g}　{r["width"]} × {r["height"]}</div><a href="{url}">{st}</a><p><b>{a}</b></p><a href="{license}">{t}</a></figcaption></figure>')
 end="""<footer><a href="#">回到页首</a>　 <a href="../index.html">返回作品集</a></footer>
<script>const $=s=>document.querySelector(s),figures=Array.from(document.querySelectorAll('figure'));function show(){let n=0;for(const f of figures){const visible=(!$('#group').value||f.dataset.group===$('#group').value)&&f.textContent.toLowerCase().includes($('#search').value.trim().toLowerCase());f.hidden=!visible;if(visible)n++}$('#count').textContent=n+' / '+figures.length}$('#search').oninput=show;$('#group').onchange=show;show()</script></html>"""
 Path('docs/参考照片.html').write_text(head+nav+'<main>'+'\n'.join(content)+'</main>'+end,encoding='utf8')
 print('Photographs',len(rows),'hashes',len(set(r['sha256'] for r in rows)))
if __name__=='__main__':index()

