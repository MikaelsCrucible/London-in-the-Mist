"""Supporting terrain and local roof parapets in the distant field.
The study area in prepare.py remains the editable central district. This coarser
surround uses the same projected OSM file and all 100 square km of DTM tiles.
"""
from pathlib import Path
import numpy as np, shapely as sh,osmium as osm,pyproj as proj, rasterio as rio
from scipy import ndimage
import os, math,pickle,csv
from shapely.geometry import box,Polygon
proj.datadir.append_data_dir(os.path.abspath('source/geo'))
tf=proj.Transformer.from_crs(4326,27700,always_xy=True)
def met(x,y):return tuple(np.round(j-offset,2) for j,offset in zip(tf.transform(x,y),(530500,180000)))
def pt(x,y):
 a,b=tf.transform(x,y)
 return a-530500,b-180000
known={i for i,n,g,h in pickle.load(open('build/fringe.bin','rb'))}
a=osm.geom.WKBFactory();datafile=Path('build/reserve_raw.bin')
keep=box(-1979,-1979,1979,1579)
if not datafile.exists():
 rivers=[];outline=[];br=[];parks=[]
 class Ring(osm.SimpleHandler):
  def area(self,item):
   tags=item.tags
   if not len(tags):return
   build=tags.get('building')
   water=tags.get('water')=='river'
   bridge=tags.get('man_made')=='bridge'
   park=tags.get('leisure') in ('park','garden') or tags.get('landuse') in ('grass','forest','recreation_ground')
   if not build and not water and not bridge and not park:return
   if build and (build in ('shed','roof','construction','ruins','garage','garages','houseboat','bridge','hut','underground','greenhouse','pier','ship') or tags.get('location')=='underground'):return
   try:
    i=item.orig_id()
    if build and i in known:return
    n=next(iter(next(iter(item.outer_rings()))))
    x,y=n.lon,n.lat
    if not water and not (-.211<x<-.033 and 51.461<y<51.557):return
    if not water:
     x,y=pt(x,y)
     if math.hypot(x,y)>4775:return
     if -1899<x<1899 and -1899<y<1500:return
    shape=sh.from_wkb(a.create_multipolygon(item))
    if (build and shape.area<.000000013) or (park and shape.area<.000000731):return
    g=sh.transform(shape,met,interleaved=False)
    if not g.is_valid:g=g.buffer(0)
    if g.is_empty:return
    if water:
     if g.area>118000 and g.intersects(box(-10900,-9200,10900,9200)):rivers.append((i,g))
     return
    x,y=g.centroid.coords[0]
    if -1980<x<1980 and -1980<y<1580:return
    if bridge:br.append((i,tags.get('name',''),g))
    if park and g.area>3790:parks.append((i,g))
    if build and g.area>=114 and math.hypot(x,y)<4480:
     outline.append((i,g))
   except (StopIteration,ValueError):pass
 Ring().apply_file('source/geo/London.osm.pbf',locations=True,idx='flex_mem')
 pickle.dump((rivers,br,parks,outline),open(datafile,'wb'))
