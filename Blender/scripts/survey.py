from shapely.geometry import shape,box,Point,LineString
import json,re,collections,math,pickle,os
if not os.path.isfile('build/osm.bin'):
 db=json.load(open('source/geo/local.json'))
 db['area']=[(i,t,shape(g)) for i,t,g in db['area']]
 pickle.dump(db,open('build/osm.bin','wb'))
else:db=pickle.load(open('build/osm.bin','rb'))
A=db['area'];W=db['way'];N=db['node']
def basis(i):
 return next((g for id,t,g in A if id==i))
def xy(g):return [(round(a,1),round(b,1)) for a,b in g.coords]
def shapeinfo(g):return tuple(round(v,1) for v in g.bounds)
def nam(t):return t.get('name','')
def geom(g):return [xy(q.exterior) for q in (g.geoms if hasattr(g, 'geoms') else [g])]
def info():
 for i,t,g in A:
  if re.search('^The London Eye|^London Eye|^Westminster Bridge$|Golden Jubilee Bridge|^Hungerford Bridge|^County Hall|^Big Ben|^Elizabeth Tower|^Victoria Tower|^Royal Festival Hall$|^Palace of Westminster|^Central Tower$|^Westminster Abbey$|^Jubilee Gardens$|^Shell Centre|^Portcullis House|^River Thames$',nam(t)) and g.intersects(box(-700,-1200,800,600)):print(i,nam(t),shapeinfo(g),t.get('building'),t.get('height'),t.get('building:levels'))
 print('water',[(i,shapeinfo(g),t.get('water'),nam(t)) for i,t,g in A if t.get('natural')=='water' and g.intersects(box(-150,-800,200,300))])
 print('node',[(i,nam(t),p) for i,t,p in N if re.fullmatch('London Eye|Elizabeth Tower|Big Ben|Central Tower|Victoria Tower',nam(t))])
if __name__=='__main__':info()

