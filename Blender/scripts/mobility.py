GM='70   MOTION/72   Westminster traffic';GV='70   MOTION/73   District vehicles'
for k,c in [('Bus red','bb1221'),('TX','161b1f'),('Cab blue','455563'),('Cobalt','263d5a'),('Car white','d5d4cc'),('Gunmetal','656567'),('Blackout','131819'),('Maroon','722838')]:
 m=material(k,c,.223,.447)
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Coat Weight'].default_value=.54;bs.inputs['Coat Roughness'].default_value=.132
material('Headlight','ffefcf',.159,.123,6.7,'ffedce')
material('Tail light','dc3121',.191,.124,1.91,'ff1909')
material('Destination','ffd79c',.328,.043,1.09,'ffdb94')
material('Vinyl','343743',.55)
material('Windscreen','233037',.092,.55)
glass('Cabin glass','25323b',.739)
def loft(m,profiles,mat,cabwell=False):
 # sections are rings in YZ, outward winding
 n=len(profiles[0]);verts=sum(profiles,[])
 faces=[(i+j*n,(i+1)%n+j*n,(i+1)%n+(j+1)*n,i+(j+1)*n) for j in range(len(profiles)-1) for i in range(n) if not (stage>=11 and n==16 and ((mat=='Triplex' and i==11) or (cabwell and i==3 and j in (4,5))))]
 m.add(verts,faces,mat,True)
 m.face(profiles[0][::-1],mat);m.face(profiles[-1],mat)
def body(m,pts,mat,r=.091,cabwell=False):
 pr=[]
 for x,w,b,t in pts:
  d=min(r,w*.54,(t-b)*.416)
  pr.append([(x,y+d*cos(a),z+d*sin(a)) for j,(y,z) in enumerate([(w-d,t-d),(-w+d,t-d),(-w+d,b+d),(w-d,b+d)]) for a in grid(j*pi/2,(j+1)*pi/2,3)])
 loft(m,pr,mat,cabwell)
axleguide=None
def wheelset(m,x,y,z,r,bus=False):
 if axleguide is not None:
  axleguide[x]=abs(y),z,r,bus
  return
 p=V((x,y,z));depth=.32 if bus else .21;s=1 if y>0 else -1
 m.rod(p-Y*(depth*.45),p+Y*(depth*.45),r*.96,'Rubber',24)
 for k in [-1,1]:
  m.hoop(p+Y*(k*depth*.386),r*.84,r*.161,'Rubber',Y,24,8)
 side=p+Y*(s*depth*.514)
 m.rod(side-Y*.021,side+Y*.021,r*.652,'Steel',24)
 m.hoop(side+Y*s*.019,r*.531,.029,'Nickel',Y,24)
 m.rod(side-Y*.048,side+Y*.048,r*.227,'Cable',16)
 for a in ring(10 if bus else 8):
  u=V((cos(a),0,sin(a)))*r
  m.rod(side+u*.42,side+u*.42+Y*s*.037,r*.084,'Black',7)
  m.rod(side+u*.243,side+u*.243+Y*s*.062,r*.038,'Nickel',6)
