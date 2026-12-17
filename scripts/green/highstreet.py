import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Encode the game's vector street catalogue as a dedicated deferred UE BGRA
texture. All paths use the same EPSG:27700 origin and metres as the meshes.
Reads OpenStreetMap vectors and never contacts a map/tiles service.
"""
import json
import numpy as np
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[2]
source=Path('D:/伦敦复刻/docs/atlas/plan.js')
S=5120/1920
WIDTH,HEIGHT=5120,3200
OUT=R/'build/green/HighStreet.bgra'

def generate():
    d=json.loads(source.read_text(encoding='utf-8-sig').split('=',1)[1].strip(' ;\n'))
    layer=Image.new('RGB',(WIDTH,HEIGHT),'#F7F6F5')
    pen=ImageDraw.Draw(layer)
    def xy(x,y):
        return (round((x+1060)*S),round((y+506)*S))
    def path(key,fill=None,line=None,size=1,ofs=(0,0)):
        for v in d['paths'][key].split('M')[1:]:
            a=np.fromstring(v.rstrip('Z').replace(',',' '),sep=' ').reshape(-1,2)
            if len(a)<2:continue
            if a[:,0].min()>886 or a[:,0].max()<-1085 or a[:,1].max()<-531 or a[:,1].min()>719:continue
            pts=[xy(x+ofs[0],y+ofs[1])for x,y in a]
            if fill and len(a)>2:pen.polygon(pts,fill)
            if line:
                if v.endswith('Z'):pts.append(pts[0])
                pen.line(pts,line,width=max(1,round(size*S)),joint='curve')
    path('plaza','#F7F1E6');path('parks','#C2EFD6','#ACDCBC',.46)
    path('water','#92D9EA','#82CEDF',2.85)
    path('pond','#A4DDEC','#8DC3DD',.6)
    path('bridge','#D4DDE2','#CDD6D8',1.72)
    path('pier','#EDEDE7','#AEC1C7',.67)
    path('major',line='#BDC8D1',size=9.8)
    path('street',line='#CFD8E0',size=4.78)
    path('rail',line='#BCC7CF',size=1.21)
    path('major',line='#D6DFE4',size=8.7)
    path('street',line='#D6DFE4',size=3.86)
    path('walk',line='#FFFEFC',size=1.36)
    for x,y in d['trees']:
        a,b=xy(x,y);r=1.21*S
        if -10<a<WIDTH+10 and -10<b<HEIGHT+10:pen.ellipse((a-r,b-r,a+r,b+r),'#B2D7BC')
    for k in ('city','deep','key'):path(k,'#E0E2E5',ofs=(.67,1.02))
    path('city','#E8E9ED','#D4D8D9',.35)
    path('deep','#EEEDF0','#CFD2D3',.42)
    path('key','#FBF6E9','#EDDEBE',.76)
    path('wheel',line='#D2955D',size=1.89)
    from waybill import draw
    draw(pen,xy,S)
    raw=np.empty((HEIGHT,WIDTH,4),dtype=np.uint8)
    raw[:,:,0:3]=np.asarray(layer)[:,:,::-1]
    raw[:,:,3]=255
    raw.tofile(OUT)
    (OUT.with_suffix('.json')).write_text(json.dumps(dict(res=[WIDTH,HEIGHT],metres=[1920,1200],source=str(source),credit=d['credit']),ensure_ascii=False,indent=1),encoding='utf8')
    print(OUT,OUT.stat().st_size)

def install(parts,tmp):
    if any(part.get('premises')for part in parts):
        import shutil
        assert OUT.stat().st_size==WIDTH*HEIGHT*4
        shutil.copyfile(OUT,tmp/'Survey'/OUT.name)
        import wordmark
        if not wordmark.OUT.is_file():wordmark.build()
        shutil.copyfile(wordmark.OUT,tmp/'Survey'/wordmark.OUT.name)
        gallery=OUT.with_name('Gallery.bgra')
        if gallery.is_file():shutil.copyfile(gallery,tmp/'Survey'/gallery.name)
if __name__=='__main__':generate()
