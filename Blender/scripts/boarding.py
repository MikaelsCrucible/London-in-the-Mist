# Waterloo | London Eye catwalk survey. Detail layout inferred from oblique and top-down images.
base_eye=B.objects['EYE • survey spindle axis']
GEAR='40   LONDON EYE/45   Friction drives'
material('Plant • orange','cf492a',.372,.27)
material('Plant • red','bc291b',.375,.34)
material('Plant • primer','872c22',.372,.341)
material('Drive belt','383535',.649,.015)
material('Anti-slip','595f62',.54,.381)
material('Warning','e1a432',.478,.043)
material('Post blue','133255',.367,.168)
material('Stanchion','e1dacf',.39,.282)
glass('Toughened • roofs','718c94',.317)
def drive(ax,sign):
 m=Mesh()
 new=stage>=13;rad=61.052 if new else 59.8;step_x=2.976 if new else 0.
 bed=4.015-EYE.z if new else -66.789
 # Deck inclination follows the running rail rather than the ground.
 def p(y,x=4.836,z=0):return V((x*ax,y*sign,-sqrt(rad**2-y**2)+z))
 def dr(a,b,x,z,w,h,ma):m.beam(p(a,x,z),p(b,x,z),w,h,ma)
 for a,b in [(15.1,18),(18,21),(21,24),(24,26.3)]:
  dr(a,b,5.963,-1.06,3.124,.263,'Ivory')
  dr(a,b,5.963,-.904,3.124,.081,'Anti-slip')
  dr(a,b,3.414,-.564,2.124,.142,'Ivory')
  for x in [4.531,7.483,5.652]:
   dr(a,b,x,-1.508,.238,.956,'Ivory')
   dr(a,b,x,-1.925,.494,.105,'Enamel')
   if x>7:dr(a,b,x+.042,-1.352,.061,.092,'Cable')
  for x in [2.389,7.483]:
   for z in (.205,-.208,-.586):m.rod(p(a,x,z),p(b,x,z),.033,'Enamel')
   for y in grid(a,b,3)[:-1]:m.rod(p(y,x,-1.01),p(y,x,.229),.033,'Ivory')
 for y in (15.128,26.31):
  for x in grid(2.382,7.47,5):m.rod(p(y,x,-.896),p(y,x,.219),.032,'Ivory')
  for z in (.205,-.208,-.586):m.rod(p(y,2.389,z),p(y,7.483,z),.033,'Enamel')
  m.box(p(y,5.968,-1.438),(3.163,.196,.95),'Enamel')
  for x in grid(4.52,7.329,9):
   m.rod(p(y-.156,x,-1.482),p(y+.16,x,-1.482),.031,'Nickel',6)
 for y in [17.271,23.88]:
  foot=V((ax*5.903,y*sign,bed))
  top=p(y,5.76,-1.637)
  m.box(foot+Z*.191,(1.801,1.775,.392),'Steel')
  m.beam(foot,top,1.105,1.168,'Enamel')
  m.beam(top-Z*2,p(y-1.35,4.836,-1.474),.705,.71,'Ivory')
  m.beam(top-Z*2.51,p(y+1.902,5.795,-1.655),.744,.571,'Ivory')
  for sx in (-1,1):
   for sy in [-1,1]:
    m.cyl(foot+V((sx*.69,sy*.68,.44)),.097,.203,'Nickel',6)
  m.cyl(foot+Z*.599,.85,.287,'Ivory',12)
  m.rod(foot+V((ax*.642,0,.734)),top+X*ax*.642,.082,'Chassis')
  for d in seq(6):
   at=foot.lerp(top,d)
   m.box(at,(1.19,1.229,.063),'Ivory')
  m.beam(p(y,4.632,-1.416),p(y,7.48,-1.416),.375,1.06,'Ivory')
 m.beam(p(17.271,5.76,-3),V((ax*5.903,sign*23.88,bed+.999)),.282,.239,'Ivory')
 # Power modules on either side of the wheel. Several independent sprung contact rollers.
 for a,b in [(15.7,20.23),(20.58,25.52)]:
  for x in (3.54,4.807):
   dr(a,b,x,.034,.415,.618,'Plant • red')
   dr(a,b,x,.365,.45,.063,'Plant • orange')
  for y in grid(a+.429,b-.429,3):
   n=V((0,-sign*y/rad,sqrt(1-(y/rad)**2)))
   cen=p(y,1.988)
   m.rod(cen-n*.224,cen+n*.224,.482,'Drive belt',24)
   for shift in (-.142,-.047,.047,.142):m.hoop(cen+n*shift,.469,.019,'Blackout',n,24)
   m.rod(cen-n*.354,cen+n*.361,.261,'Steel',16)
   m.rod(cen+n*.366,cen+n*.461,.138,'Plant • orange',12)
   m.beam(cen+n*.283,p(y,3.791,.302),.173,.093,'Plant • red')
   m.beam(cen-n*.291,p(y,3.692,-.303),.183,.119,'Plant • red')
   m.rod(p(y,2.543,.107),p(y,3.281,.107),.077,'Nickel',8)
   m.rod(p(y,3.224,.113),p(y,4.843,.113),.147,'Plant • red',12)
   for x in [3.54,4.8]:
    m.rod(p(y,x,-.864),p(y,x,.46),.133,'Plant • primer',10)
    m.rod(p(y,x,.429),p(y,x,.51),.177,'Steel',6)
   m.path([p(y,3.424,.46),p(y+.24,3.63,.781),p(y+.41,4.246,.751),p(y,4.74,.417)],.038,'Rubber',6)
  y=(a+b)*.499
  dr(y-.829,y+.829,5.892,-.293,1.171,1.097,'Plant • red')
  dr(y-.902,y+.882,5.892,.281,1.217,.099,'Plant • orange')
  for h in grid(-.554,.169,9):dr(y-.559,y+.559,6.493,h,.029,.039,'Plant • primer')
  for z in [-.368,-.107]:
   m.rod(p(y-.868,5.664,z),p(y-1.889,5.664,z),.216,'Plant • red',12)
   for d in grid(1.,1.743,7):m.rod(p(y-d,5.664,z),p(y-d-.041,5.664,z),.241,'Plant • orange',12)
   m.path([p(y-1.885,5.664,z),p(y-2.034,5.648,z+.208),p(y-1.729,5.229,z+.287),p(y-1.684,4.927,.324)],.061,'Rubber')
 for x in [6.871,7.11]:dr(15.117,26.31,x,-.741,.136,.128,'Rail')
 # Hooped access ladder on outside of the plant.
 lo=V((ax*7.861,sign*25.48,bed+.048));hi=p(25.48,7.861,.14)
 for k in [-1,1]:
  s=Y*k*.327;m.rod(lo+s,hi+s,.032,'Enamel')
 for k in range(1,int((hi.z-lo.z)/.301)):
  a=lo+Z*(.301*k);m.rod(a-Y*.323,a+Y*.323,.021,'Steel')
  if k%3==0 and k>7:
   m.path([a+V((ax*.468*cos(d),.411*sin(d),0)) for d in grid(-pi/2,pi/2,12)],.019,'Enamel')
 for d in grid(-pi/2,pi/2,4):
  offs=V((ax*.468*cos(d),.411*sin(d),0))
  m.rod(lo+offs+Z*2.701,hi+offs-Z*.187,.017,'Ivory')
 m.finish('Traction assembly %s%s'%('G' if ax>0 else 'R','N' if sign>0 else 'S'),GEAR,(ax*step_x,0,0),parent=base_eye)
