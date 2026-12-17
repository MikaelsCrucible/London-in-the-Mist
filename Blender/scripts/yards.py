"""The surviving medieval hall, the Members’ arcade, cloistered forecourt and ironwork.
Front datum of Westminster Hall set by footprint 367642704. See Yard0 to Yard3 and survey.npz."""
GY=GW+'/58   Great Hall & Yard'
def hall():
 m=Mesh();o=V((-277.316,-413.383,5.121));a=pi-.15165
 def pt(x,y,z=0):return local(o,a,x,y,z)
 m.reset(o,a)
 # Roof profile sampled across the ridge. The OSM envelope formerly enclosed a much taller block here.
 m.box((0,38.06,4.832),(24.022,76.283,13.291),'Bath')
 pyramid(m,0,38.358,11.385,25.31,24.81,76.85,.512,76.85,'Roof lead')
 m.box((0,38.323,25.34),(.442,77.48,.413),'Dull lead')
 for s in (-1,1):
  m.box((s*12.09,38.259,11.911),(.795,76.718,1.313),'Weather bed')
  for y in grid(.652,76.114,63):
   m.rod((s*12.38,y,11.693),(s*.183,y,25.371),.039,'Dull lead',6)
  for t in (.21,.491,.751):
   m.box((s*(12.433-12.051*t),38.23,11.474+t*13.89),(.096,75.82,.107),'Dull lead')
  for j in range(13):
   y=6.642+j*5.73
   if j<12:
    m.reset(pt(s*12.042,y+2.88),a+s*pi/2)
    lancet_lead(m,0,-.075,4.451,3.648,6.543,3)
    m.box((0,-.118,11.168),(5.766,.352,.419),'Hood mould')
    m.box((0,-.35,11.461),(5.783,.243,.201),'Relief')
    m.reset(o,a)
   m.box((s*13.074,y,4.409),(2.992,1.361,12.124),'Bath')
   m.beam((s*14.327,y,9.97),(s*12.047,y,12.901),1.612,.644,'Weather bed')
   for z in (2.411,6.256,9.391):m.box((s*13.261,y,z),(2.977,1.63,.284),'Hood mould')
   m.cyl((s*12.616,y-1.197,6.02),.09,11.55,'Dull lead',7)
 # The gable and projecting, corbelled door hood are separated from the roof.
 for s in (-1,1):
  if s>0:m.face([(-12.237,-.277,10.705),(12.237,-.277,10.705),(0,-.276,25.604)],'Bath')
  for i in range(3):
   m.beam((0,-.449,25.526+i*.214),(s*12.553,-.449,11.461+i*.214),.642-.111*i,.251,'Relief' if i!=1 else 'Hood mould')
  for j in range(20):
   t=j/20.4
   p=V((s*(.297+11.895*t),-.395,25.467-13.34*t))
   m.rod(p,p+V((s*.146,-.096,.38)),.116,'Hood mould',7,.109)
   m.ell(p+V((s*.149,-.076,.424)),(.16,.148,.158),'Relief',7,4)
  # Flanking towers, narrow stair slits and square merlons.
  x=s*10.751
  m.box((x,1.794,8.247),(7.174,8.815,19.582),'Bath')
  for h in (2.44,5.863,12.419,17.374):
   for z,w,ma in [(h-.14,7.424,'Hood mould'),(h+.133,7.688,'Weather bed'),(h+.277,7.77,'Relief')]:
    m.box((x,1.783,z),(w,w+1.567,.174),ma)
  battlement(m,x,1.76,18.319,7.49,9.012,'Bath',5)
  for side in (0,s*pi/2,pi,-s*pi/2):
   m.reset(pt(x,1.782),a+side);w=4.479 if abs(sin(side))<.6 else 3.629
   for u in (-2.463,0,2.463):
    if u==0:
     lancet_lead(m,u,-w,6.522,1.878,4.46,2)
     lancet(m,u,-w-.121,13.36,1.827,3.174,'Window','Hood mould',1,.083,1)
    else:
     lancet(m,u,-w,6.262,1.013,5.166,'Recess dark','Relief',0,.058,0)
     effigy(m,u,-w-.21,7.009,.892,1,'Weather bed')
     spire(m,(u,-w-.254,9.775),.486,1.369,'Relief',6,'Hood mould',1)
   for u in grid(-2.77,2.77,7):
    m.cyl((u,-w-.063,12.089),.153,.444,'Relief',6,.244)
   for u in grid(-2.78,2.78,5):lancet(m,u,-w-.117,.872,.855,3.648,'Tournai','Hood mould',0,.058)
  m.reset(o,a)
  x=s*13.441;y=-1.691
  m.cyl((x,y,9.591),1.031,21.772,'Bath',10,s=False)
  m.cyl((x,y,20.474),1.157,.537,'Hood mould',10,s=False)
  for b in ring(8):
   m.reset(pt(x,y),a+b)
   m.box((0,-.919,20.938),(.441,.337,.571),'Relief')
   for h in [3.43,9.571,15.393]:m.box((0,-1.017,h),(.164,.047,.989),'Tournai')
  m.reset(o,a)
 # Deep portal and transom gallery.
 hallglass(m,0,-.45,6.576,10.218,13.699)
 for j in range(6):lancet(m,0,-.453-.211*j,.031,5.741+j*.388,4.947+.092*j,'Old oak' if j==0 else None,'Relief' if j%2 else 'Hood mould',0,.149)
 for x in grid(-2.694,2.694,18):m.box((x,-.514,1.671),(.037,.124,3.309),'Waxed wood')
 for s in (-1,1):
  for h in [.528,1.917,2.781]:
   m.box((s*1.673,-.65,h),(2.21,.085,.073),'Wrought')
   for x in grid(.873,2.593,4):m.ell((s*x,-.678,h),(.043,.031,.043),'Steel',6,3)
  m.hoop((s*.32,-.72,1.671),.098,.013,'Monument',Y,12,5)
  for x in [4.596,5.874]:
   lancet(m,s*x,-.738,.336,1.054,4.991,'Hood mould','Relief',0,.13)
   effigy(m,s*x,-.907,1.476,1,2)
 for j in range(3):m.box((0,-.924,5.299+j*.272),(14.331,1.758+.144*j,.184),'Relief' if j%2 else 'Hood mould')
 for x in grid(-6.73,6.73,20):
  m.cyl((x,-1.712,5.28),.131,.642,'Bath',7,.246)
  rosette(m,x,-1.926,5.599,.219,4)
 spire(m,(0,-.354,25.159),.428,2.681,'Relief',7,'Bath',2)
 m.finish('Westminster Hall • hammer-beam roof exterior & great north window',GY)
