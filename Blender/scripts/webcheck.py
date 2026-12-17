"""Headless QA of our own local HTML. Optional dev package in build/ui. No network."""
from pathlib import Path
import sys,os,json,re,traceback
root=Path(__file__).resolve().parents[1]
os.chdir(root)
sys.path.insert(0,str(root/'build/ui'))
from playwright.sync_api import sync_playwright
def screen(name):
 page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
 page.screenshot(path="tests/web/"+name+".png",animations='disabled')
def go(path,width=1420,height=866,anchor=''):
 page.set_viewport_size({"width":width,"height":height})
 page.goto((root/path).as_uri()+anchor,wait_until='load',timeout=20000)
 page.wait_for_timeout(175)
 dims=page.evaluate('()=> [document.documentElement.scrollWidth, innerWidth,document.body.scrollHeight, innerHeight]')
 print('OPEN',path,anchor,dims)
 assert dims[0]<=dims[1]+1
def atlas():
 name='docs/漫游地图.html'
 go(name);screen('map')
 assert el('#which option').count()==14 and el('#stops button').count()==16
 n=page.evaluate('window.THAMES.poses.length')
 assert n==len(json.loads((root/'docs/poses.json').read_text(encoding='utf8'))) and n>=331
 for _ in range(2):
  el('#cameras').click()
  el('#search').fill('118')
  assert el('#camlist').input_value()=='118'
  el('#search').fill('钟');assert el('#camlist option').count()>0
  el('#search').fill('____');assert el('#camlist').is_disabled()
  el('#clear').click()
  el('#routes').click();assert el('#stops button').count()==16
 el('#stops button').nth(10).click()
 assert el('#dist').inner_text().startswith('843.6')
 for i in range(1,15):
  el('#which').select_option(str(i))
  assert el('#where').inner_text().strip() and el('#stops button').count()>=3
  el('#stops button').last.click()
 el('#reverse').click();el('#play').click()
 v=int(el('#progress').input_value());page.wait_for_timeout(310)
 el('#play').click();assert int(el('#progress').input_value())<v
 el('#map').focus();page.keyboard.press('+');page.keyboard.press('ArrowUp')
 el('#extent').click()
 go(name,1280,800,'#cam=03');screen('cam')
 assert el('#camlist').input_value()=='03'
 el('#camlinks button').click();assert el('#which').input_value() in ('1','2')
 go(name,391,850,'#route=3&m=298.5');screen('map_port')
 assert el('#where').inner_text()
 go(name,344,760,'#cam=316')
 assert el('#camlist').input_value()=='316'
 print(f'Map · 14 routes, {n} poses, 2 search tests, reverse playback, hash, mobile widths')
def photo():
 f='docs/参考照片.html'
 go(f,1340,815);assert el('figure').count()==len(json.loads(Path('refs/index.json').read_text(encoding='utf-8-sig')))
 screen('sources');el('#search').fill('District9')
 assert el('figure:visible').count()==1
 el('#search').fill('');el('#group').select_option(index=1)
 assert 0<el('figure:visible').count()<119
 go(f,375,825,'#Garden2')
 print('Photography · filtering and source links')
def shelf():
 file='library/index.html'
 go(file);screen('catalog')
 assert el('#grid button').count()==40
 assert page.evaluate('window.THAMES_KIT.length')==450
 val=page.evaluate('window.THAMES_KIT.filter(r=>r.zh===r.source).map(r=>[r.n,r.source])');print('No translation',val[:15]);assert not val
 el('[data-kind=material]').click();assert el('#hits').inner_text()=='71 项'
 el('#more').click();assert el('#grid button').count()==71
 el('[data-group="12"]').click()
 el('#q').fill('石灰岩');assert el('#grid button').count()>=2
 el('#q').fill('再见');assert el('#empty').is_visible()
 el('#restart').click()
 el('#q').fill('巴士');assert el('#grid button').count()>2
 el('#q').fill('235');assert el('#grid button').count()==1
 el('[data-id="235"]').click()
 assert el('#title').inner_text()=='伦敦红色双层巴士'
 el('[data-shade="0"]').click()
 page.wait_for_timeout(720);screen('bus')
 print('Bus canvas',el('#orbit').get_attribute('data-drawn'),el('#loading').inner_text())
 page.wait_for_function('document.querySelector("#orbit").dataset.drawn==="235"',timeout=5800)
 el('#glazing').click()
 screen('open_bus')
 el('#cut').fill('40');screen('cut_bus')
 el('#solid').focus();page.keyboard.press('ArrowUp');page.keyboard.press('+')
 el('#bigger').click();el('#front').click();el('#side').click();el('#fit3').click()
 el('[data-shade="2"]').click()
 screen('wire')
 el('#close').click();el('#restart').click()
 el('#sort').select_option('faces');assert el('#grid button').first.get_attribute('data-id')=='376'
 el('#grid button').first.click();el('[data-shade="1"]').click()
 page.wait_for_function('document.querySelector("#orbit").dataset.drawn==="376"',timeout=8600)
 page.wait_for_timeout(120);screen('palace')
 el('#next').click();page.wait_for_timeout(1600)
 print('After next',el('#title').inner_text(),el('#loading').inner_text(),page.evaluate('ThamesInspect.mode()'),el('#orbit').get_attribute('data-drawn'),el('#grid button').nth(1).get_attribute('data-id'));screen('tree')
 page.wait_for_function('document.querySelector("#orbit").dataset.drawn==="282"',timeout=2800)
 el('#close').click()
 go(file,390,846,'#378')
 el('[data-shade="0"]').click()
 page.wait_for_function('document.querySelector("#orbit").dataset.drawn==="378"',timeout=7300);screen('capsule_mobile')
 el('#close').click();el('#choice').select_option('14')
 assert el('#grid button').count()==27
 el('#grid button').first.click();assert el('#modes').is_hidden()
 el('#close').click()
 go(file,364,750);screen('catalog_small')
 print('Library · 450 records, filtering and embedded WebGL2 model previews, 16/32-bit, original edges')
