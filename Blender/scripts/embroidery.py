# Pugin and Barry • the river elevation. Axial local study based on 1567699, EA roof transects and Pal0, Pal3.
for key,c in [('Reflect','455663'),('Office','32414d')]:
 if key not in mats:material(key,c)
for k,c in [('Anston','b49d78'),('Anston light','c6af89'),('Anston smoke','8c7355'),('Resin shade','63513a'),('Cut stone','c2ad8e'),('Jet','342f2d'),('Patinated roof','51544f'),('Terrace skirt','d2c9ba'),('Terrace green','455d52'),('Room A','565c59'),('Room B','7a7773'),('Room C','473f39'),('Lamp bay','a49172'),('Bay shade','715a44'),('Lead drop','5c544f')]:
 material(k,c,.46 if not k.startswith('Room') else .261)
glass('Canopy panes','74818a',.592)
def botanical(m,x,y,z,w,ma):
 for b in ring(4,pi/4):
  v=V((cos(b),0,sin(b)))
  p=V((x,y,z))
  m.rod(p+v*w*.065,p+v*w*.79,w*.188,ma,5,w*.244)
 m.ell((x,y-w*.218,z),(w*.412,w*.181,w*.431),'Recess',7,3)
def baycarving(m,style):
 rng=random.Random(331+style)
 # Finest relief on string courses and roll mouldings
 for z in [3.461,10.672,18.156,22.236]:
  for x in grid(-2.143,2.153,12):
   if (round(x*13)+style)%3!=0:m.box((x,-.816,z),(.204,.153,.149),'Anston light')
   m.box((x,-.874,z+.106),(.312,.091,.054),'Carving')
  m.rod((-2.17,-.831,z-.047),(2.26,-.831,z-.047),.039,'Anston smoke',6)
 for x in (-1.828,-.899,0,.899,1.828):
  for z in (3.638,10.939):
   m.box((x,-.681,z+3.162),(.097,.217,6.28),'Anston')
   m.cyl((x,-.817,z+3.086),.043,6.113,'Carving',6)
   for h in [.326,2.94,5.732]:m.cyl((x,-.81,z+h),.089,.141,'Cut stone',7,.103)
  m.cyl((x,-.749,19.841),.051,2.93,'Cut stone',6)
 # Fine applied screens, blinds behind the mullions and tracery at the window heads.
 for j in range(4):
  x=(j-1.5)*.88
  for k,z in enumerate((3.6,10.91,18.12)):
   for s in (-1,1):
    xc=x+.182*s
    m.box((xc,-.537,z+(2.895 if k<2 else 1.584)),(.017,.021,5.1 if k<2 else 2.426),'Dull lead')
   if k<2:
    ma=rng.choices(['Room A','Room B','Room C','Lamp bay','Bay shade','Window','Reflect'],[8,5,7,5,9,42,24])[0]
    m.box((x,-.493,z+2.773),(.715,.018,4.904),ma)
    if rng.random()<.31:
     h=rng.uniform(.442,1.445)
     m.box((x,-.512,z+5.24-h/2),(.721,.027,h),'Room A' if ma!='Lamp bay' else 'Bay shade')
     for zz in range(1,int(h/.092)):m.box((x,-.532,z+5.231-zz*.092),(.681,.016,.029),'Room B')
    for h in [.329,.754,1.212,1.696,2.116,2.52,3.236,3.723,4.132,4.522,4.954]:
     m.box((x,-.571,z+h),(.691,.051,.022),'Dull lead')
    m.path([(x-.346,-.706,z+5.588),(x-.286,-.704,z+5.364),(x,-.709,z+5.512),(x+.286,-.704,z+5.364),(x+.346,-.706,z+5.588)],.032,'Cut stone',6)
    for s in [-1,1]:
     m.rod((x+.312*s,-.643,z+.42),(x+.312*s,-.642,z+5.224),.023,'Recess',5)
   else:
    m.box((x,-.493,z+1.386),(.659,.024,2.281),rng.choice(['Window','Sapphire','Room A','Reflect']))
  for z in [9.954,17.377,21.694]:
   m.hoop((x,-.703,z),.309,.032,'Anston',Y,12,5)
   for s in (-1,1):botanical(m,x+s*.362,-.694,z,.082,'Cut stone')
 for s in (-1,1):
  m.cyl((-2.603+s*.363,-1.419,11.665),.074,21.18,'Cut stone',7)
  for z in [4.42,8.41,11.731,15.729,18.33]:
   m.cyl((-2.603+s*.363,-1.418,z),.112,.29,'Anston smoke',8,.137)
   m.cyl((-2.603+s*.363,-1.418,z+.172),.14,.066,'Relief',8)
 for z in (3.371,10.442,17.731,21.939):
  botanical(m,-2.589,-1.476,z-.471,.278,'Carving')
  for j in (-1,1):
   m.rod((-2.588+j*.171,-1.428,z-.864),(-2.587+j*.388,-1.269,z-.119),.077,'Anston',6)
 for j in range(6):
  x=(j-2.5)*.747
  lancet(m,x,-.641,22.332,.352,.656,'Resin shade','Cut stone',0,.046)
  m.rod((x-.228,-.689,22.381),(x+.226,-.689,22.381),.037,'Carving',5)
 # Individual stone repairs and rain marks. The thin dark strips end immediately below the ledge.
 for xx in [-1.933,1.953]:
  for h in [3.1,10.392,17.816,22.07]:
   drop=rng.uniform(.292,1.091)
   m.face([(xx-.075,-.345,h-drop),(xx+.086,-.346,h-drop*.491),(xx+.109,-.346,h-.019),(xx-.089,-.345,h-.011)],'Anston smoke')
 for zz in [2.447,9.271,15.618,20.961]:
  if rng.random()<.7:m.box((rng.choice([-2.735,-2.441]),-1.268,zz),(.236,.062,.326),'Anston light' if rng.random()>.5 else 'Weather bed')
