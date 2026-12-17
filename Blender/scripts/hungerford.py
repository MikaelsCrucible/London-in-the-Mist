# Charing Cross: station approach, six lines narrowing to five, and the bowstring roof at Embankment Place.
GSTA='20   CROSSINGS/24   Charing Cross'
GTRAIN='70   MOTION/70r   Rail services'
for name,hex0,met in [('Marine','334459',.46),('Blue steel II','466171',.36),('Dove','b4bab6',.12),('Oxide','688f89',.47),('Front yellow','ffc522',.11),('Train blue','32487c',.36),('Livery','deded8',.225)]:
 material(name,hex0,.358,met)
 weathered(name,.36,met,.29)
B.objects.remove(B.objects['Charing Cross • six railway tracks'],do_unlink=True)
material('Trackbed','5c5551',.752)
stone('Trackbed','asphalt_02',8.3,.662,.215,False,True,.036)
for name in ['Charing Cross Railway Station','OSM 151744360']:
 if name in B.objects:B.objects.remove(B.objects[name],do_unlink=True)
def rail_deck():
 m=Mesh();m.reset(J0,JA)
 def left(x):return 9.058+max(-x,0)*.026+max(x-356,0)*.131
 def right(x):return 39.45+max((18-x),0)*.24-.044*clamp(x-98,0,65)
 for lo,hi in chain([-74,-21,3,18,98,163,295,353,377,461]):
  m.add([(x,y,z) for z in (9.87,11.89) for x,y in [(lo,left(lo)),(hi,left(hi)),(hi,right(hi)),(lo,right(lo))]],cube,'Rail')
  m.face([(x,y,11.906) for x,y in [(lo,left(lo)),(hi,left(hi)),(hi,right(hi)),(lo,right(lo))]],'Trackbed')
  for bd in [left,right]:
   n=int((hi-lo)/2.278)+1
   for j,(a,b) in enumerate(chain(grid(lo,hi,n))):
    y0=bd(a);y1=bd(b)
    for z in [9.636,12.54,14.94]:m.beam((a,y0,z),(b,y1,z),.506,.442,'Rail')
    for u,v in [(9.633,14.931),(14.931,9.633)]:m.beam((a,y0,u),(b,y1,v),.257,.261,'Rail')
    if j%3==0:
     m.box((a,y0,12.38),(.468,.441,5.538),'Chassis')
     m.box((a,y0,15.17),(.686,.677,.195),'Rail')
     for z in (10.11,12.433,14.464):
      m.box((a,y0,z),(.733,.671,.542),'Rail')
      for d0 in (-.18,.18):m.rod((a+d0,y0-.386,z),(a+d0,y0+.386,z),.048,'Steel',6)
 for x in [6,53.31,100.55,147.76,195.02,242.32,289.62,336.96,-42]:
  for y in [left(x)+2.62,right(x)-2.62]:
   m.cyl((x,y,3.03),2.469,13.03,'Damp',16,1.874)
   for z in [3.66,5.14,7.66,9.05]:m.cyl((x,y,z),2.33,.284,'Chassis',16)
  m.box((x,(left(x)+right(x))*.5,9.461),(3.881,right(x)-left(x)+1.2,.951),'Chassis')
  for y in [left(x),right(x)]:
   m.box((x,y,12.31),(2.131,1.322,5.81),'Rail')
   for z in [11.33,14.79]:m.box((x,y,z),(2.46,1.687,.284),'Chassis')
 # Brick arches beneath the throat at the Royal Festival Hall
 for a,b in chain(grid(353.21,460.71,15)):
  nd=left(a);u=right(a);z=8.419
  m.box(((a+b)/2,(nd+u)*.5,9.019),(b-a+.194,u-nd,2.389),'Brick')
  m.box((a,(nd+u)*.5,6.452),(1.32,u-nd+.147,5.259),'Brick red')
  for y in [nd-.169,u+.186]:
   m.box((a,y,6.235),(1.306,.47,4.376),'Brick')
   m.box((a,y,7.789),(1.479,.871,.332),'Stone')
   m.path([((a+b)*.5+.5*(b-a)*cos(t),y,7.757+1.231*sin(t)) for t in grid(0,pi,12)],.269,'Stock',8)
   m.box(((a+b)/2,y,6.295),(b-a-1.342,.144,3.14),'Inky')
 # Tapered deck following the viaduct toward Waterloo East. Piers stand clear of the main walks.
 xy=[(460,21.1,37.92),(503,19.36,37.64),(538,19.62,37.568),(571,18.826,38.5),(625,18.818,38.37),(669,19.776,39.883),(740,26.013,50.614)]
 for (x,y,u),(a,b,f) in chain(xy):
  m.add([(j,k,z) for z in (9.47,11.881) for j,k in [(x,y),(a,b),(a,f),(x,u)]],cube,'Stone','Rail')
  m.box((x,(y+u)*.5,7.632),(3.012,u-y,5.468),'Brick')
  for v,w in [(y,b),(u,f)]:m.beam((x,v,11.711),(a,w,11.711),.617,2.022,'Brick')
 m.finish('Hungerford • mild steel lattice & brick approach',GH)
