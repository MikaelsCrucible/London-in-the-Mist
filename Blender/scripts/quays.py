"""Tidal landings. Alignment from OSM pier footprints and access ways. Metres, Newlyn height datum.
The two main quay frames share X east, Y downriver. Pontoons registered at the modelled tide.
"""
DE=V((51.28,-48.16,TIDE+1.439));DA=-.1044
DW=V((-138.486,-213.05,TIDE+1.439));DB=-.02971
def de(x,y,z=0):return local(DE,DA,x,y,z)
def dw(x,y,z=0):return local(DW,DB,x,y,z)
for n,c,r,j in [('Quay scuff','515558',.444,.21),('Cill white','ccd3cb',.272,.314),('Steel tubes','ddddda',.344,.317),('Tension','d2d2c4',.51,.09),('Quay cover','494c51',.387,.49),('Quayside blue','1f2645',.344,.165),('Walkway','818179',.58,.139),('Mooring line','645748',.57,0),('Bascule','a59b82',.415,.236)]:
 material(n,c,r,j)
 if n not in ('Tension','Mooring line'):weathered(n,r,j,.4)
material('Pontoon lamp','97b6df',.237,.24,1.634,'72a0ff')
material('Platform LED','fff3dc',.27,.147,1.791,'fff2c0')
glass('Smoked screen','5c7578',.369)
def orange_ring(m,p,angle0=0):
 x,y,z=p
 m.hoop(p,.332,.078,'Tangerine',Y,24)
 m.hoop(p,.416,.012,'Ivory',Y,24,4)
 for a in ring(4,.7854):
  v=V((x+.332*cos(a),y,z+.332*sin(a)));r=V((sin(a),0,-cos(a)))
  m.rod(v-r*.053,v+r*.053,.081,'Ivory',8)
def cleat(m,p):
 x,y,z=p
 m.box((x,y,z+.031),(.427,.253,.073),'Black')
 m.cyl((x,y,z+.18),.094,.269,'Quay cover',10,.077)
 m.rod((x-.217,y,z+.252),(x+.217,y,z+.252),.042,'Steel',7)
def pierbar(m,p,q,h=1.187,post='Nickel',bars=True):
 a,b=V(p),V(q);d=b-a
 if d.length<.051:return
 n=max(1,round(d.length/1.842))
 for t in seq(n):m.rod(a+d*t,a+d*t+Z*h,.041,post,6)
 for z in (.127,h-.183,h):m.rod(a+Z*z,b+Z*z,.046 if z==h else .027,post,8)
 if bars:
  for k in range(1,n*11):
   if k%11:
    v=a+d*(k/(n*11))
    m.beam(v+Z*.112,v+Z*(h-.19),.024,.022,post)
def ring_pile(m,y,dx,top,r=.464):
 m.cyl((dx,y,-.185),r,2*top+.37,'Quay scuff',16)
 m.cyl((dx,y,top+.38),r+.018,.804,'Cill white',16,.009)
 m.cyl((dx,y,top-.62),r+.019,.09,'Steel')
 m.cyl((dx,y,.424),r+.132,.826,'Chassis',12)
 for z in [.072,.806]:m.cyl((dx,y,z),r+.184,.086,'Frost',14)
