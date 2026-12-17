"""London Eye • rim service gear and laminated observation cabin assembly.
The shop drawing dimensions are estimates from oblique photographs. The keel and
cab handrails follow the level pod, the rail loom and bearing saddles follow the rotor.
"""
def capsule_fit():
 gp='40   LONDON EYE/43   Stabilised capsules'
 m=Mesh()
 def p(x,a,d=0):
  r=2.03*sqrt(max(.0001,1-(max(abs(x)-1.35,0)/2.92)**2))+d
  return V((x,r*cos(a),r*sin(a)))
 def seam(x0,x1,a0,a1):
  # Radiused removable access panel. Each joint follows the barrel.
  pts=[]
  for x,a,r in [(x1-.065,a1-.034,0),(x0+.065,a1-.034,pi/2),(x0+.065,a0+.034,pi),(x1-.065,a0+.034,pi*1.5)]:
   pts.extend(p(x+.065*cos(t),a+.034*sin(t),.011) for t in grid(r,r+pi/2,3))
  m.path(pts+[pts[0]],.0091,'Inky',5)
  for x in [x0+.052,x1-.052]:
   for a in grid(a0+.073,a1-.073,4):
    m.rod(p(x,a),p(x,a,.017),.015,'Nickel',6)
 seam(-1.092,1.092,-2.06,-1.081)
 for s in [-1,1]:
  seam(*sorted((s*1.48,s*2.905)),-1.983,-1.168)
  # The dark grille slots sit just under the weather seal.
  for side in [-1,1]:
   a=-.688 if side==1 else pi+.688
   aa=-.584 if side==1 else pi+.584
   xs=grid(0,4.244,27)
   for da,th,ma in [(0,.048,'Chassis'),(.021,.027,'Nickel'),(.042,.015,'Inky')]:
    m.path([p(s*x,aa+side*da,.026) for x in xs],th,ma,6)
   for j in range(14):
    x=.136+j*.251
    if abs(x-1.28)<.162:continue
    m.beam(p(s*(x-.113),a,.002),p(s*(x+.113),a,.002),.066,.076,'Steel')
    m.rod(p(s*(x-.103),a,.027),p(s*(x+.103),a,.027),.029,'Black',7)
   for x in [0,2.68,3.553]:
    for h in [0,aa]:
     h=h if h else pi if side<0 else 0
     m.rod(p(s*x,h,.023),p(s*x,h,.073),.058,'Nickel',12)
     m.rod(p(s*x,h,.07),p(s*x,h,.078),.025,'Steel',6)
   # Interior rail with return at doorway
   q=[V((s*x,side*y,-.138)) for x,y in [(0,1.866),(1.43,1.862),(1.83,1.828),(2.39,1.715),(2.85,1.586),(3.22,1.384),(3.495,1.192),(3.72,.852)]]
   m.path(q+[q[-1]-Z*.691],.031,'Nickel',8)
   for j in [1,4,6]:
    m.rod(q[j],q[j]+Y*side*.159,.019,'Chassis',6)
   # Laminated door glazing with a pair of stainless handles
   def end(y,z):return V((s*(1.35+2.92*sqrt(max(.0001,1-(y*y+z*z)/4.12))),y,z))
   m.path([end(0,z) for z in grid(-1.046,1.25,20)],.024,'Inky',6)
   m.path([end(.11*side,z)-X*s*.085 for z in grid(-.311,.251,6)],.021,'Nickel',7)
   for z in (-.301,.247):
    at=end(.11*side,z);m.rod(at,at-X*s*.099,.029,'Chassis')
   for y in grid(.173,.626,6):
    at=end(side*y,-.314)
    m.rod(at-X*s*.029,at+X*s*.014,.019,'Ivory',8)
  # Two non-slip boarding tongues, transverse grooves and warning band
  for j in range(12):
   m.box(((3.492+.061*j)*s,0,-1.001),(.019,1.453,.009),'Anti-slip')
  m.box((4.156*s,0,-1.001),(.035,1.523,.011),'Warning')
  for j in range(6):
   m.box((.57*s,(j-2.5)*.045,-2.031),(.64,.028,.014),'Inky')
  for y in (-.322,.322):
   m.box((s*.849,y,1.893),(1.668,.128,.083),'Chassis')
   for j in range(30):m.box((s*(.069+.052*j),y,1.846),(.033,.099,.014),'Inky')
  for x in (-1.425,-.46,.46,1.425):
   m.cyl((x,s*.465,1.874),.065,.047,'Ivory',12)
   m.cyl((x,s*.465,1.845),.042,.017,'Pod LED',12)
  # Stainless saddles, backing nuts and hinge plates on each yoke
  for a in ring(24):
   at=p(s*1.286,a,.145)
   m.rod(at+X*s*.068,at+X*s*.134,.047,'Nickel',8)
   m.rod(at+X*s*.131,at+X*s*.149,.026,'Steel',6)
 for i in range(32):
  key='%02d'%(i+1 if i<12 else i+2)
  pod=B.objects['Capsule '+key]
  if not i:
   trim=m.finish('Car fittings '+key,gp,parent=pod)
  else:
   dup=clone(trim,gp,(0,0,0),parent=pod);dup.name='Car fittings '+key