rail_deck()
def rails():
 m=Mesh();m.reset(J0,JA)
 ways={i:p for i,t,p in geo['roads'] if t.get('railway')=='rail'}
 def reframe(p):
  a,b=V(p)-J0.xy
  return (a*cos(JA)+b*sin(JA),-a*sin(JA)+b*cos(JA))
 routes={}
 for i in [111789837,111789839,111789840,186930596,186930597,186930598,186930599,186930601,256367743,256367744,256367753,256367754,256367756,256367757,256367760,360591625,360591627,360591628,360591629,360591630,365168071,365168072,385947172,622907352,622907355,622907359,622907362,722695635,722695636,1500297781,1500297782,1585811090,1585811091,1585811097,1585811098]:
  q=sorted(map(reframe,ways[i]));routes[i]=q
  for p0,p1 in chain(q):
   if p0[0]>714 or p1[0]<-146:continue
   p=vec(p0);b=vec(p1);v=b-p;d=Z.cross(v.normalized())
   if b.x>710:b=p+v*((710-p.x)/v.x)
   for a in (-.718,.718):
    m.beam(p+d*a+Z*12.197,b+d*a+Z*12.197,.079,.198,'Steel')
    m.beam(p+d*a+Z*12.139,b+d*a+Z*12.139,.193,.086,'Rail')
   for u in grid(0,1,max(1,round(v.length/1.046)))[:-1]:
    c=p.lerp(b,u);m.box((c.x,c.y,11.981),(.274,2.381,.211),'Walnut',angle(v))
 m.finish('Station throat • OSM alignments and turnouts',GH)
 return routes