def gangwalk(m,p,q,w=3.311,high=2.579,glazed=False,big=True):
 # Both ends are deck elevations, including the upper bearings.
 p=V(p);q=V(q);d=q-p;n=max(6,round(d.length/3.658))
 m.reset()
 u=unit(angle(d)+pi/2)
 m.beam(p-Z*.147,q-Z*.147,w,.272,'Walkway')
 for s in [-1,1]:
  a=p+u*s*(w/2-.077);b=a+d
  m.beam(a-Z*.166,b-Z*.166,.336,.409,'Quay cover')
  m.beam(a-u*s*.198+Z*.012,b-u*s*.198+Z*.012,.079,.013,'Signal')
  m.rod(a+Z*.049,b+Z*.049,.148,'Steel tubes',10)
  m.rod(a+Z*high,b+Z*high,.123,'Cill white' if not glazed else 'Steel',10)
  for h in [.426,.695,1.107]:
   m.rod(a-u*s*.081+Z*h,b-u*s*.081+Z*h,.023 if h<1 else .039,'Nickel',7)
  for j in range(n):
   v=a.lerp(b,j/n);z=a.lerp(b,(j+1)/n)
   m.rod(v+Z*(high if j%2 else .04),z+Z*(.04 if j%2 else high),.108,'Steel tubes',9)
   m.rod(v,v+Z*1.116,.029,'Steel',5)
   m.rod(v+d/(2*n),v+Z*1.116+d/(2*n),.029,'Steel',5)
   m.rod(v+Z*.071,z+Z*.071,.027,'Pontoon lamp',6)
   if glazed:
    m.face([v,z,z+Z*high,v+Z*high],'Smoked screen')
    m.rod(v,v+Z*high,.059,'Nickel')
    m.beam(v+Z*high,v+Z*high-u*s*w,.081,.081,'Quay cover')
   if not j%2 and big:
    m.rod(v+Z*high,v+Z*high-u*s*.761+Z*.184,.055,'Cill white',8)
    m.rod(v+Z*high,v+Z*high-u*s*(w-.155),.058,'Steel tubes',8)
    m.rod(v-u*s*.145+Z*2.387,v-u*s*.144+Z*2.195,.091,'Pontoon lamp')
  for end in [a,b]:
   m.rod(end,end+Z*high,.119,'Cill white')
   m.rod(end-u*.211,end+u*.211,.174,'Steel')
   m.rod(end-u*.286,end+u*.286,.097,'Nickel')
 if glazed:m.beam(p+Z*(high+.147),q+Z*(high+.147),w+.234,.214,'Quay cover')
 for t in grid(0,1,ceil(d.length/1.812)):
  v=p+d*t
  m.beam(v-u*w*.49,v+u*w*.49,.016,.022,'Quay scuff')
