"""Bridge Street. Fit both arcade and thresholds to the gradient of the north pavement."""
def bsat(x,y=0,extra=0):
 p=local(V((-289.21,-317.37,0)),WA,x,y)
 p.z=bridge_causeway(p.x,p.y)+extra
 return p
def bridge_shops(m,i0,i1,name,ma,rd,kind):
 span=74.441/20;w=(i1-i0)*span-.086
 p=bsat(span*(i0+i1)*.5,3.741)
 m.reset(p,WA)
 h=10.86-p.z;t=min(h-.507,2.946)
 deep=6.237
 m.box((0,deep*.5,h+.081),(w,deep,.348),'Concrete')
 m.box((0,deep-.061,h*.5),(w,.129,h),'Teak')
 for side0 in [-1,1]:
  m.box((w*.5*side0,deep*.5,h*.5),(.149,deep,h),'Bays')
  m.box((w*.49*side0,-.02,1.428),(.257,.372,2.933),'Granite')
 m.box((0,deep*.5,-.097),(w,deep,.219),'Teak')
 n=2*max(2,round(w/2.93));sw=w/n
 for j in range(n):
  x=(j+.5)*sw-w*.5;door=abs(x)<.718*sw
  m.box((x-sw*.5,.01,t*.498),(.099,.191,t),'Bronze fins')
  m.box((x,0,t-.03),(sw,.234,.074),'Bronze fins')
  m.box((x,.024,.123),(sw,.178,.239 if not door else .036),'Steel band')
  m.box((x,.043,2.314),(sw,.197,.054),'Bays')
  m.face([(x+u,.071 if not door else .123,v) for u,v in [(-sw*.5,.07),(sw*.5,.07),(sw*.5,t),(-sw*.5,t)]],'Plate • shop')
  if door:
   m.cyl((x*.361,-.114,1.116),.022,.641,'Nickel')
   for z in [.841,1.366]:m.rod((x*.361,-.126,z),(x*.361,.127,z),.016,'Nickel',7)
   m.box((x,.047,1.611),(.316,.042,.146),'Tube')
   labelfront('PUSH',p,WA,x,.018,1.619,.064,'Civic cream',GPC)
  else:
   for dx in [-.283,-.147,0,.147,.283]:m.rod((x+dx,.078,1.201),(x+dx,.048,1.201),.023,'White',8)
  if j%2==0:
   pendant(m,x+.196,1.497,h-.065,t-.354,1)
   if kind=='shop':
    for level0 in range(5):
     z=.416+.387*level0
     m.box((x,2.018,z),(1.638,.583,.097),'Ivory')
     m.box((x,1.731,z+.027),(1.633,.032,.072),'Wayline')
     for xx in grid(x-.739,x+.739,12):
      ht=rd.uniform(.177,.313)
      m.box((xx,1.893,z+.047+ht*.5),(.101,.188,ht),rd.choice(['Ivory','Vellum','Cornflower','Corn','Burgundy','Cedar','Green' if 'Green' in mats else 'Olive']))
      m.box((xx,1.782,z+.164),(.072,.022,.034),'Vellum')
    m.box((x,2.04,1.124),(1.695,.177,2.259),'Stone sash')
 if kind!='shop':
  u=w*.383
  counter_top(m,p,WA,rd,-u,u,3.203,.017,.728,kind=='cafe')
  if kind=='cafe':cakes(m,u-.809,2.861,1.107,rd)
  for k in range(3):
   x=(k-1)*(w*.242)
   rack(m,p,WA,x-w*.117,x+w*.117,5.373,1.312,rd)
  menuprint(m,p,WA,-u*.771,.536,1.468,.879,'TAKE AWAY',['COFFEE','TEA','HOT CHOCOLATE','CAKES'],GPC,rd,True)
 else:
  m.box((w*.33,.467,1.338),(.801,.061,1.223),'Cornflower')
  labelfront('OPEN',p,WA,w*.33,.424,1.482,.181,'Backlit',GPC)
  labelfront('7  DAYS',p,WA,w*.33,.423,1.249,.124,'Backlit',GPC)
 m.box((0,-.127,(t+h)*.5),(w,.352,h-t+.037),ma)
 for z in [t,h]:
  m.box((0,-.271,z),(w,.206,.086),'Black bronze')
 m.box((0,-.215,t-.066),(w*.924,.11,.053),'Interior light')
 labelfront(name,p,WA,0,-.322,(t+h)*.5,min(.481,.685*(h-t)), 'Backlit',GPC)
 practical('Bridge Street • '+name,local(p,WA,0,1.41,t-.212),local(p,WA,0,3.614,.736),w-.515,1.741,893)
