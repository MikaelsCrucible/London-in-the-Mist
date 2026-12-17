import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Reproducible inspection views, separately from the packaged navigation."""
from core import *
from functools import lru_cache
from pyproj import Transformer
cv=Transformer.from_crs(27700,4326,always_xy=True)
def geo(p):
    lon,lat=cv.transform(530500+p[0],180000+p[1])
    return round(lat,7),round(lon,7)
@lru_cache(None)
def faces():
    return {r['index']:r for r in read(ROOT/'build/green/walls.json')}
def wall(j):
    k=faces()[j]
    return Facing(k['name'],k['p'],k['a'],k['length'])
def frame(j):
    k=faces()[j]
    return wall(j).child(str(j)+' '+k['name'],k['x'],w=k['width'])
def describe(ids):
    for j in ids:
        k=faces()[j];h=frame(j);v=h.local(k['view']).round(1)if k['view']else '-'
        print(j,k['name'][:10],h.p.round(1),round(h.a*180/pi),round(h.w,1),k['height'],k['door'],k['window'],v)
def lenses():
    shots=[];notes=[]
    for ii,k in enumerate(read(ROOT/'build/green/sites.json')):
        i=k['lead'];h=frame(i);f=faces()[i]
        v=f['view']
        pin=h.local(v) if v else np.array([0.,-min(18.,max(6,h.w*.65)),1.663])
        mid=np.array([0.,0.,max(1.528,k['height']*.386)])
        for jj,eye in enumerate((pin,np.array([-.24*h.w,-min(21.,max(h.w*.78,k['height']*.795,5.3)),1.632]))):
            num=3350+ii+40*jj
            shot=h.view(num,eye,mid,80)
            shots.append(shot)
            notes.append(dict(plate=num,lead=i,eye=geo(h.world(*eye)),heading=round(shot[-2]%360,2),name=k['name'],seen=f['sight']))
    csv_view(shots,'BlockScout')
    pk.write(ROOT/'build/green/views.json',notes,True)
def merge(out,*args):
    (ROOT/('build/fabric/'+out+'.csv')).write_text('\n'.join([ (ROOT/('build/fabric/'+name+'.csv')).read_text(encoding='ascii').strip()for name in args])+'\n',encoding='ascii')
if __name__=='__main__':
    lenses();merge('BookScout','QuayView','BlockScout')
    merge('QueueScout','HatchView','QuayDesk','DeckViews')