hall()

def hallwings():
 m=Mesh();o=V((-277.316,-413.383,5.121));a=pi-.15165
 def pt(x,y,z=0):return local(o,a,x,y,z)
 for id0,roof in [(367642724,11.412),(5465171,11.837),(367642700,36.426),(367642699,37.21)]:
  g=buildings[id0][1].simplify(.242)
  m.prism(g,1.124,roof,'Bath' if id0==367642724 else 'Anston','Roof lead')
  m.prism(g.buffer(.247,join_style=2),roof-.27,roof+.103,'Relief','Roof lead')
 m.reset(o,a)
 pyramid(m,24.13,9.074,6.354,10.937,20.66,14.386,18.709,.617,'Roof lead')
 pyramid(m,15.334,45.89,6.331,9.329,6.412,60.792,.502,59.981,'Roof lead')
 for y in grid(3.822,14.279,2):
  for x in grid(15.392,33.5,14):m.rod((x,y,6.371),(x,9.075,11.076),.037,'Steel',5)
 for j in range(11):
  for s in (-1,1):
   x=18.103 if s>0 else -16.073
   if j%2==0:m.reset(pt(x+s*2.113,19.847+j*5.674),a+s*pi/2)
   else:m.reset(pt(x,19.847+j*5.674),a+s*pi/2)
   m.box((0,.329,3.405),(1.843,1.729,7.957),'Bath')
   pyramid(m,0,.259,7.347,8.055,2.058,1.892,.204,1.683,'Dull lead')
   if j<10:
    m.reset(pt(x,22.692+j*5.674),a+s*pi/2)
    lancet_lead(m,0,-.052,1.833,2.471,3.628,2)
    m.box((0,-.215,5.701),(5.821,.381,.286),'Relief')
    m.box((0,-.235,.191),(5.792,.406,.364),'Hood mould')
 # West range to St Stephen's Porch.
 for start,end in (((14.057,2.511),(33.468,2.019)),((33.468,2.019),(34.214,16.176)),((34.214,16.176),(19.437,16.043))):
  p=pt(*start);d=pt(*end)-p;ll=d.length;n=round(ll/4.063)
  m.reset(p,angle(d))
  for j in range(n):
   x=(j+.5)*ll/n
   m.box((x,-.127,3.32),(ll/n+.02,.358,6.463),'Bath')
   xw=ll/n*.593
   m.box((x,-.329,3.688),(xw,.076,2.169),'Office')
   m.face([(x+xw*.5*cos(t),-.369,4.765+xw*.449*sin(t)) for t in grid(0,pi,18)],'Office')
   for i in range(2):
    m.path([(x+(xw*.51+.157*i)*cos(t),-.421,4.722+(xw*.49+.139*i)*sin(t)) for t in grid(0,pi,18)],.106,'Hood mould' if i else 'Relief')
   for dx in [-xw*.5,0,xw*.5]:m.cyl((x+dx,-.437,3.586),.102,2.396,'Relief',7)
   m.box((x,-.488,2.512),(xw+.551,.482,.173),'Relief')
   m.box((x-ll/n*.468,-.287,3.322),(.486,.599,6.194),'Bath')
   m.box((x,-.408,4.312),(xw,.106,.092),'Relief')
  for z in (.373,1.787,6.104,6.372):m.box((ll/2,-.298,z),(ll+.253,.677,.202),'Hood mould' if z<5 else 'Relief')
 m.reset(o,a)
 # Cross-axis with the great west door and three upper lights.
 m.box((3.054,85.76,29.296),(27.522,13.763,4.287),'Anston')
 for side in (0,1,2):
  p=pt(2.349,78.608) if side==0 else pt(17.721,85.788) if side==1 else pt(2.918,92.744)
  w=29.476 if side!=1 else 14.747
  m.reset(p,a+side*pi/2)
  for h in [1.682,4.476,10.52,12.11,22.61,24.47,29.981,31.866]:
   m.box((0,-.196,h),(w+.381,.93,.381),'Hood mould')
   m.box((0,-.448,h+.257),(w+.816,.741,.144),'Relief')
  for j in grid(-w/2,w/2,3 if side==1 else 6):
   m.cyl((j,-.441,16.21),.459,32.51,'Anston',8,s=False)
   for h in (4.243,10.772,13.119,22.535,30.172):
    m.cyl((j,-.497,h),.69,.532,'Relief',8,.583,s=False)
   spire(m,(j,-.499,31.738),.748,6.143,'Relief',6,'Carving',2)
  if side==1:
   for j in range(5):lancet(m,0,-.487-.184*j,0,7.81+j*.481,10.12+j*.237,'Old oak' if j==0 else None,'Relief' if j%2 else 'Weather bed',0,.174)
   for k in (-5.752,5.752):
    lancet(m,k,-.64,2.845,1.668,5.811,'Recess dark','Relief',0,.111)
    effigy(m,k,-.842,3.585,1.249,int(k>0))
  for j in range(3 if side==1 else 6):
   x=(j+.5)*w/(3 if side==1 else 6)-w*.5
   if side!=1:lancet_lead(m,x,-.143,2.008,3.374,7.692,3)
   for z,h in [(12.598,9.216),(24.857,4.844)]:lancet_lead(m,x,-.147,z,3.261,h,3)
   for z in (11.384,23.661,31.246):
    for k in [-1.276,-.424,.424,1.276]:rosette(m,x+k,-.364,z,.389,4)
 m.finish('St Stephen’s Porch • court range and nave buttresses',GY)