def concourse(m):
 # Pale ceramic returns and the first visible line of gates. Station interior ends behind the ticket hall.
 span=74.441/20;w=5*span;cx=9.5*span;p=bsat(cx,3.927)
 m.reset(p,WA)
 m.box((0,3.618,-.074),(w+.084,7.109,.171),'Granite')
 m.box((0,2.873,3.931),(w,7.443,.238),'Bronze fins')
 for d in [1.111,2.614,4.038,5.51]:
  m.box((0,d,3.708),(w,.328,.122),'Bays')
  m.box((0,d,3.629),(w-.337,.284,.028),'Interior light')
 for s in [-1,1]:
  x=s*(w*.5-.211)
  m.box((x,3.321,1.857),(.372,7.081,3.966),'Ceramic')
  for z in grid(.26,3.516,12):m.box((x-s*.192,3.321,z),(.033,7.091,.017),'Dull lead')
  m.box((x-s*.23,3.211,1.956),(.161,6.818,.169),'Tube')
  m.box((x-s*1.306,4.661,1.222),(2.413,2.442,2.769),'Steel band')
  for dx in (-.571,.571):
   xx=x-s*1.276+dx
   m.box((xx,3.275,1.122),(.927,.467,2.431),'Tube')
   m.box((xx,3.023,1.511),(.734,.067,.588),'Backlit')
   m.box((xx,2.976,1.519),(.619,.041,.437),'Fascia')
   for j in range(4):m.box((xx,2.946,1.389+j*.081),(.398,.021,.014),'Printed')
   m.box((xx,2.958,1.08),(.547,.351,.081),'Steel')
   m.box((xx,2.878,.826),(.239,.081,.063),'Black')
 # Gate bodies read from both sides, with separate glass wings and readers.
 for j in range(10):
  x=(j-4.5)*1.247;y=3.557
  m.box((x,y,.633),(.253,1.783,1.214),'Steel')
  m.box((x,y,1.217),(.269,1.864,.102),'Black bronze')
  m.box((x,y-.912,1.011),(.191,.062,.165),'Black bronze')
  m.box((x,y-.951,1.019),(.122,.032,.067),'Go' if j%4!=1 else 'Stop red')
  m.box((x,y+.911,.998),(.154,.074,.107),'Go')
  m.cyl((x,y-.628,1.279),.089,.016,'Wayline',16)
  m.cyl((x,y-.628,1.292),.057,.012,'Cornflower',16)
  if j!=9:
   for dx in [.361,.884]:m.box((x+dx,y,.683),(.466,.075,.711),'Atrium glass')
 for x in [-6.728,0,6.721]:
  m.box((x,6.377,1.741),(6.453,.437,3.914),'Ceramic')
  m.box((x,6.058,2.45),(6.376,.327,.423),'Tube')
  labelfront('District    •    Circle    •    Jubilee',p,WA,x,5.874,2.441,.221,'Backlit',GPC)
  for s in (-1,1):
   for zz,ma in [(1.872,'Tube'),(1.773,'Civic cream'),(1.653,'Bordeaux')]:
    m.box((x+s*1.591,6.078,zz),(3.14,.157,.089),ma)
   practical('Ticket hall',local(p,WA,x+1.158*s,2.552,3.362),local(p,WA,x+1.158*s,3.122,.731),2.88,2.856,176)
 for x,t in [(-4.616,'WESTMINSTER'),(4.614,'UNDERGROUND')]:
  m.box((x,-.163,3.349),(9.236,.481,.716),'Tube')
  labelfront(t,p,WA,x,-.418,3.353,.428,'Backlit',GPC)
  m.box((x,-.361,2.938),(9.122,.133,.05),'Interior light')
  m.box((x,-.322,3.717),(9.346,.313,.114),'Mullion')
 # Station flags stand on the OSM entry landing.
 for x in [36.475,58.58,18.938]:
  p0=bsat(x,-1.771);m.reset(p0,WA)
  m.cyl((0,0,1.819),.08,3.718,'Steel band',14)
  m.cyl((0,0,.598),.107,1.212,'Steel',12)
  for z in [.163,1.204,2.591]:m.cyl((0,0,z),.113,.094,'Black bronze',12)
  roundel(m,0,0,3.338,.656)
  for z in [.914,1.536]:m.box((0,0,z),(.168,.331,.284),'Marine')