def compass():
 """Check our own projection math and file URLs on a calibrated Blender scene."""
 import io
 from PIL import Image
 from panodata import calibration,VIEWS
 calibration()
 source=Path('docs/全景漫游.html').read_text(encoding='utf-8-sig')
 path=Path('tests/web/compass.html')
 source=source.replace('src="atlas/','src="../../docs/atlas/').replace('href="atlas/','href="../../docs/atlas/')
 source=source.replace('../panoramas/web/catalog.js','compass_catalog.js')
 script=Path('docs/atlas/sphere.js').read_text(encoding='utf-8-sig').replace('../panoramas/web/','./stub/')
 (path.parent/'sphere_test.js').write_text(script,encoding='utf8')
 source=source.replace('../../docs/atlas/sphere.js','./sphere_test.js')
 path.write_text(source,encoding='utf8')
 (path.parent/'stub').mkdir(exist_ok=True)
 code=(path.parent/'compass.js').read_text(encoding='utf8')
 for k,*_ in VIEWS:(path.parent/'stub'/(k+'.js')).write_text(code+'window.sphereSource("'+k+'",window.sphereTest);',encoding='utf8')
 for fallback in [False,True]:
  if fallback:
   path=Path('tests/web/compass_cpu.html')
   p=source.replace('<head>','<head><script>const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(mode,opts){return mode=="webgl"?null:get.call(this,mode,opts)}</script>')
   path.write_text(p,encoding='utf8')
  go(path,838,643,'#01')
  page.wait_for_function('document.querySelector("#eye").dataset.view==="01"')
  assert el('#eye').get_attribute('data-mode')==('cpu' if fallback else 'webgl')
  page.keyboard.press('h')
  def aim(heading,pitch=0):
   page.evaluate("""p=>{
    const field=document.querySelector('#eye');
    const h=+field.dataset.bearing,v=+field.dataset.pitch;
    for(let [change,pos,neg] of [[p[0]-h,'ArrowRight','ArrowLeft'],[p[1]-v,'ArrowUp','ArrowDown']])
     for(let i=0;i<Math.round(Math.abs(change)/4);i++)window.dispatchEvent(new KeyboardEvent('keydown',{key:change>0?pos:neg}));
   }""",[heading,pitch])
   page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
   im=Image.open(io.BytesIO(page.screenshot())).convert('RGB')
   return im.getpixel((419,321))
  for angle,color in [([0],'ff0000'),([90],'00ff00'),([180],'0000ff'),([270],'ffff00'),([0,89],'ffffff'),([0,-89],'ff00ff')]:
   v=aim(*angle);print('Projection',fallback,angle,v)
   assert all(abs(a-b)<5 for a,b in zip(v,bytes.fromhex(color))),(v,color)
  page.keyboard.press('Escape')
  el('#reset').click();el('#next').click();page.wait_for_function('document.querySelector("#eye").dataset.view==="02"')
  page.keyboard.press('m');assert el('#locator').is_visible()
  page.keyboard.press('r');page.wait_for_timeout(238)
  assert float(el('#eye').get_attribute('data-bearing'))>49.7
  el('#auto').click()
  page.mouse.move(410,331);page.mouse.down();page.mouse.move(225,338,steps=5);page.mouse.up()
  assert float(el('#eye').get_attribute('data-bearing'))>57
  screen('bearing_cpu' if fallback else 'bearing')
  go(path,375,816,'#308')
  page.wait_for_function("document.querySelector('#eye').dataset.view==='308'")
  el('#list').click();assert el('#stops').is_visible()
  el('#stops button').nth(4).click();page.wait_for_function('document.querySelector("#eye").dataset.view==="314"')
  el('#map').click();screen('mobile_view')
 print('WebGL and software projection, six physical directions, location buttons, desktop and touch layout')
