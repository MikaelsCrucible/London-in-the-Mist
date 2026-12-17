"""Source data for the geographical progress display. The two coordinates of
the base map come directly from its public 14z URL. No extraction of its data.
Use source coordinates to place every measured or estimated feature.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

import numpy as np, json, csv, re
import shapely as sh
from reference_index import WSG
from collections import Counter
R=Path(__file__).resolve().parents[1]
SET=next((s.split('=')[-1]for s in sys.argv if s.startswith('--set=')),'tavern')
F=R/'build'/SET
D=R/'reports'
files=lambda k:list(csv.DictReader((F/(k+'.csv')).open(encoding='utf-8-sig')))
read=lambda p:json.loads(Path(p).read_text('utf-8'))
GEOM=np.load(R/'build/tenements/frontages.npz')
def projected(xy):
    pts=np.asarray(xy)
    lon,lat=WSG.transform(530500.+pts[...,0],180000.+pts[...,1])
    sc=(256.*2**14)/(2*np.pi)
    y=lambda l:np.arcsinh(np.tan(np.radians(l)))
    x=640.+np.radians(lon+.1300929)*sc
    v=360.-(y(lat)-y(51.50164))*sc
    return np.stack((x,v),axis=-1).round(2)
def path(p):
    xy=projected(p)
    return 'M'+' '.join('%.2f,%.2f'%(x,y)for x,y in xy)
def loops(g):
    return ''.join(path(sh.get_coordinates(a.exterior))+'Z' for a in sh.get_parts(g) if a.area>530.)
def bounds(geoms,b):
    g=sh.union_all(sh.buffer(np.array(geoms),b,quad_segs=6))
    return loops(sh.simplify(g,5.5))
def camera():
    result={};missing=0
    pic=re.compile(r'THAMES_CAPTURE .+?[/\\]([^/\\ ]+\.png) p=X=(-?[\d.]+) Y=(-?[\d.]+) Z=(-?[\d.]+)')
    for folder in ['Crowd21','Flags21','Bell21','Music20','Rows20','Rows19c','Swiss18','Land17','Parcels15','Shops15','Oppo15','Wardour14','HighSt12','StreetAuditA','RoofSt13','StrandTurn12','Pulse09','FieldB_Side244','StudyWalk','StudyPhoto']:
        base=R/'captures'/folder
        if not (base/'engine.log').exists():continue
        for line in (base/'engine.log').open(encoding='utf-8',errors='ignore'):
            m=pic.search(line)
            if not m:continue
            file,x,y,z=m.groups()
            p=base/file
            if not p.is_file():continue
            v=float(y)*.01,float(x)*.01
            if not (-2150<v[0]<2150 and -2150<v[1]<1600):continue
            if folder=='Flags21' and file.endswith(('973.png','977.png','980.png','981.png')):continue
            if folder=='Rows20' and file.endswith(('946.png','947.png')):continue
            result.setdefault(tuple(np.rint(np.asarray(v)/28.)),[*projected(v),p.relative_to(R).as_posix()])
    return list(result.values())
def main():
    front=read(F/'photographed.json')['sites']
    ticks=read(F/'Survey/Survey.json')['routes']
    full=sh.box(-2150.,-2150.,2150.,1600.)
    streets=files('tenants')
    residences=files('residential_fronts')
    def walls(index,l=None,r=None):
        i=int(index);a=0. if l is None else float(l)
        b=GEOM['L'][i]if r is None else float(r)
        return sh.LineString(GEOM['p'][i]+np.array([[a],[b]])*GEOM['t'][i])
    verified=[walls(f['wall'],f['start'],f['end'])for f in front]
    recorded=[walls(f['wall'])for f in residences if f['method']in['documented','street photo']]
    commercial=[walls(q['wall'],q['start'],q['end'])for q in streets]
    houses=[walls(q['wall']) for q in residences]
    tracks=[sh.LineString(np.asarray(q['waypoints'])[:,[2,1]]*.01)for q in ticks]
    base=sh.box(-651.,-788.,411.,461.)
    cams=camera()
    frame=projected(np.array([[-2150.,1600.],[2150.,1600.],[2150.,-2150.],[-2150.,-2150.]]))
    assert frame[:,1].max()<701 and frame[:,0].min()>353.
    result=dict(outer=loops(full),old=loops(base),close=bounds(tracks,48.),front=bounds(verified,68.),records=bounds(recorded,39.),
        tracks=''.join(path(sh.get_coordinates(sh.simplify(g,2.5)))for g in tracks),
        shops=''.join(path(sh.get_coordinates(g))for g in commercial),
        homes=''.join(path(sh.get_coordinates(g))for g in houses),cameras=cams,ns=len(streets),nh=len(residences),np=len(front),nr=len(recorded),nt=len(ticks))
    target=D/'London_progress.html'
    src=Path(__file__).with_name('progress_map.html').read_text('utf-8')
    target.write_text(src.replace('__GEOMETRY__',json.dumps(result,ensure_ascii=False,separators=(',',':'))),encoding='utf-8')
    print('Frame',frame.tolist(),'filmed',len(cams),'streets',len(streets),'houses',len(houses),'individual',len(front),'documented housing',len(recorded),'m²',full.area)
if __name__=='__main__':main()