def interchange():
 m=Mesh();rd=Random(10671686470)
 # The missing segment from the bookshop to the Portcullis arcade is a continuous ramp.
 for x,u in chain([-334.01,-332,-330,-327,-324,-321,-318,-315,-312,-309,-306,-303,-300,-297,-294,-291,-289.214,-287,-284,-281,-278,-275,-272,-269,-266,-263,-260,-257,-254,-251,-248,-245,-242,-239,-236,-233,-230,-227,-224,-221,-218,-214.677]):
  def point(t,y):
   if t>=-289.214:return t,y,bridge_causeway(t,y)
   return t,y,5.141+shop_grade(t,y)
  def edge(t):return -338.32-(t+37)*.0184+12.881
  top=[point(x,edge(x)),point(u,edge(u)),point(u,-315.512),point(x,-315.512)]
  m.add([(e,f,4.744) for e,f,h in top]+top,cube,'Pavement')
  if x>=-289.214:
   m.add([(e,f,h) for h0 in (False,True) for e,f in [(x,-315.512),(u,-315.512),(u,-305.414),(x,-305.414)] for h in [bridge_causeway(e,f) if h0 else 4.713]],cube,'Pavement')
  else:
   y0=-315.512;y1=-304.331
   for j in range(9):
    co=[(t,lerp(y0,y1,(j+r)/9)) for t,r in [(x,0),(u,0),(u,1),(x,1)]]
    m.add([(t,b,h) for top0 in (False,True) for t,b in co for h in [5.141+shop_grade(t,b) if top0 else 4.749]],cube,'Pavement')
 # A small return separates the rising arcade from the falling Canon Row pavement.
 for j in range(17):
  y0=-315.512+j*.616;y1=y0+.616
  m.add([(x,y,h) for v0 in (0,1) for x,y in [(-289.422,y0),(-289.071,y0),(-289.071,y1),(-289.422,y1)] for h in [4.94 if not v0 else bridge_causeway(x,y)+.046]],cube,'Granite')
 for x in [-289.314,-297.644]:
  for y in grid(-314.36,-305.557,5):
   z=5.141+shop_grade(x,y)
   m.cyl((x,y,z+.36),.059,.804,'Tarred iron',9)
   m.cyl((x,y,z+.694),.077,.079,'Old gilt',10)
   m.cyl((x,y,z+.819),.11,.241,'Tarred iron',10,.047)
 m.finish('Bridge Street • north pavement and station landing',GPC)
 m=Mesh()
 for a,b,name,ma,kind in [(0,4,'TESCO   express','Tube','shop'),(4,7,'P R E T','Bordeaux','cafe'),(12,14,'LOLA’S   CUPCAKES','Cornflower','pastry'),(14,16,'CAFFÈ   NERO','Cornflower','cafe'),(16,19,'T R E A T S','Burgundy','pastry'),(19,20,'NEWS','Tube','shop')]:
  bridge_shops(m,a,b,name,ma,rd,kind)
 concourse(m)
 for x in grid(2,72,10):
  p=bsat(x,1.708)
  li=practical('Arcade • fluorescent',local(p,WA,0,0,10.762-p.z),local(p,WA,0,.919,.731),5.18,.647,368)
  li.data.color=rgb('ffeed8')
 m.finish('Westminster • ticket hall, coffee and retail',GPC)
interchange()
