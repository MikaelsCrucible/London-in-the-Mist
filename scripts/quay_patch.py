"""Isolate exactly the two pier subassemblies that collide with surveyed shops.
The triangular selection below is made before cutting World Partition tiles.
The same mask is applied to the physical copies, so the old ferry shelter cannot
obstruct a tread or collide with the public entry to the new cafe.
"""
from pathlib import Path
import numpy as np
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
ROOT=Path(__file__).resolve().parents[1]
# x is the unit along the recorded street wall, y points into the building
AXES={
    'Lambeth':([20.364,-990.601],[[.13188854,-.99126455],[.99126455,.13188854]]),
    'Savoy':([192.319,646.187],[[-.83458611,.55087751],[-.55087751,-.83458611]])}
WINGS={13382:(83830,83836,256618955),13640:(85231,85237,256618956),13646:(85268,85272,1256346289)}
def new(key):
    return key not in ('parkland','avenue','chinatown','mayfair','boroughs','boroughsA','boroughsB','streets','riverbank','city','pilot','basin')
def capture():
    from address_book import SRC,load
    data=load(SRC/'source/geo/local.json')
    parts={}
    for key,tags,coords,*_ in data['way']:
        if key in (256618957,256594820,186177889,1256346289,256618956,256618955,129861228,1051014706):
            origin,frame=AXES['Savoy' if key in (186177889,1256346289) else 'Lambeth']
            pts=(np.array(coords)-origin)@np.array(frame)
            if key==256594820:pts=pts[11:18]
            parts[str(key)]=pts.round(4).tolist()
    assert len(parts)==8
    (ROOT/'build/fabric/docks.json').write_text(json.dumps(parts),encoding='utf8')
def ignored(wall_np):
    masks={}
    for l,r,g in WINGS.values():
        for i in range(l,r):
            masks.setdefault(int(wall_np[i,6]),set()).add(int(wall_np[i,8]))
    return masks
def remove(i,p,f):
    assert i in (4,8)
    # Independent islands in source construction. Test extents and count,
    # and keep an explicit margin from the adjoining steamboat landing.
    pt=p[f,:2].mean(1)
    def subset(site,centre,r,limits,count):
        a,axes=AXES[site]
        q=(pt-a)@axes
        sel=np.hypot(q[:,0]-centre[0],q[:,1]-centre[1])<r
        assert sel.sum()==count,(site,i,sel.sum())
        data=(p[f[sel],:2]-a)@axes
        bounds=(*data.min((0,1)),*data.max((0,1)))
        assert np.allclose(bounds,limits,atol=.024),(site,bounds)
        return sel
    if i==8:
        return subset('Lambeth',(4.,3.),56,(-14.465,-1.814,15.701,36.679),4128)|subset('Savoy',(56.,10.),72.,(-.357,-.338,49.857,7.474),1964)
    return subset('Savoy',(56.,10.),112.,(-.962,-3.952,147.957,42.22),14728)
def activate(w,x,pk):
    for g,(l,r,way)in WINGS.items():
        assert w.Q[g]['osm']==way and set(x.wing[l:r])=={g}
        w.direct.update(range(l,r))
        x.active[l:r]=False
    for j in (4,8):
        b=pk.prep(pk.objs[j],True)
        gone=remove(j,b['p'],b['f'])
        w.cut.vacant[j]=gone
        w.stats['replacedLandingFaces']+=int(gone.sum())
    import city_grade,hosted
    for j,rows in ignored(x.w).items():
        b=pk.prep(pk.objs[j],True)
        _,groups,_,_=city_grade.roof_groups(b)
        drop=hosted.omit(groups,b['f'],rows)
        assert 0<drop.sum()<=len(b['f'])
        w.cut.vacant[j]=w.cut.vacant.get(j,False)|drop
        w.stats['replacedPrismFaces']+=int(drop.sum())
if __name__=='__main__':capture()
