"""48 Parliament Street. Observatory doors, mahogany bar, canted oriels and scalloped Dutch gable."""
RL=V((-320.593,-209.934,5.12));LRA=-1.598
def rl(x,y,z=0):return local(RL,LRA,x,y,z)
for k,c,r,me in [('By the glass','4e2f28',.277,.386),('Maroon','632e2c',.329,.288),('Bar tiles','224738',.266,.306),('Lithograph','d8c69e',.424,.073),('Burgundy','7e2228',.566,.041),('Old gilt','c7974a',.268,.661)]:
 material(k,c,r,me)
for k in ('By the glass','Bar tiles','Maroon','Old gilt'):weathered(k,mats[k].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value,.377,.438)
def plate(m,p,a,x,y,z,name,postcode,group):
 m.box((x,y,z),(1.302,.07,.661),'Civic cream')
 for u in [-.571,.571]:
  for h in [z-.281,z+.28]:m.rod((x+u,y-.042,h),(x+u,y-.055,h),.021,'Tarred iron')
 labelfront(name,p,a,x,y-.058,z+.107,min(.156,1.862/len(name)),'Quayside blue',group)
 labelfront(postcode,p,a,x,y-.057,z-.049,.153,'Bordeaux',group)
 labelfront('CITY OF WESTMINSTER',p,a,x,y-.055,z-.216,.088,'Bordeaux',group)
