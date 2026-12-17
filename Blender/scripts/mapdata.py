"""Assemble the offline plan from the same projected, metric sources as the Blender scene.
Paths use X east and screen-Y south. The stored camera and walk coordinates remain in X,Y,Z.
"""
from pathlib import Path
import os,pickle,json,sys,csv,math,re,ast,collections
from scipy.spatial import cKDTree
from shapely.geometry import LineString,Polygon,Point,box
import shapely as sh
import numpy as np
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
OUT=Path('docs/atlas');OUT.mkdir(exist_ok=True)
SOURCE=pickle.load(open('build/city.bin','rb'))
RIVERS,BRIDGES,PARKS,FRINGE=pickle.load(open('build/reserve_raw.bin','rb'))
FRAME=box(-1480,-1540,3640,1430);CORE=box(-784,-835,530,502)
LANDMARKS={5987419,46250966,123557148,1789966,204068874,256497249,364313092,1567699}
def walkpoints(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':
  yield list(g.exterior.coords)
  for b in g.interiors:yield list(b.coords)
 elif g.geom_type=='LineString':yield list(g.coords)
 elif hasattr(g,'geoms'):
  for a in g.geoms:yield from walkpoints(a)
def n(q):
 v=str(round(float(q),1))
 return v[:-2] if v.endswith('.0') else v
def path(g,eps=.31):
 if not FRAME.intersects(g):return ''
 if not FRAME.contains(g):
  if not g.is_valid:g=g.buffer(0)
  g=g.intersection(FRAME)
 if not g.intersects(CORE):eps=max(eps,1.09)
 g=g.simplify(eps)
 out=[]
 for pts in walkpoints(g):
  closed=pts[-1]==pts[0]
  if closed:pts=pts[:-1]
  if len(pts)<2:continue
  out.append('M'+' '.join(n(x)+','+n(-y) for x,y in pts)+('Z' if closed else ''))
 return ''.join(out)
layers=collections.defaultdict(list)
def add(layer,g,eps=.31):
 cmd=path(g,eps)
 if cmd:layers[layer].append(cmd)
for k,g in RIVERS:
 if g.intersects(CORE):
  add('water',g,.21)
for i,t,g in SOURCE['zones']:
 if t.get('natural')=='water':group='pond'
 elif t.get('area:highway') or t.get('highway'):group='plaza'
 else:group='parks'
 add(group,g)
for k,g in PARKS:add('parks',g)
for i,t,g in SOURCE['piers']:add('pier',g,.19)
for i,t,g in SOURCE['bridges']:
 if not t.get('bridge:support'):add('bridge',g,.17)
for i,name,g in BRIDGES:add('bridge',g)
for i,t,p in SOURCE['roads']:
 kind=t.get('highway')
 if t.get('railway')=='rail':group='rail'
 elif kind in ('trunk','primary','primary_link','secondary','tertiary','tertiary_link','secondary_link'):group='major'
 elif kind in ('service','residential','unclassified','living_street'):group='street'
 elif kind in ('path','footway','cycleway','steps','pedestrian','track','bridleway'):group='walk'
 else:continue
 if len(p)>1:add(group,LineString(p),.305)
for i,t,g,v in SOURCE['buildings']:
 if t.get('building') in ('houseboat','ship') or i==204068874:continue
 add('key' if i in LANDMARKS else ('deep' if v[2]>39 else 'city'),g,.14 if i in LANDMARKS else .29)
for i,g in FRINGE:add('city',g)
for i,name,g,z in pickle.load(open('build/fringe.bin','rb')):add('deep',g)
trees=[]
for i,tag,p,*other in SOURCE['nodes']:
 if tag.get('natural')=='tree' and CORE.contains(Point(p)):trees.append([round(p[0],1),round(-p[1],1)])
# Plan position of the wheel. Solid hub, outside chord and feet as authored in city.py.
wheel=[(102.31+math.sin(.102)*y,-56.93+math.cos(.102)*y) for y in (-62.77,62.77)]
add('wheel',LineString(wheel))
def rows(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))
source=rows('build/tracks.json')
code=ast.parse(Path('scripts/panel.py').read_text(encoding='utf-8-sig'))
labels=next(ast.literal_eval(node.value) for node in code.body if isinstance(node,ast.Assign) and node.targets[0].id=='TP_MARKS')
names=['伦敦眼至议会广场','南岸滨河漫步','金禧桥与维多利亚堤岸','西敏寺与白厅大街','伦敦眼码头','西敏码头','西敏寺西门','骑兵卫队阅兵场','国王查理街','宴会厅','西敏站与议会街','河上餐船甲板','泰伯恩亲水平台','串游三大机位']
colors=['#a53623','#037664','#3b5993','#815183']+['#906021']*9+['#b24026']
tour=[]
# The walking HUD describes the approach. The map pins the exact viewing stations.
labels[13]=[(843.6314 if d==825 else 1220.7543 if d==1195 else d,s) for d,s in labels[13]]
for i,(name,a) in enumerate(source.items()):
 # All walking samples remain available in CSV. Reduce this copy only on straight, level reaches.
 q=np.asarray([t[:4] for t in a]);ds=q[:,0]
 edges={j for j in range(1,len(a)) if a[j][6]!=a[j-1][6] or abs(a[j][3]-a[j-1][3])>.059}
 edges|={j-1 for j in edges}|{0,len(a)-1}|set(range(0,len(a),6))
 pts=[[round(float(u),3) for u in q[j]] for j in sorted(edges)]
 tour.append(dict(name=names[i],en=name.split(' • ')[-1],number=i+1,color=colors[i],points=pts,stops=labels[i],length=round(float(ds[-1]),2),samples=len(a)))