def pontoon(title,active):
 # 'active' is Waterloo. Westminster has the longer downstream berth.
 m=Mesh();rd=Random(7178 if active else 1827)
 p,a,F,l,h,w,ex=(DE,DA,de,-45.881,46.186,4.827,-1) if active else (DW,DB,dw,-80.236,80.265,5.102,1)
 m.reset(p,a);L=h-l;y0=(l+h)*.5
 for z,b,d,ma in [(-1.287,2*w-.218,1.644,'Rail'),(-.913,2*w,.569,'Quay scuff'),(-.361,2*w-.047,.478,'Metal' if 'Metal' in mats else 'Steel'),(-.089,2*w,.181,'Walkway')]:
  m.box((0,y0,z),(b,L,d),ma)
 for y in grid(l+.121,h-.121,round(L/1.831)):
  m.box((0,y,.003),(2*w-.163,.024,.012),'Rail')
 for s in (-1,1):
  # Offset edge bars break at the two landings and gangways. The boats are optional.
  if s==ex:
   breaks=[(-4.302,-1.886),(3.735,6.981),(22.669,25.473)] if active else [(-46.661,-43.931),(-26.328,-23.343),(8.274,11.266),(49.763,52.652)]
  else:
   breaks=[(-39.706,-35.588),(27.568,31.848)] if active else [(-40.693,-36.146),(-27.301,-22.464)]
  yy=l+.05
  for lo,hi in breaks+[(h-.021,h)]:
   pierbar(m,((w-.33)*s,yy,.029),((w-.33)*s,lo,.029),1.201,'Nickel',s==ex)
   yy=hi
  m.box(((w-.497)*s,y0,.012),(.133,L,.024),'Signal')
  m.box((s*w,y0,-.811),(.204,L-.113,.283),'Rubber')
  m.box((s*w,y0,-.097),(.172,L-.125,.179),'Quay cover')
  for y in grid(l+.928,h-.93,round(L/2.873)):
   m.box((s*(w+.083),y,-.823),(.242,.293,1.366),'Rubber')
   if any(u-.564<y<v+.564 for u,v in breaks):continue
   if rd.random()<.593:cleat(m,(s*(w-.909),y,.024))
   if s==ex and rd.random()<.207:
    m.box((s*(w-.339),y,.591),(.043,.902,.799),'Cill white')
    m.hoop((s*(w-.33),y,.632),.184,.077,'Quayside blue',X,14,4)
    m.box((s*(w-.33),y,.625),(.096,.682,.109),'Ferry blue')
   if rd.random()<.112:
    x=s*(w-1.383)
    m.cyl((x,y,.032),.406,.046,'Quay cover',18)
    m.cyl((x,y,.062),.353,.017,'Steel',18)
    for u in [-1,1]:m.box((x+u*.178,y,.067),(.032,.164,.026),'Blackout')
  for y in [l+.058,h-.051]:
   m.box((s*(w-.245),y,-.279),(.392,.248,1.039),'Rubber')
 for y in (l+.234,h-.231):
  pierbar(m,(-w+.268,y,.023),(w-.266,y,.023))
  for x in [-1,1]:orange_ring(m,(x,y-.125, .715))
  m.cyl((w-1.227,y,.793),.07,1.601,'Steel')
  m.cyl((w-1.227,y,1.639),.112,.204,'Streetlamp')
 if active:
  # South dolphin and fender boom, looking towards Westminster.
  m.box((-.347,-49.277,-.772),(5.8,6.961,1.532),'Quay scuff')
  m.box((-.311,-70.574,-1.211),(3.214,35.193,.883),'Quay cover')
  for y in grid(-52.274,-87.419,7):
   m.box((-.309,y,-1.221),(3.248,.193,.934),'Light grey')
  for y in [-47.186,44.128]:ring_pile(m,y,2.893,3.253,.413)
  for y in [-32.191,21.836,37.581]:
   ring_pile(m,y,3.81,3.632,.424)
  for s in (-1,1):
   m.cyl((s*3.631,-44.262,3.792),.153,7.819,'Steel tubes',12,.073)
   m.rod((s*3.636,-44.264,7.521),(s*3.711,-40.151,.073),.024,'Nickel')
   m.rod((s*3.636,-44.264,7.521),(s*2.008,-51.199,.074),.027,'Nickel')
  # Inverted tent modules over the waiting area.
  def shell(x,t,c):
   return (x,c+6.7*t,3.18+.472*(x/3.491)**2+.481*t*t+.561*(x/3.72)*t)
  for k,c in enumerate([-25.82,-12.42,.98,14.38]):
   for u,v in chain(grid(-3.921,3.921,12)):
    for s,t in chain(grid(-1,1,8)):m.face([shell(u,s,c),shell(v,s,c),shell(v,t,c),shell(u,t,c)],'Tension')
   for s in [-1,1]:
    x=3.921*s
    m.path([shell(x,u,c) for u in grid(-1,1,15)],.084,'Steel tubes')
    m.path([shell(u,s,c) for u in grid(-3.921,3.921,15)],.112,'Cill white')
    for e in [-1,1]:
     tip=shell(x,e,c)
     m.rod((s*3.317,c+e*5.032,0),tip,.074,'Cill white')
     m.rod((s*3.317,c+e*5.032,1.872),shell(0,e,c),.064,'Cill white')
     m.cyl((s*3.317,c+e*5.032,.126),.133,.251,'Steel')
     m.rod((s*3.089,c+e*5.689,3.051),(s*3.089,c+e*1.162,3.039),.037,'Pontoon lamp')
   m.box((-3.457,c,2.836),(.177,12.941,.536),'Quayside blue')
   m.box((-3.457,c,2.557),(.178,12.926,.033),'Pontoon lamp')
   if not k%2:
    label('LONDON EYE  •  WATERLOO PIER',F(-3.567,c,2.858),.389,'White',GPI,rot=(pi/2,0,a-pi/2),depth=.008)
  for y in [-43.52,40.43]:
   m.box((0,y,1.527),(1.384,1.579,2.967),'Cill white')
   m.box((0,y,1.525),(1.491,1.696,1.326),'Smoked screen')
   m.box((0,y,3.009),(1.873,1.967,.151),'Quayside blue')
 else:
  for y in (-62.304,-19.616,23.086,68.445):ring_pile(m,y,-5.53,5.051,.739)
  # Slender black frame with repeated roof strips. Kiosk between the access bridges.
  for y in grid(-64.189,67.641,28):
   for s in (-1,1):
    x=s*2.877-.066
    m.box((x,y,1.529),(.148,.142,3.069),'Quay cover')
    m.beam((x,y,2.696),(x+s*1.067,y,3.151),.072,.112,'Rail')
    m.box((x,y,2.442),(.157,.178,.338),'Platform LED')
   m.box((0,y,3.11),(8.761,.159,.226),'Rail')
   m.box((0,y,3.692),(.866,.168,.137),'Quay cover')
  for j,y in enumerate([-57.463,-44.393,-26.193,-17.832,1.733,16.623,43.241,55.133]):
   m.box((0,y,2.668),(2.683,.196,.558),'Quayside blue')
   m.box((0,y,2.344),(2.67,.146,.081),'Cill white')
   for s in [-1,1]:
    m.cyl((1.009*s,y,3.096),.031,.43,'Steel')
    label('River Bus  •  '+str(1+(j%3)) if j%2 else 'Westminster',F(0,y-s*.109,2.681),.309,'Ivory',GPI,rot=(pi/2,0,a+(pi if s<0 else 0)),depth=.007)
  for s in [-1,1]:
   m.beam((s*.037,1.699,3.571),(s*4.593,1.699,3.252),136.021,.156,'Quay cover')
   m.box((s*4.432,1.689,3.173),(.322,136.047,.194),'Rail')
   for y in grid(-65.671,68.812,52):
    m.beam((0,y,3.686),(s*4.562,y,3.339),.059,.042,'Chassis')
  for y in [-55,-35,-6,17,43,62]:
   m.box((3.816,y,2.675),(.121,8.137,.637),'Quayside blue')
   label('WESTMINSTER  PIER',F(3.892,y,2.689),.401,'White',GPI,rot=(pi/2,0,a+pi/2),depth=.008)
  for y in [-31.858,28.991]:
   m.box((-1.953,y,1.384),(2.365,5.231,2.783),'Quayside blue')
   m.box((-1.955,y,1.783),(2.411,5.293,1.453),'Window')
   m.box((-1.938,y,1.066),(2.667,5.489,.132),'Steel')
   for dy in [-2.523,.09,2.523]:m.box((-.747,y+dy,1.831),(.084,.086,1.777),'Rail')
  # Landward ticket apron at street height.
  m.box((-25.649,-50.537,2.097),(11.476,19.959,.685),'Granite')
  m.box((-25.612,-50.537,1.03),(10.828,19.442,1.919),'Tidal granite')
  for y in [-60.468,-40.512]:
   pierbar(m,(-30.942,y,2.451),(-20.136,y,2.451))
  for lo,hi in [(-60.263,-57.609),(-53.525,-44.452),(-40.429,-40.28)]:pierbar(m,(-20.106,lo,2.458),(-20.106,hi,2.458))
 # Lighted stop markers and seating, with vertical variation in the wall panels.
 for j,y in enumerate(([-21.526,-10.474,1.522,10.917] if active else [-53.76,-11.092,6.647,19.691,39.611,53.941])):
  x=-1.347*ex
  m.box((x,y,1.384),(.101,5.37,2.767),'Smoked screen')
  m.box((x,y,2.676),(.221,5.568,.143),'Nickel')
  m.box((x,y,1.37),(.26,3.057,.282),'Quayside blue')
  for k in [-1,0,1]:m.box((x,y+k*2.686,1.331),(.173,.152,2.807),'Steel')
  for k in [-1,1]:
   m.box((x+ex*.409,y+k*1.016,.43),(.587,1.86,.122),'Teak')
   m.box((x+ex*.166,y+k*1.016,.741),(.108,1.86,.624),'Steel')
   for d in [-1,1]:m.box((x+ex*.334,y+k*1.016+d*.683,.219),(.144,.118,.436),'Rail')
  light0=light('Pontoon • berth','AREA',F(ex*.433,y,2.971),46,'b4c6ff' if active else 'ffe8c4',GPI)
  light0.data['watts']=104 if active else 258;light0.data['evening']=0.
  light0.data.shape='RECTANGLE';light0.data.size=1.866;light0.data.size_y=4.31;light0.rotation_euler.z=a
  light0.visible_glossy=False;light0.visible_transmission=False
  label(('RB1   '+str(j+1)) if j%2==0 else 'River Bus',F(x+.142*ex,y,1.37),.219,'White',GPI,rot=(pi/2,0,a+pi/2*ex))
 # Accessible approaches with sloping decks over water, to the inside edge of the quay.
 if active:
  gangwalk(m,(112.863,-91.876,5.224),F(4.101,-37.714,.067),3.545,2.532)
  gangwalk(m,(120.141,-24.742,5.226),F(4.064,29.552,.067),3.567,2.557)
 else:
  gangwalk(m,F(-20.331,-55.585,2.471),F(-4.416,-38.259,.056),3.243,2.523,True)
  gangwalk(m,F(-20.331,-42.684,2.468),F(-4.416,-25.143,.062),3.141,2.497,True)
 main=m.finish(title+' • landing, rails, queues and access bridges',GPI)
 main['Datum AOD']=round(p.z,4);main['Footprint']=204068877 if active else 2739442