hallwings()
def yardwalk():
 m=Mesh()
 # Open arcade parallel to the east wing, with stone vaults and parapet. The bay rhythm follows OSM 367642706.
 p=V((-242.132,-365.117,5.188));q=V((-247.33,-417.733,5.188));d=q-p;a=angle(d)
 w=d.length/11
 m.reset(p,a)
 m.box((d.length*.5,2.979,4.625),(d.length+.661,6.471,.637),'Limestone grey')
 m.box((d.length*.5,2.979,4.967),(d.length+.88,6.851,.215),'Hood mould')
 for j in range(12):
  x=w*j
  m.box((x,.151,1.967),(1.055,1.402,4.262),'Repoint')
  for dx in [-.436,.436]:
   m.cyl((x+dx,-.446,2.037),.133,4.211,'Relief',7)
   for h in (.417,2.266,3.824):m.cyl((x+dx,-.476,h),.209,.214,'Weather bed',7,.189)
  for z in (.261,.941,2.301,4.181,5.46):
   m.box((x,.052,z),(1.31,1.635,.31),'Repoint' if z>2.5 else 'Limestone grey')
   m.box((x,.052,z+.18),(1.425,1.759,.117),'Hood mould')
  m.box((x,-.431,5.726),(.79,.712,2.07),'Repoint')
  lancet(m,x,-.824,5.049,.464,1.431,'Recess dark','Relief',0,.067)
  spire(m,(x,-.51,6.511),.486,2.04,'Relief',6,'Bath',1)
  if j==11:continue
  mid=x+w*.5;r=w*.5-.515
  for k in range(14):
   q0=k/14*pi;q1=(k+1)/14*pi
   b=[(mid+cos(t)*r,2.274+sin(t)*1.831) for t in (q0,q1)]
   v=[(x1,y,z0) for y in (-.491,1.033) for x1,z0 in [b[0],b[1],(b[1][0],4.577),(b[0][0],4.577)]]
   m.add(v,cube,'Repoint')
  for b in [-.578,-.743]:
   m.path([(mid+(r+.044)*cos(t),b,2.295+1.891*sin(t)) for t in grid(0,pi,21)],.102,'Hood mould' if b>-.6 else 'Relief',7)
  for dx in [-1,1]:
   m.rod((mid+r*dx,-.51,2.387),(mid,2.843,4.451),.104,'Relief')
   rosette(m,mid+r*dx*.796,-.642,3.959,.278,4)
  for dx in grid(-1.702,1.702,4):
   m.cyl((mid+dx,-.131,5.52),.083,1.034,'Relief',6)
   m.hoop((mid+dx,-.223,5.551),.323,.046,'Limestone grey',Y,8)
  m.box((mid,-.131,6.014),(w,.471,.196),'Repoint')
  m.box((mid,2.879,.011),(w+.001,6.032,.124),'Pavement')
 m.finish('Pale arcade • eleven arched openings',GY)