trackpts=rails()
def station():
 origin=local(J0,JA,-66.9,36.15);a=JA-.2526
 m=Mesh()
 shape0=buildings[27038418][1].simplify(.341)
 m.prism(shape0,2.6,11.945,'Brick','Rail')
 m.prism(shape0,17.63,21.114,'Dove','Roof lead')
 m.reset(origin,a)
 m.box((-159.71,6.67,18.63),(74.021,61.424,13.36),'Stock')
 for x in (-13,-24,-35,-46,-57,-68,-79,-90,-101):
  for s in [-1,1]:
   m.box((x,s*18.0,26.39),(2.311,.839,34.91),'Portland')
   m.box((x,s*18.0,17.511),(3.111,1.166,.843),'Stone')
 # The front screen is about 52m AOD. The higher arch behind reaches 61m.
 for x,L,w,z0,top in [(-16.21,21.856,18,39.58,52.15),(-42.91,69.61,20.12,46.79,60.83)]:
  def arch(t):return z0+(top-z0)*sqrt(max(0,1-(t/w)**2))
  m.box((x-L/2,0,(z0+20.1)*.5),(L,2*w,z0-20.1),'Marine')
  for lo,hi in chain(grid(-w,w,36)):
   m.add([(xx,y,z) for f in [False,True] for xx,y in [(x-L,lo),(x,lo),(x,hi),(x-L,hi)] for z in [arch(y) if f else z0-.24]],cube,'Oxide')
   m.rod((x-L,lo,arch(lo)+.05),(x,lo,arch(lo)+.05),.075,'Blue steel II',6)
   # Tall windows through both stages of the arch.
   m.face([(x+.05,lo,19.11),(x+.05,hi,19.11),(x+.05,hi,arch(hi)-.292),(x+.05,lo,arch(lo)-.292)],'Glints' if int(lo+.1)%3 else 'Reflect')
   m.box((x+.094,lo,(arch(lo)+20.12)*.5),(.218,.101,arch(lo)-20.12),'Blue steel II')
  for rd,depth,r in [(1,.58,.737),(.932,.79,.262)]:
   m.path([(x+depth,w*rd*cos(t),z0+(top-z0)*rd*sin(t)) for t in grid(0,pi,57)],r,'Oxide',10)
  for h in grid(23.03,z0+2,5):
   m.box((x+.14,0,h),(.91,w*1.972,.229),'Blue steel II')
  for side0 in (-1,1):
   m.beam((x+.67,side0*w*.91,22.14),(x+.66,0,z0+4.654),.46,.49,'Oxide')
   m.beam((x+.61,side0*w*.91,z0+1.461),(x+.626,0,26.735),.34,.31,'Blue steel II')
   z=z0+(1.19 if L<30 else 2.48)
   m.box((x-L/2,side0*21.18,(z+20.25)*.5),(L,9.211,z-20.24),'Marine')
   for e in grid(x-L+.35,x-.35,round(L/1.71)):
    m.box((e,side0*25.791,(z+20.25)*.5),(1.479,.189,z-20.41),'Glints')
    m.box((e+.841,side0*25.926,(z+20.25)*.5),(.19,.44,z-20.302),'Oxide')
   for e in grid(22.78,z,round((z-23.15)/3.71)):
    m.box((x-L/2,side0*25.811,e),(L,.477,.568),'Dove')
   for u in range(6):
    yy=side0*(17.95+u*1.483)
    m.box((x+.083,yy,(z+22)/2),(.471,1.396,z-22),'Office' if u%3 else 'Half blind')
    m.box((x+.239,yy+.683,(z+22)*.5),(.412,.173,z-22),'Oxide')
    m.box((x-.704,yy,z+u*.312),(3.583,1.48,1.316+u*.614),'Oxide')
  for side0 in (-1,1):
   for y in [17.97,25.46]:
    m.box((x+.48,side0*y,(z0+20)*.5),(.921,1.391,z0-17.43),'Oxide')
 # Retained masonry piers, terraces, bowed forward balconies and core towers
 for s in (-1,1):
  for x,y,z,r in [(-38.15,24.784,54.72,4.76),(-98.34,25.4,63.2,5.01)]:
   m.box((x,s*y,(z+11.81)/2),(r*2,r*1.36,z-11.81),'Stone')
   m.cyl((x,s*y,z-1.39),r*.94,3.9,'Oxide',12,2.1)
   for u in grid(20.7,z-3.8,10):m.box((x,s*y,u),(r*2+.4,r*1.423,.46),'Dove')
   for dx in (-1,1):
    m.box((x+dx*2.361,s*(y+r*.69),(21.41+z)/2),(1.929,.33,z-21.41),'Reflect')
  m.box((.24,s*25.842,14.1),(4.378,3.29,24.731),'Brick red')
  for u in [11.84,18.21,24.3,26.25]:m.box((.24,s*25.842,u),(4.715,3.63,.847),'Stone')
  for x,y,z,r in [(-8.974,17.437,28.664,7.08),(-5.194,7.61,24.16,4.78)]:
   m.cyl((x,s*y,(z+19.91)/2),r,z-19.91,'Office',28)
   for h in grid(20.11,z,round((z-20.1)/3)):m.cyl((x,s*y,h),r+.28,.497,'Dove',28)
   for t in ring(24):m.cyl((x+r*cos(t),s*y+r*sin(t),(z+20.1)*.5),.103,z-20,'Steel')
   for h in [.11,.72,1.24]:m.hoop((x,s*y,z+h),r,.048,'Steel',Z,28)
 # Platform canopies and valances
 for y in [-17.34,-10.1,1.545,6.608,14.32,22.86]:
  m.box((-75.013,y,12.513),(88.551,2.33,.863),'Stone')
  m.box((-75.013,y,16.728),(93.95,3.26,.49),'Light grey')
  for x in grid(-119,-31,14):m.box((x,y,16.435),(3.133,.115,.138),'Pod LED')
 m.finish('Embankment Place • double bowstring',GSTA)