def otherpiers():
 m=Mesh()
 for i,t,g in geo['piers']:
  if i in (204068877,2739442) or extent(centre(g))>1.13:continue
  ramp=Polygon()
  if i==37691336:ramp=LineString([(-39.9,362.8),(-24.1,355.8)]).buffer(2.081,cap_style=2)
  if i==204064487:ramp=LineString([(262.3,321.3),(223,354.6)]).buffer(2.083,cap_style=2)
  m.reset();m.prism((g-ramp).simplify(.152),.267,2.659,'Rail','Walkway')
  for poly in polys(g):
   for pa,pb in chain(list(poly.simplify(1.136).exterior.coords)):
    p,q=pz(pa,2.659),pz(pb,2.659);d=q-p
    if d.length<6 or not ramp.is_empty and ramp.buffer(.6).intersects(LineString([pa,pb])):continue
    m.beam(p-Z*.687,q-Z*.687,.273,.629,'Rubber')
    pierbar(m,p,q,1.086,'Ivory',False)
    for f in grid(0,1,ceil(d.length/9)):
     pt=p.lerp(q,f)
     m.cyl(pt+Z*.225,.111,.451,'Signal')
     m.cyl(pt+Z*.425,.154,.086,'Inky')
     m.cyl(pt-Z*1.091,.314,1.434,'Rubber',10)
 for x,y,a,L,w in [(-12.965,373.771,-.4374,66,5.722),(225.991,351.041,.701,22,5.079)]:
  m.reset((x,y,2.659),a)
  m.box((0,0,3.38),(w,L,.239),'Ivory')
  m.box((0,0,3.176),(w-.22,L,.175),'Ferry blue')
  for yy in grid(-L*.48,L*.48,round(L/4.661)):
   for s in [-1,1]:
    m.cyl((s*(w*.5-.561),yy,1.59),.093,3.211,'Steel')
    m.rod((s*(w*.5-.561),yy,2.36),(s*(w*.5-1.931),yy,3.371),.081,'Ivory')
  for yy in [-L*.548,L*.548]:
   for s in [-1,1]:ring_pile(m,yy,w*.404*s,4.416,.461)
 gangwalk(m,(-39.898,362.782,5.224),(-24.105,355.813,2.697),3.363,2.64,True)
 gangwalk(m,(263.353,320.341,5.119),(224.237,353.891,2.713),3.321,2.253,False)
 m.finish('Embankment and Festival • landings',GPI)