yardwalk()


def parliament_rail(m,pa,pb,z=5.183,h=2.81,pier=True,gates=False):
 p,q=pz(pa,z),pz(pb,z);d=q-p;a=angle(d);ll=d.length
 n=1 if gates else max(1,round(ll/(4.269 if pier else 2.749)))
 w=ll/n
 m.reset(p,a)
 for i in range(n):
  x=(i+.5)*w
  if not gates:
   m.box((x,0,h*.069-.093),(w+.027,.499 if pier else .264,.163*h+.222),'Tournai' if pier else 'Stone')
   m.box((x,0,h*.164),(w+.034,.594 if pier else .291,.11),'Limestone grey')
  for v in ([.079,.144,.652,.759,.914] if gates else [.261,.817,.921]):
   m.box((x,0,h*v),(w+.025,.082,.058),'Wrought')
  count=max(4,round(w/.158))
  for j in range(count):
   u=(i+(j+.5)/count)*w
   h0=h+(sin((j+.5)/count*pi)*.495 if gates else 0)
   foot=.048*h if gates else .169*h
   m.cyl((u,0,(h0+foot)/2),.021 if pier else .016,h0-foot,'Wrought',6)
   if pier:
    m.cyl((u,0,h0-.062),.044,.148,'Black bronze',6,.009)
    if j%4==1:m.ell((u,0,h*.866),(.061,.057,.066),'Black bronze',6,4)
   if gates and j%2==0:
    m.hoop((u+.077,0,h*.711),.141,.019,'Wrought',Y,10,4)
    m.hoop((u+.077,0,h*.219),.142,.021,'Black bronze',Y,10,4)
  if gates:
   m.path([((i+t)*w,-.011,h*.929+sin(t*pi)*.516) for t in seq(21)],.064,'Wrought',7)
   m.hoop((x,0,h*.676),.451,.062,'Wrought',Y,28,5)
   for k in range(4):
    m.box((x+.152*(k-1.5),-.018,h*.672),(.027,.06,.632),'Black bronze')
    m.box((x,-.032,h*.672+.154*(k-1.5)),(.649,.073,.033),'Black bronze')
 for j in range(n+1):
  x=w*j
  if pier:
   width=.768 if gates or j in (0,n) else .539
   m.box((x,0,h*.485),(width,width,h+.326),'Weather bed')
   for t,sz in [(.203,1.2),(.862,1.188),(.961,1.219),(1.036,1.299)]:
    m.box((x,0,h*t),(width*sz,width*sz,.149),'Relief' if t>.91 else 'Hood mould')
   pyramid(m,x,0,h*1.069,h+.444,width*1.353,width*1.353,width*.371,width*.371,'Hood mould')
   m.ell((x,0,h+.481),(.123,.123,.152),'Anston',7,4)
  else:m.cyl((x,0,h*.506),.039,h,'Wrought',7)
 m.reset()