for sx in (-1,1):
 for sy in (-1,1):drive(sx,sy)


def platform():
 m=Mesh();deck=-63.881
 for y in grid(-28.24,28.24,8):
  for x in (-7,4,11):
   m.cyl((x,y,-73.4),.742,12.941,'Damp',16)
   m.cyl((x,y,-68.5),.786,2.48,'Chassis')
   m.rod((x,y,-70.331),(x+3.76,y,-67.63),.223,'Steel')
 bounds=rect(-9.21,-29.771,17.81,29.771)-rect(10.19,-5.246,22,5.246)
 m.prism(bounds,-68.751,-67.069,'Granite')
 m.prism(bounds,-67.092,-66.763,'Chassis','Pavement')
 for x in grid(-8.78,15.491,8):
  m.box((x,0,-68.797),(.281,58.683,.668),'Blue steel')
  for s in [-1,1]:
   m.box((x,29.778*s,-67.897),(.381,.189,1.719),'Ivory')
 for z,ma in [(-68.794,'Rail'),(-66.844,'Ivory')]:
  m.box((-9.193,0,z),(.282,59.817,.238),ma)
  for s in [-1,1]:m.box((4.112,29.779*s,z),(26.887,.211,.211),ma)
 railing(m,(-8.989,-29.461,-66.765),(-8.989,29.461,-66.765),1.148,False,'Ivory')
 for sign in [-1,1]:
  railing(m,(-9,29.467*sign,-66.765),(15.946,29.467*sign,-66.765),1.14,False,'Ivory')
  railing(m,(15.942,sign*5.435,-66.765),(15.946,29.467*sign,-66.765),1.14,False,'Ivory')
  for y in grid(5.344,28.343,7):
   m.beam((15.8,y*sign,-66.91),(15.87,y*sign,-70.139),.497,.547,'Granite')
   m.beam((15.8,y*sign,-67.104),(20.84,y*sign,-70.478),.339,.45,'Granite')
  m.beam((16.32,5.162*sign,-68.522),(16.32,29.76*sign,-68.522),.775,3.563,'Slate')
  for y in grid(6.102,28.9,14):m.box((16.811,y*sign,-68.413),(.239,1.47,3.12),'Shopfront' if y>10 else 'Office')
 # Promenade level stair to capsule threshold
 for x in [4.643,9.657]:
  for y in grid(-14.77,14.77,6):
   m.box((x,y,(deck-66.771)/2),(.349,.453,2.835),'Ivory')
   m.beam((x,y-.79,deck-.17),(x,y+.64,-66.758),.107,.107,'Steel')
  m.box((x,0,deck-.404),(.216,32.06,.609),'Enamel')
 m.box((7.379,0,deck-.242),(5.974,31.9,.341),'Ivory')
 m.box((7.379,0,deck-.062),(5.974,31.91,.124),'Anti-slip')
 # The moving cabin touches the tongue at its narrow lower nose.
 m.box((4.246,0,deck-.094),(.596,27.263,.172),'Steel')
 for j in range(91):
  y=(j-45)*.294
  m.box((4.268,y,deck-.009),(.632,.284,.023),'Anti-slip')
  m.box((4.521,y,deck+.005),(.076,.261,.008),'Warning')
 for x in grid(4.73,9.965,29):
  m.box((x,0,deck+.001),(.008,30.54,.006),'Steel')
 for y in grid(-15.33,15.33,24):
  m.box((7.481,y,deck+.002),(5.693,.013,.008),'Chassis')
 for sign in [-1,1]:
  for x in (4.533,10.26):
   railing(m,(x,sign*11.59,deck),(x,sign*15.957,deck),1.111,False,'Ivory')
  railing(m,(4.533,sign*15.957,deck),(10.19,sign*15.957,deck),1.111,False,'Ivory')
  railing(m,(10.264,sign*5.174,deck),(10.264,sign*11.593,deck),1.111,False,'Nickel')
  for y in grid(1.54,10.724,4):
   m.cyl((5.388,sign*y,deck+.512),.034,1.032,'Nickel')
   m.cyl((5.388,sign*y,deck+.046),.184,.067,'Steel')
   m.cyl((5.388,sign*y,deck+.993),.069,.098,'Post blue')
  m.box((5.388,sign*6.132,deck+.993),(.02,9.204,.067),'Post blue')
  m.box((6.167,sign*1.896,deck+.494),(.089,.432,1.036),'Ivory')
  m.box((6.167,sign*1.897,deck+1.09),(.211,.419,.157),'Black')
  m.box((6.281,sign*1.896,deck+1.092),(.021,.229,.081),'Pod LED')
 # Central stair with rails. Clear opening through plinth avoids buried treads.
 runx=.341;step=(70.043+deck)/32
 for j in range(32):
  x=10.369+j*runx
  m.box((x,0,deck-.149-j*step),(.347,10.302,.291),'Portland')
  m.box((x+runx*.394,0,deck-.008-j*step),(.066,10.217,.013),'Ivory')
  for y in (-4.751,4.751):m.box((x+runx*.263,y,deck-.033-j*step),(.181,.498,.062),'Warning')
 for y in [-5.169,-1.76,1.76,5.169]:
  p=V((10.401,y,deck));q=V((21.328,y,-70.041))
  m.beam(p-Z*.321,q-Z*.321,.293,.425,'Steel')
  for k in seq(9):
   u=p.lerp(q,k)
   m.rod(u-Z*.282,u+Z*.992,.038,'Nickel')
  for z in (.599,1.011):m.rod(p+Z*z,q+Z*z,.034,'Nickel')
 # Transparent cover in three leaves, central bay extends above the fixed stairs
 for a,b,x1 in [(-15.041,-5.141,15.732),(-5.14,5.14,18.661),(5.141,15.041,15.732)]:
  x0=4.519;z0=-60.475
  def archroof(x,y):return V((x,y,z0+.418*(x-x0)/(x1-x0)-.143*((x-x1)/(x1-x0))**2))
  for x in grid(x0,x1,6):
   m.beam(archroof(x,a),archroof(x,b),.057,.071,'Nickel')
  for y in grid(a,b,5):
   m.beam(archroof(x0,y),archroof(x1,y),.095,.147,'Ivory')
   if y<b-.02:
    y1=y+(b-a)/5
    m.face([archroof(x0,y),archroof(x1,y),archroof(x1,y1),archroof(x0,y1)],'Toughened • roofs')
   if y>=a+.201 and y<=b-.201:
    m.beam(archroof(5.221,y)-Z*.079,archroof(10.12,y)-Z*.079,.112,.021,'Pod LED')
  for y in [a,b]:
   for x in [6.48,10.269,14.921]:
    foot=deck if x<10.301 else -66.881
    m.rod((x,y,foot-.161),archroof(x,y),.108,'Enamel',12)
    m.rod((x,y,-61.823),archroof(x+1.011,y),.069,'Ivory',7)
 # Entrance lettering, wind screen, automatic gates and queue
 for s in [-1,1]:
  for y in [s*5.145,s*10.126]:
   m.cyl((20.198,y,-67.47),.119,5.259,'Stanchion')
  m.box((20.213,s*7.627,-65.241),(.489,5.177,.717),'Post blue')
  m.box((20.201,s*7.627,-65.652),(.411,5.047,.071),'Pod LED')
  task='FAST TRACK' if s<0 else 'STANDARD'
  label(task,(20.469,s*7.628,-65.235),.415,'Ivory',GD,rot=(pi/2,0,pi/2),parent=base_eye)
 for s in [-1,1]:
  for y in [2.63,4.45]:
   x=21.746
   m.box((x,y*s,-69.442),(.911,.219,1.163),'Nickel')
   m.box((x,y*s,-68.847),(.939,.202,.071),'Inky')
   m.box((x+.371,y*s,-68.794),(.138,.138,.037),'Destination')
 for j in range(6):
  x=21.809+j*1.06
  for y in grid(-10.1,10.1,7):
   m.cyl((x,y,-69.519),.033,1.092,'Nickel')
   m.cyl((x,y,-70.043),.19,.048,'Chassis')
   m.cyl((x,y,-69.017),.053,.129,'Post blue')
  m.box((x,0,-69.004),(.017,20.212,.059),'Post blue')
 for sig in (-1,1):
  m.box((20.168,sig*5.199,-62.011),(.269,.309,6.583),'Ivory')
  m.rod((20.168,sig*5.199,-61.77),(18.349,sig*5.139,-60.105),.077,'Enamel')
  m.rod((20.168,sig*5.199,-63.415),(17.088,sig*5.139,-60.212),.079,'Enamel')
 m.box((20.17,0,-63.143),(.423,10.65,1.407),'Post blue')
 label('L O N D O N    E Y E',(20.405,0,-63.116),.874,'Pod LED',GD,rot=(pi/2,0,pi/2),parent=base_eye)
 m.finish('Waterloo plinth | bridges, tickets and glazed canopy',GD,parent=base_eye)