def bus():
 m=Mesh();red='Bus red'
 body(m,[(-5.62,1.046,.493,4.078),(-5.53,1.192,.364,4.289),(-5.284,1.252,.31,4.39),(-4.94,1.262,.288,4.413),(4.842,1.262,.288,4.407),(5.16,1.246,.331,4.374),(5.39,1.199,.367,4.228),(5.512,1.021,.478,3.95)],red,.204)
 m.box((0,0,4.426),(8.51,2.061,.066),'Car white')
 m.box((-3.46,0,4.463),(2.57,1.951,.091),'Ivory')
 for x in grid(-4.37,-2.64,13):m.box((x,0,4.515),(.057,1.782,.049),'Chassis')
 # deep black continuous glazing with expressed mullions, opening lights and curved end bands
 for s in [-1,1]:
  for z,h in [(1.656,1.236),(3.532,1.254)]:
   m.box((.025,s*1.257,z),(10.341,.049,h),'Blackout')
   for j in range(8):
    x=(j-3.45)*1.273
    m.box((x,s*1.283,z),(1.175,.022,h-.193),'Windscreen' if j%3 else 'Reflect')
    m.box((x-.611,s*1.309,z),(.049,.039,h-.045),'Rubber')
    if j%3==1:
     m.box((x,s*1.318,z+.239),(1.171,.025,.044),'Rail')
     m.box((x,s*1.311,z+.418),(.038,.023,.332),'Cable')
   for e in [-1,1]:
    m.beam((5.09*e,s*1.249,z),(5.482*e,s*1.092,z),.068,h*.944,'Blackout')
  m.box((0,s*1.263,.463),(10.283,.094,.167),'Inky')
  m.box((0,s*1.273,2.428),(10.122,.062,.081),'Maroon')
  m.box((-2.217,s*1.286,2.611),(5.293,.059,.431),'Ivory')
  for x in [-3.352,2.666]:
   m.rod((x,s*1.213,.497),(x,s*1.296,.497),.578,'Rubber',28)
   wheelset(m,x,s*1.213,.504,.504,True)
   m.path([(x+.621*cos(a),s*1.324,.476+.619*sin(a)) for a in grid(0,pi,17)],.045,red,8)
   m.box((x-.628,s*1.212,.296),(.059,.312,.339),'Black')
  for x in [-5,-4.218,-2.48,1.9,3.389,5.024]:
   m.box((x,s*1.307,.775),(.113,.041,.042),'Signal')
  for x in [-1.781,1.763]:
   m.hoop((x,s*1.333,.792),.175,.031,'White',Y,24)
   m.box((x,s*1.344,.791),(.539,.042,.078),'Ivory')
  m.path([(5.03,s*1.117,2.395),(5.536,s*1.532,2.421),(5.641,s*1.46,2.102)],.043,'Black',8)
  m.box((5.648,s*1.477,1.961),(.129,.214,.41),'Blackout')
 for x in [4.23,.024,-4.636]:
  for dx in [-.293,.293]:
   m.box((x+dx,1.328,1.316),(.562,.051,1.961),'Blackout')
   m.box((x+dx,1.363,1.433),(.471,.022,1.527),'Office')
   m.box((x+dx,1.389,1.048),(.468,.042,.061),'Signal')
 for z,h in [(1.618,1.967),(3.471,1.11)]:
  m.box((5.49,0,z),(.092,2.172,h),'Blackout')
  m.box((5.551,0,z-.14 if z<2 else z),(.048,2.039,h-.438 if z<2 else h-.121),'Windscreen')
  m.box((5.589,.011,z),(.029,.036,h-.33),'Black')
 m.box((5.576,0,2.458),(.072,2.146,.474),'Black')
 m.box((-5.627,0,3.432),(.05,1.923,1.213),'Windscreen')
 m.box((-5.631,0,2.311),(.047,1.98,.469),'Black')
 for k in range(14):m.box((-5.621,0,.914+k*.069),(.073,1.49,.032),'Blackout')
 for s in [-1,1]:
  for x in [5.543,-5.623]:
   for y in [.756,.941]:
    m.rod((x,s*y,.587),(x+(.051 if x>0 else -.051),s*y,.587),.081,'Headlight' if x>0 else 'Tail light',16)
   m.box((x,s*1.024,.818),(.091,.076,.056),'Signal')
  m.rod((5.634,.723*s,.91),(5.634,.287*s,1.487),.018,'Black',6)
  m.rod((5.641,.366*s,1.026),(5.641,.21*s,1.968),.023,'Rubber',6)
 m.box((5.561,0,.526),(.068,.631,.142),'Ivory')
 m.box((-5.642,0,.521),(.072,.638,.142),'Signal')
 return m
