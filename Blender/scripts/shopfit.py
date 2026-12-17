"""Street-facing joinery, threshold details and independently lit shop interiors."""
for key,h,r,k in [('Old oak','8f593f',.478,.071),('Verde','355140',.137,.232),('Sherry','68362a',.105,.237),('Claret glass','3b1d2a',.172,.249),('Bone china','e1dfd4',.265,.148),('Seville','d78448',.361,.16),('Hearth','944634',.481,.11),('Fired tile','355e59',.296,.164),('Chalkboard','2b3534',.684,.071),('Tarnished copper','b66c43',.248,.721),('Rattan','c69d73',.379,.058),('Roast','37211b',.228,.19),('Black label','1b2428',.64,.095),('Grounds','683b2a',.412,.016)]:
 material(key,h,r,k)
 if key in ['Verde','Sherry','Claret glass','Fired tile']:mats[key].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.54
glass('Plate • shop','526976',.167)
t=mats['Plate • shop'].node_tree
bs=t.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=.106
fr=node(t,'ShaderNodeFresnel',-713,376);fr.inputs[0].default_value=1.482
op0=op(t,'MULTIPLY_ADD',-433,386);op0.inputs[1].default_value=.783;op0.inputs[2].default_value=.138
wire(t,fr,op0);wire(t,op0,next(n for n in t.nodes if n.type=='MIX_SHADER'))
tc=node(t,'ShaderNodeNewGeometry',-1527,-76)
n=noise(t,tc,-1362,-181,27,5)
rp=ramp(t,n,-1042,72,[(.269,'25302e'),(.593,'536461'),(.679,'9a8875')],'Street condensation')
wire(t,rp,bs,0,'Roughness')
bump0=bump(t,n,-724,-61,.00026,.041);wire(t,bump0,bs,0,'Normal')
class Bottles:
 def __init__(self):
  self.styles=[]
  for j in range(8):
   m=Mesh();col=['Claret glass','Verde','Sherry','Roast','Sherry','Verde','Claret glass','Fired tile'][j]
   cap=['Lantern red','Gold','Silver' if 'Silver' in mats else 'Steel','Bordeaux','Grip','Lantern red','Rattan','Bronze'][j]
   r=[.043,.036,.045,.047,.041,.032,.038,.035][j]
   lab=['Vellum','Linen','Black label','Bone china','Rattan','Ivory','Vellum','Black label'][j];ink='Ivory' if lab=='Black label' else 'Roast'
   y=.207 if j%3 else .169
   for lo,hi,a,b in [(0,.019,.923,1),(.018,y,1,1),(y-.001,y+.036,1,.374),(y+.034,y+.105,.372,.356)]:
    m.cyl((0,0,(lo+hi)*.5),a*r,hi-lo,col,11,b*r)
   m.cyl((0,0,y+.097),r*.428,.028,cap,11)
   m.cyl((0,0,y+.079),r*.413,.006,'Gilt',11)
   m.cyl((0,0,.094),r*1.016,.097 if j!=4 else .133,lab,11)
   for z in [.061,.139]:m.cyl((0,0,z),r*1.023,.004,cap,11)
   for z,d in [(.11,.026),(.106,.041),(.089,.046),(.084,.032),(.08,.037)]:
    m.box((0,-r*1.002,z),(d,.003,.0019),ink)
   m.ell((0,-r*1.017,.121),(.008,.004,.01),cap,7,5)
   self.styles.append(asset(m,'House pour • '+str(j)))
 def set(self,p,a,j,scale=1):
  scatter(self.styles[j%len(self.styles)],p,a,scale,'60   SOUTH BANK/65   Riverside Terrace/65c   Bottle collection' if p.x>0 else '50   WESTMINSTER/59   Whitehall/59j   Derby Gate')
def cafelabel(label0,p,a,x,y,z,h,ma,gd,d=.002):
 return label(label0,local(p,a,x,y,z),h,ma,gd,rot=(pi/2,0,a),depth=d)
def practical(name,p,q,w,h,kw):
 obj=lightarea('Hospitality • '+name,p,q,kw,'ffd4a5',w,h)
 obj.visible_glossy=False;obj.visible_volume_scatter=False;obj.visible_transmission=False
 obj.data.spread=2.51
 return obj
def pendant(m,x,y,h,z,i=1):
 m.cyl((x,y,h-.049),.08,.115,'Metal' if 'Metal' in mats else 'Black label',10)
 m.rod((x,y,z+.112),(x,y,h),.009,'Grip',6)
 m.cyl((x,y,z+.169),.046,.111,'Tarnished copper',10)
 for j,(r,d,q,t) in enumerate([(.178,.094,.223,.092),(.143,.091,.16,.121),(.058,.148,.116,.091),(.041,.214,.031,.064)]):
  m.cyl((x,y,z+d),r,t,'Tarnished copper' if i else 'Black label',15,q)
 m.hoop((x,y,z+.048),.204,.011,'Gilt',Z,19,5)
 m.ell((x,y,z+.022),(.122,.122,.072),'Streetlamp',12,6)
