# Upper reaches from Hungerford • block silhouettes with physically separate verticals and roof decks.
# Sources and footprint numbers are described in the survey register. Curtain wall bay depths are estimates.
def south_horizon(i,shape,m,h):
 if i not in (24553530,111633682,15894173,540215911,540215912,1123025793,184057015,1052491830,1052491831,1184563649,1175607965):return False
 p=centre(shape)
 silk='Beyond • Milk';smoke='Beyond • Sky';shadow='Beyond • Lead'
 def crown(g,b,t,ma,rim=None):
  if not g.is_empty:m.prism(g,b,t,ma,rim or 'Slate')
 def band(g,z,d=.191,dep=.27,ma='Nickel'):
  q=g.buffer(dep,quad_segs=1,join_style=2,mitre_limit=1.46)
  if not q.is_empty:m.prism(q,z-d,z,ma)
 def fins(g,b,t,w=.18,step=3.68,ma='Steel',depth=.304):
  for poly in polys(g):
   for q1,q2 in chain(list(orient(poly).exterior.coords)):
    d=vec(q2)-vec(q1);n=max(1,round(d.length/step))
    if d.length<1.6:continue
    a=angle(d)
    for j in range(n):
     q=vec(q1)+d*(j/n)
     m.box(pz(q,(b+t)*.5),(w,depth,t-b),ma,a)
 def mass(g,b,t,n,ma,trim,d=.184,dep=.21,step=3.8,w=.144):
  crown(g,b,t,ma)
  for z in grid(b,t,n)[1:]:band(g,z,d,dep,trim)
  fins(g,b,t,w,step,trim,dep*2+.094)
  band(g,t+.56,.569,dep*.466,'Roof lead')
 def mast(x,y,z,h0):
  m.cyl((x,y,z+.5*h0),.163,h0,'Steel',7)
  m.cyl((x,y,z+h0),.232,.34,'Tail light',8)
 if i==111633682:
  # Do not extrude the overlapping hall to the 115 m median of the shared footprint.
  crown(shape,-.1,16.06,'Beyond • Stone');band(shape,16.12,.44,.39,'Portland')
  q=shape.intersection(rect(-319,-1354,-286,-1332)).buffer(-1.687,join_style=2)
  crown(q,15.92,22.247,'Beyond • Ivory');band(q,22.319,.28,.389,'Slate')
 elif i==24553530:
  # Bowed vertical strips, metal spandrels and the recessed upper plant floor
  outline=buildings[i][1].simplify(.227)
  sides=list(orient(outline).exterior.coords);rows=[]
  for a,b in chain(sides):
   v=vec(b)-vec(a);length=v.length;d=v.normalized()
   amp=.521 if length>10 else .064
   for j in range(max(1,round(length/2.134))):
    r=j/max(1,round(length/2.134))
    q=vec(a)+v*r+d.cross(Z)*amp*sin(pi*r)
    rows.append(q.xy[:])
  g=Polygon(rows)
  if not g.is_valid:g=outline
  mass(g,7.91,115.72,30,shadow,'Nickel',.371,.154,2.183,.171)
  band(g,116.637,.953,.269,'Steel')
  g1=g.buffer(-2.952,join_style=2).simplify(.538)
  crown(g1,116,121,'Beyond • Stone');band(g1,121.467,.531,.192,'Nickel')
  for x in [-303.38,-293.12]:
   m.box((x,-1301.374,121.54),(3.319,7.691,1.386),'Slate')
  mast(-292,-1307,121,3.45)
 elif i==184057015:
  # Circular glass drum • five perimeter winter garden bays and a setback lantern.
  c=V((p.x,p.y,0));top=186.4
  m.cyl(c+Z*84.871,15.77,169.781,smoke,34)
  for z in grid(6,170.146,49):
   m.cyl(c+Z*z,15.978,.214,'Steel',34)
  for t in ring(5,.363):
   q=c+unit(t)*14.678;u=unit(t+pi/2)
   m.box(q+Z*88,(5.126,7.027,163.28),silk,t)
   for k in [-1,1]:m.box(q+Z*88+u*(3.642*k),(5.679,.296,166.188),'Portland',t)
   for z in grid(9,169.682,24):m.box(q+Z*z,(5.631,7.18,.263),'Nickel',t)
  shaft(m,c,[(169.,15.978),(173.682,15.138),(178.8,10.784),(180.,8.19),(185.82,7.893)],shadow,32)
  for t in ring(20):
   m.beam(c+unit(t)*15.666+Z*169,c+unit(t)*8.137+Z*183,.274,.338,'Steel')
  m.cyl(c+Z*186.17,8.171,.234,'Nickel',24)
 elif i==1184563649:
  # KPF • articulated main tower, south block and terrace link.
  body=shape.intersection(rect(-250,-2226,-157,-2189))
  lower=shape.intersection(rect(-237,-2263,-161,-2226))
  mass(body,-.5,171.72,50,smoke,'Marl',.271,.431,4.071,.38)
  mass(lower,-.4,83.716,23,shadow,'Stone',.372,.35,4.932,.274)
  crown(lower.buffer(-2.433,join_style=2),83.42,85.44,'Chassis')
  m.box((-195,-2221,81.43),(19.6,23.3,24.81),silk,-.142)
  for z in grid(69.43,93.9,7):m.box((-195,-2221,z),(20.01,23.84,.24),'Steel',-.142)
  for z in (36.3,91,131.78,169.1):band(body,z,1.288,.757,'Dressed')
  mast(-185.3,-2202.11,171.92,3.3)
 elif i in (1052491830,1052491831,1175607965):
  n=56 if i==1052491831 else 42 if i==1052491830 else 39
  g=shape
  if i==1052491830:
   crown(g,-.5,19.427,'Beyond • Ivory')
   g=g.intersection(Polygon([(-454,-2171),(-414,-2219),(-376,-2186),(-422,-2143)]))
  mass(g,1,h-2,n,smoke if n!=39 else shadow,'Steel',.172,.204,3.07,.29)
  band(g,h,2.44,.237,'Nickel')
  fins(g,h-1.61,h+.327,.666,4.4,'Steel',.692)
  cap=g.buffer(-3.254,join_style=2).simplify(.684)
  crown(cap,h-.26,h+1.968,'Slate')
  if n>39:
   pt=centre(g);mast(pt.x,pt.y,h+1.61,2.48)
 elif i==15894173:
  for y0,y1,top,ma in [(-1562,-1551,48.16,'Brick'),(-1551,-1539,91.4,'Nickel'),(-1539,-1527,69.45,'Portland')]:
   g=shape.intersection(rect(-63,y0,-36,y1))
   mass(g,0,top,round(top/3.402),shadow,ma,.281,.366,4.453,.497)
 elif i==1123025793:
  outline=buildings[i][1].simplify(.926)
  mass(outline,1,60.442,17,shadow,'Stone',.288,.23,3.71,.262)
  hi=outline.intersection(rect(-55,-1512,-23,-1490))
  mass(hi,60.447,79.81,6,shadow,'Stone',.288,.23,3.71,.262)
  top=hi.intersection(rect(-53,-1512.1,-33,-1496))
  mass(top,79.882,98.133,6,shadow,'Stone',.288,.23,3.71,.262)
 else:
  g=buildings[i][1].simplify(1.014)
  g=g.buffer(-.489,quad_segs=1).buffer(.521,quad_segs=1)
  h0=80.33 if i==540215911 else 89.18
  crown(g,-.71,h0,silk)
  for z in grid(6,h0,23 if i==540215911 else 26):band(g,z,.293,.469,'Nickel')
  crown(g.buffer(-2.889),h0-.27,h0+1.243,'Slate')
 return True