def street():
 checkstudy(False)
def realview():
 checkstudy(True)
def checkstudy(real):
 name='docs/实景对照.html' if real else 'docs/街景对照.html'
 go(name,1480,960)
 page.wait_for_function('document.querySelector("#slide").dataset.loaded')
 assert not el('#status').is_visible()
 total=el('#rows button').count();assert total>0
 screen('photos' if real else 'street')
 key=el('#slide').get_attribute('data-loaded')
 if not real:
  assert key=='129'
  el('#range').focus();page.keyboard.press('ArrowRight')
  assert el('#range').input_value()=='461'
  page.keyboard.down('Space');assert el('#slide').get_attribute('data-display')=='old'
  page.keyboard.up('Space');assert el('#slide').get_attribute('data-display')=='wipe'
  el('[data-mode=side]').click()
  assert el('#slide').get_attribute('data-display')=='side'
  screen('side')
 if total>1:
  el('#next').click()
  page.wait_for_function('val=>document.querySelector("#slide").dataset.loaded!==val',arg=key)
  el('#previous').click()
  page.wait_for_function('val=>document.querySelector("#slide").dataset.loaded===val',arg=key)
 el('#expand').click()
 assert page.evaluate('document.body.classList.contains("large")')
 screen('blowup_p' if real else 'blowup_s')
 page.keyboard.press('Escape')
 el('#search').fill('___');assert el('#next').is_disabled()
 el('#search').fill('');assert el('#rows button').count()==total
 if el('#filter option').count()>1:
  el('#filter').select_option(index=1)
  assert el('#rows button').count()>=1
 go(name,375,817,'#'+key)
 page.wait_for_function('val=>document.querySelector("#slide").dataset.loaded===val',arg=key)
 assert el('#jump').input_value()==key
 if not real:el('[data-mode=side]').click()
 screen('photos_phone' if real else 'street_phone')
 go(name,336,726)
 page.wait_for_function('document.querySelector("#slide").dataset.loaded')
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 print('Check comparison',name,'count',total,'success')
def registration():
 name='docs/视线校核.html'
 go(name,1420,922,'#Sight10')
 assert el('#rail button').count()==7 and el('#point').input_value()=='central'
 page.wait_for_function('document.getElementById("original").naturalWidth===960')
 page.wait_for_function('document.getElementById("marks").querySelector("circle")!==null')
 screen('fits')
 final='--final' in sys.argv
 for i in range(7):
  el('#rail button').nth(i).click()
  el('#all').check()
  assert el('#art').bounding_box()['width']>460
  el('#point').select_option(index=2)
  assert el('#data .active').get_attribute('data-k')==el('#point').input_value()
  el('#all').uncheck()
  for b in ['S11','S13']:
   but=el('[data-ed="'+b+'"]')
   if not final and but.is_disabled():continue
   but.click()
   page.wait_for_function("document.getElementById('plate').complete&&document.getElementById('plate').naturalWidth>0")
   assert page.evaluate("document.getElementById('plate').naturalWidth===document.getElementById('original').naturalWidth")
   el('[data-mode=fade]').click();el('#slider').fill("29")
   assert page.evaluate("document.getElementById('original').style.opacity==='0.29'")
   el('[data-mode=slide]').click();el('#slider').fill("50")
  el('#pin').uncheck();el('#pin').check()
 el('#full').click();screen('fits_wide');el('#full').click()
 go(name,390,852,'#Court06');screen('fits_phone')
 go(name,342,805,'#Sight07')
 page.keyboard.press('4');assert el('#label').inner_text()=='向北三十米'
 page.keyboard.press('1');assert el('#point').input_value()=='hub'
 page.keyboard.press('m');assert not el('#pin').is_checked()
 print("Seven calibrated gates and interactive markers")
