"""Rasterise the vector end credits at 24 fps with a local, isolated HTML renderer.
The only input is the project's map. No network requests or browser profile.
"""
from pathlib import Path
import os,sys,re,hashlib,json,time
root=Path(__file__).resolve().parents[1];os.chdir(root)
sys.path.insert(0,str(root/'build/ui'))
from playwright.sync_api import sync_playwright
def render():
 sample='--sample' in sys.argv
 out=root/'film/titles';out.mkdir(exist_ok=True)
 source=root/'scripts/endcard.html';plan=root/'docs/atlas/plan.js'
 def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
 input_hash=[sha(p) for p in (source,plan)]
 with sync_playwright() as client:
  exe=next(Path(k) for k in [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',r'C:\Program Files\Google\Chrome\Application\chrome.exe'] if Path(k).is_file())
  browser=client.chromium.launch(executable_path=str(exe),headless=True,args=['--disable-gpu','--disable-background-networking','--disable-sync','--no-default-browser-check','--disable-component-update'])
  ctx=browser.new_context(locale='zh-CN',accept_downloads=False,viewport={'width':2304,'height':1296})
  ctx.route(re.compile('^https?://'),lambda route:route.abort())
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(source.as_uri(),wait_until='load')
  page.evaluate('()=>document.fonts.ready')
  assert page.evaluate('()=>!!window.seekFrame && window.THAMES.routes.length==14') and not errors,errors
  files=[];t=time.perf_counter()
  for f in ([143] if sample else range(144)):
   path=(root/'tests/film/endcard.png') if sample else (out/('credits_%04d.png'%(f+1)))
   page.evaluate('n=>window.seekFrame(n)',f)
   page.screenshot(path=path,animations='disabled',omit_background=False)
   assert not errors,errors
   files.append([f+1,sha(path)])
   if f%24==23:print('TITLE',f+1,round(time.perf_counter()-t,1),path,flush=True)
  browser.close()
  if not sample:
   assert len(set(code for f,code in files))>=90
   (root/'logs/titles.json').write_text(json.dumps(dict(sources=input_hash,fps=24,credit='© OpenStreetMap contributors / ODbL 1.0 · © Environment Agency 2022 / OGL v3.0',frames=files),indent=1,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':render()
