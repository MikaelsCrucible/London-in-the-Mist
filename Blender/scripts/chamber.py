# County Hall. Open public face of the hemicycle, with the contemporary low infill.
CP=V((105,-313.5,5.1));CA=-.1042
def ch(x,y,z=0):return local(CP,CA,x,y,z)
def arc0(b,r,dz=0):return ch(-9.59+r*cos(b),112.455+r*sin(b),dz)
def chamber():
 m=Mesh();rd=Random(6473364)
 # Replace the approximate survey chords on the Thames elevation with the circular reveal.
 def part(a,b,inner,outer,z0,z1,ma):
  m.add([arc0(q,r,z) for z in (z0,z1) for q,r in [(a,inner),(a,outer),(b,outer),(b,inner)]],cube,ma)
 for a,b in chain(grid(-1.242,1.242,76)):
  part(a,b,28.682,30.103,-.258,23.387,'Portland')
  part(a,b,26.93,29.491,18.467,23.564,'Portland')
  for z,r,d,ma in [(4.11,26.765,.143,'Stone'),(4.35,26.593,.069,'Reveals'),(4.68,26.43,.138,'Dressed'),(18.214,26.12,.214,'Stone'),(18.437,26.073,.296,'Dressed'),(18.862,26.21,.094,'Reveals'),(19.693,26.308,.139,'Stone'),(20.169,26.44,.103,'Dressed'),(22.926,26.426,.159,'Stone'),(23.378,26.175,.124,'Reveals'),(23.652,26.136,.16,'Dressed')]:
   part(a,b,r,28.13,z,z+d,ma)
  if abs(a)<1.14:
   for j in range(4):
    q=lerp(a,b,j/4)
    m.box(arc0(q,26.482,19.649),(.412,.138,.248),'Dressed',CA+q)
   for radius in (26.51,27.22):m.rod(arc0(a,radius,24.692),arc0(b,radius,24.692),.038,'Nickel')
  if abs(a)<1.071:
   part(a,b,27.16,27.39,24.251,25.184,'Window')
   m.rod(arc0(a,27.115,24.314),arc0(a,27.115,25.301),.035,'Steel')
   m.rod(arc0(a,27.127,25.175),arc0(b,27.127,25.175),.069,'Dressed')
 for j,b in enumerate(grid(-1.061,1.061,12)):
  m.reset(arc0(b,26.989),CA+b-pi/2)
  m.box((0,.072,4.687),(2.127,1.947,.366),'Portland')
  m.cyl((0,0,4.937),1.046,.193,'Dressed',20)
  for zz,rad,w in [(5.31,.881,.091),(5.694,.794,.071),(5.59,.814,.048),(17.201,.723,.067),(17.43,.803,.042),(17.846,.916,.073),(18.05,.964,.042)]:m.hoop((0,0,zz),rad,w,'Dressed',Z,32)
  # Fleurettes, fascia roundels and Ionic volutes.
  for s in [-1,1]:
   m.box((s*.883,-.218,17.939),(.423,1.648,.586),'Dressed')
   for sy in [-1,1]:
    m.hoop((s*.901,sy*1.025,17.919),.311,.069,'Portland',Y,18)
    m.rod((s*.89,sy*.826,17.915),(s*.89,sy*1.03,17.915),.313,'Dressed',15)
    m.path([(s*(.893+.27*(1-f)*cos(f*tau*1.78)),sy*1.073,17.917+.27*(1-f)*sin(f*tau*1.78)) for f in seq(26)],.032,'Reveals',6)
  for a in ring(8):
   v=V((sin(a),0,cos(a)))
   m.ell(V((0,-.574,21.531))+v*.481,(.143,.081,.136),'Dressed',9,5)
  m.rod((0,-.633,21.531),(0,-.547,21.531),.329,'Dressed' if j%3 else 'Gilt',14)
  m.hoop((0,-.619,21.531),.689,.051,'Portland',Y,23)
  m.cyl((0,.096,24.353),.029,1.116,'Bronze')
  if not j%2:
   m.ell((0,0,31.641),(.101,.101,.128),'Gold')
   m.box((0,-.064,24.65),(.474,.577,.742),'Dressed')
 for j,b in enumerate(grid(-.98,.98,11)):
  m.reset(arc0(b,28.501),CA+b-pi/2)
  for z in [7.58,12.616,16.401]:
   m.box((0,-.131,z-1.579),(3.271,.541,.149),'Dressed')
   for s in [-1,1]:
    m.box((s*1.4,-.048,z),(.161,.332,3.198),'Dressed')
   if z<11:
    m.box((0,-.106,z+1.714),(3.298,.59,.185),'Dressed')
    m.path([(1.344*cos(t),-.262,z+1.883+.674*sin(t)) for t in grid(0,pi,18)],.131,'Dressed',8)
   if z>11:
    for x in grid(-1.213,1.214,13):m.cyl((x,-.522,z-1.168),.027,.779,'Rail',6)
    m.box((0,-.52,z-.791),(2.511,.064,.074),'Bronze')
  m.box((0,-.058,5.641),(2.384,.344,1.692),'Inky')
  for x in [-.61,0,.61]:m.cyl((x,-.231,5.6),.044,1.682,'Bronze',8)
  m.box((0,-.183,19.348),(1.411,.427,.694),'Dressed')
  for s in [-1,1]:m.box((s*1.223,-.461,21.543),(.164,.28,2.74),'Portland')
 m.reset()
 # Roof seams and north-facing clerestory
 for b in grid(-1.17,1.17,39):
  m.beam(arc0(b,26.917,24.204),arc0(b,33.219,35.83),.055,.059,'Roof lead')
 for j in range(47):
  u=j/46;z=24.27+11.474*u;r=26.95+6.2*u-.042
  m.path([arc0(d,r,z) for d in grid(-1.174,1.174,40)],.024,'Walnut',4,False)
 if stage>=13:
  m.finish('Ionic order | ashlar returns, parapet & roof seams',GC)
  run('cupola13');return
 # The copper lantern is seated on a tapering square base.
 m.reset(ch(22.719,112.45),CA)
 pyramid(m,0,0,26.1,36.011,9.939,9.939,6.822,6.822,'Patina')
 for z,r in [(35.52,4.18),(37.21,3.787),(37.538,3.338),(42.756,3.097),(43.31,2.874),(46.98,1.782)]:
  m.cyl((0,0,z),r,.159,'Verdigris',8,phase=pi/8)
 for u in ring(8):m.rod(unit(u)*4.192+Z*34.616,unit(u)*4.192+Z*36.871,.077,'Patina')
 m.cyl((0,0,50.531),.061,3.122,'Gilt',8)
 m.ell((0,0,52.118),(.179,.179,.203),'Gold')
 m.finish('Ionic order | ashlar returns, parapet, copper details',GC)
