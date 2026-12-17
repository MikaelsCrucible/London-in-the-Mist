"""Raised architectural lettering via the local system text compositor.
Convert just the requested phrases to watertight geometry, including counters.
"""
import sys,json,functools,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from joinery import R,D,Module,pk,np
import shapely as sh
import shapely.affinity
import mapbox_earcut as cut
LUT=json.loads((D/'glyphs.json').read_text('utf8'))
FACES=['Georgia Bold','Arial Bold','Georgia','Bahnschrift']

def prism_xz(m,poly,y,d,mat):
    parts=[poly.exterior]+list(poly.interiors)
    loops=[];edges=[]
    for j,part in enumerate(parts):
        loop=np.asarray(part.coords,dtype='d')[:-1]
        if bool(sh.is_ccw(part))!=(j==0):loop=loop[::-1]
        off=sum(map(len,loops));loops.append(loop)
        edges.extend((i+off,off+(i+1)%len(loop)) for i in range(len(loop)))
    xz=np.concatenate(loops);n=len(xz)
    ends=np.cumsum(list(map(len,loops))).astype('u4')
    tri=cut.triangulate_float64(xz,ends).astype('i').reshape((-1,3))
    face=xz[tri]
    e1=face[:,1]-face[:,0];e2=face[:,2]-face[:,0]
    orient=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]
    tri[orient<0]=tri[orient<0,::-1]
    tri=tri[np.abs(orient)>1.e-10]
    p=np.column_stack((xz[:,0],np.full(n,y),xz[:,1]))
    ids=np.array(edges,'i')
    sides=np.vstack((np.column_stack((ids[:,0],ids[:,0]+n,ids[:,1]+n)),np.column_stack((ids[:,0],ids[:,1]+n,ids[:,1]))))
    t=np.concatenate((tri,tri[:,::-1]+n,sides))
    m.poly(np.concatenate((p,p+[0,d,0])),t,mat)

@functools.lru_cache
def shape(letter,face):
    record=LUT[FACES[face]][letter]
    poly=sh.Polygon()
    for g in record['outlines']:
        p=sh.Polygon(g)
        if not p.is_valid:p=p.buffer(0)
        poly=poly.symmetric_difference(p)
    return [p for p in sh.get_parts(poly.simplify(.643,preserve_topology=True)) if p.area>1.9],record['advance']
def sign(m,line,x,y,z,width,height,mat='Old gilt',face=0,space=65,depth=.014):
    pieces=[];u=0.
    for ch in line.upper():
        contours,adv=shape(ch,face)
        pieces.extend(sh.affinity.translate(p,xoff=u)for p in contours)
        u+=adv+space
    if not pieces:return 0.,0.
    mnx,mny,mxx,mxy=sh.total_bounds(pieces)
    cx=(mxx+mnx)*.5;cz=(mxy+mny)*.5
    dy=min(height/(mxy-mny),width/(mxx-mnx)*1.43)
    dx=min(width/(mxx-mnx),dy*1.175)
    for p in pieces:
        poly=sh.affinity.affine_transform(p,[dx,0.,0.,dy,x-cx*dx,z-cz*dy])
        prism_xz(m,poly,y,depth,mat)
    return dx*(mxx-mnx),dy*(mxy-mny)

if __name__=='__main__':
    for face in range(4):
        m=Module()
        for i,phrase in enumerate(['THE BELL & SPARROW','BAKERY','QXZJCKUDVM','0123456789','POST OFFICE','GALLERY','WM. ST. PAUL']):
            sign(m,phrase,0.,-.003,i*.4,3.628,.273,face=face)
        b=m.block()
        print(FACES[face],len(b['f']),np.ptp(b['p'],axis=0))
