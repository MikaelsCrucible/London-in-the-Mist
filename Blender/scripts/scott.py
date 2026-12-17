"""A pair of buildings on either side of King Charles Street.
The deep masonry wings remain editable as GN modules with named elevation types."""
FC=V((-360.721,-143.512,5.12));FA=.051+pi/2
TR=V((-366.461,-261.413,5.12));TA=-.067+pi/2
def fc(x,y=0,z=0):return local(FC,FA,x,y,z)
def tr(x,y=0,z=0):return local(TR,TA,x,y,z)
material('Aberdeen granite','614441',.386,.091)
material('India Office','413029',.355,.244)
material('Kaolin','dbd6cc',.625)
def stonefigure(m,x,y,z,h=1.682):
 ma='Jones'
 m.box((x,y,z+h*.032),(h*.457,h*.392,h*.07),ma)
 m.cyl((x,y,z+h*.357),h*.171,h*.59,'Paine',9,h*.109)
 m.ell((x,y,z+h*.67),(h*.142,h*.107,h*.152),ma,9,5)
 m.ell((x,y-.027,z+h*.878),(h*.072,h*.074,h*.109),ma,9,5)
 for s in (-1,1):
  m.rod((x+.107*h*s,y,z+h*.737),(x+.166*h*s,y-.083*h,z+h*.498),h*.056,ma,6,h*.043)
  m.rod((x+.166*h*s,y-.083*h,z+h*.498),(x+.062*h*s,y-.168*h,z+h*(.594+.158*s)),h*.047,ma,6,h*.028)
 for i in range(6):
  a=i*.471+.368
  m.rod((x+.176*h*cos(a),y-.167*h*sin(a),z+.066*h),(x+.098*h*cos(a+.341),y-.13*h*sin(a+.341),z+.659*h),.033*h,ma,5,.012*h)
def upperhead(m,x,y,z,r):
 m.rod((x,y,z),(x,y-.245,z),r*.966,'Rustication',28)
 m.hoop((x,y-.257,z),r,.084*r,'Jones',Y,27,6)
 m.hoop((x,y-.287,z),.756*r,.052*r,'Paine',Y,27,6)
 m.ell((x,y-.296,z+.118*r),(.317*r,.139*r,.417*r),'Jones',8,5)
 m.ell((x,y-.286,z-.242*r),(.53*r,.152*r,.185*r),'Soane',10,4)