def yardplant(k,small=True):
 # Closely pollarded decorative trees, previously missing in overhead comparisons.
 rd=Random(k*117+297);m=Mesh();n=7 if small else 11
 top=2.151 if small else 2.98;r0=.084 if small else .464
 m.cyl((0,0,top*.5),r0,top+.218,'Bark',10,r0*.659)
 for j in range(7):
  u=unit(j*.898);m.rod(u*r0*1.973,u*.1+Z*.592,r0*.27,'Bark',6,r0*.15)
 def sprout(p,a,l,r,up,level):
  q=p+unit(a)*l*.59+Z*(up*.327)
  v=q+unit(a+rd.uniform(-.65,.7))*l*.551+Z*(up*.744)
  branch(m,[p,q,v],[r,r*.72,r*.41],'Bark' if r>.046 else 'Twig',5)
  if level:
   for b in (-1,1):sprout(v,a+rd.uniform(.33,1.47)*b,l*rd.uniform(.43,.805),r*.514,up*rd.uniform(.479,1.045),level-1)
   if not small and level>1:sprout(q,a+1.31,l*.423,r*.348,up*.892,level-1)
  else:
   for _ in range(rd.randrange(3,9) if small else rd.randrange(0,4)):
    root=q.lerp(v,rd.random());alpha=rd.uniform(0,6.28)
    leaf(m,root,unit(alpha)*rd.uniform(.09,.161)+Z*rd.uniform(-.166,.076),unit(alpha+pi/2)*.137,rd.choice(['Bud','Olive','Ochre','Umber']),False)
 for b in ring(n):
  sprout(Z*top,b,rd.uniform(.49,.938)*(1 if small else 2.921),r0*.593,rd.uniform(.161,.513)*(1 if small else 4.879),3 if small else 4)
 return m.finish('New Palace Yard • pollard '+str(k),parts)