pontoon('London Eye • Waterloo',True)
pontoon('Westminster',False)
otherpiers()
log('Piers • six gangways and paired moorings')

def queues():
 rd=Random(253881);wd=[0,1,5,6,7,8,9,10,11,13,14,15]
 for frame,side,base,clusters in [(de,-1,DA,[-27.752,-23.6,-20.2,-15.26,-8.842,-5.519,-.492,4.191,8.721,16.472,26.272]),(dw,1,DB,[-60.551,-56.369,-52.328,-48.164,-44.09,-40.576,-37.199,-34.322,-29.676,-26.117,-21.726,-18.55,-10.784,-5.813,2.137,15.668,23.722,36.726,41.914,47.38])]:
  for k,y in enumerate(clusters):
   group=rd.sample(wd,rd.choice([1,2,2,3,4]))
   for j,i in enumerate(group):
    x=rd.uniform(1.351,2.332) if k%2==0 else rd.uniform(2.31,3.277)
    yaw=base+(pi if side<0 else 0)+rd.uniform(-.83,.69)+(1.47 if j==1 and k%4 else -.823 if j==2 else 0)
    lookout(i,frame(x*side,y+j*.889,.024),yaw,0,rd.uniform(.932,1.094))
 for P,Q in [((112.863,-91.876,5.224),de(4.101,-37.714,.067)),((120.141,-24.742,5.226),de(4.064,29.552,.067)),(dw(-20.331,-55.585,2.471),dw(-4.416,-38.259,.056)),(dw(-20.331,-42.684,2.468),dw(-4.416,-25.143,.062))]:
  P=V(P);Q=V(Q);u=angle(Q-P)
  for k,t in enumerate([.17,.26,.44,.471,.537,.782]):
   if rd.random()<.32:continue
   g=1 if k%2 else -1
   x=P.lerp(Q,t)+unit(u+pi/2)*(g*.896)+Z*.019
   lookout(rd.choice(wd),x,u+(pi if g<0 else 0)+rd.uniform(-.18,.25),0,rd.uniform(.944,1.071))
queues()
