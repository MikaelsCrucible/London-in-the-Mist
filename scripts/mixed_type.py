"""Small extruded metal, painted and carved letters for measured premises.
Case and diacritics are retained. The local workshop builds only the selected
business names, never a runtime font. All dimensions are real metres.
"""
from pathlib import Path
import sys,functools,unicodedata,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lettering import prism_xz
from joinery import Module,pk,D,np
import shapely as sh
FACES=['georgiab.ttf','arialbd.ttf','BASKVILL.TTF','bahnschrift.ttf','OLDENGL.TTF','BOD_R.TTF','timesi.ttf','ITCEDSCR.TTF','simhei.ttf','malgunbd.ttf']
LUT=pk.read(D/'type_layout.json')
def convert(s):
    return s.replace('’',"'").replace('‘',"'").replace('–','-').replace('—','-').replace('№','Nº')
@functools.lru_cache(4096)
def metal(c,face,quality=0):
    v=str(ord(c));bank=LUT[FACES[face]]
    data=bank.get(v)
    if not data:
        for k in (8,9,1,0):
            data=LUT[FACES[k]].get(v)
            if data:break
    if not data:return None
    spacing=data['advance'];outline=sh.Polygon()
    for item in data['outlines']:
        if len(item)<3:continue
        p=sh.Polygon(item)
        if not p.is_valid:p=p.buffer(0.)
        if p.area>.01:outline=outline.symmetric_difference(p)
    m=Module()
    for g in sh.get_parts(outline.simplify((1.95 if not quality else .574),preserve_topology=True)):
        if g.area>2.:prism_xz(m,g,0.,1.,'Black')
    if not m.f:return np.empty((0,3)),np.empty((0,3),'i'),float(spacing)
    return np.concatenate(m.p),np.concatenate(m.f),float(spacing)
@functools.lru_cache(9000)
def layout(label,face,space=64,quality=0):
    rows=[];pos=0.;idx=0
    for c in convert(label):
        record=metal(c,face,quality)
        if record is None:return None
        p,f,advance=record
        if len(f):
            rows.append((p+[pos,0,0],f+idx))
            idx+=len(p)
        pos+=advance+space
    if not rows:return None
    p=np.concatenate([r[0]for r in rows]);f=np.concatenate([r[1]for r in rows])
    size=np.maximum(.01,np.ptp(p,axis=0));p-=(p.min(0)+p.max(0))*.5
    return p,f,size
def cast(m,label,x,y,z,width,height,mat='Old gilt',face=2,space=62,d=.016,quality=1):
    if not label:return 0.,0.
    v=layout(label,face,space,quality)
    if v is None:return 0.,0.
    p,f,size=v
    dx=min(width/size[0],height/size[2]*1.154)
    dz=min(height/size[2],dx*1.386)
    m.poly(p*[dx,d,dz]+[x,y+d*.5,z],f,mat)
    return size[0]*dx,size[2]*dz
if __name__=='__main__':
    all_labels=[a['sign']for a in pk.read('data/addresses/units.json')['entries']if a['sign']]
    print('Names',len(all_labels))
    missing=[];amount=0
    for j,k in enumerate(all_labels):
        q=layout(k,j%4)
        if q is None:missing.append(k)
        else:amount+=len(q[1])
    print('Available',len(all_labels)-len(missing),'missing',missing[:8],'triangles',amount)

@functools.lru_cache(512)
def set_page(label,face,space):
    item=layout(label,face,space,0)
    if item is None:return
    pt,fc,size=item
    i=fc[np.max(pt[fc,1],axis=1)<0]
    index,unpack=np.unique(i,return_inverse=True)
    return pt[index]*[1.,0.,1.],unpack.reshape(-1,3).astype('i'),size
def print_line(m,label,x,y,z,w,h,mat='Vellum',face=2,space=48):
    if not label:return
    ink=set_page(label,face,space)
    if ink is None:raise ValueError(('Missing text',label,face))
    p,f,size=ink
    dx=min(w/size[0],h/size[2]*1.076)
    dz=min(h/size[2],dx*1.282)
    m.poly(p*[dx,0.,dz]+[x,y,z],f,mat)