def parliament_pavilion():
 m=Mesh();e=5.111
 m.box((0,0,15.61),(10.13,10.173,31.45),'Anston')
 for h in [1.01,3.31,10.48,17.823,22.03,28.716,30.87,31.41]:
  for d,w,k,ma in [(0,10.653,.268,'Cut stone'),(-.227,10.51,.16,'Anston smoke'),(.133,10.818,.074,'Carving')]:
   m.box((0,0,h+d),(w,w,k),ma)
 for b in ring(4):
  m.reset((0,0,0),b)
  for xx in (-3.035,-1.819,-.606,.606,1.819,3.035):
   for z,h in [(3.842,5.62),(11.062,5.767),(18.34,3.134),(22.381,5.95)]:
    lancet(m,xx,-5.157,z,1.006,h,'Office' if xx>0 and z>20 else 'Window','Cut stone',1,.075,1)
    for zz in grid(.232,h-.523,8):m.box((xx,-5.238,z+zz),(.943,.034,.031),'Dull lead')
   for z in [2.082,9.947,17.285,21.808,29.92]:
    rosette(m,xx,-5.264,z,.321 if z<29 else .458,4,'Carving')
   lancet(m,xx,-5.249,31.514,1.051,1.128,'Resin shade','Carving',0,.065)
   botanical(m,xx,-5.348,31.95,.209,'Relief')
  for xx in grid(-3.667,3.667,6):
   m.box((xx,-5.196,15.772),(.216,.397,31.192),'Cut stone')
   m.cyl((xx,-5.481,15.771),.078,31.3,'Relief',7)
   for z in (3.311,10.46,17.821,22.018,28.693,31.416):
    m.cyl((xx,-5.449,z-.15),.134,.359,'Cut stone',8,.24)
    m.cyl((xx,-5.449,z+.041),.252,.094,'Anston light',8)
   spire(m,(xx,-5.128,31.567),.322,2.554 if abs(xx)<3.43 else 3.445,'Anston',6,'Carving',1)
   m.box((xx,-5.088,32.063),(1.268,.36,.986),'Anston')
  for xx in (-3.893,3.886):
   m.rod((xx,-5.291,.273),(xx,-5.291,28.631),.101,'Lead drop')
   for zz in range(1,30,3):m.cyl((xx,-5.291,zz),.145,.186,'Anston smoke',7)
  for xx in (-1.436,1.436):
   m.box((xx,-5.14,1.777),(1.637,.224,1.781),'Recess dark')
   for q in [-.76,-.45,-.15,.15,.45,.76]:m.box((xx+q,-5.28,1.78),(.031,.043,1.594),'Dull lead')
 m.reset()
 for s in (-1,1):
  for k in (-1,1):
   x=s*4.863;y=k*4.855
   m.cyl((x,y,15.66),.793,31.211,'Anston',8,s=False,phase=pi/8)
   for t in ring(8,pi/8):
    m.cyl(V((x,y,15.994))+unit(t)*.784,.085,31.637,'Cut stone',6)
   for z in [1.27,3.32,10.482,17.854,22.115,28.69,30.83,31.52]:
    m.cyl((x,y,z),1.011,.47,'Anston light',8,.918,s=False,phase=pi/8)
    m.cyl((x,y,z-.274),.932,.098,'Anston smoke',8,s=False,phase=pi/8)
   spire(m,(x,y,31.3),.948,7.618,'Anston',8,'Relief',2)
 pyramid(m,0,0,31.16,35.169,9.84,9.84,3.455,3.455,'Patinated roof')
 for s in (-1,1):
  for d in grid(-4.716,4.716,9):
   for b in range(2):
    q=(d,s*4.894,31.267);p=(d*.34,s*1.738,35.179)
    m.rod(q if not b else (q[1],q[0],q[2]),p if not b else (p[1],p[0],p[2]),.044,'Dull lead',5)
 m.box((0,0,35.25),(3.82,3.82,.278),'Dull lead')
 m.cyl((0,0,35.592),.079,2.631,'Dull lead')
 return m
