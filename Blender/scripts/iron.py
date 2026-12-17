# Westminster Bridge. Ornament studies Wes9_B, Wes10_B and Wes11_B. Hand-built flutes and scrolls.
material('Lantern cap','344147',.267,.591)
material('Rail shadow','344e41',.423,.33)
material('Parapet','83a899',.386,.214)
material('Bell metal','cfa15b',.259,.716)
material('Royal blue','234574',.262,.262)
material('Blood red','a62d2a',.293,.236)
material('English green','15584b',.342,.263)
material('Coat black','222422',.317,.203)
material('Pearl white','e1d5bc',.31,.187)
def triple_lantern(m):
 # Pier rosette, tapering eight sided socket and fluted shaft.
 for z,r,h,r2,ma in [(.046,.416,.111,.414,'Cast'),(.135,.381,.074,.367,'Rib'),(.194,.341,.079,.314,'Mint'),(.527,.327,.596,.257,'Rib'),(.994,.264,.344,.217,'Cast'),(1.181,.225,.076,.249,'Mint'),(1.249,.254,.071,.182,'Rib'),(1.306,.177,.081,.139,'Cast'),(1.44,.139,.193,.116,'Teal'),(1.991,.123,.977,.108,'Cast'),(2.451,.14,.061,.158,'Mint'),(2.514,.162,.089,.226,'Teal'),(2.564,.267,.052,.284,'Mint'),(2.618,.22,.051,.218,'Cast')]:
  m.cyl((0,0,z),r,h,ma,8,r2,s=False,phase=pi/8)
 for a in ring(8,pi/8):
  v=unit(a)
  m.rod(v*.348+Z*.256,v*.251+Z*1.121,.033,'Mint',7)
  m.cyl(v*.247+Z*1.145,.034,.122,'Bell metal',6,.005)
  m.rod(v*.124+Z*1.408,v*.117+Z*2.463,.013,'Mint',6)
  m.cyl(v*.361+Z*.121,.022,.044,'Nickel',6)
  m.hoop(v*.31+Z*.41,.051,.011,'Bell metal',v,14)
  m.rod(v*.267+Z*.418,v*.325+Z*.423,.027,'Bronze',6)
 for z,r,h in [(.229,.339,.022),(.951,.274,.012),(1.298,.185,.021),(1.429,.129,.02),(2.453,.14,.019),(2.649,.218,.019)]:
  m.hoop((0,0,z),r,h,'Gilt',Z,16)
 for a in ring(19):
  v=unit(a)
  m.hoop(v*.218+Z*2.696,.036,.009,'Gilt',v,12,4)
  m.ell(v*.221+Z*2.742,(.015,.014,.019),'Gilt',6,4)
 r=.773;z0=3.406
 for sign in [-1,1]:
  # Four ogee branches around the cast cipher
  for up in [-1,1]:
   centre=V((sign*r,0,z0+up*r))
   def bow(t,h=0,d=0):return centre+V((-sign*cos(t),0,-up*sin(t)))*(r+h)+Y*d
   phases=grid(.054,pi/2-.035,23)
   m.path([bow(k) for k in phases],.056,'Rib',8)
   for side0 in [-1,1]:
    m.path([bow(k,.009,.052*side0) for k in phases],.019,'Parapet',7)
    m.path([bow(k,.047,.022*side0) for k in phases],.015,'Mint',6)
   if up<0:
    for lo,hi in chain(grid(.161,1.437,10)):
     p=bow(lo,-.101);q=bow(hi,-.101)
     h=-(p.lerp(q,.5)-centre).normalized()
     m.path([p.lerp(q,(1-cos(b))/2)-h*.044*sin(b) for b in grid(0,pi,8)],.012,'Gilt')
     m.rod(p-h*.032,p+h*.033,.026,'Gilt',6,.004)
     m.ell(p,(.022,.027,.021),'Gold',7,4)
  v=X*sign*r+Z*z0
  m.cyl(v-Z*.109,.061,.112,'Gilt',8,.101)
  m.ell(v-Z*.171,(.039,.039,.037),'Gold',9,5)
 # Monogram within gilded roundel
 m.hoop((0,0,z0),.318,.017,'Gilt',Y,40)
 for j in [-1,1]:
  m.hoop((0,j*.022,z0),.302,.009,'Bell metal',Y,40)
  quatre(m,0,.023*j,z0,.312,.016,'Gilt',12)
  m.path([(-.107,j*.023,z0+.11),(-.006,j*.023,z0-.11),(.103,j*.023,z0+.11)],.012,'Gilt')
  m.path([(-.097,j*.02,z0-.103),(0,j*.02,z0+.098),(.101,j*.02,z0-.103)],.012,'Gilt')
  m.box((0,j*.016,z0-.024),(.14,.032,.023),'Gilt')
  for x in [-.109,.109]:
   for z in [-.106,.106]:m.box((x,j*.022,z0+z),(.069,.024,.015),'Gilt')
 # Three cast frames, foot cage, flaring mullions, ribbed domes, crosses and finials.
 for dx in [-r,0,r]:
  p=V((dx,0,z0+(.726 if dx==0 else .015)))
  for z,h,rad,r0,ma in [(-.021,.087,.081,.122,'Cast'),(.019,.032,.137,.122,'Mint'),(.064,.042,.101,.092,'Rib'),(.237,.029,.205,.209,'Lantern cap'),(.514,.543,.193,.254,'Streetlamp'),(.79,.038,.25,.279,'Lantern cap'),(.824,.023,.284,.267,'Bronze')]:
   m.cyl(p+Z*z,rad,h,ma,8,r0,s=False,phase=pi/8)
  for a in ring(8,pi/8):
   v=unit(a);w=Z.cross(v)
   m.path([p+v*(.069+.141*t**2)+Z*(.066+.173*t) for t in seq(8)],.011,'Lantern cap')
   m.rod(p+v*.198+Z*.219,p+v*.263+Z*.788,.012,'Lantern cap',7)
   m.ell(p+v*.201+Z*.227,(.021,.021,.024),'Lantern cap',7,5)
   b=unit(a+pi/8);d=Z.cross(b)
   m.path([p+b*(.232+.008*sin(t))+d*.094*cos(t)+Z*(.702+.074*sin(t)) for t in grid(0,pi,9)],.01,'Lantern cap',5)
   m.path([p+v*(.263-.217*(1-cos(t*pi/2))**.5)+Z*(.831+.251*(t**1.47)) for t in seq(10)],.012,'Lantern cap')
  for z0a,z1a,r0,r1 in [(.831,.891,.267,.239),(.891,.972,.239,.112),(.972,1.042,.112,.065),(1.042,1.098,.065,.052)]:
   m.cyl(p+Z*(z0a+z1a)/2,r0,z1a-z0a,'Lantern cap',24,r1)
  for a in ring(32):
   v=unit(a)
   m.ell(p+v*.259+Z*.853,(.018,.018,.026),'Gilt',7,4)
  for z,r0,r1,h in [(1.089,.078,.064,.051),(1.137,.057,.042,.052),(1.221,.052,.022,.114),(1.323,.031,.029,.103)]:
   m.cyl(p+Z*z,r0,h,'Gilt',8,r1)
  m.hoop(p+Z*1.142,.051,.009,'Gold',Z,12)
  m.ell(p+Z*1.36,(.034,.035,.054),'Gilt',7,6)
  for d in ring(4):
   v=unit(d)
   m.rod(p+Z*1.274,p+Z*1.274+v*.059,.024,'Gilt',7,.032)
   m.ell(p+Z*1.273+v*.057,(.029,.026,.025),'Bell metal',6,4)
