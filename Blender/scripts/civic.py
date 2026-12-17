# Local facade schedules based on Archive and Commons elevations.
GPC='50   WESTMINSTER/57   Portcullis and station'
GRF='60   SOUTH BANK/62   Southbank Centre'
GSH='60   SOUTH BANK/63   Shell Centre'
for s0,h in [('Bronze fins','483f39'),('Vent','4d4849'),('Service','524f4b'),('Patinated','5a5850'),('Bays','2c2928'),('Mullion','4a4746'),('Cladding','d0ccbc'),('Concrete','ada9a0'),('Corten','6b493b'),('Ceramic','c0bda6'),('Dark glass','2d3641')]:
 material(s0,h,.424,.287);weathered(s0,.367,.52 if s0 in ('Bronze fins','Vent','Bays','Mullion','Patinated') else .074)
def portcullis():
 m=Mesh();rd=Random(79893)
 q0=[V((x,y,0)) for x,y in [(-289.21,-317.37),(-214.782,-318.738),(-213.039,-265.37),(-288.161,-262.972)]]
 def offset(v):return [p+(q0[(i+1)%4]-p).normalized()*v+(q0[i-1]-p).normalized()*v for i,p in enumerate(q0)]
 def strip(x,y,z0,z1,k):
  v=offset(x)+offset(y)
  m.add([p+Z*(z0 if i<4 else z1) for i,p in enumerate(v)],side(4),k)
 def band(x,y,z,k):
  v=[p+Z*z for p in offset(x)+offset(y)]
  m.add(v,side(4),k)
 if stage>=11:
  u=offset(3.98)
  for v0 in u[:2]:v0.y+=7.2
  m.add([p+Z*z for z in [4.83,11.168] for p in u],side(4),'Bays')
  m.prism(Polygon([(p.x,p.y) for p in u]),10.915,11.195,'Bays')
 else:strip(3.98,3.98,4.93,11.154,'Bays')
 strip(0,0,11.113,27.93,'Bays')
 strip(14.91,14.91,4.83,32.77,'Patinated')
 for x,y,z,k in [(0,4,11.136,'Concrete'),(0,0,27.94,'Vent'),(9.08,14.91,34.92,'Vent')]:band(x,y,z,k)
 strip(0,9.08,27.82,34.92,'Vent')
 strip(14.91,14.91,32.75,34.92,'Patinated')
 m.prism(Polygon([(p.x,p.y) for p in offset(14.9)]),11.91,12.53,'Patinated','Reflect')
 for i in range(4):
  a=q0[i];u=q0[(i+1)%4]-a;L=u.length;ang=angle(u);m.reset(a,ang)
  n=[20,15,20,15][i];w=L/n
  if i==0 and stage<11:
   m.add([(x,y,z) for zb in [4.704,None] for x,y in [(0,-4.385),(L,-4.385),(L,4.407),(0,4.407)] for z in [zb if zb else 6.227+.02087*x]],cube,'Pavement')
  for j in range(n+1):
   x=j*w
   m.box((x,-.078,19.439),(.75,.714,16.919),'Stone')
   for u0 in [-.303,.303]:
    m.box((x+u0,-.447,19.574),(.063,.082,16.513),'Granite')
   if j<n:
    x1=x+w*.5
    m.box((x1,-.128,27.95),(w,.681,.157),'Bronze fins')
    for f in range(4):
     z=11.192+f*4.151
     m.box((x,-.439,z),(.774,.251,.581),'Cladding')
     m.rod((x,-.571,z),(x,-.595,z),.124,'Bays',14)
     m.box((x1,-.079,z+.449),(w-.731,.395,1.211),'Patinated')
     for u0 in [-1,0,1]:
      x2=x1+u0*.219*w
      m.box((x2,-.218,z+2.413),(w*.213,.197,2.868),rd.choices(['Office','Dark glass','Reflect','Window','Lit','Desk','Half blind'],[17,23,12,20,3,4,7])[0])
      m.box((x2-.11*w,-.353,z+2.384),(.062,.143,2.847),'Bronze fins')
     for z0 in [.947,2.902,3.841]:m.box((x1,-.352,z+z0),(w-.694,.182,.088),'Bays')
     if f in [0,1]:
      for h in (.191,.259,.33,.401):m.box((x1,-.314,z+h),(w-.751,.112,.038),'Mullion')
    # Set-back retail and portico at street level
    if stage<11 or i!=0:m.box((x1,3.91,8.284),(w-.09,.225,5.285),rd.choice(['Window','Shopfront','Desk','Office']))
    for k in ([] if i==0 and stage>=11 else [-.465,0,.465]):m.box((x1+w*k,3.802,8.384),(.09,.196,5.39),'Bronze fins')
    if stage<11 or i!=0:m.box((x1,3.681,10.04),(w,.344,.446),'Bays')
    m.box((x1,.995,10.996),(w*.638,.164,.051),'Opal')
    # dormer prism
    m.box((x1,.817,28.942),(w-.514,2.426,2.011),'Mullion')
    m.box((x1,-.394,28.933),(w-.837,.214,1.803),'Office')
    m.box((x1,-.54,29.862),(w-.34,.373,.153),'Bronze fins')
    m.box((x1,-.516,28.893),(.093,.185,1.926),'Bays')
    for l in range(4):
     xx=x1+(l-1.5)*(w/4)
     m.beam((xx,.069,27.987),(clamp(xx,9.47,L-9.47),9.08,35.034),.046,.048,'Bays')
   m.box((x,0,8.241),(.786,1.083,5.489),'Stone')
   m.box((x,0,10.908),(.927,1.236,.423),'Granite')
   m.box((x,-.091,10.664),(.58,1.142,.371),'Bronze fins')
   for s in [-1,1]:
    m.beam((x,0,10.567),(x+s*.791,0,11.167),.779,.265,'Granite')
   m.beam((x,-.363,27.712),(clamp(x,9.48,L-9.48),8.931,35.054),.277,.298,'Bronze fins')
   m.box((x,-.417,27.781),(.431,.752,.271),'Vent')
  for t0 in grid(.002,.997,11):
   m.box((L/2,t0*9.08,27.895+t0*7.116),(L-19.02*t0,.065,.074),'Bays')
  for j in range(4 if not i%2 else 3):
   x=clamp((j+.5)*L/(4 if not i%2 else 3),10.11,L-10.11)
   for dx in [-4.86,-2.43,0,2.43,4.86]:m.beam((x+dx,-.547,27.665),(clamp(x,9.61,L-9.61),9.036,35.777),.391,.431,'Bays')
   for z,h,r,r1 in [(34.813,1.159,3.282,3.231),(35.981,1.341,3.224,1.472),(36.872,.409,1.669,1.471),(38.664,3.283,1.212,1.213),(40.326,.289,1.446,1.446),(41.077,.256,1.493,1.493)]:
    m.cyl((x,9.319,z),r,h,'Vent',12,r1,s=False)
   for a0 in ring(12):
    d=unit(a0);p=V((x,9.319,0))
    m.rod(p+d*1.228+Z*36.873,p+d*1.228+Z*41.069,.061,'Bays',5)
    m.rod(p+d*3.262+Z*35.374,p+d*1.489+Z*36.662,.051,'Bronze fins',5)
   for z in grid(37.049,40.194,5):m.cyl((x,9.319,z),1.247,.073,'Bays',12)
   m.cyl((x,9.319,40.721),.996,.722,'Black',12)
 m.reset(q0[0],angle(q0[1]-q0[0]))
 for x in grid(14.62,60.191,21):
  for s in [-1,1]:m.beam((x,26.843,16.431),(x,26.843+s*11.673,12.656),.108,.166,'Ivory')
 for z in [16.43,16.32]:
  for y in grid(-11.5,11.5,10):m.box((37,26.843+y,z-abs(y)*.32),(45.428,.084,.112),'Steel')
 m.finish('Portcullis House • 14 extract towers, courtyard and colonnade',GPC)