station()
if stage>=11:run('railcar')
def coach(cab,tail=False):
 m=Mesh()
 # The front of the driving vehicle is +X. The painted metal shell has a curved, ribbed roof.
 def shell(l,r,ma,v=None,sc=1.):
  q=[(-1.22,.839),(-1.36,.94),(-1.407,1.542),(-1.407,3.16),(-1.339,3.421),(-1.114,3.672),(-.483,3.791),(0,3.814),(.483,3.791),(1.114,3.672),(1.339,3.421),(1.407,3.16),(1.407,1.542),(1.36,.94),(1.22,.839)]
  if stage>=11 and l<0:
   saloon_465(m,cab,tail,q);return
  n=len(q)
  vs=[(l,y,z) for y,z in q]+[(r if not v else r-v*max(0,z-1.74),sc*y,z) for y,z in q]
  m.add(vs,[(j,j+n,(j+1)%n+n,(j+1)%n) for j in range(n)]+[tuple(range(n)),tuple(reversed(range(n,n*2)))],ma)
 shell(-9.879,9.124 if cab else 9.879,'Livery')
 if cab:
  shell(9.12,10.202,'Front yellow',.29,.942)
  for s in (-1,1):
   m.face([(10.193,s*.035,1.831),(10.193,s*1.181,1.831),(9.772,s*1.079,3.276),(9.772,s*.043,3.276)],'Inky')
   m.face([(10.195,s*.131,1.961),(10.195,s*1.051,1.961),(9.819,s*.943,3.224),(9.819,s*.101,3.224)],'Office')
   m.rod((10.226,s*.74,1.92),(10.02,s*.91,2.821),.022,'Rail')
   m.ell((10.191,s*.948,1.243),(.066,.274,.169),'Inky')
   for y in (.854,1.078):m.ell((10.229,s*y,1.247),(.063,.061,.063),'Tail light' if tail else 'Headlight',8,5)
   m.box((10.134,s*.75,.891),(.276,.827,.236),'Rail')
  m.ell((9.827,0,3.401),(.057,.238,.135),'Headlight' if not tail else 'Front yellow')
  m.box((10.271,0,.769),(.316,.551,.302),'Chassis')
  m.box((9.897,0,2.989),(.081,1.02,.297),'Black')
  for k in range(8):m.box((9.91,(k-3.5)*.108,2.942),(.082,.023,.086),'Destination')
 else:m.box((9.973,0,1.94),(.282,1.598,2.421),'Rubber')
 m.box((-9.97,0,1.94),(.279,1.59,2.444),'Rubber')
 for s in (-1,1):
  for yy,zz,w,d,h,ma in [(1.37,1.182,19.41,.093,.394,'Marine'),(1.39,1.469,18.492,.06,.083,'Train blue'),(1.387,3.263,18.564,.044,.055,'Front yellow')]:
   m.box((-.234,s*yy,zz),(w,d,h),ma)
  for x in (-5.463,5.239):
   m.box((x,1.421*s,2.106),(1.91,.067,2.154),'Train blue')
   for j in (-1,1):
    m.box((x+.45*j,s*1.467,2.355),(.619,.069,.911),'Window')
    m.box((x+.829*j,s*1.457,1.744),(.083,.054,.124),'Signal')
   m.box((x,s*1.455,2.078),(.032,.033,2.131),'Rail')
   m.box((x,s*1.385,1.002),(1.86,.343,.148),'Steel')
  for ix,x in enumerate([] if stage>=11 else [-8.399,-7.118,-3.709,-2.243,-.768,.685,2.11,3.514,6.916,8.231]):
   m.box((x,s*1.413,2.387),(1.397,.069,1.231),'Inky')
   m.box((x,s*1.441,2.415),(1.25,.053,1.067),'Office' if ix%4 else 'Curtain')
   m.box((x,s*1.456,2.61),(1.281,.049,.042),'Inky')
   m.box((x+.082,s*1.459,2.871),(1.031,.023,.037),'Pod LED')
  for x in (-6.707,6.707):
   m.box((x,s*1.018,.638),(3.498,.33,.402),'Rail')
   for j in [-1,1]:
    u=x+j*1.254
    m.rod((u,.911*s,.423),(u,.614*s,.423),.423,'Steel',16)
    m.rod((u,1.197*s,.419),(u,.927*s,.419),.181,'Chassis',10)
  m.box((-.38,s*.907,.707),(8.981,.692,.41),'Chassis')
 for x in (-6.84,6.8):
  m.box((x,0,3.834),(3.67,1.697,.146),'Rail')
  for y in (-.539,.539):m.cyl((x,y,3.943),.362,.09,'Inky',14)
  for u in grid(-1.58,1.58,22):m.box((x+u,0,3.976),(.054,1.53,.044),'Steel')
 for y in [-1.11,-.96,.96,1.11]:m.box((-.205,y,3.704),(18.361,.074,.113),'Steel')
 o=m.finish('Networker • '+('DMOS' if cab else 'TSO')+(' rear' if tail else ''),parts)
 o.asset_mark()
 return o