def basket(m,x,y,z,w,h,ma,door):
 w1=w-.229
 m.box((x,y+.143,z+h-.291),(w,.289,.562),ma)
 if not door:
  m.box((x,y+.079,z+.309),(w,.257,.737),'By the glass')
  m.box((x,y-.029,z+.68),(w,.472,.081),'Maroon')
  m.box((x,y+.113,z+.833),(w1,.171,.362),'Bar tiles')
  m.box((x,y+.027,z+.698),(w1-.1,.059,.534),'By the glass')
  for z1,r,k in [(.776,.024,'By the glass'),(.839,.021,'Maroon'),(.915,.016,'Bronze')]:
   m.rod((x-w1*.5,y-.208,z+z1),(x+w1*.5,y-.208,z+z1),r,k,10)
  m.box((x,y-.017,z+.881),(w1,.399,.089),'By the glass')
 for s in (-1,1):
  xx=x+w1*.5*s
  m.box((xx,y,z+h*.488),(.162,.326,h),'By the glass')
  m.box((xx,y-.11,z+.569),(.204,.261,1.22),'Black bronze')
  for zz,d in [(.186,.102),(.766,.132),(1.074,.113),(2.881,.179),(3.124,.214)]:
   m.box((xx,y-.157,z+zz),(.234,.211,d),'Old gilt' if d<.12 else 'By the glass')
  m.cyl((xx,y-.164,z+1.966),.059,1.74,'Aberdeen granite',11)
  if not door:
   m.box((x+w1*.221*s,y-.137,z+.532),(w1*.378,.04,.367),'Maroon')
   m.box((x+w1*.221*s,y-.158,z+.532),(w1*.327,.021,.282),'By the glass')
 if door:
  # Paired recessed leaves, individual kickplates, push bars, clear lights and arched fanlight.
  m.box((x,y+.022,z+.086),(w1+.221,.879,.158),'Tournai')
  m.box((x,y+.051,z+.175),(w1-.056,.357,.027),'Tarnished copper')
  for k in range(5):m.box((x,y-.112-.044*k,z+.172),(w1-.079,.013,.014),'Black bronze')
  m.box((x,y+.174,z+1.021),(w1-.082,.141,.146),'By the glass')
  m.box((x,y+.164,z+2.559),(w1,.221,.166),'By the glass')
  m.box((x,y+.185,z+2.141),(w1-.061,.123,.064),'By the glass')
  m.face([(x+dx,y+.126,z+dh) for dx,dh in [(-w1*.498,2.611),(w1*.498,2.611),(w1*.498,3.269),(-w1*.498,3.269)]],'Plate • shop')
  for s in (-1,1):
   xx=x+s*(w1*.5-.075);offset=x+s*w1*.247;half=.25*w1
   m.box((xx,y+.172,z+1.374),(.163,.296,2.41),'By the glass')
   m.box((x+s*.044,y+.137,z+1.381),(.082,.147,2.384),'Maroon')
   m.box((offset,y+.195,z+.587),(w1*.459,.12,.816),'By the glass')
   m.box((offset,y+.099,z+.602),(w1*.356,.059,.566),'Maroon')
   m.box((offset,y+.069,z+.602),(w1*.311,.041,.491),'By the glass')
   m.box((offset,y+.099,z+.299),(w1*.425,.042,.192),'Old gilt')
   m.face([(offset+dx,y+.146,z+dh) for dx,dh in [(-half,1.044),(half,1.044),(half,2.561),(-half,2.561)]],'Plate • shop')
   for v in [1.109,2.084,2.483]:m.box((offset,y+.126,z+v),(.418*w1,.049,.022),'Bronze')
   for v in [.31,1.769,2.372]:
    m.cyl((xx,y+.024,z+v),.027,.128,'Bronze',9)
   for v in [1.187,1.492]:
    m.rod((x+s*.163,y+.144,z+v),(x+s*.163,y-.081,z+v),.019,'Old gilt',9)
    m.rod((x+s*.163,y+.161,z+v),(x+s*.163,y+.118,z+v),.046,'Tarnished copper',13)
   m.cyl((x+s*.163,y-.075,z+1.344),.022,.333,'Old gilt',10)
   m.box((xx,y+.04,z+1.791),(.041,.019,1.296),'Tarnished copper')
   m.hoop((offset,y+.128,z+1.727),w1*.076,.007,'Old gilt',Y,37,5)
 else:
  for j in range(3):
   px=x+(j-1)*w1/3
   m.face([(px+dx,y+.041,z+dz) for dx,dz in [(-w1/6,.889),(w1/6,.889),(w1/6,3.342),(-w1/6,3.342)]],'Plate • shop')
   for s in (-1,1):m.box((px+s*w1/6,y-.021,z+1.982),(.035,.107,2.12),'By the glass')
   m.hoop((px,y+.036,z+1.799),w1*.084,.006,'Old gilt',Y,40,5)
   m.hoop((px,y+.038,z+1.799),w1*.076,.003,'Gilt',Y,40,5)
   for h1 in (-1,1):
    m.box((px,y+.033,z+1.807+.169*h1),(w1*.082,.007,.006),'Old gilt')
    m.box((px,y+.033,z+1.807+.137*h1),(w1*.11,.007,.006),'Old gilt')
    for h0 in [-1,1]:
     a=V((px+.106*h0,y+.033,z+1.809+.049*h1))
     m.rod(a,a+V((w1*.024*h0,0,.046*h1)),.004,'Old gilt',6)
   m.ell((px,y+.035,z+1.899),(.017,.006,.016),'Old gilt',8,5)
  for zz in [1.007,1.421,2.241,2.633]:m.box((x,y-.009,z+zz),(w1,.132,.078),'By the glass')
  for zz in [1.501,2.156]:m.box((x,y-.037,z+zz),(w1,.027,.016),'Old gilt')
 for u,v in chain(grid(0,pi,16)):
  m.add([(x+cos(t)*w1*.5,y+dy,z+2.641+f(t)) for dy in [-.136,.101] for t,f in [(u,lambda r:.469*sin(r)),(v,lambda r:.469*sin(r)),(v,lambda r:.794),(u,lambda r:.794)]],cube,ma)
 m.path([(x+w1*.5*cos(t),y-.163,z+2.637+.471*sin(t)) for t in grid(0,pi,20)],.054,'Maroon',7)
 for k in range(1,6):
  dx=k/3-1
  m.cyl((x+w1*.5*dx,y-.039,z+2.642+.197*sqrt(1-dx*dx)),.014,.397*sqrt(1-dx*dx),'Old gilt',6)