def sedan(ma,taxi):
 m=Mesh();n=1 if taxi else 0;h=1.883 if taxi else 1.486
 body(m,[(-2.278,.642,.321,.94),(-2.159,.823,.214,1.043),(-1.878,.901,.221,1.107),(-1.49,.919,.207,1.067),(.704,.92,.223,1.064),(1.68,.913,.226,.967),(2.143,.829,.271,.883),(2.27,.627,.297,.791)],ma,.19)
 body(m,[(-1.962 if taxi else -1.817,.763,.874,1.152),(-1.72 if taxi else -1.131,.794,.924,h-.164),(-1.365 if taxi else -.849,.745,.948,h-.057),(.294,.764,.947,h-.079),(.941 if taxi else 1.364,.848,.93,1.098)],'Windscreen',.111)
 body(m,[(-1.79 if taxi else -1.191,.643,h-.234,h-.119),(-1.451 if taxi else -.991,.767,h-.102,h),(.347,.772,h-.142,h-.006),(.492,.706,h-.166,h-.046)],ma,.052)
 m.box((2.249,0,.564),(.071,.939,.413),'Black')
 if taxi:
  m.box((-.023,0,h+.105),(.422,.539,.181),'Signal')
  m.box((.209,0,h+.124),(.05,.471,.129),'Destination')
  for i in range(15):m.box((2.311,(i-7)*.056,.603),(.033,.021,.348),'Nickel')
 for s in [-1,1]:
  m.beam((.381,s*.752,h-.061),(.979 if taxi else 1.31,s*.853,1.017),.084,.092,ma)
  m.beam((-.531,s*.752,h-.04),(-.526,s*.81,.991),.082,.135,'Black')
  m.beam((-1.393 if taxi else -.931,s*.751,h-.051),(-1.842 if taxi else -1.717,s*.823,.931),.109,.127,ma)
  m.box((-.196,s*.906,.922),(2.396,.034,.042),'Nickel')
  m.box((-.421,s*.938,.343),(2.941,.061,.104),'Blackout')
  for x in [-1.469,1.426]:
   m.rod((x,s*.902,.354),(x,s*.941,.354),.387,'Black',20)
   wheelset(m,x,s*.876,.346,.346)
   m.path([(x+cos(a)*.426,s*.942,.344+.42*sin(a)) for a in grid(0,pi,14)],.037,ma,6)
  m.ell((.747,s*.981,1.078),(.104,.149,.062),ma)
  for x in (-1.071,-.335):
   m.box((x,s*.943,.84),(.156,.052,.037),'Steel')
   m.box((x-.126,s*.925,.661),(.014,.026,.497),'Black')
  m.ell((2.144,.64*s,.719),(.078,.138 if taxi else .221,.121 if taxi else .073),'Headlight',14)
  m.ell((-2.21,.651*s,.816),(.076,.181,.139 if taxi else .059),'Tail light',14)
  m.box((2.122,.65*s,.524),(.081,.126,.052),'Signal')
 for x in [-2.29,2.34]:m.box((x,0,.463),(.027,.514,.132),'Signal' if x<0 else 'White')
 return m
def vehicle_assets():
 objs=[]
 for ma in ['TX','Cab blue','Cobalt','Car white','Gunmetal','Maroon','Bus red']:
  m=bus() if ma=='Bus red' else sedan(ma,ma=='TX')
  if stage>=11:district_markings(m,len(objs))
  o=m.finish('New London double deck' if ma=='Bus red' else 'London cab' if ma=='TX' else 'Saloon • '+ma,parts)
  o.asset_mark();objs.append(o)
 return objs
if stage>=10:run('motorworks')
cars=vehicle_assets()
rolling_cars=cars
if stage>=11:
 rolling_cars=[];wheel_library={};axles={}
 for typ,ma in enumerate(('TX','Cab blue','Cobalt','Car white','Gunmetal','Maroon','Bus red')):
  axleguide={}
  bodymesh=bus() if typ==6 else sedan(ma,typ==0)
  movingbody=bodymesh.finish(cars[typ].name+' • live',parts)
  rolling_cars.append(movingbody)
  axles[typ]=list(axleguide.items());axleguide=None
  for _,key in axles[typ]:
   if key not in wheel_library:
    y,z,r,bus0=key;w=Mesh()
    for v in (-y,y):wheelset(w,0,v,0,r,bus0)
    wheel_library[key]=w.finish('Axle • %.3f m'%r,parts)