chamber()


GFRONT='60   SOUTH BANK/64   Thames retail'
material('Dusk','3f433b',.486,.126);material('Canopy light','dbd0b9',.696,.009)
material('Lantern red','962e28',.532,.018);material('Cobalt banner','184064',.449,.088)
material('Linen','c9b69b',.701,.01);material('Leaf green','5a7534',.416,.18)
material('Vellum','ece0c7',.637,.048)
material('Cafe gold','d5ae64',.336,.226,.931,'ffb457')
glass('Door • clear','536466',.249)
if stage>=11:bottles=Bottles()
def shop(m,p,a,L,H,title,trim='Marine',sign='Vellum',board='Mullion',depth=2.06,brow=.586,coat=0,lit=True,gd=GFRONT):
 m.reset(p,a);rd=Random(sum(ord(x) for x in title)*53)
 if stage>=11:return new_shop(m,p,a,L,H,title,trim,sign,board,depth,brow,coat,lit,gd)
 n=max(3,int(L/1.273));w=L/n
 def at(x,y,z):return local(p,a,x,y,z)
 # Cabinet windowing and a recessed display between the front edge and the base building
 m.box((0,depth/2,.093),(L,depth,.186),'Granite')
 m.box((0,depth/2,H-.201),(L+.09,depth,.392),board)
 m.box((0,depth-.1,H*.474),(L,.147,H-.21),'Marl' if coat else 'Varnish')
 for i in [-1,1]:
  m.box((i*.491*L,depth/2,H*.479),(.146,depth,H*.974),trim)
 for j in range(n):
  x=(j+.5)*w-L/2;door=abs(j+.5-n/2)<1.031
  m.face([(x-w*.5,.044,.169),(x+w*.5,.044,.169),(x+w*.5,.044,H-brow),(x-w*.5,.044,H-brow)],'Door • clear')
  m.box((x-w*.5,0,(H-brow)*.501),(.111,.117,H-brow),trim)
  m.box((x,.012,H-brow-.241),(w,.152,.085),trim)
  for z in [.311,1.137]:
   m.box((x,-.032,z),(w,.129,.041 if z>1 else .152),trim)
  if door:
   m.cyl((x-(w*.312 if x>0 else -w*.312),-.161,1.224),.032,.884,'Nickel')
   for z in [1.544,.969]:
    m.box((x-(w*.312 if x>0 else -w*.312),-.103,z),(.034,.171,.049),'Nickel')
   m.box((x,depth-.256,1.311),(w-.13,.074,2.423),'Shopfront')
   m.box((x,depth-.35,1.941),(w-.202,.032,.544),'Desk')
  else:
   m.box((x,depth*.781,.517),(w-.039,depth*.368,.869),'Teak')
   m.box((x,depth*.756,1.014),(w-.022,depth*.4,.106),'Portland')
   for z in [1.272,1.887,2.326]:
    m.box((x,depth*.739,z),(w-.158,depth*.344,.056),'Varnish')
    for k in range(5):
     xx=x+w*(k-2)*.138
     v=rd.choice(['Gold','White','Wine','Teal','Patina','Blue steel','Vellum','Lantern red'])
     if not coat:
      m.cyl((xx,depth*.673,z+.121),rd.uniform(.041,.071),rd.uniform(.145,.27),v,8)
      m.cyl((xx,depth*.673,z+.272),.028,.16,v,8)
     else:
      m.box((xx,depth*.691,z+.171),(.128,.274,rd.uniform(.181,.391)),v)
   for z in [1.84,2.271]:m.box((x,depth*.626,z),(w-.244,.061,.046),'Interior light')
  if not j%2:
   m.cyl((x,.431,H-brow-.264),.016,.671,'Blackout',5)
   m.cyl((x,.431,H-brow-.599),.164,.179,'Bronze',10,.059)
   m.ell((x,.431,H-brow-.666),(.112,.11,.086),'Streetlamp',10,6)
 m.box((L*.5,0,(H-brow)*.5),(.132,.163,H-brow),trim)
 m.box((0,-.082,H-brow/2),(L+.081,.32,brow),board)
 m.box((0,-.251,H+.012),(L+.147,.197,.059),trim)
 m.box((0,-.259,H-brow+.026),(L+.118,.216,.042),'Gilt')
 if title:label(title,at(0,-.257,H-brow*.51),min(.78*brow,L*.89/(max(len(title),2)*.71)),sign,gd,rot=(pi/2,0,a),depth=.013)
 if lit:
  o=lightarea('Evening • '+title,at(0,depth*.238,H-.632),at(0,depth*.79,.621),min(193,L*21.09),'ffce92',L*.755,depth*.312)
  o.data.spread=2.413
