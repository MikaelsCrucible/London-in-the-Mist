import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Compact plan of existing visible ground, buildings and protected paths. For layout only."""
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from math import pi
STORE=ROOT/'build/green'
@lru_cache(None)
def terrain():
    q=np.load(STORE/'catchment.npz')
    return {k:q[k] for k in ('area','ground','top','height')}
def sample(p,axis='ground'):
    v=np.floor((np.asarray(p)[...,0:2]+640)*4).astype(int)
    return terrain()[axis][v[...,1],v[...,0]]
@lru_cache(None)
def lots():return read(STORE/'registry.json')
@lru_cache(None)
def routes():
    return [np.array(v['waypoints'])[:,[2,1,3]]*.01 for v in read(FROZEN/'Survey/Survey.json')['routes']]
@lru_cache(None)
def centreline():return sh.union_all([sh.LineString(v[:,:2])for v in routes()])
@lru_cache(None)
def woods():
    return np.asarray([np.array(v['t'])[[1,0,2]]*.01 for v in read(STORE/'arbor.json')])
def draw(n,x0,y0,x1,y1,scale=5,step=10):
    from scout import faces,frame
    w=round((x1-x0)*scale);h=round((y1-y0)*scale)
    x=x0+np.arange(w)/scale;y=y1-np.arange(h)/scale
    a=np.array([[int(hex[i:i+2],16)for i in (0,2,4)] for hex in (
        '84868d','373b46','9e8785','d3d8d3','b2b5bd','d5d2c9','938c87','82af6e','b9aa8a','d4af6c',
        'f1ce7f','cccccc','b6b0aa','ffc834','3b7aab','79766c','7d694d','f6f6ee')],'u1')
    ij=np.ix_(np.floor((y+640)*4).astype(int),np.floor((x+640)*4).astype(int))
    v=a[terrain()['ground'][ij]]
    v[~terrain()['area'][ij]]=np.array([23,28,34])
    img=Image.fromarray(v)
    g=ImageDraw.Draw(img,mode='RGBA')
    xy=lambda x,y,*_:(round((x-x0)*scale),round((y1-y)*scale))
    def line(pts,col,w=1):g.line([xy(*p)for p in pts],fill=col,width=w)
    for osm,t,pt in lots()['ways']:
        if len(pt)<2:continue
        if t.get('building')and len(pt)>2:
            g.polygon([xy(*v) for v in pt],fill=(58,54,56,142),outline='#e9cdac')
        if t.get('barrier') in ['fence','wall','railing','hedge','gate','chain','bollard']:line(pt,(92,15,80,185),2)
    for v in routes():line(v,(51,135,246,231),2)
    for p in woods():g.circle(xy(*p),3,'#006834',outline='#d4ffba',width=1)
    for i in range(int(x0)//step*step,int(x1),step):
        line([(i,y0),(i,y1)],(255,255,255,62))
        g.text(xy(i,y1),str(i),'white',stroke_width=1,stroke_fill='#313348')
    for i in range(int(y0)//step*step,int(y1),step):
        line([(x0,i),(x1,i)],(255,255,255,62))
        g.text(xy(x0,i),str(i),'white',stroke_width=1,stroke_fill='#313348')
    for e in read(STORE/'stroll.json'):
        x,y=e['p'][:2];a=radians(e['angle'])
        if x0<x<x1 and y0<y<y1:
            line([(x,y),(x+4*sin(a),y+4*cos(a))],'#e24d16',2)
            g.text(xy(x,y),str(e['idx']),fill='#101321',stroke_width=1,stroke_fill='white',anchor='mm')
    img.save(STORE/(n+'.png'))
if __name__=='__main__':draw(sys.argv[1],*map(int,sys.argv[2:]))