def silverjubilee():
 m=Mesh();lawn=max(polys(next(g for i,t,g in geo['zones'] if i==1444384322)),key=lambda v:v.area)
 yard=Polygon([(-323.03,-353.1),(-314,-345.411),(-241.515,-347.819),(-238,-367),(-245,-420),(-315.76,-409.81),(-324.84,-385.44)])
 green=sh.union_all([g for i,t,g in geo['zones'] if i in (54497643,413062038,1190221874,1444384324)])
 floorpatch(m,yard-green-lawn,None,5.222,'Setts')
 floorpatch(m,green,5.117,5.264,'Grass')
 floorpatch(m,lawn,5.072,5.517,'Tournai','Grass')
 floorpatch(m,lawn.buffer(.178)-lawn,5.071,5.568,'Tournai','Hood mould')
 # X of the ventilation feature follows OSM 162513945. The returns indicate flush grilles in the turf.
 m.reset((-315.77,-345.751,5.271),-.778)
 for u in grid(1.446,14.148,5):
  for v in [-6.492,-3.197]:
   m.box((u,v,0),(2.371,2.565,.229),'Granite')
   m.box((u,v,.127),(2.259,2.49,.077),'Wrought')
   for j in range(21):m.box((u+(j-10)*.105,v,.179),(.039,2.447,.037),'Zinc')
 m.reset()
 for a,b in chain([(-229.942,-347.651),(-240.72,-346.44),(-241.37,-346.98),(-314.81,-344.85),(-323.38,-352.88),(-323.748,-369.518)]):
  parliament_rail(m,a,b)
 for y0,y1,g in [(-369.518,-374.251,1),(-374.251,-379.599,0),(-379.599,-384.535,1),(-384.535,-410.114,0),(-410.114,-432.849,0)]:
  def corner(y):return (-323.38+(y+352.88)*.02396,y)
  parliament_rail(m,corner(y0),corner(y1),5.197,3.198 if g else 2.81,True,g)
 for u in range(2):
  b=lawn.exterior.simplify(.194)
  if u==1:b=LineString([(-323.12,-409),(-323.123,-393.379),(-317.8,-393.95),(-315.6,-405.67)])
  for p,q in chain(list(b.coords)):parliament_rail(m,p,q,5.493 if not u else 5.213,.943 if not u else 1.138,False)
 m.finish('Barry • granite setts, court railings & square gate piers',GY)
 rd=Random(34711);small=[yardplant(k) for k in range(3)]
 trees0=[yardplant(k,False) for k in (3,4)]
 for e in np.arange(0,lawn.exterior.length,3.126):
  p=lawn.buffer(-.66).exterior.interpolate(max(.01,e/lawn.exterior.length),normalized=True)
  if abs(p.x+271.95)<3.045 and p.y<-380:continue
  scatter(rd.choice(small),(p.x,p.y,5.513),rd.random()*6.28,rd.uniform(.949,1.14),GY)
 for x,y in [(-267.069,-351.435),(-254.917,-351.903),(-278.456,-350.992),(-301.453,-350.09),(-290.08,-350.533)]:
  scatter(rd.choice(trees0),(x,y,5.197),rd.random()*6.28,rd.uniform(.861,1.219),GY)
 for x,y in [(-243.8,-361.897),(-255.3,-397.34),(-248.86,-382.748),(-301.1,-398.717),(-310.315,-386.18),(-310.214,-369.227),(-321.337,-369.157),(-321.338,-384.44)]:
  scatter(pav_lamp,(x,y,5.227),0,1.,GY)
 # The centre of the basin is surveyed. The spout profile is interpretive.
 m=Mesh()
 for z,r,h,ma in [(.103,3.297,.477,'Basalt'),(.427,2.991,.251,'Granite'),(.617,2.932,.123,'Limestone grey'),(.742,2.712,.071,'Reflect'),(.834,1.537,.193,'Basalt'),(1.135,1.042,.481,'Black bronze'),(1.476,.794,.147,'Tournai'),(1.879,.342,.676,'Black bronze')]:m.cyl((0,0,z),r,h,ma,36)
 m.hoop((0,0,.794),2.898,.126,'Relief',Z,48,7)
 m.hoop((0,0,1.533),.839,.116,'Black bronze',Z,24,7)
 for a in ring(19):
  u=unit(a)
  m.path([u*(.553+t*1.914)+Z*(1.511+.493*t-1.249*t*t) for t in seq(11)],.018,'Dew',5)
 m.ell((0,0,2.263),(.291,.291,.294),'Gilt')
 x,y=-271.711,-379.983
 fountain=m.finish('Silver Jubilee • fountain',GY,(x,y,5.341+levels.ground(x,y)))
 fountain['Survey fixed']=True