gothic_lamp=triple_lantern


def heraldry(m,x,y,z,s):
 # Escutcheons on quatrefoil ironwork. Three old armorial colour schemes repeat at the haunches.
 v=V((x,y,z));dir=Y*s
 off=int(round(abs(x*.626)))%3
 for r,k in [(.784,'Rib'),(.836,'Mint'),(.892,'Teal')]:
  m.hoop(v+dir*.073,r,.044,k,Y,36,6)
 for a in ring(4):
  u=V((sin(a),0,cos(a)));at=v+u*.399+dir*.121
  m.hoop(at,.345,.069,'Mint',Y,24,6)
  m.hoop(at+dir*.053,.321,.019,'Parapet',Y,22,6)
  m.rod(v+dir*.047,v+u*.307+dir*.151,.052,'Rib',6)
 contour=[(0,.613),(.102,.57),(.229,.561),(.349,.587),(.423,.439),(.383,.326),(.348,.099),(.349,-.037),(.367,-.175),(.414,-.292),(.311,-.379),(.201,-.408),(.143,-.518),(.052,-.598),(0,-.62)]
 outline=contour+[(-a,b) for a,b in reversed(contour[1:-1])]
 def p(h,k,d):return v+X*h+Z*k+dir*d
 q=[p(a,b,.236) for a,b in outline]
 m.add([p0-dir*.123 for p0 in q]+q,side(len(q)),'Bronze')
 m.face(q,'Bell metal')
 m.face([p0-dir*.123 for p0 in reversed(q)],'Bronze')
 for d in [.187,.243]:m.path([p(a,b,d) for a,b in outline+[outline[0]]],.022,'Gilt',6)
 for side0 in [-1,1]:
  for up in [-1,1]:
   clip=Polygon(outline).buffer(-.039).intersection(rect(.008 if side0==1 else -.471,.012 if up==1 else -.648,.471 if side0==1 else -.008,.627 if up==1 else -.012))
   gu=off==2
   color='Coat black' if gu else ('English green' if side0*up>0 else 'Blood red') if off==1 else 'Royal blue' if side0<0 and up<0 else 'Blood red'
   for poly in polys(clip):m.face([p(a,b,.257) for a,b in list(poly.exterior.coords)[:-1]],color)
   h0=side0*.173
   if gu and up*side0<0 or off==1 and up*side0>0:
    for j in range(3):
     z0=up*(.071+j*.136);x0=h0-(.021*side0 if up<0 and j==2 else 0)
     m.box(p(x0,z0,.274),(.211 if up<0 and j==2 else .278,.032,.064),'Pearl white')
   elif not off and up<0 and side0<0:
    m.path([p(a,b,.283) for a,b in [(-.271,-.076),(-.102,-.121),(-.077,-.392),(-.279,-.228),(-.271,-.076)]],.014,'Gilt')
    for j in range(5):m.rod(p(-.23+j*.025,-.103,.278),p(-.23+j*.025,-.25-j*.021,.279),.006,'Pearl white',4)
   elif up*side0<0:
    # miniature raised heraldic beasts
    h=up*.253
    m.path([p(h0+.013,h+.116,.288),p(h0-.077,h+.054,.288),p(h0-.011,h-.016,.286),p(h0+.071,h-.142,.289)],.022,'Bell metal',7)
    for k in [-1,1]:
     m.path([p(h0+.013,h+.012,.291),p(h0+k*.081,h+.081,.287),p(h0+k*.098,h+.133,.287)],.012,'Gilt')
     m.path([p(h0+.025,h-.06,.283),p(h0+k*.061,h-.096,.283),p(h0+k*.093,h-.143,.28)],.013,'Gilt')
    m.ell(p(h0-.011,h+.129,.297),(.052,.032,.047),'Gilt',7,4)
   else:
    for j in range(3):
     h=up*(.095+.145*j);hx=h0 if j<2 or up>0 else h0*.86
     m.ell(p(hx,h,.281),(.082,.021,.023),'Bell metal',9,4)
     m.ell(p(hx-.077,h+.031,.287),(.036,.031,.041),'Gilt',7,4)
     for a in [-.046,.049]:m.rod(p(hx+a,h,.282),p(hx+a-.034,h-.041,.281),.013,'Gilt',6)
     m.path([p(hx+.054,h,.282),p(hx+.099,h+.024,.282),p(hx+.082,h+.053,.282)],.011,'Gilt')
