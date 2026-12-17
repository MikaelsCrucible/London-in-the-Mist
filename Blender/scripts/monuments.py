# Public realm, the Cenotaph, stylised bronze silhouettes and Parliament Square planting
for k,h in [('Basalt','62615d'),('Monument','625348'),('Black bronze','443e34'),('Acanthus','394635'),('Claret','9b1e26'),('Poppy','a52a24')]:
 material(k,h,.446,.21)
weathered('Basalt',.48,.044);weathered('Black bronze',.351,.616)
def cenotaph():
 p=V((-340.938,-142.129,5.195));a=-.028
 m=Mesh();m.reset(p,a)
 for z,w,d,h,k in [(.097,6,8,.193,'Granite'),(.261,5.41,7.37,.187,'Stone'),(.423,4.847,6.92,.179,'Granite'),(.641,4.276,6.278,.313,'Portland'),(1.358,3.756,5.78,1.218,'Portland'),(2.019,3.873,5.903,.167,'Stone'),(9.042,3.137,5.201,.22,'Portland'),(9.343,2.591,4.629,.424,'Portland'),(9.657,2.551,4.583,.306,'Portland'),(10.369,2.119,4.121,1.144,'Portland'),(10.977,2.277,4.361,.176,'Dressed')]:
  m.box((0,0,z),(w,d,h),k)
 pyramid(m,0,0,2.023,9.005,3.642,5.697,3.118,5.174,'Portland')
 for j in range(10):
  z=j*.681+2.363;w=3.648-.52*(z-2)/7
  m.box((0,0,z),(w+.008,w+2.056,.0125),'Stone')
 for s in [-1,1]:
  m.reset(p,a+(pi if s>0 else 0))
  o=V((0,-2.732,7.146));m.hoop(o,.674,.114,'Stone',Y,28)
  for ang in ring(48):
   q=V((cos(ang),0,sin(ang)));d=V((-sin(ang),0,cos(ang)))
   m.rod(o+q*.671,o+q*.803+d*.148,.084,'Dressed',6,.017)
   m.rod(o+q*.721,o+q*.609+d*.115,.073,'Dressed',6,.018)
  for j,txt in enumerate(['THE','GLORIOUS','DEAD']):
   label(txt,m.at((0,-2.807-j*.013,4.186-j*.321)),.25,'Bronze',GSTAT,rot=(pi/2,0,a+(pi if s>0 else 0)),depth=.006)
  for x in grid(-1.583,1.583,6):
   p0=V((x,-3.321,.842));m.hoop(p0,.277,.077,'Acanthus',Y,19)
   for b in ring(14):
    q=p0+V((.271*cos(b),-.067,.273*sin(b)))
    m.ell(q,(.069,.026,.069),'Poppy',7,4)
    m.ell(q-Y*.021,(.023,.012,.021),'Black',6,3)
  for j,y in enumerate([-1.379,0,1.379]):
   m.rod((1.849,y,2.023),(2.041,y,7.569),.036,'Bronze',9)
   m.ell((2.041,y,7.602),(.063,.063,.083),'Gold')
   for f in range(14):
    for u in range(5):
     def q(t,v):
      return (2.03+t*.628+v*.233+.068*sin(t*13+v*3+j),y+v*.544+.111*sin(t*4+j),7.327-t*4.986-v*1.441+.057*sin(t*6+v*5))
     ma='Jack red' if u==2 else 'Cotton' if u in [1,3] else ['Jack blue','Jack red','Cotton'][j]
     m.add([q(l/14,k/5) for l,k in [(f,u),(f+1,u),(f+1,u+1),(f,u+1)]],[(0,1,2,3)],ma,True)
 m.finish('Whitehall • Cenotaph, carved wreaths and colours',GSTAT)