def lattice(m,x,y,z,w,h,trim):
 for s in [-1,1]:
  for dx,d,th,ma in [(.046,.132,.106,trim),(.098,.087,.017,'Nickel')]:
   m.box((x+s*(w*.5-dx),y,z+h*.5),(th,d,h),ma)
   m.box((x,y,z+h*(1+s)*.5-s*dx),(w,d,th),ma)
def counter_top(m,p,a,rd,x0,x1,y,z,depth,shop0):
 w=x1-x0;x=(x0+x1)*.5
 m.box((x,y,z+.501),(w,depth,.942),'Teak')
 m.box((x,y,z+.102),(w+.026,depth+.048,.157),'Black label')
 for j in grid(x0+.044,x1-.044,max(3,round(w/.064))):
  m.box((j,y-depth*.5,z+.551),(.044,.036,.776),'Varnish' if rd.random()<.694 else 'Old oak')
 m.box((x,y,z+1.01),(w+.13,depth+.112,.111),'Portland')
 m.box((x,y-depth*.5-.059,z+.981),(w+.142,.012,.024),'Tarnished copper')
 for i in (-1,1):
  m.rod((x+i*w*.382,y-depth*.5,z+.239),(x+i*w*.382,y-depth*.5-.174,z+.239),.022,'Gold',8)
 m.rod((x0+.031,y-depth*.5-.17,z+.238),(x1-.031,y-depth*.5-.17,z+.238),.022,'Gold',8)
 for u in range(5):
  for j in range(rd.randrange(1,6)):
   xx=x0+.202+.092*u;yy=y-.031;zz=z+1.087+j*.024
   m.cyl((xx,yy,zz),.037,.111,'Vellum',9,.047)
   m.cyl((xx,yy,zz+.048),.047,.019,'Ivory',10)
   m.cyl((xx,yy,zz),.045,.054,'Hearth',10)
 if w>2.181:
  coffee_accessories(m,x0,x1,y,z,rd)
  xx=x1-.69
  for i in [-1,1]:m.box((xx+i*.389,y,z+1.25),(.113,.424,.408),'Steel')
  m.box((xx,y,z+1.439),(.836,.524,.219),'Tarnished copper')
  m.box((xx,y-.281,z+1.445),(.733,.077,.153),'Nickel')
  for i in [-.234,0,.234]:
   m.cyl((xx+i,y-.205,z+1.294),.046,.114,'Steel',10)
   m.rod((xx+i,y-.237,z+1.29),(xx+i+.056,y-.441,z+1.268),.021,'Grip',7)
   m.ell((xx+i,y-.331,z+1.466),(.027,.018,.029),'Interior light',7,4)
   m.cyl((xx+i,y-.187,z+1.152),.048,.089,'Bone china',10)
   for k in range(3):m.cyl((xx+i,y+.135,z+1.591+k*.062),.056,.079,'Bone china',11,.042)
shoprooms=[]
bottles=None
def rack(m,p,a,x0,x1,y,z,rd,big=False):
 w=x1-x0;x=(x0+x1)*.5
 for s in [-1,1]:
  m.box((x+s*(w*.5-.025),y,z+.646),(.055,.279,1.513),'Old oak')
  m.box((x+s*(w*.5-.024),y-.15,z+.626),(.029,.021,1.429),'Tarnished copper')
 for j in range(3):
  h=z+.446*j
  m.box((x,y,h),(w,.328,.059),'Teak')
  m.box((x,y-.17,h-.006),(w,.027,.033),'Tarnished copper')
  m.box((x,y-.081,h-.036),(w-.098,.063,.023),'Interior light')
  num=max(2,int((w-.177)/(.142 if big else .233)))
  for i,xx in enumerate(grid(x0+.124,x1-.124,num-1)):
   if rd.random()<.165:continue
   bottles.set(local(p,a,xx+rd.uniform(-.016,.016),y+rd.uniform(-.078,.072),h+.031),a+rd.uniform(-.482,.482),rd.randrange(8),rd.uniform(.823,1.153))