def rolling():
 prototypes=[coach(True),coach(False),coach(True,True)]
 for n,ids in enumerate([[111789837,360591627,1500297781,365168071],[111789839,622907362,722695636,360591630,622907355]]):
  q=[]
  for k in ids:q+=trackpts[k]
  route=LineString(q)
  def at(d):
   p=route.interpolate(max(.012,min(route.length-.015,d))).coords[0]
   return local(J0,JA,*p,12.295)
  def running(t):
   # A gradual pull away and a braking curve, with the train remaining within the laid track.
   t=clamp(t)
   return (21.35+464.77*(.38*t+.62*t*t)) if n==0 else (route.length-15.12-422.11*(1.59*t-.59*t*t))
  for k in range(4):
   typ=0 if k==0 else (2 if k==3 else 1)
   o=clone(prototypes[typ],GTRAIN,(0,0,0))
   if stage>=11:coach_light(o)
   loc=[];rot=[]
   for f in range(1,1594,8):
    d=running((f-1)/1584)+(3-k)*(20.207 if n==0 else -20.207)
    # Each bogie finds a point on the actual curve. Bridge and station use the same world elevation.
    fore,aft=at(d+6.707),at(d-6.707)
    p=(fore+aft)*.5
    a=angle(fore-aft)+pi*((n+(k==3))%2)
    loc.append((f,p));rot.append((f,(0,0,a)))
   tween(o,'location',loc);tween(o,'rotation_euler',rot)
   if typ!=1:label('465 '+('185' if n else '023'),(10.226,0,1.413),.147,'Inky',GTRAIN,rot=(pi/2,0,pi/2),parent=o)
   for side0 in (-1,1):
    label('Southeastern',(-3.141,side0*1.45,1.639),.164,'Train blue',GTRAIN,rot=(pi/2,0,pi if side0>0 else 0),parent=o)
rolling()
log('Networker • two four-car sets   |   Embankment Place, DSM 52 / 61')