def civic_bronze(j):
 m=Mesh();dark='Black bronze'
 # Small non-portrait bronze studies. Mantles, coat tails and groups of folds.
 def section(p,z,w,d,a=0):
  return [V((p[0]+cos(t)*w,p[1]+sin(t)*d,z)) for t in ring(14,a)]
 def vertical(sections,ma):
  n=len(sections[0]);v=sum(sections,[]);f=[tuple(i+k*n for i in t) for k in range(len(sections)-1) for t in side(n)]
  m.add(v,f,ma,True)
 for s in [-1,1]:
  q=V((.154*s,.147*s,.081))
  m.ell(q+X*.092,(.177,.097,.083),dark)
  m.rod(q,q*.52+Z*.633,.077,dark,10,.111)
  m.rod(q*.52+Z*.533,V((0,.127*s,1.102)),.103,dark,10,.132)
  elbow=V((.034+s*.107,.283*s,1.341))
  hand=V((.235,.221*s,1.279)) if j%2 or s==1 else V((.029,.291*s,.922))
  if j==2 and s>0:elbow.z=1.457;hand.z=1.746;hand.x=.373
  m.rod(elbow,hand,.083,dark,12,.059);m.ell(hand,(.057,.058,.098),dark)
  m.rod((0,.206*s,1.668),elbow,.106,dark,12,.079)
  m.ell((0,.212*s,1.662),(.109,.106,.112),dark)
  m.ell(elbow,(.086,.086,.084),dark)
  if j==0 and s==1:m.rod(hand,hand-Z*1.244,.017,'Bronze',7)
 low=[.57,.914,.752,.941][j]
 vertical([section((-.079,0),low,.251,.351),section((-.024,0),1.092,.173,.222),section((0,0),1.369,.159,.207),section((-.011,0),1.613,.184,.269),section((0,0),1.723,.143,.242),section((.016,0),1.776,.086,.135)],dark)
 for k in range(11):
  a=k*tau/11
  m.beam((-.079+.247*cos(a),.349*sin(a),low),(-.013+.162*cos(a),.214*sin(a),1.288),.028,.024,'Monument')
 m.cyl((.024,0,1.814),.086,.213,dark)
 m.ell((.041,-.024*j,1.944),(.115,.107,.152),dark,14,9)
 m.ell((.009,-.023*j,1.992),(.13,.119,.123),dark,11,7)
 m.ell((.152,-.022*j,1.925),(.032,.019,.038),dark,8,6)
 m.box((0,0,.023),(.796,.749,.091),dark)
 return asset(m,'Bronze studies %02d'%j)
def squaremonuments():
 m=Mesh();protos=[civic_bronze(k) for k in range(4)]
 points=[(-359.294,-346.975),(-390.831,-345.101),(-419.667,-354.551),(-414.627,-395.171),(-375.09,-346.055),(-419.052,-371.249),(-418.015,-387.891),(-404.229,-340.993),(-412.328,-367.794),(-418.581,-379.36)]
 for j,(x,y) in enumerate(points):
  p=V((x,y,5.136));a=.073 if x<-411 else -.983
  m.reset(p,a);h=[2.21,2.286,2.993,.971,1.83,2.741,2.966,2.486,1.189,1.412][j]
  for z,w,d,t,ma in [(.118,2.128,2.262,.238,'Granite'),(.306,1.911,1.956,.166,'Stone'),(h*.51+.166,1.304,1.493,h-.274,'Stone' if j%3 else 'Basalt'),(h-.064,1.472,1.678,.127,'Granite'),(h+.07,1.589,1.753,.157,'Stone')]:
   m.box((0,0,z),(w,d,t),ma)
  m.box((.669,0,h*.653),(.038,.681,.473 if h>1.44 else .243),'Monument')
  scatter(protos[j%4],p+Z*(h+.167),a,1.414 if j==0 else 1.268 if j%2 else 1.164,GSTAT)
 m.finish('Parliament Square • measured plinth positions',GSTAT)
 # low seat wall round lawn
 m=Mesh()
 g=next(g for i,t,g in geo['zones'] if i==59683579)
 for f in polys(g.simplify(.261)):
  for a,b in chain(list(f.exterior.coords)):
   p=pz(a,5.213);q=pz(b,5.213)
   if (p-q).length<.224:continue
   m.beam(p,q,.236,.141,'Granite')
   m.beam(p+Z*.083,q+Z*.083,.268,.061,'Stone')
 m.finish('Parliament • lawn kerb',GSTAT)
cenotaph();squaremonuments()