def relief_lion(m,x,y,z):
 # Heraldic ornament, raised from the parapet.
 m.ell((x,y,z),(.167,.111,.323),'Burgundy',10,6)
 m.ell((x-.149,y,z+.326),(.218,.113,.209),'Burgundy',12,6)
 m.ell((x-.343,y-.044,z+.331),(.095,.103,.081),'Burgundy',7,5)
 for i in [-1,1]:
  m.path([(x-.091,y,z+.133*i),(x-.241,y-.013,z+.189*i),(x-.338,y-.019,z+.286*i),(x-.437,y-.067,z+.271*i)],.054,'Burgundy',6)
  m.path([(x+.036,y,z-.142),(x+.174*i,y,z-.309),(x+.141*i,y-.046,z-.421),(x+.117*i-.139,y-.03,z-.506)],.073,'Burgundy',6)
 m.path([(x+.042,y,z-.191),(x+.347,y,z-.191),(x+.466,y,z+.028),(x+.327,y,z+.287),(x+.409,y,z+.517)],.047,'Burgundy',7)
def gable(m,x,y,z,w,h,rd,ma='Soane',lion=False):
 for s in (-1,1):
  q=[(x+s*u*w,y,z+v*h) for u,v in [(.017,1),(.064,.993),(.098,.929),(.088,.86),(.101,.817),(.133,.747),(.21,.694),(.27,.646),(.298,.582),(.327,.451),(.341,.371),(.403,.311),(.436,.247),(.469,.133),(.487,0)]]
  for p0,q0 in chain(q):m.face([p0,q0,(x,y,q0[2]),(x,y,p0[2])],ma)
  for u,d in [(0,.093),(.121,.064)]:m.path([V(v)-Y*u for v in q],d,'Paine' if u else ma,7)
  for u0,v0 in [(.321,.438),(.421,.244)]:rosette(m,x+u0*w*s,y-.128,z+v0*h,.144,6,'Jones')
 m.box((x,y+.364,z+.14*h),(w*.751,.512,h*.281),ma)
 if lion:relief_lion(m,x,y-.162,z+h*.654)
 else:upperhead(m,x,y-.104,z+h*.629,.477)
 band(m,x,y-.048,z,w,.388,.741)
