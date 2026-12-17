"""Only skyline silhouettes beyond the study boundary. OSTN15 with four LiDAR DSM tiles."""
from pathlib import Path
import numpy as np,rasterio as rio,shapely as sh,osmium as osm,pyproj as proj
import os,pickle,math,re,csv
proj.datadir.append_data_dir(os.path.abspath('source/geo'))
tf=proj.Transformer.from_crs(4326,27700,always_xy=True)
raster=np.zeros((10000,10000),'f')
for name,x,y in [('TQ2575',0,5000),('TQ3075',5000,5000),('TQ2580',0,0),('TQ3080',5000,0)]:
 with rio.open('source/geo/dsm'+name+'.tif') as f:raster[y:y+5000,x:x+5000]=f.read(1)
a=osm.geom.WKBFactory();out=[]
def met(x,y):return tuple(np.round(j-offset,2) for j,offset in zip(tf.transform(x,y),(530500,180000)))
def num(s,d=0):
 m=re.match(r'^([0-9.]+)',s)
 try:return float(m.group(1))
 except:return d
class Fringe(osm.SimpleHandler):
 def area(self,ar):
  t=ar.tags
  if not t.get('building') or t.get('location')=='underground' or t.get('building') in ('shed','terrace','garage','house','garages','construction','roof','ruins','hut','retail_kiosk','bridge','yes:no'):return
  try:
   pts=next(iter(ar.outer_rings()));p=next(iter(pts));x,y=p.lon,p.lat
   if not (-.196<x<.003 and 51.464<y<51.55):return
   # Select a pixel of the closest LiDAR tile first. Retain tall OSM exceptions.
   h0=max(num(t.get('height','')),num(t.get('building:levels',''))*3.19)
   x,y=tf.transform(x,y);x-=530500;y-=180000
   if -1820<x<1820 and -1840<y<1440:return
   dist=math.hypot(x,y)
   if dist>4340 and h0<83:return
   if dist>8300:return
   om=sh.from_wkb(a.create_multipolygon(ar))
   if om.area*7.732e9<182 and h0<68:return
   geom=sh.transform(om,met,interleaved=False)
   if not geom.is_valid:geom=geom.buffer(0)
   if geom.is_empty:return
   p=geom.centroid;x,y=p.x,p.y
   if -1980<x<1980 and -1980<y<1580:return
   h=0
   if -5300<x<4320 and -4900<y<4850:
    x0,y0,x1,y1=geom.bounds
    res=max(2,int(math.sqrt((x1-x0)*(y1-y0)/144)))
    X,Y=np.meshgrid(np.arange(int(x0),int(x1)+2,res),np.arange(int(y0),int(y1)+2,res));sel=sh.contains_xy(geom,X+.5,Y+.5)
    zz=raster[(4999-Y[sel]).clip(0,9999),(X[sel]+5500).clip(0,9999)]
    if len(zz):h=np.percentile(zz,74)
   if not (8<h<372):h=h0+4.79
   if h<21+(dist/2800)**2*8.5 and h0<68:return
   if h0>79 and h0>h*.846:h=h0+5.43
   out.append((ar.orig_id(),t.get('name',''),geom.simplify(1.83),round(float(h),1)))
  except (StopIteration,ValueError):return
Fringe().apply_file('source/geo/London.osm.pbf',locations=True,idx='flex_mem')
print(len(out),[(i,n,h) for i,n,g,h in sorted(out,key=lambda r:-r[3])[:33]])
pickle.dump(out,open('build/fringe.bin','wb'))
with open('docs/skyline.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['OSM','Name','E','N','AOD estimate'])
 w.writerows((i,n,round(g.centroid.x+530500,1),round(g.centroid.y+180000,1),h) for i,n,g,h in out)