def riverpavilions(pt,a,gp):
 o=None
 for i,(x,y,w,d,z) in enumerate([(-5.894,-24.15,11.734,9.576,.931),(-5.678,-4.493,11.575,9.178,.926),(-15.826,69.228,10.488,10.01,.99),(-15.364,140.334,10.561,10.072,.994),(-5.281,212.677,11.722,9.418,.964),(-5.299,232.98,11.751,11.34,.951)]):
  p=pt(x,y)
  if not o:
   o=parliament_pavilion().finish('Thames • projecting pavilion',gp,p,a);o.asset_mark();obj=o
  else:obj=clone(o,gp,p,a)
  obj.scale=(w/10.12,d/10.17,z)
def membersterrace(pt,a,gp):
 m=Mesh();m.reset(pt(0,0),a)
 # Copings follow the terrace, not an arbitrary straight river datum.
 def edge(y):return -.013+y*.0038
 for y1,y2 in chain(grid(.322,207.789,188)):
  x1=edge(y1);x2=edge(y2)
  m.beam((x1-.3,y1,.365),(x2-.3,y2,.365),.532,.733,'Anston')
  for h,w,d,ma in [(.12,.691,.132,'Anston smoke'),(.653,.635,.167,'Cut stone'),(.793,.614,.119,'Anston light')]:
   m.beam((x1-.31,y1,h),(x2-.31,y2,h),w,d,ma)
  m.box((x1-.67,y1,.46),(.384,.263,.962),'Anston light')
  m.box((x1-.254,y1,.399),(.621,.096,.722),'Hood mould')
  m.box((x1-.289,y1,.956),(.116,.106,.345),'Bronze')
 for a0,b0 in [(1.1,64.71),(64.78,135.72),(135.78,206.7)]:
  m.rod((edge(a0)-.273,a0,1.086),(edge(b0)-.273,b0,1.086),.047,'Bronze',8)
 for y in grid(.38,207.793,24):
  x=edge(y)
  m.box((x-.174,y,.562),(.77,.589,1.123),'Cut stone')
  m.box((x-.174,y,1.103),(.851,.689,.119),'Repoint')
  m.cyl((x-.147,y,1.417),.063,.533,'Dull lead',8)
  m.ell((x-.147,y,1.761),(.157,.157,.223),'Pod LED',9,5)
  m.cyl((x-.147,y,2.024),.202,.178,'Bronze',8,.039)
  m.box((x+.159,y,-1.968),(.331,.294,3.51),'Tournai')
  for z in [-3.07,-1.336,-.714]:m.box((x+.186,y,z),(.45,.497,.179),'Hood mould')
 for y in grid(4.74,201.31,6):
  x=edge(y)
  for k in [-1,1]:
   m.rod((x+.263,y+k*.218,-3.879),(x+.263,y+k*.218,.786),.038,'Dull lead',7)
   m.path([(x+.265,y+k*.218,.784),(x+.171,y+k*.218,.89),(x-.473,y+k*.218,.846),(x-.61,y+k*.218,.641)],.037,'Dull lead')
  for z in grid(-3.154,-.121,9):m.rod((x+.293,y-.219,z),(x+.293,y+.219,z),.028,'Dull lead',6)
 # Low pavilion at the southern end, its fabric covering is divided over aluminium ribs.
 for x in [-8.741,-1.176]:
  m.box((x,53.59,1.787),(.133,96.991,3.574),'Canopy panes')
  for z in [.139,.921,3.281,3.579]:m.box((x,53.59,z),(.263,97.192,.136),'Terrace skirt')
  m.box((x,53.59,.59),(.193,97.117,.981),'Terrace green')
 for k,(u,v) in enumerate(chain(grid(5.104,102.086,21))):
  def q(t,y,d=0):return (-4.971-3.924*cos(t),y,3.414+1.627*sin(t)+d)
  for t0,t1 in chain(grid(0,pi,16)):
   m.face([q(t0,u),q(t1,u),q(t1,v),q(t0,v)],'Terrace skirt')
  m.path([q(t,u,.04) for t in grid(0,pi,16)],.076,'Steel',6)
  for x in [-8.743,-1.169]:
   for y in [u,(u+v)/2,v]:m.box((x,y,1.809),(.222,.157,3.696),'Terrace skirt')
   m.box((x,(u+v)/2,3.195),(.235,v-u,.056),'Terrace green')
  m.box((-5.17,(u+v)/2,3.36),(3.931,.093,.059),'Canopy panes')
  if k%4==1:m.ell((-3.28,u+2.18,2.816),(.173,.468,.127),'Pod LED')
 for y in [5.112,102.063]:
  q=[(-8.886,y,.065),(-1.052,y,.065)]+[(-4.976+3.916*cos(t),y,3.426+1.612*sin(t)) for t in grid(0,pi,16)]
  m.face(q,'Canopy panes')
  m.path(q,.094,'Terrace skirt')
  m.box((-4.976,y,1.382),(.14,.321,2.737),'Terrace skirt')
 for y in grid(110,198,17):
  for x in [-6.688,-3.316]:
   m.cyl((x,y,.744),.727,.077,'Terrace skirt',16)
   m.cyl((x,y,.39),.079,.821,'Bronze',7)
   m.cyl((x,y,.071),.281,.126,'Dull lead',8)
   for v in (-1,1):
    m.box((x,y+v*.898,.438),(.526,.483,.067),'Terrace green')
    m.box((x,y+v*1.097,.68),(.517,.063,.59),'Terrace green')
    for b in (-1,1):
     for r in (-1,1):m.cyl((x+b*.218,y+v*.898+r*.19,.22),.028,.456,'Bronze',6)
 # River-side landings of the projecting pavilion bases.
 for xx,y,w,d in [(-5.82,-14.229,13.241,30.99),(-5.23,223.173,13.481,31.831)]:
  for h,t,ma in [(-2.212,4.688,'Stone'),(-3.657,2.594,'Damp'),(-.174,.32,'Anston light')]:
   m.box((xx,y,h),(w,d,t),ma)
  for u in grid(-d*.47,d*.47,4):m.box((xx+w/2,y+u,-1.83),(.364,.548,3.512),'Tournai')
 m.finish('Members’ Terrace • covered gallery, steps and parapets',gp)

