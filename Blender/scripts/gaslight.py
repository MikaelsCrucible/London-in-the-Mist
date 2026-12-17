"""Evening spill from mapped lanterns and the inferred regular runs on major approaches."""
def public_lighting():
 from routes import ROUTES
 rd=Random(310247)
 group='01   ATMOSPHERE/02   Practical lights'
 poles=[];objects=[];mapped=0
 def switch(x,y,a,h=1.,level=.012):
  dx,dy=cos(a)*.332*h,sin(a)*.332*h
  lamp=light('Pavement • warm LED','POINT',(x+dx,y+dy,roadbase(x,y)+level+levels.ground(x,y)+4.268*h),144,rd.choice(['ffe1b9','ffdda9','ffdfac','ffebd3','ffdaa0']),group)
  lamp.data.shadow_soft_size=.444*h;lamp.data['watts']=rd.uniform(174,248)*h**2;lamp.data['evening']=1.
  lamp.visible_volume_scatter=False
  poles.append((x,y))
 for i,t,(x,y),z in geo['nodes']:
  if extent((x,y))>1.051:continue
  if t.get('highway')=='street_lamp':
   if 61<x<152 and -572<y<96:poles.append((x,y));continue
   switch(x,y,(i%31)*.663);mapped+=1
  elif t.get('amenity') in ('bench','waste_basket','bicycle_parking','telephone','post_box') or t.get('highway') in ('bus_stop','traffic_signals','crossing') or t.get('natural')=='tree' or t.get('barrier')=='bollard':objects.append((x,y))
 fixed=mapped
 for li in list(B.objects):
  if li.type=='LIGHT' and li.name.startswith(('Sturgeon','Pier light','Bridge light')):poles.append(tuple(li.location.xy))
 paths=[LineString([(x,y) for x,y,z in path]) for k,path in ROUTES]
 for pts in json.loads((ROOT/'build/stroll.json').read_text(encoding='utf8')).values():
  if len(pts)>1:paths.append(LineString([tuple(p[:2]) for p in pts]))
 pedestrians=sh.STRtree(paths)
 structures=sh.STRtree([g for i,t,g,z in geo['buildings']])
 furniture=sh.STRtree([Point(x,y) for x,y in objects])
 sh.prepare(roadarea)
 roadedge=roadarea.buffer(.417,quad_segs=2)
 sh.prepare(roadedge)
 # Priority to arterial streets. Avoid bridge ramps, crossings, covered or private ways and complex interchanges.
 extra=0
 for oid,t,p,w in sorted(traffic,key=lambda a:({'trunk':0,'primary':1,'secondary':2,'tertiary':3}.get(a[1].get('highway'),4),a[0])):
  if not t.get('name') or t.get('tunnel') or t.get('covered') or t.get('access') in ('private','no'):continue
  if t.get('highway') not in ('trunk','primary','secondary','tertiary') and t.get('name') not in ('Belvedere Road','Horse Guards Road','Horse Guards Avenue','Whitehall Place','Whitehall Court','King Charles Street','Great College Street','Bridge Street','Northumberland Avenue'):continue
  line=LineString(p);L=line.length
  if L<11:continue
  n=max(1,round(L/29.6))
  for i in range(n):
   u=(i+.5)*L/n;c=line.interpolate(u)
   direction=angle(vec(line.interpolate(u+.631).coords[0])-vec(line.interpolate(u-.631).coords[0]))
   for j in range(2):
    a=direction+(-1 if (j+i+oid)%2 else 1)*pi/2
    x=c.x+cos(a)*(w*.5+.721);y=c.y+sin(a)*(w*.5+.721)
    if extent((x,y))>1.061 or (-341<x<239 and -363<y<-312) or (63<x<169 and -317<y<166):continue
    pt=Point(x,y)
    if roadedge.contains(pt) or ty_cut.contains(pt) or river.contains(pt):continue
    if any((X-x)**2+(Y-y)**2<19.5**2 for X,Y in poles):continue
    if any(len(tree.query(pt,predicate='dwithin',distance=r)) for tree,r in ((furniture,2.),(structures,1.81),(pedestrians,1.117))):continue
    h=1.151 if t['highway'] in ('trunk','primary') else 1.038
    scatter(pav_lamp,(x,y,roadbase(x,y)+.009),direction,h,GFURN);switch(x,y,a+pi,h,.009)
    extra+=1;break
 # Promenade light strips and a little spill onto the lower landing.
 for x in (14.77,21.48,36.03,43.53):
  fittedlight('Tyburn • downlight',tq(x,-2.684,3.071),tq(x,-3.98,0),109,'ffe1be',6.19,.154)
 for x,y,z in [(31.82,-10.46,1.538),(27.46,-14.012,1.473),(24.736,-17.799,1.511)]:
  fittedlight('Tyburn • patina',tq(x,y,z),tq(24.881,-14.4,4.523),79,'ffdca9',.616,.263)
 for name,loc,target,power,width in [
  ('Whitehall Court',(-130.77,161.941,6.881),(-211.436,180.931,24.75),7859,29.22),
  ('Whitehall Court',(-169.31,46.22,8.6),(-248.535,68.333,25.3),7243,32.19),
  ('Whitehall Stairs',(-132.1,8.1,6.917),(-136.5,8.5,12.3),282,1.26),
  ('Banqueting House',bh(-13.186,6.204,3.418),bh(-.393,4.941,13.05),4519,17.946),
  ('Horse Guards',hg(26.861,-1.314,3.028),hg(0,0,15.991),5491,17.46),
  ('Treasury',(-351.77,-242.783,7.134),(-371.852,-238.155,18.62),4891,17.254),
  ('Clock and stone',(-222.461,-332.447,40.17),(-230.1,-359.325,49.8),2216,9.128)]:
  fittedlight('Façade • '+name,loc,target,power,'ffdeb6',width,width*.211)
 log('Pavement lights •',fixed,'mapped,',extra,'estimated from kerbs')
public_lighting()