poses=rows('docs/poses.json')
roads=np.asarray([[v[1],v[2],v[3]*.52,i+1,v[0]] for i,a in enumerate(list(source.values())[:13]) for v in a])
tree=cKDTree(roads[:,:3])
for p in poses:
 d,i=tree.query([p['x'],p['y'],(p['aod']-1.682)*.52])
 p['route']=int(roads[i,3]);p['d']=round(float(roads[i,4]),4);p['gap']=round(d,3)
# Selected labels are typographic anchors, not new measurements.
POI=[[-111,351,'堤岸站','Embankment',1],[28,199,'金禧步行桥','Golden Jubilee',0],
 [320,200,'皇家节日音乐厅','Festival Hall',1],[172,65,'禧年花园','Jubilee Gardens',0],
 [225,-106,'郡政厅','County Hall',0],[319,-10,'壳牌中心','Shell Centre',1],
 [96,-45,'伦敦眼','London Eye',0],[-198,-283,'西敏站','Westminster',2],
 [-35,-364,'威斯敏斯特桥','Westminster Bridge',0],[-241,-385,'伊丽莎白塔','Elizabeth Tower',0],
 [-246,-558,'威斯敏斯特宫','Palace of Westminster',0],[-416,-527,'威斯敏斯特教堂','Westminster Abbey',0],
 [-378,-371,'议会广场','Parliament Sq',1],[-157,-334,'码头','Westminster Pier',2],
 [-467,111,'骑兵卫队','Horse Guards',1],[-303,69,'宴会厅','Banqueting House',1],
 [-421,-131,'白厅大街','Whitehall',0],[-217,-12,'白厅花园','Whitehall Gdns',1],
 [-138,114,'泰伯恩码头','Tyburn Quay',2],[319,-524,'圣托马斯医院','St Thomas’ Hospital',1],
 [437,108,'滑铁卢站','Waterloo',1],[-121,-152,'维多利亚堤岸','Victoria Embankment',2],
 [125,-240,'女王步道','The Queen’s Walk',2],[78,-101,'浮码头','London Eye Pier',2]]
output={'credit':'© OpenStreetMap contributors · ODbL 1.0 / © Environment Agency copyright and/or database right 2022. All rights reserved.','bounds':list(FRAME.bounds),'paths':dict((k,''.join(v)) for k,v in layers.items()),'trees':trees,'routes':tour,'poses':poses,'labels':POI}
(OUT/'plan.js').write_text('window.THAMES='+json.dumps(output,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
print('ATLAS',len(tour),len(poses),len(trees),sum(len(r['points']) for r in tour),dict((k,len(v)) for k,v in layers.items()),(OUT/'plan.js').stat().st_size)