def redlion():
 m=Mesh();rd=Random(1226437);group=WH+'/59j   Derby Gate'
 m.reset(RL,LRA);m.box((0,9.428,10.019),(4.469,17.614,12.032),'Victorian')
 m.box((0,9.391,3.903),(5.672,18.762,.587),'Teak')
 m.box((0,9.47,0),(5.661,18.872,.194),'Rattan')
 pyramid(m,0,9.381,15.354,18.139,5.688,18.99,1.261,16.327,'Slate')
 # Oak floor joints visible at the threshold
 for u in grid(-2.737,2.737,26):m.box((u,9.412,.101),(.008,18.764,.008),'Old oak')
 # Fitted bar wall, mirrors and stepped shelves. Glazing has its own material.
 m.box((-2.512,9.061,1.832),(.796,18.21,3.925),'Maroon')
 m.box((.019,18.649,1.861),(5.476,.419,3.734),'By the glass')
 counter_top(m,RL,LRA,rd,-1.931,.881,3.223,.083,.793,True)
 for q in grid(.971,17.349,8):
  pendant(m,1.711,q,3.669,2.474,1)
  m.box((-1.203,q,.53),(1.214,2.041,1.031),'By the glass')
  m.box((-1.181,q,1.132),(1.241,2.069,.097),'Teak')
 m.reset(rl(-1.923,.066),LRA+pi*.5)
 for j in range(8):rack(m,rl(-1.923,.066),LRA+pi*.5,j*2.161,(j+1)*2.161,.041,1.324,rd)
 for i in [3.112,9.161,15.241]:
  practical('Pub • counter',rl(1.153,i,3.113),rl(-.822,i,1.29),3.612,1.284,563)
 # Hanging stemware, loose glasses, high stools and brass hand-pulls beside the corner room.
 m.reset(RL,LRA)
 for i in [2.29,6.981,11.3,15.43]:
  practical('Pub • back bar',rl(-.872,i,2.514),rl(-1.817,i,1.671),.833,3.411,115)
 practical('Pub • threshold',rl(.842,.728,2.921),rl(.618,-.943,.786),.806,1.02,169)
 for q in grid(.322,17.776,8):
  if q<4.:continue
  for j in range(3):
   x=-.847-.263*j
   stemware(m,x,q+rd.uniform(-.347,.346),1.183,1)
  x=-.174
  m.cyl((x,q,.893),.227,.108,'Hearth',16,.219)
  m.hoop((x,q,.919),.225,.005,'Old gilt',Z,24)
  for u in ring(4):m.rod(V((x,q,.867))+unit(u)*.127,V((x,q,.103))+unit(u)*.193,.033,'Varnish')
  m.hoop((x,q,.403),.176,.017,'Tarnished copper',Z,18)
 for y in (1.109,1.748,2.147):
  stemware(m,-1.213,y,1.189,1)
 for i,x in enumerate([-1.123,-.873,-.615]):
  y=2.984
  m.cyl((x,y,1.378),.047,.462,'Tarnished copper',12,.032)
  m.rod((x,y,1.548),(x,y+.061,1.796),.028,'By the glass',10,.046)
  m.ell((x,y-.037,1.589),(.084,.053,.139),['Vellum','Bar tiles','Hearth'][i],16,9)
  m.rod((x,y,1.405),(x,y-.167,1.395),.021,'Nickel')
  m.rod((x,y-.167,1.395),(x,y-.167,1.343),.017,'Nickel')
 for j in range(2):
  # Return around the right angle.
  W=5.682 if j==0 else 18.804
  p=RL if not j else rl(2.823,9.394)
  ang=LRA+j*pi/2;m.reset(p,ang)
  n=3 if not j else 7
  for k in range(n):
   x=W*((k+.5)/n-.5)
   door=not j and k==2 or j and k in (0,5)
   basket(m,x,-.071,.023,W/n,3.592,'By the glass',door)
   if door:
    for s0 in (-1,1):cafelabel('PUSH',p,ang,x+s0*.249*(W/n-.229),.042,1.754,.048,'Old gilt',group)
   else:
    for ri,text0 in enumerate(['THE','RED','LION']):
     cafelabel(text0,p,ang,x+(ri-1)*(W/n-.229)/3,-.048,1.823,.061,'Old gilt',group)
    if j and k in [1,3]:
     menuprint(m,p,ang,x+.732,-.134,1.683,.536,'TODAY',['SOUP   &   BREAD','PIE   &   MASH','FISH   &   CHIPS','LONDON   ALE'],group,rd,True)
  m.box((0,-.076,3.733),(W,.433,.728),'By the glass')
  for z0 in [3.418,4.021]:
   m.box((0,-.276,z0),(W+.041,.28,.089),'Bronze')
   m.box((0,-.403,z0),(W+.06,.08,.022),'Old gilt')
  for k1,word in enumerate(['THE','RED','LION'] if not j else ['ALES','LONDON','THE','RED','LION','DINING','ROOM']):
   u=(k1-1)*1.676 if not j else (k1-3)*2.635
   labelfront(word,p,ang,u,-.334,3.721,.387 if not j else .351,'Cafe gold',group)
  for u in ([-2.476,-.838,.843,2.474] if not j else list(grid(-9.221,9.221,7))):
   m.box((u,-.216,3.724),(.263,.223,.596),'Old gilt')
   m.box((u,-.321,3.724),(.176,.079,.523),'Vellum')
   if abs(u)>2.23:
    walllamp(m,u,-.182,3.03,.708)
    m.rod((u,-.257,3.907),(u,-.742,4.114),.024,'Wrought',7)
    m.box((u,-.802,4.096),(.199,.174,.097),'Black bronze')
    m.box((u,-.792,4.037),(.159,.126,.043),'Interior light')
  if not j:plate(m,p,ang,2.113,-.181,5.224,'PARLIAMENT','STREET   SW1',group)
  nb=1 if not j else 5
  for k in range(nb):
   x=W*((k+.5)/nb-.5);w=W/nb
   for r,(z,h,sz,base) in enumerate([(4.012,3.801,2.311,.824),(7.786,3.546,2.347,.512),(11.321,3.716,2.312,.541),(15.011,2.312,1.291,.314)]):
    if r==3 and not j:continue
    oriel=(r<2 and (not j or k in [0,3,4]))
    if oriel:
     m.box((x,.253,z+.14),(w,.483,h*.143),'Soane')
     for s in [-1,1]:m.box((x+s*(w*.25+.697),.283,z+h*.5),(w*.5-1.344,.65,h),'Jones')
     streetbay(m,x,-.656,z,1.672,h,1.326,sz,base,'Soane','Stone sash',1,2,rd,moulding=0)
     for s in [-1,1]:
      m.reset(local(p,ang,x+s*1.123,-.334),ang+s*.804)
      streetbay(m,0,0,z,.92,h,.563,sz,base,'Jones','Stone sash',0,2,rd,moulding=0)
      for zz in [z+.051,z+h-.1]:band(m,0,-.081,zz,.999,.171,.292)
     m.reset(p,ang)
     band(m,x,-.553,z+h-.156,1.994,.213,.621)
     m.box((x,-.074,z+base+sz+.117),(2.787,1.086,.183),'Paine')
    else:streetbay(m,x,0,z,w+.014,h,1.532 if r<3 else 1.311,sz,base,'Jones','Stone sash',1,2,rd,moulding=1)
    if r<3:
     for s in [-1,1]:
      xx=x+s*(w*.5-.222)
      m.box((xx,-.112,z+h*.5),(.28,.272,h),'Paine')
      for zz in [z+.249,z+h-.284]:m.box((xx,-.142,zz),(.38,.394,.173),'Jones')
      rosette(m,xx,-.316,z+h-.466,.121,6,'Soane')
   if not j or k==0:
    lintel(m,x,-.376,10.872,1.919,.464,'Jones',True,.747)
    upperhead(m,x,-.602,10.724,.237)
  for z in [4.126,4.531,7.811,11.298,14.729,15.047]:band(m,0,-.114,z,W,.261,.461)
  if not j:
   gable(m,0,-.039,14.9,5.634,4.573,rd,'Soane',True)
   m.box((0,.549,15.538),(3.091,.51,1.457),'Paine')
   streetbay(m,0,-.423,14.868,2.373,1.574,1.477,1.047,.171,'Jones','Stone sash',1,1,rd)
   for s in [-1,1]:
    stonefigure(m,1.661*s,-.158,11.962,1.917)
    m.box((s*1.661,-.054,12.992),(.872,.213,2.253),'Paine')
  else:
   for x in [-7.452,6.396]:pipe(m,x,.031,15.022,-.333)
   band(m,0,-.142,17.274,W,.354,.659)
   plate(m,p,ang,-7.849,-.234,4.932,'DERBY GATE','SW1',group)
  practical('The Red Lion',local(p,ang,0,-1.031,4.22),local(p,ang,0,0,3.321),W,.226,169 if not j else 278)
  for u in ([-1.681,1.681] if not j else [-7.784,-1.973,4.002,8.145]):practical('Pub • wall',local(p,ang,u,-.569,2.694),local(p,ang,u,-.262,1.114),.451,.266,62)
 m.reset(rl(-2.87,9.315),LRA-pi/2);m.box((0,.229,10.916),(18.891,.457,14.062),'Stock')
 m.reset(rl(0,18.912),LRA+pi)
 for i in range(4):ends(m,0,0,4.053+i*3.219,5.612,3.24,'Paine',rd,2)
 m.finish('Mahogany and etched glass • No 48',group)