capsule_fit()


def wheel_service():
 rotor=B.objects['Rotor | 30 minutes per turn']
 base=B.objects['EYE • survey spindle axis']
 m=Mesh()
 def p(t,r,x=0):return V((x,r*sin(t),r*cos(t)))
 for j,t in enumerate(ring(160)):
  r=p(t,1);t2=t+tau/160;u=p(t+pi/2,1)
  # Clipped multicore runs at the inner chord
  for x in (-.192,-.064,.064,.192):
   m.rod(p(t,56.643,x),p(t2,56.643,x),.042,'Steel' if abs(x)<.071 else 'Ivory',6)
  m.rod(p(t,56.634,-.274),p(t,56.634,.274),.066,'Chassis',6)
  for sign in (-1,1):
   q=p(t,59.789,sign*1.279)
   m.rod(q-.133*u,q+.133*u,.239,'Ivory',10)
   m.rod(q-.31*r,q-.102*r,.124,'Enamel',9,.168)
   if j%5==0:
    at=q+r*.673
    m.rod(at-.167*u,at+.167*u,.159,'Nickel',12)
    m.rod(at-.221*u,at+.221*u,.082,'Chassis',10)
    for dx in [-1,1]:
     m.rod(at+dx*.149*u-r*.1,at+dx*.128*u+r*.235,.069,'Ivory',8)
     m.rod(at+dx*.193*u+r*.12,at+dx*.103*u+r*.12,.069,'Nickel',6)
    m.rod(at+r*.174-X*.161,at+r*.174+X*.161,.114,'Chassis',10)
   # Paired tension fork pins around the main cable sockets
   if j%5==0:
    w=p(t,56.823)
    for xx in [.268,.366]:
     m.rod(w+X*sign*xx-r*.192,w+X*sign*xx+r*.165,.062,'Ivory')
    m.rod(w+X*sign*.156,w+X*sign*.489,.112,'Nickel',10)
    m.rod(w+X*sign*.488,w+X*sign*.533,.073,'Steel',6)
 m.finish('Pin clamps, saddles and four cable runs','40   LONDON EYE/42   Driven ring',parent=rotor)
 m=Mesh()
 for sign in [-1,1]:
  foot=V((30.42,sign*14.72,-68.61));top=V((12.49,sign*.73,-.12))
  d=(top-foot).normalized();u=d.cross(X).normalized();v=d.cross(u).normalized()
  # Level steel bearing seats socketed in concrete
  for s in [-1,1]:
   at=foot+Y*s*2.029
   m.rod(at,at+Y*s*.101,.746,'Nickel',28)
   m.rod(at+Y*s*.107,at+Y*s*.134,.424,'Steel',24)
   m.rod(at+Y*s*.143,at+Y*s*.186,.221,'Ivory',12)
   for a in ring(16):
    pos=at+(X*cos(a)+Z*sin(a))*.591
    m.rod(pos+Y*s*.091,pos+Y*s*.17,.049,'Chassis',6)
   m.box(foot+Y*s*1.774-Z*1.107,(2.829,1.443,.245),'Nickel')
   for x in grid(-1.231,1.231,6):
    at=foot+Y*s*2.325+X*x-Z*.976
    m.cyl(at,.103,.084,'Steel',12)
    m.cyl(at+Z*.084,.081,.136,'Chassis',6)
    m.cyl(at+Z*.171,.042,.087,'Nickel',10)
  for f in [.036,.24,.47,.72,.938]:
   cen=foot.lerp(top,f)
   for h in [.003,.175]:m.hoop(cen+d*h,1.358+.28*f,.014,'Steel',d,48,5)
   for a in ring(24):
    at=cen+(u*cos(a)+v*sin(a))*(1.319+.28*f)
    m.rod(at-.037*d,at+.261*d,.036,'Ivory',6)
  # Backstay anchorage plates, yoke and retainer
  for j in range(4):
   q=V((58.6+.43*j,sign*(5.46+j*.36),-69.71));h=V((14.71,sign*(.54+j*.19),-.44));w=(h-q).normalized()
   for dst,rad,ma in [(.91,.214,'Steel'),(1.05,.175,'Ivory'),(2.31,.155,'Nickel'),(2.501,.12,'Cable')]:
    m.rod(q+w*dst,q+w*(dst+.114),rad,ma,12)
   m.rod(q+w*.661-X*.167,q+w*.661+X*.167,.095,'Nickel',10)
  for x in grid(8.331,16.241,12):
   m.box((x,sign*2.95,-3.668),(.099,.717,.258),'Enamel')
   m.cyl((x,sign*3.23,-3.813),.077,.069,'Rim LEDs',10)
 m.finish('Erection joints • king pins and anchor bolts','40   LONDON EYE/41   Spindle & A frame',parent=base)
if stage<13:wheel_service()
log('Eye • 32 sets of fittings, saddle pins and access hatches')

