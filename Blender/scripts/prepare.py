"""Thames | reductions in British National Grid. Native survey resolution retained in source/geo."""
from survey import *
from pathlib import Path
import rasterio as rio, numpy as np, shapely as sh
from rasterio.windows import Window
from PIL import Image,ImageDraw
import csv
def mosaic(typ):
 a=np.zeros((3600,4000),dtype='f')
 for tile,u,v in [('TQ2575',-5500,0),('TQ3075',-500,0),('TQ2580',-5500,5000),('TQ3080',-500,5000)]:
  pth=Path('source/geo/'+typ+tile+'.tif')
  if not pth.exists():continue
  x,y=max(u,-2000),min(v,1600)
  w,h=min(u+5000,2000)-x,y-max(v-5000,-2000)
  with rio.open(pth) as src:
   a[1600-y:1600-y+h,x+2000:x+2000+w]=src.read(1,window=Window(x-u,v-y,w,h))
 return a
d=mosaic('dsm');dt=mosaic('dtm')
np.savez_compressed('build/survey.npz',surface=d,terrain=dt)
def sample(g,a=d):
 x0,y0,x1,y1=g.bounds
 ix0=max(0,int(x0)+1999);iy0=max(0,int(1599-y1))
 sub=a[iy0:max(0,int(1602-y0)),ix0:max(0,int(x1)+2002)]
 Y,X=np.indices(sub.shape)
 return sub[sh.contains_xy(g,X+ix0-1999.5,1599.5-Y+0-iy0)]
def inside(p,extra=0):
 x,y=p;return -890-extra<x<740+extra and -1010-extra<y<580+extra
def values(g):
 v=sample(g)
 if len(v)==0:return [0]*4
 return [float(round(float(i),2)) for i in np.percentile(v,[25,62,90,99])]
s=dict(buildings=[],zones=[],roads=[],nodes=[],river=None,bridges=[],piers=[])
for i,t,g in A:
 if i==28934:
  s['river']=max(g.geoms,key=lambda k:k.area).intersection(box(-2200,-2300,2200,1700));continue
 x,y=g.centroid.coords[0]
 if not (-1980<x<1980 and -1980<y<1580):continue
 if not g.is_valid:g=g.buffer(0)
 if g.is_empty:continue
 if 'building' in t and t['building'] not in ('no','roof','construction','ruins','underground') and g.area>(6 if inside((x,y)) else 100) and t.get('location')!='underground':
  if t.get('layer','0').startswith('-'):continue
  v=values(g)
  s['buildings'].append((i,t,g,v))
 if 'bridge:support' in t or t.get('man_made')=='bridge':s['bridges'].append((i,t,g))
 if t.get('man_made') in ('pier','jetty','quay','floating_dock'):s['piers'].append((i,t,g))
 if t.get('landuse') in ('grass','forest','meadow','village_green','recreation_ground','flowerbed') or t.get('leisure') in ('garden','park','playground','pitch') or t.get('natural') in ('wood','scrub','grassland','water') or t.get('area:highway') or t.get('highway') in ('pedestrian','footway'):
  s['zones'].append((i,t,g))
for i,t,pts in W:
 if not any(inside(p,550) for p in pts) or len(pts)<2:continue
 if t.get('area')=='yes' or t.get('tunnel') in ('yes','building_passage') or t.get('location')=='underground' or t.get('layer','0').startswith('-'):continue
 if t.get('highway') or t.get('barrier') or t.get('railway')=='rail' or t.get('waterway')=='river' or t.get('man_made')=='pier':s['roads'].append((i,t,pts))
for i,t,(x,y) in N:
 if not inside((x,y),200):continue
 if t.get('natural')=='tree' or t.get('highway') or t.get('amenity') or t.get('railway') or t.get('historic') or 'shop' in t:
  arr=d[1598-int(y):1603-int(y),1998+int(x):2003+int(x)]
  s['nodes'].append((i,t,(x,y),round(float(np.percentile(arr,80)),1)))
print({k:len(v) for k,v in s.items() if k!='river'})
pickle.dump(s,open('build/city.bin','wb'))
with open('docs/roof_survey.csv','w',encoding='utf-8-sig',newline='') as f:
 c=csv.writer(f);c.writerow(['OSM','name','East','North','area','AOD_P25','AOD_P62','AOD_P90','AOD_P99','OSM_height','levels'])
 for i,t,g,v in s['buildings']:
  x,y=g.centroid.coords[0];c.writerow([i,nam(t),round(530500+x,2),round(180000+y,2),round(g.area,1),*v,t.get('height'),t.get('building:levels')])
for name,ar in [('DSM',d),('DTM',dt)]:
 a=ar[1150:2370,1310:2510]
 lo,hi=(0,75) if name=='DSM' else (0,13)
 colors=np.array([[23,42,61],[50,70,84],[95,122,135],[158,176,170],[203,192,162],[251,211,145],[245,155,88],[255,253,225]])
 norm=(a-lo)/(hi-lo)*7
 im=Image.fromarray(np.stack([np.interp(norm,np.arange(8),c) for c in colors.T],axis=-1).astype('uint8'))
 im.save('docs/'+name+'.png')