else:rivers,br,parks,outline=pickle.load(open(datafile,'rb'))
print('Extension source',len(outline),len(parks),len(br),[(i,tuple(map(int,g.bounds))) for i,g in rivers],flush=True)
water=sh.union_all([p for i,g in rivers for p in sh.get_parts(g) if p.area>44200],grid_size=.02).buffer(.025)
bridges=[(i,n,g) for i,n,g in br if g.overlaps(water) and g.area>536]
print('Extended bridges',[(i,n,tuple(map(int,g.bounds))) for i,n,g in bridges],flush=True)
tiles=[('TQ2575',0,5000),('TQ3075',5000,5000),('TQ2580',0,0),('TQ3080',5000,0)]
coarse={}
for kind in ['dtm','dsm']:
 a=np.zeros((2000,2000),dtype='f')
 for name,x,y in tiles:
  with rio.open('source/geo/'+kind+name+'.tif') as f:
   a[y//5:y//5+1000,x//5:x//5+1000]=f.read(1,out_shape=(1000,1000),resampling=rio.enums.Resampling.average)
 a=np.where((a<-7)|(a>382),5,a)
 coarse[kind]=a
# 100 m terrain controls with an additional shore apron and core transition.
dtm=coarse['dtm'];dsm=coarse['dsm']
land=ndimage.median_filter(dtm[::5,::5],size=3)
land=ndimage.gaussian_filter(land,sigma=1.571)
def sample(X,Y,r):
 return r[np.clip(((5000-Y)/10000*len(r)).astype(int),0,len(r)-1),np.clip(((X+5500)/10000*len(r)).astype(int),0,len(r)-1)]
def expo(x,y):return max(0,x-2150,-2150-x,-2150-y,y-1600)
def grade(x,y):
 return 5.11+(max(2.443,land[max(0,min(399,int((5000-y)*.04))),max(0,min(399,int((x+5500)*.04)))])-5.11)*min(expo(x,y)/312.,1.)
def fastgeom(g):
 return tuple(round(j,1) for j in g.bounds)
roof=[];dropped=0;count=0
for i,g in outline:
 p=g.centroid;x,y=p.coords[0]
 d=math.hypot(x,y)
 if g.area < (150 if d<2640 else 234 if d<3370 else 371):continue
 x0,y0,x1,y1=g.bounds
 X,Y=np.meshgrid(np.arange(x0+2.5,x1,5.),np.arange(y0+2.5,y1,5.))
 ok=sh.contains_xy(g,X,Y)
 if not np.any(ok):continue
 z=sample(X[ok],Y[ok],dsm)
 highest=np.quantile(z,.713)
 if highest<grade(x,y)+3.868 or highest>215:continue
 # Isolated low terraces can be grouped, keeping gaps along street axes.
 sh0=g.simplify(2.67 if d<2732 else 4.31)
 if sh0.is_empty or sh0.area<95:continue
 count+=sh.get_num_coordinates(sh0)
 roof.append((i,sh0,round(float(highest),2)))
print('Extended building footprints',len(roof),'outline vertex count',count,flush=True)
with open('docs/outer_heights.csv','w',encoding='utf-8-sig',newline='') as fp:
 w=csv.writer(fp);w.writerow(('OSM','E','N','AOD • 5m Q71'))
 for i,g,h in roof:
  x,y=g.centroid.coords[0];w.writerow((i,round(530500+x,1),round(180000+y,1),h))
# Clip terrain faces on a shared grid. Add supports under all footprint shells.
extent=box(-10700,-10700,10700,10700)
field=extent.difference(box(-2150,-2150,2150,1600))
shore=water.intersection(field)
far=field.difference(shore.simplify(.966))
xs=sorted(set([-10700,-2150,2150,10700]+list(range(-5800,5300,100))))
ys=sorted(set([-10700,-2150,1600,10700]+list(range(-5500,5500,100))))
crossing=shore.boundary.difference(field.boundary.buffer(.13)).simplify(1.519)
plots=[]
# Drape triangles using the same ground values at all common nodes.
for x0,x1 in zip(xs,xs[1:]):
 sheet=sh.clip_by_rect(far,x0,-10700,x1,10700)
 if not sheet.is_valid:sheet=sheet.buffer(0)
 for y0,y1 in zip(ys,ys[1:]):
  if x0>=-2150 and x1<=2150 and y0>=-2150 and y1<=1600:continue
  k=sh.clip_by_rect(sheet,x0,y0,x1,y1)
  if not k.is_valid:k=k.buffer(0)
  if not k.is_empty:plots.append(k)
pickle.dump((land,plots,crossing,bridges,roof),open('build/surround.bin','wb'))
print('Plots',len(plots),flush=True)

