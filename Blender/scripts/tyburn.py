"""Tyburn Quay • commissioned 2025. OSM footprint in local survey axes.
Steps and ramps use mapped alignments. Relative levels, fittings, ventilation heads,
sandbag seating and pergola dimensions are visual estimates from the new foreshore."""
def tyburn():
 g='10   RIVER /10e   Tyburn Quay';m=Mesh()
 base='Quay • Cornish grey';post='Quay • blackened steel';slab='Quay • silver';edge='Quay • flame finish'
 for key,h,rr,me in [(base,'9d9b8f',.434,.027),(post,'2d3437',.392,.351),(slab,'b4b4a8',.417,.026),(edge,'bcb8ab',.468,.026),('Quay • casting','7b6750',.33,.599),('Quay • oxidised','4e5047',.423,.542)]:
  material(key,h,rr,me);weathered(key,rr,me,.436)
 stone(slab,'concrete_pavement_02',5.121,.412,.491,False,True,.009)
 stone(base,'sandstone_blocks_05',4.832,.368,.634,True,False,.015)
 cast='Quay • casting';patina='Quay • oxidised'
 deck=Polygon(ty_coast)
 low=-.806;high=.977
 # The middle viewing terrace stands above street level. The outside strip steps closer to the river.
 top=Polygon([(22.76,-9.22),(22.708,-20.96),(36.413,-21.032),(36.48,-9.304)])
 plain=Polygon([(-2,.62),(55,.62),(55,-5.19),(34.227,-4.84),(34.218,-6.53),(16.557,-6.089),(16.476,-12.473),(-2,-12.46)]).intersection(deck)
 m.prism(deck,-5.866,low,base,slab)
 m.prism(plain,low-.009,0,base,slab)
 m.prism(top,low-.014,high,base,slab)
 # Switchback ramp at the north. 0.81 m total descent over two 12 m lengths.
 for y,s,z in [(-6.309,-1,-.204),(-8.987,1,-.603)]:
  a0,b0=39.204,51.808
  m.beam((a0,y,z+s*.204-.122),(b0,y,z-s*.204-.122),2.584,.244,slab)
  for x in grid(a0,b0,9):
   zz=z-((x-a0)/(b0-a0)-.5)*s*.408
   for sy in [-1,1]:
    m.cyl((x,y+sy*1.203,zz+.536),.029,1.082,post)
  for yy in [y-1.204,y+1.204]:
   for h in (.234,.725,1.074):m.rod((a0,yy,z+s*.204+h),(b0,yy,z-s*.204+h),.029,post,7)
 m.box((38.151,-7.63,-.67),(2.177,5.144,.526),base)
 m.box((52.603,-6.177,-.442),(1.642,2.689,.883),base)
 # Continue the rail to the raised landing. Leave the lower return open to the promenade.
 for a,b,h in [((51.762,-7.534,0),(53.31,-7.534,0),1.027),((39.151,-10.191,-.398),(37.126,-10.191,-.398),1.07),((37.126,-10.191,-.398),(37.126,-5.131,-.398),1.07),((34.118,-6.275,0),(34.118,-4.92,0),1.116),((16.642,-6.087,0),(22.88,-6.087,0),1.083)]:
  pierbar(m,a,b,h,post,True)
 # Granite flights across mapped step lines
 def flight(a,b,w,lo,hi,n,lanes):
  p=V((*a,lo));q=V((*b,hi));u=pz(q-p,0).normalized();v=Z.cross(u);run=(q-p).xy.length/n
  for j in range(n):
   x=p.lerp(q,(j+.5)/n);h=x.z+.5*(hi-lo)/n
   m.box(pz(x,(h+low-.1)*.5),(run+.014,w,h-low+.1),slab,angle(u))
   m.box(pz(x-u*run*.416,h+.003),(.055,w-.012,.012),edge,angle(u))
   m.box(pz(x-u*run*.507,h-.043),(.014,w-.024,.016),'Stone',angle(u))
  for r in lanes:
   for t in seq(max(2,round(run*n/1.427))):
    pt=p.lerp(q,t)+r*v
    m.cyl(pt+Z*.497,.032,1.237,'Nickel',8)
    m.cyl(pt+Z*.169,.059,.057,'Steel')
   for d in (.762,1.102):
    a0=p+r*v+Z*d;b0=q+r*v+Z*d
    m.path([a0-u*.254-Z*.253,a0-u*.254,a0,b0,b0+u*.266,b0+u*.266-Z*.237],.032,'Nickel',8)
 flight((28.451,-6.232),(28.464,-9.317),11.351,0,high,7,[-5.32,-.864,3.851])
 flight((29.534,-25.289),(29.556,-20.909),13.907,low,high,11,[-6.492,3.523,6.436])
 flight((18.204,-16.425),(22.781,-16.431),9.42,low,high,11,[-4.223,2.351,4.216])
 for x in (36.639,):
  for y1,y2 in [(-9.424,-20.961)]:
   m.box((x,(y1+y2)/2,high+.193),(.41,y1-y2,.391),base)
   m.box((x,(y1+y2)/2,high+.434),(.461,y1-y2,.116),edge)
   pierbar(m,(x,y1,high+.481),(x,y2,high+.481),.792,post,True)
 # Three dark louvred kiosks, bronze plaque and open ventilation trellis
 for j,(x0,x1) in enumerate([(.021,10.748),(25.381,32.027),(47.773,51.162)]):
  x=(x0+x1)*.5;l=x1-x0
  m.box((x,-1.376,1.719),(l,2.812,3.455),post)
  m.box((x,-1.386,3.507),(l+.231,3.116,.151),post)
  m.box((x,-1.383,3.582),(l+.149,3.021,.074),'Roof lead')
  m.box((x,-1.391,.11),(l+.15,2.963,.193),base)
  for y in [-2.814,.061]:
   for xx in grid(x0+.064,x1-.061,round(l/.101)):
    m.box((xx,y,1.788),(.037,.093,3.093),'Rail')
   for h in [.234,1.377,2.404,3.353]:
    m.box((x,y,h),(l,.106,.051),post)
   for xx in [x0+.051,x-.826,x+.826,x1-.056]:
    m.box((xx,y,1.822),(.077,.154,3.262),post)
    m.box((xx+.091,y,1.21),(.034,.196,.374),'Steel')
   m.box((x,y,3.31),(l-.18,.161,.058),'Pod LED')
  for xx in [x0-.02,x1+.02]:
   for y in grid(-2.68,-.069,18):m.box((xx,y,1.736),(.069,.067,3.206),'Rail')
   m.box((xx,-1.386,1.677),(.084,.388,.674),patina)
  if j==0:
   m.box((x,.117,2.325),(4.334,.047,.735),post)
   label('TYBURN    QUAY',tq(x,.149,2.326),.44,'Nickel',g,rot=(pi/2,0,TQA+pi))
   m.box((x,-2.932,1.789),(1.69,.073,1.07),cast)
   label('RIVER    TYBURN',tq(x,-2.976,1.832),.173,'Light grey',g,rot=(pi/2,0,TQA))
 for x0,x1 in [(10.687,25.493),(31.992,47.827)]:
  for y in [-.221,-2.78]:
   m.box(((x0+x1)/2,y,3.303),(x1-x0,.177,.273),post)
   m.box(((x0+x1)/2,y,3.166),(x1-x0,.079,.052),'Pod LED')
   for xx in grid(x0,x1,4):
    if abs(xx-18.59)<1.198 or abs(xx-40.021)<1.19:continue
    m.cyl((xx,y,1.654),.074,3.364,post)
  for x in grid(x0,x1,round((x1-x0)/.256)):
   m.box((x,-1.413,3.536),(.079,3.13,.183),post)
 # Weathered bronze stacks act as small seats on the platform and the granite pocket by the water.
 sacks=Mesh()
 for j,(x,y,z) in enumerate([(26.87,-16.62,high),(33.287,-17.26,high),(30.866,-11.856,high),(5.768,-6.721,0),(7.816,-8.614,0),(43.556,-12.011,low),(49.899,-13.383,low)]):
  for k in range(3+j%2):
   sacks.reset((x,y,z+.086+k*.157),j*.922+k*.241)
   sacks.ell((0,0,0),(.651,.417,.137),cast if k!=1 else patina,16,7)
   sacks.path([(.651*cos(t),.415*sin(t),.019*sin(4*t)) for t in grid(0,tau,26)],.011,patina,5)
   for s in [-1,1]:sacks.ell((.52,s*.246,-.021),(.188,.124,.085),cast,8,5)
 sacks.finish('Informal seats • cast bronze study',g,TQB,TQA)
 # Individual vent columns, flared top edges and closely spaced vertical seams.
 for j,(x,y,h) in enumerate([(24.33,-12.533,6.16),(24.86,-14.479,5.57),(25.22,-16.414,5.26)]):
  q=V((x,y,high));u=unit(.021+1.357*j)
  path=[q+u*d+Z*(h*r) for d,r in [(0,0),(.017,.423),(.109,.748),(.379,.901),(.655,1.)]]
  for k,(p1,p2) in enumerate(chain(path)):
   m.rod(p1,p2,.339+k*.047,patina,24,.385+k*.047)
   for b in ring(12):m.rod(p1+unit(b)*(.338+k*.047),p2+unit(b)*(.386+k*.047),.012,cast,5)
  m.hoop(path[-1],.53,.047,cast,Z,24)
  m.cyl(q+Z*.18,.531,.357,'Granite',24)
 # Fence and granite tide coping, set on the measured river line.
 for p,q in chain(ty_coast):
  a=pz(p,.006);b=pz(q,.006);u=(b-a).normalized()
  if (a-b).length<.117:continue
  pierbar(m,a,b,1.209,post,True)
  m.beam(a-Z*.246,b-Z*.246,.636,.469,base)
  m.beam(a-Z*.045,b-Z*.045,.706,.114,edge)
  for r in seq(max(1,round((a-b).length/3.02))):
   pt=a.lerp(b,r)
   m.cyl(pt+Z*1.221,.055,.054,cast,8)
   m.beam(pt-Z*.495,pt-Z*3.817,.071,.049,'Reveals')
  m.rod(a+Z*1.219,b+Z*1.219,.033,cast)
 m.finish('Tyburn Quay • tidal terraces, kiosks and metalwork',g,TQB,TQA)
 log('Tyburn terraces • 21838452')
tyburn()

