import json,pickle,math,sys
from shapely.geometry import LineString,Point
from routes import embank
from pathlib import Path
geo=pickle.load(open('build/city.bin','rb'))
s=LineString([q[:2] for q in embank])
treeobs=[]
for i,t,(x,y),z in sorted(geo['nodes'],key=lambda q:-q[2][1]):
 if t.get('natural')!='tree' or s.distance(Point(x,y))>1.368:continue
 u=s.project(Point(x,y));p=s.interpolate(u)
 dist=x-p.x
 if abs(dist)>1.215:continue
 sign=-1 if dist>=0 else 1
 if y<-263:sign=1
 if 99<y<238:sign=-1
 if -205<y<-170:sign=-1
 treeobs.append((u,sign*1.162+dist))
def shift(v):
 temp=[d*(1-(v-u)**2/5**2)**2 for u,d in treeobs if abs(v-u)<5]
 return max(temp,key=abs) if temp else 0.
us=set([s.project(Point(p[:2])) for p in embank])
for u,d in treeobs:us.update([u-5,u-2,u,u+2,u+5])
walk=[]
for dist in sorted(us):
 x,y=s.interpolate(dist).coords[0]
 walk.append([round(x+shift(dist),3),round(y,3),5.155])
print(treeobs)
print(repr([tuple(p[:2]) for p in walk if 285>p[1]>-298]))
Path('build/emb.json').write_text(json.dumps([p[:2] for p in walk if 291>p[1]>-301]))
