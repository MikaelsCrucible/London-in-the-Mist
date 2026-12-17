"""Incremental first-edition register of fitted frontages inside the two coloured regions.
No street furniture, movement, shader or editor dependencies.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import math,csv,collections
from functools import lru_cache
import numpy as np
from film_zone import *
import pack as pk
@lru_cache(None)
def wallframes():
    f=walls()
    return {k:f[k]for k in ('p','t','L','norm','road','wing')}
def tenant_midpoint(row):
    f=wallframes();i=int(row['wall']);x=(float(row['start'])+float(row['end']))*.5
    return f['p'][i]+f['t'][i]*x
def take():
    f=wallframes();xy=f['p']+f['t']*f['L'][:,None]*.5
    eligible=permitted(xy)
    homes=[h for h in rows('residential_fronts')if eligible[int(h['wall'])]]
    units=rows('tenants')
    units=[r for ok,r in zip(permitted(np.array([tenant_midpoint(r)for r in units])),units)if ok]
    record=[int(h['wall'])for h in homes]
    points=np.load(BASE/'placements.npy')
    used=np.asarray([*record,*[int(r['wall'])for r in units]],int)
    points=points[np.isin(points[:,0],used)]
    by=collections.defaultdict(list)
    for p in points:by[str(int(p[0]))].append(p.tolist())
    recipes=read(BASE/'architecture.json')['roles']
    recipes={str(i):recipes[i]for i in sorted(set(points[:,7].astype(int).tolist()))}
    addr={r['wall']:r['street']for r in csv.DictReader((BASE/'districts.csv').open(encoding='utf-8-sig'))if r['wall']in by}
    for j,r in enumerate(units):
        r['location']=addr.get(r['wall'],'');r['seq']=j
    print('registered walls, sections, homes, trade, parts',eligible.sum(),len(np.unique(f['wing'][eligible])),len(homes),len(units),len(points))
    pk.write(ROOT/'build/fabric/GreenRegister.json',dict(meshes=[],homes=homes,shops=units,placements=by,roles=recipes))
@lru_cache(None)
def book():return read(ROOT/'build/fabric/GreenRegister.json')
def assignments(h):
    for a in book()['placements'].get(str(h['wall']),[]):
        v=np.asarray(a,float);yield v,book()['roles'][str(int(v[7]))]['recipe']
def csv_view(points,name):
    with (ROOT/('build/fabric/'+name+'.csv')).open('w',encoding='ascii',newline='')as f:
        f.write('# weather,plate,north,east,eye,pitch,yaw,HFOV\n')
        csv.writer(f).writerows(points)
def view(p,theta,local,target,i,fov=75.,weather=1):
    r=np.array([[math.cos(theta),-math.sin(theta),0],[math.sin(theta),math.cos(theta),0],[0,0,1]])
    a=p+np.array(local)@r.T
    b=np.subtract(target,local)@r.T
    angle=lambda x,y:math.degrees(math.atan2(x,y))
    return [weather,i,*np.round([a[1],a[0],a[2],angle(b[2],math.hypot(*b[:2])),angle(b[0],b[1]),fov],5).tolist()]
def fits(m,yaw,o):
    if not len(m.p):return False
    a=np.asarray(m.p) if np.ndim(m.p[0])==1 else np.concatenate(m.p)
    r=np.array([[math.cos(yaw),-math.sin(yaw)],[math.sin(yaw),math.cos(yaw)]])
    return bool(permitted(a[:,:2]@r.T+np.asarray(o)[:2]).all())
def certified(ids,extra=()):
    out=[]
    for i in ids:
        j=read(ROOT/('data/evidence/review/C%d.json'%i))
        out.append({k:j.get(k)for k in ['page','date','author','link','license']})
    out.extend(extra)
    return out
if __name__=='__main__':take()