def embassy(variant,rd):
 m=Mesh();D=variant==0;port=variant==1;w=5.627
 ma='Victorian';frame='India Office';sx=2.611
 streetbay(m,0,0,-.473,w,8.439,3.28 if port else 2.492,6.027 if port else 4.362,.674 if port else 2.437,'Soane','India Office',2,4,rd,'gate' if port else 'arch',courses=.489)
 for s in [-1,1]:
  x=s*2.377
  m.box((x,-.118,2.218),(.767,.834,5.036),'Jones')
  m.box((x,-.532,2.487),(.596,.098,3.915),'Paine')
  m.box((x,-.571,2.487),(.467,.074,3.771),'Soane')
  for z,h in [(.294,.486),(.544,.187),(4.679,.129),(4.871,.332)]:band(m,x,-.304,z,1.004,h,.809,'Jones','Paine',0)
  m.ell((s*1.792,-.186,6.337),(.214,.189,.288),'Paine',9,5)
  m.rod((s*1.801,-.213,6.159),(s*2.423,-.224,5.308),.154,'Jones',8,.251)
  for v in (.573,.711,.864):
   m.rod((s*1.903,-.242,6.058),(s*(1.644+v),-.291,5.676+v),.141,'Jones',7,.064)
  m.ell((s*2.581,-.228,6.458),(.167,.147,.261),'Jones',7,4)
 if port:
  for x in [-2.036,2.036]:walllamp(m,x,-.506,3.115,.937)
  for j in range(2):m.box((0,-.298-.339*j,.073-.05*j),(4.076,.391,.158),'Granite')
 else:
  band(m,0,-.136,1.572,2.832,.174,.39)
  upperhead(m,0,-.048,1.426,.264)
  for s in [-1,1]:m.box((s*.919,-.282,1.647),(.254,.367,.471),'Jones')
 for z,sz,d,dy in [(6.839,.201,.611,-.054),(7.229,.539,.733,-.134),(7.72,.421,1.149,-.149),(8.043,.193,1.401,-.187),(15.344,.712,.883,-.123),(15.914,.416,1.223,-.211),(16.299,.211,1.339,-.154),(22.949,.272,.81,-.141),(23.41,.629,1.011,-.182),(23.911,.456,1.394,-.23),(24.383,.362,1.669,-.208)]:
  band(m,0,dy,z,w,sz,d,'Jones','Paine',0)
 for j in range(13):
  x=(j-6)*.441
  m.box((x,-.667,7.511),(.179,.519,.277),'Jones')
  m.box((x,-.79,23.901),(.224,.571,.423),'Paine')
  if not j%2:rosette(m,x,-.431,7.187,.188,7,'Jones')
 for k,z0 in enumerate([7.943,16.104]):
  h=7.329 if not k else 6.932
  streetbay(m,0,0,z0,w,h,3.152,5.288,.947,'Soane',frame,4,3,rd,'arch',moulding=1)
  if not k:
   m.face([(1.565*cos(a),-.101,z0+4.597+1.552*sin(a)) for a in grid(0,pi,26)],'Paine')
   upperhead(m,0,-.049,z0+5.31,.562)
   decorated_rail(m,0,-.332,z0+.131,3.231,.796)
  for s in [-1,1]:
   for u in [.719,1.477]:order(m,u*s,-.174,z0+.904,3.81,.117,'Aberdeen granite',0)
   if D:
    m.box((s*2.417,-.164,z0+h*.5),(1.014,.867,h-.097),'Soane')
    for j in range(2):m.box((s*(2.122+j*.418),-.569,z0+h*.5),(.232,.19,h-.191),'Jones')
   else:
    order(m,s*2.193,-.439,z0+.172,h-.213,.386,'Jones',2)
   for r0 in [1.824,1.967]:
    m.path([(r0*cos(a),-.353,z0+4.61+r0*sin(a)) for a in grid(0,pi,19)],.083,'Jones',6)
   rosette(m,s*1.665,-.249,z0+6.269,.22,6,'Paine')
  m.box((0,-.15,z0+4.52),(3.288,.467,.187),'Jones')
  m.box((0,-.136,z0+.611),(3.472,.438,.161),'Jones')
 decorated_rail(m,0,-.061,24.569,w-.09,1.067,'Jones',0)
 for x in [-2.459,2.459]:
  m.box((x,-.134,25.189),(.741,.846,1.483),'Jones')
  band(m,x,-.081,25.911,.928,.169,.967,detail=0)
 if variant==3:
  stonefigure(m,-2.289,-.183,26.026,2.297)
 return asset(m,'Scott • '+['corner pier','portal','double order','allegory'][variant])
def ashlarcourt(kind,variant,rd):
 m=Mesh();w=5.61
 # Lower vertex budget along returns to the park and in open courts.
 if kind=='Scott':
  for j,(z,h) in enumerate([(-.41,8.177),(7.758,7.934),(15.686,8.711)]):
   streetbay(m,0,.038,z,w,h,2.589,4.27,1.388,'Victorian','Cedar',2,3,rd,'arch' if j==0 else 'flat',detail=0,moulding=1 if j!=1 else 2)
   band(m,0,-.107,z+h-.116,w,.491,.813,'Jones','Paine',0)
   m.box((-2.551,-.003,z+h*.5),(.391,.523,h),'Soane')
  decorated_rail(m,0,-.087,24.551,w,.966,'Paine',0)
 else:
  for j,(z,h) in enumerate([(-.311,6.651),(6.317,4.932),(11.229,6.28),(17.489,5.96)]):
   streetbay(m,0,.033,z,w,h,2.167,h*.483,h*.232,'Paine','Stone sash',2,3,rd,'arch' if j==0 else 'flat',detail=0,moulding=1 if j==2 else 0)
   band(m,0,-.093,z+h-.116,w,.479,.711,'Soane','Paine',0)
  m.box((-2.451,-.017,16.777),(.816,.742,12.996),'Jones')
 return asset(m,kind+' • return '+str(variant+1))
def putbay(proto,p,a,stretch,group,high=24.4):
 # Relief stage will shift the anchor to DTM. Counter-scale to keep the eaves at the design AOD.
 scatter(proto,p,a,(stretch,1,1-levels.ground(p.x,p.y)/high),group)