glass('Atrium glass','8d9da1',.198)
material('Interior light','ffe8c1',.211,.146,1.741,'ffdfb4')
def festival():
 m=Mesh();rd=Random(8077)
 # coordinate along the long riverside elevation
 p=V((284.83,275.277,0));a=angle(V((243.688,211.783,0))-p)
 m.prism(buildings[5987419][1].buffer(-.65,join_style=2).simplify(.371).difference(Polygon([(pt.x,pt.y) for pt in [local(p,a,x,y) for x,y in [(-1,-5),(77,-5),(77,12),(-1,12)]]])),4.99,25.319,'Concrete','Slate')
 m.reset(p,a);W=75.617
 for d,z in [(0,5.133),(0,10.38),(0,18.633),(0,25.494)]:
  m.box((W/2,28.73,z),(W,61.56,1.31 if z>11 else .778),'Cladding')
 for x in [0,W]:
  m.box((x,31.141,15.512),(1.16,65.05,21.321),'Portland')
  for z in [12.76,18.118,22.401]:
   for j in range(17):
    m.box((x,7.16+j*2.75,z),(1.36,2.675,1.414),'Window')
    m.box((x,7.16+j*2.75,z-.746),(1.58,2.832,.103),'Granite')
 for j in range(30):
  x=(j+.5)*W/30
  for z,h,back in [(7.66,4.477,1.31),(14.337,7.31,-.39),(21.954,5.63,1.128)]:
   m.box((x,back,z),(W/30-.044,.15,h),'Atrium glass')
   m.box((x-W/60,back-.139,z),(.094,.232,h+.194),'Cladding')
   m.box((x,back-.132,z+.447),(W/30,.166,.104),'Steel')
   m.box((x,back-.137,z-h*.366),(W/30,.18,.114),'Ivory')
   if j%3==0:m.box((x-W/60,-1.596,z),(.172,.279,h+.27),'Ivory')
 for x in grid(.22,W-.22,10):
  m.cyl((x,.696,13.202),.257,16.792,'Cladding',10)
  m.cyl((x,-1.129,8.102),.223,6.34,'Steel',10)
 for x in [11.32,65.517]:
  m.box((x,34.325,26.09),(4.318,42.003,1.78),'Portland')
  for y in grid(17.391,49.19,8):m.cyl((x,y,27.584),.58,2.804,'Steel',10)
 # stone barrel roof and fly tower
 m.box((37.181,32,28.697),(37.772,50.115,6.21),'Portland')
 arch=[(x,31.721+4.609*(1-((x-37.182)/18.895)**2)) for x in grid(18.281,56.041,64)]
 for (x,h),(x1,h1) in chain(arch):
  for y0,y1,d0,d1,k in [(6.948,57.052,False,0,'Cladding'),(6.783,57.291,-.01,.207,'Roof lead')]:
   m.add([(xx,y,(hh+d if d is not False else 31.026)) for d in [d0,d1] for xx,hh,y in [(x,h,y0),(x1,h1,y0),(x1,h1,y1),(x,h,y1)]],cube,k)
  if int(round(x*64/37.76))%3==0:m.box((x,32.038,h+.229),(.055,50.481,.066),'Steel')
 m.box((37.62,36.633,36.266),(8.412,24.644,2.271),'Slate')
 for s in [-1,1]:m.box((37.62+s*3.893,36.633,37.512),(.34,25.723,.354),'Portland')
 for x in [2.31,8.13,14.93,21.11,53.41,59.712,65.138,72.87]:
  m.cyl((x,-2.31,13.704),.071,11.485,'Steel',8) if stage>=10 else m.cyl((x,-2.31,12.281),.071,14.319,'Steel',8)
 # Foyer behind transparent glass
 for x in grid(2.67,73.2,17):
  for z,h in [(5.521,4.438),(10.791,7.192),(19.354,5.396)]:
   k=rd.choice(['Stone','Patinated','Varnish','Dressed','Walnut'])
   m.box((x,11.71,z+h*.486),(4.186,.391,h),k)
   if rd.random()<.9:
    m.box((x,11.416,z+h*.523),(3.253,.197,2.812),'Lit' if rd.random()<.31 else 'Curtain')
    for xx in [-1.381,0,1.381]:m.box((x+xx,11.278,z+h*.523),(.086,.229,3.04),'Mullion')
   for j in range(4):m.box((x,1.684+2.133*j,z+h-.172),(4.16,.183,.111),'Teak')
   if rd.random()<.741:
    for y in [2.384,9.115]:
     m.box((x,y,z+h-.284),(3.43,.171,.084),'Interior light')
   if z>7:
    for y in [3.432,7.554]:
     m.cyl((x,y,z+.644),.068,1.273,'Bronze')
    for xx in [-.68,.68]:
     for y in [3.432,7.554]:
      m.box((x+xx,y,z+.437),(.447,.472,.091),'Burgundy')
      m.box((x+xx,y+.236,z+.689),(.476,.086,.586),'Burgundy')
      for u in [-.201,.201]:m.cyl((x+xx+u,y,z+.207),.019,.423,'Zinc')
   if z<8:
    m.box((x,7.018,z+.624),(4.121,1.264,1.248),'Varnish')
    m.box((x,7.018,z+1.254),(4.157,1.417,.095),'Concrete')
    m.box((x,7.633,z+1.484),(3.383,.254,.071),'Interior light')
 for z in [10.779,19.297]:
  railing(m,(1.255,2.613,z),(74.756,2.613,z),1.069,False,'Mullion')
 for x in [7.88,67.558]:
  for z in [5.481,10.745,19.33]:
   m.cyl((x,6.71,z+2.28),.489,6.881,'Stone',16)
 for z in [8.678,15.611,23.171]:
  for x in [8.541,25.119,46.01,64.992]:
   o=lightarea('RFH | Foyer',m.at((x,5.385,z)),m.at((x,9.29,z-3.421)),405,'ffdaac',6,2)
 # Entrance canopy, doors and thresholds
 for x in ([] if stage>=10 else [9.21,38.05,65.378]):
  m.box((x,-1.591,9.081),(12.51,5.93,.317),'Marine')
  m.box((x,-4.533,9.031),(12.56,.178,.181),'Cladding')
  m.box((x,-2.09,8.881),(9.961,.287,.106),'Interior light')
  for j in range(6):
   x0=x+(j-2.5)*1.462
   m.box((x0,.711,7.14),(1.409,.144,3.365),'Atrium glass')
   m.box((x0-.72,.632,7.156),(.104,.269,3.441),'Marine')
   m.cyl((x0-.421,.471,6.587),.023,1.39,'Steel',8)
   m.box((x0,.341,6.754),(1.39,.071,.081),'Gold')
  for j in range(3):m.box((x,-.311-j*.451,5.276-j*.082),(12.283,1.306+j*.634,.153),'Granite')
 for j in range(2):
  x=17.1+j*27.82
  for k in range(28):
   m.box((x+k*.423,6.33,10.911+k*.291),(.433,2.38,.223),'Concrete')
  for s in [-1,1]:railing(m,(x,6.33+s,10.91),(x+11.435,6.33+s,18.863),1.129,False,'Nickel')
 m.finish('Royal Festival Hall • river curtain wall & arched roof',GRF)
 label('ROYAL FESTIVAL HALL',local(p,a,29.149,6.83,28.66),1.569,'London blue',GRF,rot=(pi/2,0,a),depth=.081)
 label('S O U T H B A N K      C E N T R E',local(p,a,36.909,-2.126,10.446),.644,'Guide black',GRF,rot=(pi/2,0,a),depth=.023)