def menuprint(m,p,a,x,y,z,w,title,rows,gd,rd,light=False):
 # Menu headings with individual lines. No copied signage artwork.
 m.box((x,y,z),(w,.074,w*.986),'Old oak')
 m.box((x,y-.042,z),(w-.039,.031,w*.948),'Vellum' if light else 'Chalkboard')
 ink='Black label' if light else 'Vellum'
 cafelabel(title,p,a,x,y-.064,z+w*.359,w*.092,ink,gd)
 for i,txt in enumerate(rows):
  zz=z+w*(.211-i*.161)
  cafelabel(txt,p,a,x,y-.066,zz,w*.049,ink,gd)
  m.box((x,y-.068,zz-w*.064),(w*rd.uniform(.341,.661),.003,w*.003),ink)
 for s in [-1,1]:
  for t0 in [-1,1]:m.rod((x+s*w*.449,y-.058,z+t0*w*.444),(x+s*w*.449,y-.074,z+t0*w*.444),.009,'Nickel',6)
def new_shop(m,p,a,L,H,title,trim,sign,board,depth,brow,coat,lit,gd):
 rd=Random(sum(ord(x) for x in title)*53)
 long=depth>3;deep=8.42 if long else depth;tall=H-brow
 n=2*max(2,round(L/2.713));w=L/n;near=title.startswith('ZEN')
 def at(x,y,z):return local(p,a,x,y,z)
 m.reset(p,a)
 m.box((0,deep*.5,-.023),(L,deep,.162),'Granite')
 m.box((0,deep*.5,H-.126),(L+.069,deep,.283),'Varnish' if long else 'Marl')
 m.box((0,deep-.084,H*.487),(L,.178,H-.146),'Hearth' if long and title.startswith(('LA','S ')) else 'Teak' if long else 'Portland')
 for s in (-1,1):
  m.box((s*(L*.5-.074),deep*.5,H*.482),(.154,deep,H*.994),trim)
  m.box((s*(L*.5-.103),-.031,tall*.491),(.237,.237,tall),trim)
  m.box((s*(L*.5-.103),-.046,.233),(.261,.271,.457),'Granite')
  m.box((s*(L*.5-.183),-.051,tall-.183),(.336,.239,.282),'Nickel')
 for j in range(n):
  x=(j+.5)*w-L*.5;door=abs(x)<w*.721;s=1 if x>0 else -1
  dy=.312 if door else .068
  m.box((x-w*.5,0,tall*.506),(.091,.215,tall),trim)
  m.box((x-w*.5,-.112,tall*.507),(.026,.016,tall),'Nickel')
  m.box((x,0,tall-.083),(w,.203,.101),trim)
  mm=2.418 if tall>2.623 else tall-.241
  m.box((x,.015,mm),(w,.177,.106),trim)
  m.face([(x-w*.5,.049,mm),(x+w*.5,.049,mm),(x+w*.5,.049,tall),(x-w*.5,.049,tall)],'Plate • shop')
  if door:
   # Fold a real door leaf back into the dining room. Preserve the threshold and reveal.
   m.box((x+s*(w*.5-.039),.172,mm*.496),(.097,.487,mm),trim)
   m.box((x,.14,mm-.034),(w,.455,.091),trim)
   m.box((x,.041,.031),(w,.551,.084),'Granite')
   for d in grid(-.189,.314,10):m.box((x,d,.076),(w-.099,.017,.013),'Nickel')
   ang=(-1.257 if long and title.startswith('LA') and x>0 else 0.)
   q=at(x+s*w*.5,dy,0)-unit(a+ang)*w*.5*s
   m.reset(q,a+ang)
   lattice(m,0,0,.073,w-.036,mm-.103,trim)
   for y in [-1,1]:
    m.cyl((-s*w*.326,.119*y,1.192),.023,.843,'Nickel',10)
    for h in (1.503,.874):m.rod((-s*w*.326,.017*y,h),(-s*w*.326,.117*y,h),.015,'Nickel',8)
   m.box((0,.017,.195),(w-.116,.108,.213),'Nickel')
   m.box((0,-.027,1.661),(.303,.018,.114),'Chalkboard')
   cafelabel('PUSH',q,a+ang,0,-.042,1.663,.058,'Vellum',gd)
   m.face([(-w*.465,.012,.237),(w*.465,.012,.237),(w*.465,.012,mm-.088),(-w*.465,.012,mm-.088)],'Plate • shop')
   m.box((s*.274,0,mm-.129),(.419,.111,.069),'Steel')
   m.reset(p,a)
   continue
  m.face([(x-w*.5,dy,.163),(x+w*.5,dy,.163),(x+w*.5,dy,mm),(x-w*.5,dy,mm)],'Plate • shop')
  m.box((x,.029,.164),(w+.012,.179,.276),trim)
  m.box((x,-.021,.309),(w+.01,.182,.028),'Steel')
  for z in (.923,1.482):
   if (near and abs(x)<2.167 or title.startswith('LA') and -2.247<x<0):continue
   for u in range(5):m.rod((x+(u-2)*.11,.061,z),(x+(u-2)*.11,.048,z),.014,'Ivory',7)
  if long:continue
  if coat:
   # Visitor reception, ticket desks, queues and souvenir stock.
   if j%3==0:
    m.box((x,1.196,.53),(w-.062,.673,1.014),trim)
    m.box((x,1.165,1.044),(w-.037,.687,.073),'Old oak')
    m.box((x+.473,1.2,1.29),(.033,.037,.451),'Nickel')
    m.box((x,1.2,1.295),(.096,.106,.359),'Grip')
    m.box((x,1.193,1.491),(.672,.082,.381),'Bistro' if 'Bistro' in mats else 'Black')
    m.box((x,1.143,1.491),(.593,.029,.316),'Desk')
    cafelabel('TICKETS',p,a,x,1.113,1.497,.084,'Vellum',gd)
   elif j%3==1:
    m.box((x,1.719,1.379),(w-.079,.411,2.338),'Teak')
    for sz in [.447,.879,1.271,1.689,2.093]:
     m.box((x,1.387,sz),(w-.092,.337,.038),'Old oak')
     for i in range(6):
      h=rd.uniform(.176,.352)
      m.box((x+(i-2.5)*.183,1.327,sz+h*.5+.022),(.162,.143,h),rd.choice(['Verde','Hearth','Ivory','Teal','Corten','Old oak','Seville']))
   else:menuprint(m,p,a,x,1.783,1.716,.953,'THE RIVER',['TICKETS','GROUPS','COLLECTION','EXIT'],gd,rd,True)
  if j%2==0:pendant(m,x,.532,H-.24,tall-.844,j%4)
 if not long and not coat:
  for s in [-1,1]:
   x=s*(L*.251+w*.5);dw=L*.493-w-.391
   if near or s<0:
    counter_top(m,p,a,rd,x-dw*.5,x+dw*.5,.728,.062,.578,near)
    if near and s>0:cakes(m,x-.176,.624,1.13,rd)
    if near and s<0:salver(m,x-.267,.618,1.131,.243,rd)
    rack(m,p,a,x-dw*.421,x+dw*.421,deep-.316,1.259,rd)
   else:
    m.box((x,1.107,.56),(dw,.884,1.013),'Black label')
    m.box((x,1.093,1.074),(dw+.082,.916,.096),'Old oak')
   menuprint(m,p,a,s*w*1.488,.251,1.46,.662,'ZEN CAFÉ' if near else 'Welcome',['ESPRESSO','FLAT WHITE','TEA','PASTRIES'] if near else ['COUNTY HALL','RECEPTION','LONDON','GUESTS'],gd,rd,True)
  if near:
   for sign0 in [-1,1]:
    for k in [-.137,.137]:
     m.box((sign0*w*1.488+k,.318,1.924),(.018,.024,1.653),'Bronze')
     m.box((sign0*w*1.488+k,.307,2.796),(.062,.081,.112),'Grip')
  m.box((.017,deep-.19,1.281),(w*1.347,.137,2.453),'Teak')
  lattice(m,0,deep-.286,.17,w*1.383,2.381,trim)
  m.box((0,deep-.317,1.637),(.694,.021,.916),'Chalkboard')
  cafelabel('COFFEE',p,a,0,deep-.345,1.784,.133,'Civic cream' if 'Civic cream' in mats else 'Vellum',gd)
 if long:shoprooms.append((p,a,L,H,title,trim,sign,board,deep))
 # Projecting fascia with underside brackets, jointed metal drip and enamel return.
 m.box((0,-.089,H-brow*.5),(L+.066,.341,brow),board)
 m.box((0,-.255,H+.012),(L+.149,.187,.054),trim)
 m.box((0,-.241,H-brow+.01),(L+.103,.219,.042),'Gilt')
 for x in grid(-L*.5+.171,L*.5-.171,max(3,round(L/1.621))):
  m.box((x,-.166,H-brow-.067),(.049,.327,.054),'Bronze')
  m.rod((x,-.041,H-brow-.293),(x,-.266,H-brow-.054),.02,trim,6)
  m.rod((x,-.219,H-.13),(x,-.281,H-.13),.017,'Nickel',8)
 if title:
  cafelabel(title,p,a,0,-.284,H-brow*.519,min(.613*brow,L*.719/(len(title)*.714)),sign,gd,.011)
  if not long:
   for x in [-L*.32,0,L*.32]:
    m.rod((x,-.251,H-.066),(x,-.694,H+.119),.021,'Grip',7)
    m.box((x,-.712,H+.106),(.583,.167,.104),'Rail')
    m.box((x,-.714,H+.046),(.527,.094,.027),'Streetlamp')
   practical(title+' • fascia',at(0,-.906,H-.008),at(0,-.261,H-brow*.667),L*.878,.203,66)
 if lit and not long:
  practical(title+' • display',at(0,.581,H-.59),at(0,1.481,1.031),L*.923,.551,341)