redlion()
def neighbours():
 rd=Random(1890);m=Mesh();group=WH+'/59j   Derby Gate'
 for i,x,w,ma in [(0,-8.301,10.939,'Victorian'),(1,-19.85,12.193,'St James red')]:
  p=rl(x,-.196 if i else .011)
  m.reset(p,LRA)
  m.box((0,6.673,10.845),(w-.381,12.035,12.793),ma)
  m.box((0,6.671,17.611),(w-.539,11.982,1.138),'Paine')
  pyramid(m,0,6.643,17.836,19.287,w-.136,12.22,w-2.017,3.472,'Slate')
  if not i:
   m.box((0,6.698,2.011),(w-.283,8.879,5.169),'Paine')
   for dx in [-w*.336,0,w*.336]:
    basket(m,dx,-.011,.01,w*.338,3.615,'Bar tiles',not dx)
    m.box((dx,1.991,1.558),(w*.324,.212,3.438),'Old oak')
    m.box((dx,1.423,.508),(w*.321,.966,1.016),'Bar tiles')
    pendant(m,dx,.521,3.219,2.233)
    rack(m,p,LRA,dx-w*.138,dx+w*.138,1.617,1.281,rd)
    m.beam((dx,-.011,3.091),(dx,-1.053,2.671),w*.313,.079,'Table green')
    m.box((dx,-1.043,2.571),(w*.318,.059,.217),'Table green')
   m.box((0,.073,3.674),(w,.819,.47),'Bar tiles')
   m.box((0,.024,4.119),(w,1.431,.451),'Soane')
   fineiron(m,0,-.641,4.223,w,.984)
   practical('Derby Gate',local(p,LRA,0,.388,3.387),local(p,LRA,0,1.311,1.163),w*.9,.414,316)
   for j in range(6):
    xx=(j-2.5)*w/6
    for k,(z,h,sz) in enumerate([(4.187,4.146,2.484),(8.313,3.942,2.611),(12.226,3.773,2.523),(15.991,2.297,1.36)]):
     streetbay(m,xx,.013,z,w/6+.003,h,1.176 if k<3 else 1.122,sz,.591 if k<3 else .279,ma,'Stone sash',1,1,rd,'arch' if k==2 else 'flat',moulding=1,courses=.371 if k==0 else 0)
     if k in (0,3) and j%2:lintel(m,xx,-.181,z+sz+(.903 if k==0 else .553),1.454,.271,'Jones',k==3,.361)
     if k==1:
      m.box((xx,-.281,z+.414),(1.516,.641,.177),'Jones')
      for t in [-.53,.53]:m.box((xx+t,-.332,z+.204),(.147,.464,.331),'Paine')
   for z in [4.284,7.971,8.313,12.079,12.501,15.714,16.049,18.289]:band(m,0,-.042,z,w,.278,.467)
  else:
   m.box((0,7.167,2.326),(w-1.095,10.241,5.246),'Stock')
   for x1 in [-3.892,0,3.892]:
    streetbay(m,x1,-.061,-.366,3.904,5.699,2.621,4.281,.459,'St James coal','Black bronze',3,4,rd,'gate' if not x1 else 'arch',courses=.477)
    m.box((x1-1.836,-.045,8.871),(.379,.592,17.951),'St James coal')
    for j in [-1,0,1]:
     dx=x1+j*1.132
     for k,z in enumerate([5.311,9.218,13.319]):
      streetbay(m,dx,0,z,1.413 if j else 1.116,4.141 if k==2 else 3.937,.829,2.236,.798,ma,'Stone sash' if k==2 else 'Black bronze',1,3,rd,'arch',moulding=0)
    if not x1:
     for z in [5.084,9.06,13.347]:rosette(m,x1,-.247,z,.291,9,'Rustication')
    else:
     lintel(m,x1,-.209,17.313,4.164,2.068,'St James coal',False,.647)
     m.box((x1,-.473,17.922),(1.602,.147,1.031),'St James red')
     for t in [-.569,0,.569]:m.box((x1+t,-.59,17.926),(.491,.101,.733),'Window')
   for z in [4.929,5.342,8.647,9.179,12.692,13.331,16.89,17.307]:band(m,0,-.074,z,w,.296,.437,'St James coal','Rustication')
  m.reset(p,LRA)
  for s in [-1,1]:
   pipe(m,s*(w*.5-.111),.013,17.991,-.261)
   m.box((s*(w*.5-.591),4.384,18.619),(1.14,1.349,3.211),ma)
   band(m,s*(w*.5-.591),4.384,20.237,1.361,.24,1.464)
   for u in range(3):m.cyl((s*(w*.5-.591),3.914+u*.467,20.662),.184,.622,'Cedar',8,.138)
   m.reset(local(p,LRA,s*w*.5,6.47),LRA+s*pi*.5)
   for k in range(5):ends(m,0,0,k*3.687,12.963,3.69,ma,rd,3)
   m.reset(p,LRA)
  m.reset(local(p,LRA,0,13.014),LRA+pi)
  for k in range(5):ends(m,0,0,k*3.677,w,3.695,ma,rd,4)
 m.finish('Parliament Street • stone, red stock and green canvas',group)
neighbours()