silverjubilee()
log('Great Hall • Westminster medieval roof, arcade, garden and railings')

def west_green():
 # Replace two survey proxies that were interpreted as little houses.
 group=GW+'/58   Great Hall & Yard'
 m=Mesh()
 for p,q in chain([(-325.32,-433.86),(-326.31,-478.47),(-325.15,-482.11),(-322.71,-485.08),(-314.55,-487.84)]):
  parliament_rail(m,p,q,5.136,1.331,False)
 green=next(g for i,t,g in geo['zones'] if i==111435388)
 floorpatch(m,green,None,5.194,'Grass')
 m.finish('Cromwell Green • lawn and ironwork',group)
 m=Mesh();x,y=-314.432,-456.332;z=5.173+levels.ground(x,y)
 for h,w,d,t,ma in [(.113,5.424,5.478,.583,'Tournai'),(.443,4.781,4.778,.169,'Portland'),(.579,3.823,3.8,.211,'Relief'),(.779,3.219,3.213,.221,'Weather bed'),(1.062,2.945,2.915,.543,'Portland'),(1.43,2.533,2.583,.193,'Hood mould'),(2.341,2.29,2.46,1.691,'Portland'),(3.147,2.437,2.791,.212,'Repoint'),(3.341,2.526,2.847,.193,'Hood mould'),(3.553,2.181,2.311,.261,'Portland')]:
  m.box((0,0,h),(w,d,t),ma)
 # Recumbent bronze companion.
 m.ell((-.036,-1.762,1.21),(.443,.812,.314),'Black bronze')
 for s in (-1,1):
  m.ell((.251,-1.819+s*.229,.984),(.566,.139,.157),'Black bronze')
 m.ell((.136,-1.629,1.551),(.354,.338,.397),'Black bronze')
 m.ell((.333,-1.651,1.482),(.226,.217,.143),'Monument')
 for k in range(6):
  a=k*.586
  m.ell((.104,-1.669+cos(a)*.327,1.469+sin(a)*.402),(.117,.119,.131),'Black bronze',7,4)
 base=m.finish('Stone plinth and bronze • west green',group,(x,y,z),pi+.001)
 base['Survey fixed']=True
 o=clone(B.objects['Bronze studies 01'],group,(x,y,z+3.671),pi-.159,1.589)
 o['Survey fixed']=True
 # Memorial to former Westminster scholars on a stepped cross base.
 p=V((-543.906,-500.103,5.171+levels.ground(-543.906,-500.103)))
 m=Mesh()
 material('Scott granite','8d5648',.36)
 weathered('Scott granite',.327,.066)
 for j in range(4):
  m.cyl((0,0,.102+j*.198),2.992-.235*j,.207,'Tournai' if j%2 else 'Limestone grey',8,s=False,phase=pi/8)
 for z,r,h,r1,ma in [(.906,1.818,.303,1.729,'Weather bed'),(1.156,1.688,.203,1.688,'Relief'),(1.365,1.564,.225,1.426,'Tournai'),(2.224,1.397,1.564,1.373,'Limestone grey'),(3.021,1.492,.253,1.511,'Relief'),(3.26,1.524,.25,1.576,'Hood mould'),(3.568,1.648,.405,1.672,'Weather bed'),(4.493,.92,1.687,.839,'Black bronze'),(5.362,.936,.331,1.016,'Tournai'),(8.94,.901,7.094,.667,'Scott granite'),(9.133,.87,.212,.856,'Weather bed'),(9.274,.868,.148,.877,'Relief'),(12.495,.721,.231,.754,'Tournai'),(12.894,.883,.683,1.088,'Black bronze'),(13.311,1.123,.341,1.13,'Weather bed'),(14.623,.888,2.537,.831,'Tournai'),(16.557,.795,1.447,.347,'Weather bed'),(17.353,.42,.214,.434,'Limestone grey')]:
  m.cyl((0,0,z),r,h,ma,32 if ma=='Scott granite' else 8,r1,s=ma=='Scott granite',phase=pi/8)
 for a in ring(8):
  m.reset((0,0,0),a)
  for z in [3.451,5.401,9.111,12.934]:
   r=1.501 if z<4 else .934 if z<6 else .822 if z<10 else .99
   for dx in (-.271,0,.271):
    m.ell((dx,-r,z),(.168,.132,.136),'Tournai',7,4)
  m.path([(-.308,-.838,9.197),(0,-.879,8.854),(.309,-.838,9.197)],.05,'Weather bed',6)
  m.box((0,-.829,14.254),(.487,.244,1.841),'Recess dark')
  effigy(m,0,-.932,13.523,.641,2,'Limestone grey')
  for s in (-1,1):
   m.cyl((s*.347,-.894,14.256),.078,1.728,'Repoint',7)
   m.beam((s*.398,-.92,15.099),(0,-.948,15.716),.155,.149,'Repoint')
  m.path([(-.363,-.892,15.123),(0,-.934,16.363),(.366,-.893,15.133)],.087,'Hood mould')
  spire(m,(0,-.901,16.174),.113,.677,'Limestone grey',6,'Relief',0)
  # external iron octagon
  for z in [.154,.599,.932]:m.box((0,-3.164,z),(2.641,.054,.056),'Black bronze')
  for dx in grid(-1.309,1.309,4):
   m.cyl((dx,-3.161,.524),.031,1.069,'Black bronze',7)
   m.ell((dx,-3.161,1.027),(.062,.063,.091),'Black bronze',7,4)
  for dx in [-1.31,-.655,0,.655]:
   for s in [-1,1]:m.rod((dx,-3.162,.703+s*.201),(dx+.651,-3.162,.703-s*.211),.018,'Black bronze',5)
 for k,a in enumerate(ring(4)):
  m.reset((0,0,0),a)
  m.box((0,-1.327,2.221),(1.003,.111,1.487),'Scott granite')
  for dz in [1.462,2.982]:m.box((0,-1.388,dz),(1.036,.12,.094),'Hood mould')
  for dx in [-.587,.602]:m.cyl((dx,-1.334,2.17),.103,1.538,'Weather bed',8)
  # Restrained inscription, leave out the names.
  lines=['TO THE MEMORY','OF THOSE EDUCATED AT','WESTMINSTER SCHOOL','1854   •   1859'] if k==2 else ['WESTMINSTER','1854   •   1859']
  for j,words in enumerate(lines):
   loc=local(p,a-.08,0,-1.386,2.623-j*.209)
   o=label(words,loc,.067 if len(words)>15 else .081,'Recess dark',GW+'/56   Westminster Abbey',rot=(pi/2,0,a-.08),depth=.002)
   o['Survey fixed']=True
  # Four crouching stone lions on the upper ledge.
  m.reset((0,0,0),a+pi/4)
  m.ell((0,-1.098,4.05),(.43,.537,.359),'Limestone grey')
  for s in [-1,1]:m.ell((s*.219,-1.373,3.891),(.131,.365,.117),'Repoint',8,5)
  m.ell((0,-1.411,4.386),(.366,.382,.432),'Weather bed')
  for b0 in ring(9):m.ell((.322*cos(b0),-1.612,4.437+.354*sin(b0)),(.108,.136,.127),'Tournai',7,4)
  m.ell((0,-1.712,4.378),(.237,.264,.251),'Repoint')
  m.ell((0,-1.905,4.338),(.156,.094,.137),'Hood mould')
  m.reset((0,0,0),a)
  m.ell((0,-.872,4.137),(.424,.131,.417),'Black bronze')
  rosette(m,0,-1.041,4.202,.349,5,'Weather bed')
 m.reset()
 effigy(m,0,0,17.473,.853,2,'Weather bed')
 m.path([(-.176,.039,18.735),(-.32,-.148,18.902),(-.296,-.198,19.231)],.079,'Limestone grey')
 m.ell((-.314,-.22,19.258),(.094,.095,.094),'Limestone grey')
 ob0=m.finish('Broad Sanctuary • scholars memorial',GW+'/56   Westminster Abbey',p,-.08)
 ob0['Survey fixed']=True
west_green()