def echoes():
 name='docs/测绘复核.html'
 go(name,1440,911)
 assert el('#part option').count()==13 and el('#areas tr').count()==13
 screen('echo_01')
 bb=el('#view').bounding_box()
 x=bb['x']+bb['width']/2;y=bb['y']+bb['height']/2
 page.mouse.move(x,y);page.mouse.down();page.mouse.move(x+132,y-82,steps=8);page.mouse.up()
 el('#rays').check()
 el('#far').check();screen('echo_02')
 el('#far').uncheck();el('#rays').uncheck()
 for n in ('A','B','raw'):
  el('[data-pick="'+n+'"]').click()
  assert el('#far').is_disabled()==(n=='raw')
 for n in ('2020','2018','both'):
  el('[data-pick="'+n+'"]').click()
  assert el('[data-pick="'+n+'"]').get_attribute('aria-pressed')=='true'
 for i in range(13):
  el('#part').select_option(index=i)
  assert el('#count').inner_text().endswith('回波')
  assert 'NaN' not in el('#statistics').inner_text()
 el('#part').select_option('court');el('#front').click();screen('echo_03')
 el('[data-pick="B"]').click();el('#top').click();el('#rays').check();screen('echo_04')
 page.keyboard.press('r')
 page.mouse.move(x,y);page.mouse.wheel(0,-150)
 page.wait_for_timeout(200)
 assert '1.3×' in el('#hover').inner_text()
 go(name,390,844,'#central');screen('echo_phone')
 go(name,338,786,'#lanterns');el('#areas button').first.click();assert el('#part').input_value()=='rims'
 print("Checked linked survey choices, orbit, zoom, masks and both layouts")
def rays():
 import numpy as np,csv
 p='docs/漫游地图.html'
 go(p,1440,951,'#route=14&m=843.63&az=35')
 assert el('#rays').is_checked() and el('#raysheet').is_visible()
 assert page.evaluate('window.RAYS.count')==1401 and '346' in el('#cameras').inner_text()
 el('#tracefit').click();screen('rays')
 a=np.load('build/horizon.npz',allow_pickle=False)
 with open('docs/walk/horizon.csv',encoding='utf-8-sig') as f:r=list(csv.DictReader(f))[::3]
 for i in range(1,15):
  el('#which').select_option(str(i));el('#progress').evaluate("el=>{el.value=10000;el.dispatchEvent(new Event('input'))}")
  ix=max(j for j,t in enumerate(r) if int(t['route'])==i)
  for g,angle in enumerate([-4,-1,0]):
   k=(i*13+g*7)%72
   el('#decline').select_option(str(angle))
   el('#bearing').evaluate("(el,a)=>{el.value=a;el.dispatchEvent(new Event('input'))}",5*k)
   page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
   actual=el('#reach').inner_text();expected=a['dist'][ix,g,k];ob=a['names'][a['indices'][ix,g,k],1]
   assert abs(float(actual.split()[0])-expected)<.01,(i,g,actual,expected)
   assert ' '.join(str(ob).split()) in ' '.join(el('#hitname').inner_text().split())
 el('#cameras').click()
 for s in ('中央塔','白厅宫苑'):
  el('#search').fill(s);assert el('#camlist option').count()>=4
 go(p,356,790,'#route=1&m=465.2&az=330&tilt=-1')
 assert el('#decline').input_value()=='-1'
 el('#tracefit').click();screen('rayphone')
 assert page.evaluate('document.documentElement.scrollWidth')<=356
 print('All 14 endpoints × 3 inclinations match Blender, map links, search and phone OK')

def run():
 global browser,page,el
 errors=[];failures=[]
 requested=[t for t in sys.argv[1:] if not t.startswith('--')] or ['atlas','photo']
 with sync_playwright() as p:
  executable=next(Path(k) for k in [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',r'C:\Program Files\Google\Chrome\Application\chrome.exe'] if Path(k).is_file())
  browser=p.chromium.launch(executable_path=str(executable),headless=True,args=['--disable-gpu','--enable-unsafe-swiftshader','--disable-background-networking','--disable-sync','--no-default-browser-check','--disable-component-update'])
  ctx=browser.new_context(locale='zh-CN',accept_downloads=False)
  ctx.route(re.compile('^https?://'),lambda route:route.abort())
  for tag in requested:
   try:
    page=ctx.new_page();page.set_default_timeout(3800);el=page.locator
    page.on('console',lambda m:print('warn',m.text[:240]) if m.type=='warning' else None)
    page.on('pageerror',lambda e:errors.append('PageError '+str(e)))
    page.on('console',lambda m:errors.append(m.type+' '+m.text[:150]) if m.type=='error' else None)
    page.on('requestfailed',lambda r:errors.append('Resource '+r.url[:140]+' '+str(r.failure)) if r.failure!='net::ERR_ABORTED' else None)
    globals()[tag]()
   except Exception:
    traceback.print_exc();failures.append(tag)
   finally:page.close()
  browser.close()
 print('Failures',failures,'errors',errors[:18])
 if failures or errors:raise SystemExit(1)
if __name__=='__main__':run()