def perimeter(g,o,a,group,skip,kind,rd,front=None):
 variants=[ashlarcourt(kind,k,rd) for k in range(5)]
 m=Mesh()
 for ib,r in enumerate([orient(g).exterior,*orient(g).interiors]):
  for a0,b0 in chain(list(r.simplify(.348).coords)):
   d=V((*b0,0))-V((*a0,0));l=d.length;mid=V((*a0,5.12))+d*.5
   if l<.42:continue
   along=(mid-o).dot(unit(a));deep=(mid-o).dot(unit(a+pi/2));ang=atan2(d.y,d.x)
   if ib==0 and skip(along,deep,l,ang):continue
   if l<2.788:
    m.reset(mid,ang);m.box((0,.419,11.585),(l+.085,1.271,24.69),'Paine')
   else:
    n=max(1,round(l/5.461))
    for j in range(n):
     p=mid+d*((j+.5)/n-.5)
     proto=rd.choice(variants);bw=5.61
     if front and ib==0 and l>4.197 and (deep<115 and abs(along)>39 or deep<4):
      proto=rd.choice(front);bw=5.47
     putbay(proto,p,ang,l/n/bw,group)
    if l>9 and not ib:
     m.reset(mid,ang)
     for x in [-l*.5+.213,l*.5-.224]:pipe(m,x,.024,23.861,-.512)
 m.finish(kind+' • returns',group)
def scott():
 group=WH+'/59g   Foreign Office';m=Mesh();rd=Random(78291)
 g=buildings[78291][1].simplify(.317)
 m.prism(g.buffer(-.585,join_style=2),1.473,29.292,'Paine','Slate')
 m.prism(g.buffer(-3.696,join_style=2),29.28,31.683,'Rustication','Roof lead')
 perimeter(g,FC,FA,group,lambda x,y,w,a:y<2.3,'Scott',rd)
 m.reset(FC,FA)
 mods=[embassy(j,rd) for j in range(4)]
 for lo,hi,n,y,kind in [(-49.276,-37.372,2,-.098,0),(-37.391,-9.621,5,.815,2),(-9.637,10.113,3,-.784,3),(10.094,37.925,5,.887,2),(37.902,49.445,2,-.169,0)]:
  w=(hi-lo)/n
  for j in range(n):
   x=lo+(j+.5)*w;door=kind==3 and j==1
   putbay(mods[1 if door else kind],fc(x,y),FA,w/5.627,group)
   if door:continue
   # Sloping glazed basement lights and a detached run of turned balusters.
   if kind==2:
    for p in grid(x-w*.5,x+w*.5,5):
     m.beam((p,y-.093,1.397),(p,y-2.251,.414),.056,.116,'Stone sash')
    m.face([(x+dx*w*.5,y+t,z) for dx,t,z in [(-1,-.11,1.37),(-1,-2.272,.37),(1,-2.272,.37),(1,-.11,1.37)]],'Crown glass')
   decorated_rail(m,x,y-2.361,.432,w,1.012)
   m.box((x,y-2.352,.159),(w+.037,.536,.613),'Soane')
   m.box((x+w*.5,y-2.356,.752),(.412,.493,1.649),'Jones')
  if kind in (0,3):
   for t in [lo+.157,hi-.157]:
    m.box((t,y+.634,11.91),(.458,2.094,24.986),'Paine')
    stonefigure(m,t,y,26.045,1.94)
 for x,y in [(-42.132,6.043),(43.718,5.962),(.175,7.731)]:
  m.box((x,y,25.061),(11.028,9.631,3.997),'Paine')
  pyramid(m,x,y,26.813,28.411,11.09,9.683,7.859,1.922,'Slate')
 for x in [-3.011,3.167]:pipe(m,x,.013,23.857,-1.362)
 # Square belvedere at the park front.
 p=fc(64.766,158.463);m.reset(p,FA-.114)
 m.box((0,0,26.144),(15.611,15.792,9.424),'Soane')
 for a in ring(4):
  m.reset(p,FA-.114+a)
  for x in [-4.668,0,4.668]:
   streetbay(m,x,-8.131,27.061,4.722,6.143,2.52,3.912,1.064,'Paine','Tarred iron',1,2,rd,'arch',detail=0)
  band(m,0,-7.809,33.171,16.659,.822,1.314)
  decorated_rail(m,0,-7.734,33.571,15.933,1.196,'Jones',0)
 m.reset(p,FA-.114);m.box((0,0,32.991),(15.621,15.61,.593),'Slate')
 m.finish('Venetian arcades • basement lights & park belvedere',group)
 awash('Scott • concealed uplight',fc(.717,-10.67,4.967),fc(.717,0,16.234),11.97,6.13,2209)
scott()