plate=heraldry
def filigree(width):
 m=Mesh();w=width
 # Cast mass, recessed inner flange and three bubble mouldings around each cut-through.
 discs=[Point(dx,dz).buffer(.12,quad_segs=9) for dx,dz in [(.107,-.063),(-.107,-.063),(0,.094)]]
 aperture=Polygon(sh.union_all(discs).exterior)
 g=rect(-w*.5,-.243,w*.5,.243).difference(aperture)
 m.prism(g,-.073,.073,'Mint')
 for s in [-1,1]:
  for l,d,r,ma in [(aperture,0,.014,'Rib'),(aperture.buffer(.012,quad_segs=2),.008,.009,'Parapet')]:
   m.path([(x,z,(.078+d)*s) for x,z in l.exterior.simplify(.0047).coords],r,ma,5)
  for x in (-.241,.241):
   m.path([(x-.024,-.206,.076*s),(x*.886,0,.081*s),(x+.013,.216,.078*s)],.011,'Rib',5)
 m.v=[(x,-z,y) for x,y,z in m.v]
 return m
trefoil=filigree

def haunch(m,x,d,s,w,az):
 def low(v):return az(v)+.74
 def high0(v):return WZ(v)-.996
 u=[x+d*q for q in grid(.033,w*.879,99) if low(x+d*q)<high0(x+d*q)-.01]
 if len(u)<6:return
 g=Polygon([(v,low(v)) for v in u]+[(v,high0(v)) for v in reversed(u)])
 # Cast spandrel plate with trefoil apertures, retaining an edge for the beaded mouldings.
 off=1.131;count=0
 while off<abs(u[-1]-x)-.144:
  xx=x+d*off;h=high0(xx)-low(xx)
  if h<.257:break
  rr=.838 if not count else min(.615,h*.429)
  zz=WZ(x)-2.02 if not count else (high0(xx)+low(xx))*.5
  hole=sh.union_all([Point(xx+rr*.485*cos(t),zz+rr*.485*sin(t)).buffer(rr*.363,quad_segs=6) for t in ring(4)])
  hole=Polygon(hole.exterior)
  g=g-hole
  if count:
   m.hoop((xx,12.916*s,zz),rr,.038,'Mint',Y,24)
   m.hoop((xx,12.931*s,zz),rr-.048,.011,'Parapet',Y,24,5)
   for q in hole.exterior.coords[:1]:
    m.path([(jx,12.949*s,jz) for jx,jz in hole.exterior.coords],.022,'Rib',6)
  else:
   heraldry(m,xx,s*12.932,zz,s)
   cx=x+.382*d;cz=low(cx)+(zz-low(cx)-.126)*.52;cr=min(.276,(zz-low(cx)-.126)*.354)
   if cr>.105:
    g=g-Point(cx,cz).buffer(cr,quad_segs=7)
    m.hoop((cx,s*12.919,cz),cr,.04,'Mint',Y,18)
  off+=rr+min(.625,max(.101,(high0(xx+d*(rr+.516))-low(xx+d*(rr+.516)))*.401))+.067
  count+=1
 mesh=Mesh();mesh.prism(g,-.066,.066,'Mint')
 m.add([(a,s*12.839-c,b) for a,b,c in mesh.v],mesh.f,'Mint')
 for yy,dist,r,ma in [(12.914,.016,.036,'Cast'),(12.931,.108,.013,'Parapet')]:
  m.path([(v,yy*s,low(v)+dist) for v in u],r,ma)
  m.path([(v,yy*s,high0(v)-dist) for v in u],r,ma)
 m.rod((x,12.877*s,low(x)),(x,12.877*s,high0(x)),.087,'Rib')

