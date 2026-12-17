"""Robertson tower, Belvedere Road. Primary 51.5 m front from OSM 46250966,
stepped shoulders and hipped crown from EA DSM local profiles. Shell0 / Shell1 in refs.
The lower entrance and east service side are inferred. Retain OSM's rear projections.
"""
def robertson():
 g=buildings[46250966][1].simplify(.74)
 rd=Random(826501)
 origin=V((293.96,25.74,0));yaw=-1.87422
 u=unit(yaw);v=Z.cross(u)
 def pt(x,y,z=0):return origin+u*x+v*y+Z*z
 localpoly=Polygon([((vec(p)-origin).dot(u),(vec(p)-origin).dot(v)) for p in list(g.exterior.coords)])
 m=Mesh();m.reset(origin,yaw)
 width=51.49;centre0=width*.5
 a0=5.726;a1=width-a0
 # Lower service block, raised middle and shoulder clear-storeys.
 m.prism(localpoly,3.86,95.396,'Cladding','Slate')
 m.prism(localpoly.intersection(rect(a0,.07,a1,31.88)),95.311,99.692,'Cladding','Slate')
 m.prism(localpoly.intersection(rect(a0,.246,a1,24.891)),99.44,106.417,'Cladding','Slate')
 m.box((centre0,12.28,106.721),(40.823,25.173,.447),'Portland')
 m.box((centre0,12.28,106.969),(40.479,24.868,.153),'Steel')
 for s in [-1,1]:
  sx=centre0+s*22.793
  m.box((sx,12.3,95.508),(5.86,24.635,.211),'Dressed')
  m.box((sx,11.232,97.428),(4.434,17.67,3.94),'Dark glass')
  m.box((sx,11.232,99.414),(4.948,18.07,.327),'Slate')
  for y in grid(2.455,20,9):m.box((sx+s*2.213,y,97.456),(.131,.153,3.827),'Steel')
  for j in range(2):
   q=V((centre0+s*24.933,1.84,95.645+j*.542))
   m.rod(q,q+Y*20.193,.023,'Steel',6)
   m.rod(q,q-X*s*4.961,.023,'Steel',6)
  for y in grid(1.84,22.05,10):m.cyl((centre0+s*24.933,y,96.01),.029,1.167,'Steel',7)
  m.cyl((centre0+s*19.486,1.195,111.331),.071,9.026,'Enamel',9)
  m.ell((centre0+s*19.486,1.195,115.86),(.101,.101,.163),'Old gilt' if 'Old gilt' in mats else 'Gold',9,5)
 # Standing seams run down the actual slopes of a four-sided roof.
 x0,x1=6.318,45.172;y0,y1=.823,23.924
 corners=[V((x,y,107.036)) for x,y in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]]
 hip=[V((x,12.37,111.195)) for x in [16.71,34.78,34.78,16.71]]
 for j in range(4):
  a,b=corners[j],corners[(j+1)%4];h,k=hip[j],hip[(j+1)%4]
  m.face([a,b,k,h] if (h-k).length>.1 else [a,b,h],'Slate')
  for t in seq(58 if j%2==0 else 33):m.rod(a.lerp(b,t),h.lerp(k,t),.024,'Rail',5)
  m.rod(a,h,.063,'Steel',7)
 m.rod(hip[0],hip[1],.102,'Steel')
 # Robertson's narrow double-hung windows and dark horizontal plant band.
 def bay(x,z,w,h,shade=None):
  ma=rd.choices(['Window','Reflect','Office','Dark glass','Glints','Half blind','Desk','Bay shade'],[18,16,31,13,15,4,3,2])[0] if shade is None else shade
  if ma not in mats:ma='Window'
  m.box((x,-.065,z),(w+.119,.149,h+.177),'Bays')
  m.box((x,-.15,z),(w,.046,h),ma)
  if rd.random()<.263:
   d=rd.uniform(.136,h*.581)
   m.box((x,-.181,z+h*.5-d/2),(w-.047,.023,d),rd.choice(['Mullion','Granite','Steel','Half blind']))
   m.box((x,-.196,z+h*.5-d),(w-.043,.026,.043),'Inky')
  for t in [-1,1]:
   m.box((x+t*(w*.5+.13),-.175,z),(.211,.352,h+.16),'Portland')
   m.box((x+t*(w*.5+.009),-.193,z),(.064,.094,h+.056),'Mullion')
  m.box((x,-.172,z+.049*h),(w,.105,.065),'Mullion')
  if w>1.9:m.box((x,-.167,z),(.092,.11,h),'Mullion')
  m.box((x,-.117,z+h*.5+.132),(w+.459,.298,.122),'Portland')
  m.box((x,-.215,z-h*.5-.14),(w+.593,.463,.132),'Dressed')
  m.box((x,-.257,z-h*.5-.046),(w+.29,.337,.071),'Chassis')
 def grille(x,z,w):
  m.box((x,-.04,z),(w,.219,2.724),'Vent')
  for h in grid(-1.297,1.297,14):m.box((x,-.184,z+h),(w,.11,.063),'Bays')
  m.box((x,-.188,z),(.067,.188,2.78),'Bronze fins')
 def elevation(length,front):
  # Datum 13.89, eight office rows, service band, thirteen upper rows.
  W=length;le=5.726 if front else 1.534
  n=7 if front else 4
  for x in grid(le,W-le,n):
   m.box((x,-.299,55.14),(.623 if front else .424,.599,82.38),'Portland')
   if front:m.box((x,-.323,100.519),(.66,.677,11.899),'Portland')
  for z,w,h in [(5.59,.737,.774),(13.953,.171,.343),(14.305,.564,.242),(45.019,.181,.211),(48.271,.22,.214),(95.315,.648,.237)]:
   m.box((W/2,-w*.45,z),(W+.225,w,h),'Dressed' if h<.34 else 'Cladding')
  for k in range(22):
   z=16.043+3.714*k
   for j in range(n):
    pitch=(W-2*le)/n;x=le+(j+.5)*pitch
    if k==8:grille(x,z,pitch-.641);continue
    for t in [-1,1]:bay(x+pitch*.236*t,z,1.351 if front else 1.315,2.497 if k>8 else 2.369)
    m.box((x,-.039,z+1.782),(pitch-.626,.177,.043),'Ceramic')
   if front:
    for x in (2.673,W-2.673):bay(x,z,2.623,2.36)
  if front:
   for j in range(n):
    x=le+(j+.5)*(W-2*le)/n
    for t in [-1,1]:
     bay(x+1.347*t,97.757,1.364,2.047,'Dark glass')
     m.cyl((x+t*1.144,-.101,100.282),.089,.419,'Bays',7)
    m.box((x,-.007,103.434),(4.748,.182,4.119),'Ceramic')
    m.box((x,-.121,103.467),(3.641,.128,2.884),'Dark glass')
    for t in grid(-1.576,1.576,6):m.box((x+t,-.233,103.53),(.046,.123,2.941),'Bronze fins')
    m.box((x,-.242,101.813),(4.517,.478,.162),'Dressed')
    m.box((x,-.158,105.706),(5.373,.645,.191),'Cladding')
   m.box((W/2,-.157,99.723),(W-2*le,.491,.339),'Portland')
  for j in range(n+2):
   pitch=W/(n+2);x=(j+.5)*pitch
   m.box((x,-.082,9.764),(pitch-1.424,.253,7.694),'Bays')
   for k in range(3):
    gx=x+(k-1)*(pitch-1.48)/3
    m.box((gx,-.208,9.564),((pitch-1.692)/3,.079,7.323),'Office' if j!=4 else 'Reflect')
    for z in [8.111,9.138,12.412]:m.box((gx,-.278,z),((pitch-1.531)/3,.168,.107),'Bronze fins')
   m.box((x-pitch/2,-.284,9.68),(.812,.633,8.249),'Portland')
   if front and j in (3,4,5):
    m.box((x,-.916,9.216),(pitch+.014,1.839,.268),'Bronze fins')
    m.box((x,-1.712,9.053),(pitch-.196,.181,.059),'Pod LED')
 m.reset(origin,yaw);elevation(width,True)
 # North and south returns are shorter than the front. Preserve their different setbacks.
 for right in [False,True]:
  length=25.69 if right else 28.52
  m.reset(pt(width,0) if right else pt(0,length),yaw+pi/2 if right else yaw-pi/2)
  elevation(length,False)
 m.reset(pt(a1,24.892),yaw+pi)
 for j in range(6):bay(2.169+j*3.98,103.526,1.415,2.614)
 # Inward-facing service elevation follows the polygon, including the lift core.
 for aa,bb in chain(list(orient(localpoly).exterior.coords)):
  dx,dy=bb[0]-aa[0],bb[1]-aa[1]
  length=hypot(dx,dy)
  if abs(dx)<1.5 or aa[1]<22 or bb[1]<22:continue
  m.reset(pt(*aa),yaw+atan2(dy,dx))
  n=max(1,round(length/3.01))
  for j in range(n):
   for k in range(22):bay((j+.5)*length/n,16.043+3.714*k,min(1.45,length/n-.57),2.361)
 m.finish('Shell Centre • ashlar bays, shoulders and zinc roof',GSH)
robertson()
