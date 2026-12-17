"""Rasterise the user's own metric vector street plan for an offline UE HUD. No web map tiles."""
from pathlib import Path
from PIL import Image,ImageDraw
import json, numpy as np
R=Path(__file__).resolve().parents[1]
B=R/'build'/'city'/'Survey';B.mkdir(exist_ok=True,parents=True)
source=Path('D:/伦敦复刻/docs/atlas/plan.js')
text=source.read_text(encoding='utf-8-sig')
assert text.startswith('window.THAMES=')
d=json.loads(text.split('=',1)[1].strip(' \n;'))
# Stored paths use x=east and y=south. The plan stays in metre coordinates.
K=3.2
w,h=round(1200*K),round(1080*K)
im=Image.new('RGB',(w,h),'#14242e')
pen=ImageDraw.Draw(im)
def point(x,y):return (round((x+700)*K),round((y+446)*K))
def paths(layer,fill=None,outline=None,stroke=1,offset=(0,0)):
    for path in d['paths'][layer].split('M')[1:]:
        p=np.fromstring(path.rstrip('Z').replace(',',' '),sep=' ').reshape((-1,2))
        if p[:,0].min()>520 or p[:,1].min()>655 or p[:,0].max()<-725 or p[:,1].max()<-465:continue
        xy=[point(x+offset[0],y+offset[1])for x,y in p]
        if len(xy)<2:continue
        if fill and len(xy)>2:pen.polygon(xy,fill=fill)
        if path.endswith('Z'):xy.append(xy[0])
        if outline:pen.line(xy,fill=outline,width=round(stroke*K),joint='curve')
paths('plaza','#20343e');paths('parks','#1c3d3d','#34524b',.73)
paths('water','#215064','#183b4a',5.3);paths('water',outline='#60999c',stroke=1.44)
paths('pond','#215064','#39696c',1.34)
paths('bridge','#243844','#5a777e',1.8)
paths('pier','#3f5860','#75928e',1.3)
paths('major',outline='#1c3039',stroke=11.2)
paths('rail',outline='#51656c',stroke=1.29)
paths('major',outline='#6a818b',stroke=5.5)
paths('street',outline='#445d68',stroke=2.84)
paths('walk',outline='#46636b',stroke=1.05)
for x,y in d['trees']:
    a,b=point(x,y);r=K*1.62
    pen.ellipse((a-r,b-r,a+r,b+r),fill='#345d56')
for layer in ('city','deep','key'):
    paths(layer,'#0c1922',offset=(2.8,3.6))
paths('city','#304552','#49616a',.72)
paths('deep','#3f5562','#5c727d',.99)
paths('key','#725c46','#d2a96b',1.47)
paths('wheel',outline='#eacd90',stroke=3)
for y in (-119.4,5.5):
    x=102.31-.102*(y-56.93);a,b=point(x,y);r=K*4.8
    pen.ellipse((a-r,b-r,a+r,b+r),fill='#d2a96b')
im=im.resize((1920,1728),Image.Resampling.LANCZOS)
rgba=np.empty((1728,1920,4),dtype=np.uint8)
rgba[:,:,:3]=np.asarray(im)[:,:,::-1];rgba[:,:,3]=255
rgba.tofile(B/'Plan.bgra')
im.save(R/'analysis'/'atlas.png')
(R/'reports'/'plan.json').write_text(json.dumps(dict(credit=d['credit'],sources='docs/atlas/plan.js',extent_m=[-700,-634,500,446],pixels=[1920,1728],format='BGRA8',axes='east,north'),ensure_ascii=False,indent=1),encoding='utf8')
print('Atlas',im.size,d['credit'])