def newfront():
 m=Mesh()
 c=ch(-9.59,112.455)
 # LiDAR roof elevation at the low entrance ~8.2–8.6 metres AOD. Older photos show the open court.
 shape0=Point(*c[:2]).buffer(29.846,quad_segs=48)
 clip=Polygon([tuple(local(c,CA,x,y)[:2]) for x,y in [(1.05,-25.71),(32,-25.71),(32,25.71),(1.05,25.71)]])
 body=Polygon([tuple(local(c,CA,x,y)[:2]) for x,y in [(3.126,-25.71),(32,-25.71),(32,25.71),(3.126,25.71)]])
 m.prism(shape0.intersection(body),5.079,8.252,'Stone')
 m.prism(shape0.intersection(clip),8.149,8.452,'Portland','Roof lead')
 for y in [-25.299,25.299]:
  m.reset(c,CA);m.box((5.124,y,1.719),(8.291,.55,3.542),'Portland')
 m.reset()
 for y in range(-23,24,2):
  x0=sqrt(28**2-y**2)-.7
  m.beam(local(c,CA,1.1,y,3.382),local(c,CA,x0,y,3.382),.096,.044,'Steel')
 for y in [-21.667,-18.057,-14.457,-11.02,11.023,14.46,18.07,21.667]:
  m.reset(local(c,CA,1.249,y),CA-pi/2)
  m.box((0,.918,1.612),(3.891,1.984,3.23),'Portland')
  for z in grid(.637,3.116,6):m.box((0,-.085,z),(3.879,.043,.025),'Reveals')
  m.box((0,-.124,1.673),(2.66,.089,2.246),'Dressed')
  m.box((0,-.195,1.67),(2.364,.071,2.016),'Window')
  for u in [-.79,0,.79]:m.box((u,-.229,1.67),(.075,.055,2.018),'Bronze')
  m.box((0,-.241,1.645),(2.398,.053,.063),'Bronze')
 for s in [-1,1]:
  m.reset(local(c,CA,1.247,s*24.362),CA-pi/2)
  m.box((0,.937,1.618),(1.99,2.09,3.285),'Portland')
  m.cyl((0,-.221,2.298),.077,1.23,'Bronze',6)
  m.ell((0,-.221,2.977),(.197,.197,.236),'Lamp globe')
  m.box((0,0,3.96),(2.47,1.181,1.616),'Portland')
  m.box((0,0,4.801),(2.75,1.256,.147),'Dressed')
  m.cyl((0,0,12.179),.086,14.86,'Ivory')
  m.ell((0,0,19.631),(.143,.143,.177),'Gilt')
 shop(m,local(c,CA,1.068,0),CA-pi/2,18.876,3.217,'','Post blue','White','Stone',2.32,.477,1)
 m.reset(local(c,CA,1.006,0),CA-pi/2)
 m.box((0,.624,3.878),(18.939,1.463,1.023),'Portland')
 m.box((0,.559,4.451),(19.038,1.669,.171),'Dressed')
 m.box((0,-.151,3.332),(18.917,.284,.079),'Dressed')
 label('SHREK’S ADVENTURE!',local(c,CA,.814,0,3.926),.887,'Dusk',GFRONT,rot=(pi/2,0,CA-pi/2),depth=.056)
 for y in [-1,1]:
  for row in range(3):
   x=1.032+row*.683
   # Keep a continuous public passage between the barriers and the river.
   for q in grid(1.846,8.15,3):
    m.cyl((y*q,-x,.51),.031,1.032,'Nickel')
    m.cyl((y*q,-x,.061),.141,.084,'Rail')
   m.box((y*4.99,-x,.973),(6.29,.014,.057),'Post blue')
 m.reset()
 shop(m,ch(-2.522,210.625),CA-pi/2,9.749,3.788,'ZEN   CAFÉ','Mullion','White','Lantern red',1.902,.636)
 shop(m,ch(-1.926,35.521),CA-pi/2,8.24,3.689,'COUNTY  HALL','Teal','Gold','Inky',1.891,.661)
 m.finish('Queen’s Walk | attraction entrance and display windows',GFRONT)
newfront()