if stage>=13:run('landing13')
else:platform()


def board_people():
 rd=Random(3356)
 people=[0,1,5,6,7,8,9,10,11,13,14,15]
 for i,pod in enumerate([o for o in col(GP).objects if o.name.startswith('Capsule ')]):
  # Keep a clear strip at each nose and both ends of the oak bench for shots.
  positions=[(-2.781,-.51,pi),(-2.467,.721,2.38),(-1.259,-1.054,-1.2),(-.044,1.11,1.531),(1.22,-1.099,-2.458),(2.514,.724,.369),(2.721,-.412,-.458)]
  if i==16:positions=positions[1:5]
  lineup=rd.sample(people,7)
  if i==16:lineup=[6,7,9,11]
  for who,(x,y,a) in zip(lineup,rd.sample(positions,min(len(positions),rd.randrange(3,8)))):
   if stage>=11 and who==15:who=next(q for q in (7,0,14,1,10,13,11,9,6,8,5) if q not in lineup)
   o=clone(standing.get(who,cast[who]),GCAST,(x,y,-1.093),a+rd.uniform(-.46,.244),rd.uniform(.949,1.022),pod)
   o.name='Passenger %02d • '%(i+1)+o.name[:28]
  for sig in [-1,1]:
   label(pod.name.split(' ')[1],(sig*3.824,0,-.989),.229,'White',GP,rot=(0,0,sig*pi/2),parent=pod)
 for j in range(5):
  x=22.329+1.061*j
  for i in range(13):
   y=(i-6)*1.37+rd.uniform(-.169,.191)
   if rd.random()<.25:continue
   lookout(rd.choice(people),ez(x+rd.uniform(-.101,.098),y,-68.471 if stage>=13 else -70.051),EA+pi*.5*(-1)**j+rd.uniform(-.53,.41),0,rd.uniform(.925,1.029))
 for x in (6.668,7.933,9.05):
  list0=rd.sample(people,8)
  for who,y in zip(list0,[-9.4,-6.821,-4.62,-2.935,1.18,4.398,6.809,8.51]):
   if rd.random()<.32:continue
   lookout(who,ez(x+rd.uniform(-.113,.167),y+rd.uniform(-.406,.318),-66.506 if stage>=13 else -63.87),EA+pi+rd.uniform(-.677,.854),0,rd.uniform(.928,1.034))
if not globals().get('bench_only',False):board_people()
log('Boarding • drive decks, capsule passengers & Waterloo gates')

