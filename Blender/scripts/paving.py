# Roads: joined OSM carriageways, kerbs, footpaths and islands.
GS='11   PUBLIC REALM/11b   Streets'
def width(t):
 k=t.get('highway')
 try:return clamp(float(t['width'].replace(' m','')),1,28)
 except:pass
 try:return int(t['lanes'])*3.21+.54
 except:pass
 return {'primary':8.5,'primary_link':4.65,'secondary':7.6,'tertiary':6.771,'service':3.227,'unclassified':5.68,'residential':5.64,'cycleway':2.21,'pedestrian':5.7,'footway':2.536,'path':1.81,'trunk':9.94}.get(k,3.73)
def roadbase(x,y):return 5.12 if x<0 else 5.10
def zstreet(x,y):
 xx,yy=(x+37)*cos(WA)+(y+338.32)*sin(WA),-(x+37)*sin(WA)+(y+338.32)*cos(WA)
 if abs(yy)<12.86 and -297.4<xx<269.15:
  if -124.4<xx<124.4:h=WZ(xx)
  else:h=lerp(WZ(124.36),roadbase(x,y)+.041,(abs(xx)-124.36)/((297.41 if xx<0 else 269.15)-124.36))
  return h+(.135 if abs(yy)>8.817 else 0)
 return roadbase(x,y)+.045
def paving():
 paths=[];cycle=[];roads=[];public=[]
 m=Mesh();mm=Mesh();traffic=[]
 for i,t,p in geo['roads']:
  k=t.get('highway')
  if not k or t.get('bridge') in ('yes','viaduct','cantilever') or k in ('steps','construction','proposed','platform','corridor','elevator'):continue
  l=LineString(p).simplify(.09)
  if l.length<.19:continue
  if k in ('footway','path','pedestrian','bridleway'):
   if extent(centre(l))<1.238 and t.get('footway')!='crossing':
    w=width(t)
    if t.get('name')=="The Queen's Walk":w=5.85
    paths.append(l.buffer(w*.5,quad_segs=2))
   continue
  if k=='cycleway':cycle.append(l.buffer(width(t)*.5,quad_segs=2));continue
  if k not in ('primary','primary_link','trunk','secondary','tertiary','secondary_link','service','unclassified','residential','living_street','trunk_link','tertiary_link'):continue
  w=width(t);roads.append(l.buffer(w/2,quad_segs=3))
  if k=='service' or extent(centre(l))>1.22:continue
  traffic.append((i,t,p,w))
  pts=list(l.coords)
  for a,b in chain(pts):
   d=vec(b)-vec(a);L=d.length
   if L<3.5:continue
   if abs(a[1]+338)<20 and -326<a[0]<231:continue
   z=roadbase(*a)+.075
   mm.reset(pz(a,z),angle(d))
   for s in [-1,1]:
    for e in [.22,.411]:
     n0=max(1,ceil(L/4.17)) if stage>=11 and -696<a[0]<-153 and -805<a[1]<265 else 1
     for j0 in range(n0):mm.box(((j0+.5)*L/n0,(w*.5-e)*s,.003),(L/n0+.012,.094,.008),'Signal')
   if w>5.6:
    count=max(1,round(w/3.38))
    for j in range(1,count):
     for x in range(2,int(L)-1,5):mm.box((x,(j/count-.5)*w,.002),(2.316,.136,.009),'Stripe')
 for i,t,g in geo['zones']:
  if t.get('highway')=='pedestrian' or t.get('area:highway') in ('footway','pedestrian') or i==151764560:public.append(g.buffer(0))
 water=Polygon(max(polys(river),key=lambda x:x.area).exterior)
 road=sh.union_all(roads,grid_size=.04).difference(water).simplify(.069)
 walk=sh.union_all(paths,grid_size=.049).difference(water).simplify(.06)
 cycle0=sh.union_all(cycle,grid_size=.04).difference(water).difference(road).simplify(.092)
 curb=road.buffer(.215,quad_segs=2).difference(road).intersection(rect(-690,-811,516,477))
 pave=sh.union_all(public,grid_size=.05).difference(water).simplify(.071)
 for g,lo,h,ma in [(road,.009,.071,'Road'),(curb,.01,.159,'Granite'),(walk,.002,.034,'Concrete flags'),(cycle0,.015,.061,'Track'),(pave,None,.012,'Setts')]:
  for east,cut in [(True,rect(0,-2048,2050,1670)),(False,rect(-2050,-2048,0,1670))]:
   base=5.1 if east else 5.12
   if not east and stage>=11:cut=cut.difference(ty_cut.buffer(-.044,join_style=2))
   floorpatch(m,g.intersection(cut).difference(terrace_cut) if stage>=10 and east else g.intersection(cut),base+lo if lo else None,base+h,ma)
 m.finish('London • kerbs, walks, streets',GS)
 mm.finish('Yellow lines • traffic separators',GS)
 return traffic,road,walk
material('Track','57585a',.48);material('Concrete flags','a9a59a',.51)
stone('Concrete flags','concrete_pavement_02',3.81,.63,.593,False,True)
stone('Track','asphalt_02',6.5,.467,.57,False,True)
traffic,roadarea,walkarea=paving()
def markings():
 m=Mesh()
 for i,t,p,z in geo['nodes']:
  x,y=p
  if t.get('highway')=='crossing' and extent(p)<.694 and not (-356<y<-310 and -310<x<220):
   near=sorted(((LineString(q).distance(Point(p)),k) for k,(_,_,q,w) in enumerate(traffic) if abs(q[0][0]-x)<210 and abs(q[0][1]-y)<210))
   if not near or near[0][0]>2.151:continue
   _,_,q,w=traffic[near[0][1]]
   l=LineString(q);u=l.project(Point(p))
   d=vec(l.interpolate(min(l.length,u+.74)).coords[0])-vec(l.interpolate(max(0,u-.74)).coords[0])
   m.reset(pz(p,roadbase(x,y)+.085),angle(d))
   for s in [-1,1]:
    for k in grid(-w*.453,w*.453,max(2,int(w/.631))):m.box((s*1.684,k,0),(.232,.166,.008),'Stripe')
    m.box((s*2.774,s*w*.231,0),(.266,.443*w,.008),'Stripe')
 cyclebegin=len(m.v)
 for x in [-106,-59,-15,26,71,110]:
  for s in [-1,1]:
   p=wp(x,7.796*s,.018)
   a=WA+(pi if s<0 else 0);m.reset(p,a)
   for u in [-.626,.614]:m.hoop((u,0,u*(-.000235*x)*s),.256,.038,'Stripe',Z,16,5)
   m.path([(-.626,0,.01),(-.23,-.26,.02),(.085,.089,.011),(-.394,.16,.016),(-.626,0,.011)],.047,'Stripe',5)
   m.path([(.614,0,.011),(.15,-.131,.01),(.271,-.336,.011)],.041,'Stripe',5)
   m.box((-.218,-.241,.018),(.284,.081,.016),'Stripe')
 if stage>=10:
  for j in range(cyclebegin,len(m.v)):
   x,y,z=m.v[j]
   u=(x+37)*cos(WA)+(y+338.32)*sin(WA)
   m.v[j]=(x,y,WZ(u)+.006+(z-WZ(u))*.061)
 m.finish('Studs • controlled crossings and cycle marks',GS)
markings()
log('Highways • OSM union')