def shellcentre():
 g=buildings[46250966][1].simplify(.74)
 m=Mesh();m.prism(g,3.89,108.583,'Cladding','Slate')
 rd=Random(8923)
 for aa,bb in chain(list(orient(g).exterior.coords)):
  u=vec(bb)-vec(aa);L=u.length;a=angle(u);m.reset(pz(aa,0),a)
  m.box((L/2,-.172,107.691),(L,.569,.611),'Portland')
  n=max(1,round(L/2.97))
  for j in range(n):
   x=(j+.5)*(L/n)
   m.box((x-L/n/2,-.131,56.98),(.463,.426,97.19),'Portland')
   for k in range(25):
    z=11.645+k*3.799
    m.box((x,-.086,z),(L/n-1.08,.188,2.373),rd.choice(['Window','Window','Reflect','Office','Office','Office','Desk','Half blind','Glints','Glints','Reflect','Window']))
    m.box((x,-.226,z),( .062,.177,2.356),'Granite')
    m.box((x,-.226,z+.834),(L/n-1.056,.173,.066),'Granite')
    m.box((x,-.251,z-1.434),(L/n-.541,.374,.087),'Dressed')
 m.reset((300,-4,108.61),-.302)
 m.box((0,0,.83),(18.4,34,1.87),'Stone')
 m.finish('Shell Centre • Portland stone tower',GSH)
portcullis();festival()
if stage>=11:run('shelltower')
else:shellcentre()
log('Civic landmarks • revision')