def traffic_deck():
 rd=Random(57489)
 for s in [1,-1]:
  for j,y in enumerate([4.781,1.611]):
   spacing=65 if not j else 44
   speed=5.05 if j==0 else 6.011
   for k in range(-10,11):
    x0=(k*spacing+(3 if not j else rd.uniform(-9,9)))*s+(-6 if s>0 else 21)
    typ=6 if (not j and k%4==0) else 0 if k%3==0 else rd.randrange(6)
    o=clone(rolling_cars[typ],GM,(0,0,0))
    pos=[];rot=[];keys=[]
    for f in range(-11,1611,12):
     x=x0+s*speed*(f-1)/24
     p=local(WB,WA,x,y*s);p.z=zstreet(*p[:2])+.016
     pos.append((f,p));rot.append((f,(0,-atan2(zstreet(*local(p,WA,.51*s)[:2])-zstreet(*local(p,WA,-.51*s)[:2]),1.02),WA+(pi if s<0 else 0))))
     keys.append((f,(1,1,1) if -288<x<254 else (.0001,)*3))
    if all(k0[0]<.01 for _,k0 in keys):
     B.objects.remove(o,do_unlink=True);continue
    if stage>=11:
     for xp,key in axles[typ]:
      cy=clone(wheel_library[key],GM,(xp,0,key[1]),parent=o)
      tween(cy,'rotation_euler',[(1,(0,0,0)),(1585,(0,speed*66/key[2],0))])
    tween(o,'location',pos);tween(o,'rotation_euler',rot);tween(o,'scale',keys)
    for f in o.animation_data.action.fcurves:
     if f.data_path=='scale':
      for k0 in f.keyframe_points:k0.interpolation='CONSTANT'
    if typ==6:
     label('148    Camberwell Green' if s>0 else '148        White City', (5.629,0,2.461),.163,'Destination',GM,rot=(pi/2,0,pi/2),parent=o)
     label('148',(-5.725,0,2.418) if stage>=11 else (-5.668,0,2.314),.316,'Destination',GM,rot=(pi/2,0,-pi/2),parent=o)
     for sign in [-1,1]:
      label('T H E    S O U T H    B A N K',(-2.23,sign*1.326,2.61),.229,'Blue steel',GM,rot=(pi/2,0,pi if sign>0 else 0),parent=o)
     if stage<10:label('LT  148',(5.604,0,.524),.096,'Black',GM,rot=(pi/2,0,pi/2),parent=o)
    elif typ==0:label('TAXI',(.260,0,1.869) if stage>=10 else (.237,0,2.011),.094,'Black',GM,rot=(pi/2,0,pi/2),parent=o)
    if stage>=10:plate(o,typ,k,s)
    if typ in (6,0):
     li=light('Road • dipped beam','SPOT',(5.749 if typ==6 else 2.432,0,.684),62,'ffebcf',GM)
     li.data.spot_size=1.32;li.data.spot_blend=.788;li.data.shadow_soft_size=.368;li.parent=o
     li.rotation_euler=V((1,0,-.177)).to_track_quat('-Z','Y').to_euler();li.data['watts']=141
     if stage>=10:
      tween(li,'hide_render',[(fr,kk[0]<.01) for fr,kk in keys])
      for kp in li.animation_data.action.fcurves[0].keyframe_points:kp.interpolation='CONSTANT'
 # left hand traffic on surrounding mapped segments, positioned clear of junctions
 for i,t,q,w in traffic:
  line=LineString(q)
  if line.length<20:continue
  for u in range(12,int(line.length-8),rd.randrange(24,46)):
   p=vec(line.interpolate(u).coords[0]);d=vec(line.interpolate(u+2.01).coords[0])-vec(line.interpolate(u-2.01).coords[0])
   if extent(p)>1.17 or abs(p.y+338)<29 and abs(p.x)<333:continue
   s=1 if t.get('oneway')=='yes' else rd.choice([-1,1])
   loc=p+Z.cross(d.normalized())*min(w*.223,1.78)*s
   loc.z=roadbase(*p[:2])+.078
   typ=rd.choices(range(7),weights=[5,4,4,5,5,3,1])[0]
   if stage>=11 and t.get('name') in ('Whitehall','Parliament Street') and -290<loc.y<149:continue
   scatter(cars[typ],loc,angle(d*s),1.,GV)
traffic_deck()
if stage>=11:run('boulevard')
log('Surface transport')

