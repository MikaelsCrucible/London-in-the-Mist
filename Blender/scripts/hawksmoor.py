"""Great West Door, Hawksmoor’s towers and the chapel at the east end.
The blended late-medieval / classical vocabulary is different from the river elevation.
"""
def westclock(m,x,y,z,r,roman=True):
 m.rod((x,y+.147,z),(x,y,z),r,'Inky' if roman else 'Grey grisaille',36)
 for i in range(4):
  m.hoop((x,y-.167,z),r*(.943+i*.071),.087 if i!=2 else .136,'Repoint' if i==2 else 'Weather bed',Y,40,7)
 if not roman:
  rosette(m,x,y-.245,z,r*.87,10,'Relief')
  rosette(m,x,y-.286,z,r*.63,10,'Repoint')
  return
 for rd in [.39,.74,.946]:m.hoop((x,y-.067,z),r*rd,.026,'Gilt',Y,36)
 for j in range(60):
  u=V((sin(j*tau/60),0,cos(j*tau/60)))
  p=V((x,y-.096,z));v=Y.cross(u)
  m.rod(p+u*r*.897,p+u*r*.97,.019,'Gilt',5)
  if j%5==0:
   for i in (-1,1):m.rod(p+u*(r*.588)+v*.083*i,p+u*(r*.844)+v*(.045 if j%3 else -.082)*i,.021,'Gilt',5)
   for rr in (.583,.839):m.rod(p+u*(r*rr)-v*.16,p+u*(r*rr)+v*.16,.018,'Gilt',5)
 for t,ll in ((38/60,.936),((4+38/60)/12,.625)):
  p=V((x,y-.237,z));v=V((sin(tau*t),0,cos(tau*t)))*r*ll
  m.rod(p-v*.264,p+v,.064,'Gilt',7,.018)
  m.ell(p+v*.807,(.075,.056,.077),'Gilt',7,5)
 m.ell((x,y-.28,z),(.176,.06,.176),'Gilt')
def hawksmoor(pt,a,g):
 m=Mesh()
 for s in (-1,1):
  t=pt(6.378,s*10.296)
  m.reset(t,a)
  m.box((0,0,27.834),(11.564,10.948,56.58),'Portland')
  for h in (2.424,10.56,14.564,20.072,27.051,33.249,35.361,40.66,43.697,51.74,58.344):
   m.box((0,0,h),(12.027,11.382,.528),'Repoint')
   m.box((0,0,h+.36),(12.476,11.722,.181),'Weather bed')
   m.box((0,0,h-.381),(11.901,11.281,.191),'Relief')
  m.box((0,0,57.161),(11.633,10.993,2.103),'Portland')
  for xx in [-5.368,5.368]:
   for yy in [-5.174,5.174]:
    m.box((xx,yy,28.489),(2.123,2.213,57.11),'Portland')
    m.cyl((xx,yy,56.612),1.585,3.704,'Dressed',8,s=False,phase=pi/8)
    m.cyl((xx,yy,59.021),1.197,1.58,'Repoint',8,s=False,phase=pi/8)
    m.cyl((xx,yy,59.91),1.337,.191,'Hood mould',8)
    spire(m,(xx,yy,59.91),1.061,8.32,'Repoint',8,'Relief',2)
  for i in range(4):
   b=a+i*pi/2;w=5.642 if not i%2 else 5.913
   m.reset(t,b)
   for h in (2.413,4.946,12.165,15.099,26.211,30.877,33.512,34.877,40.791,43.889,51.749,58.254):
    m.box((0,-w-.276,h),(13.42,1.207,.305),'Relief' if h<35 else 'Repoint')
    m.box((0,-w-.631,h+.226),(13.192,.726,.129),'Weather bed')
   for xp in (-5.42,-3.781,3.781,5.42):
    m.box((xp,-w-.161,28.123),(1.278,.798,56.781),'Portland')
    for dx in [-.393,.389]:
     m.cyl((xp+dx,-w-.668,29.34),.131,57.7,'Repoint',7)
     for h in (6.226,11.861,16.32,23.152,26.11,33.12,43.612,51.325,57.822):m.cyl((xp+dx,-w-.633,h),.204,.307,'Relief',7,.28)
    for h in (5.284,13.634,22.736,35.191,44.315,52.382):
     lancet(m,xp,-w-.591,h,.768,6.692 if h<45 else 5.129,'Limestone grey','Repoint',0,.081,1)
   # Bell stage. Paired gables and recessed timber louvres.
   lancet(m,0,-w-.184,44.035,5.162,9.059,'Hood mould','Repoint',3,.132)
   higharch(m,0,-w-.444,44.043,5.331,9.514,.166,'Repoint',2)
   for j in range(20):m.box((0,-w-.337,44.4+j*.297),(4.559,.179,.139),'Tournai')
   for j in [-1.149,0,1.149]:m.cyl((j,-w-.473,47.469),.141,6.744,'Repoint',7)
   for j in [-1,1]:
    m.beam((j*3.224,-w-.668,50.547),(0,-w-.649,54.156),.261,.331,'Repoint')
    m.cyl((j*2.556,-w-.444,47.693),.241,7.634,'Portland',8)
    lancet(m,j*1.086,-w-.198,54.721,1.63,2.679,'Grey grisaille','Relief',1,.09,1)
   for j in grid(-3.23,3.23,4):
    spire(m,(j,-w,58.232),.329,1.922,'Repoint',7,'Relief',0)
    m.hoop((j,-w-.321,58.875),.497,.079,'Relief',Y,8,5)
   westclock(m,0,-w-.499,38.089,2.136,i==3 and s>0)
   for side in [-1,1]:
    for j in (-.776,.776):
     m.rod((side*3.193+j,-w-.491,35.116),(side*3.193+j,-w-.491,40.754),.12,'Repoint',7)
    m.path([(side*2.641,-w-.789,39.672),(side*2.362,-w-1.536,40.114),(side*2.246,-w-1.671,40.526)],.197,'Hood mould')
   for j in grid(-2.238,2.238,5):
    lancet(m,j,-w-.181,31.262,.76,1.534,'Tournai','Relief',0,.061)
   lancet_lead(m,0,-w-.231,21.537,4.449,8.442,3)
   for l in range(13):m.box((0,-w-.399,22.011+l*.412),(4.182,.036,.181),'Dull lead')
   higharch(m,0,-w-.59,20.951,4.866,9.631,.154,'Repoint',2)
   for r in (-1,1):m.cyl((r*2.738,-w-.522,24.249),.164,12.493,'Repoint',7)
   for xx in (-1.339,0,1.339):
    lancet(m,xx,-w-.21,15.071,1.298,4.778,'Limestone grey','Relief',0,.074)
    effigy(m,xx,-w-.46,15.392,.944,2,'Repoint')
    spire(m,(xx,-w-.398,18.124),.649,2.672,'Repoint',6,'Relief',1)
   lancet_lead(m,0,-w-.231,5.317,3.542,8.538,2)
   higharch(m,0,-w-.71,5.549,4.072,8.799,.141,'Repoint',3)
   for j in range(4):m.box((0,-w-.263,.59+j*1.049),(6.571,.524,.091),'Hood mould')
  m.reset(t,a)
  m.cyl((0,0,60.798),.066,7.613,'Steel')
 # The main portal projects past the OSM footprint. The tympanum above it was hidden by the survey block.
 m.reset(pt(-1.893,0),a-pi/2)
 m.box((0,.408,16.589),(12.556,.74,33.264),'Portland')
 m.box((0,-.156,32.752),(14.466,.786,1.072),'Repoint')
 for i,(h,d) in enumerate([(1.438,.781),(7.616,1.237),(11.385,1.622),(12.136,1.821),(13.066,.839),(29.946,.907),(32.75,1.297)]):
  m.box((0,-.314,h),(12.713,d,.232),'Weather bed' if i%2 else 'Repoint')
  m.box((0,-.321,h+.209),(13.041,d+.177,.214),'Relief')
 hallglass(m,0,-.121,13.718,9.471,15.381)
 for j in range(6):
  lancet(m,0,-.312-.189*j,0,5.315+j*.382,6.315+.116*j,'Old oak' if j==0 else None,'Relief' if j%2 else 'Repoint',0,.154)
 for j in range(17):
  m.box(((j-8)*.293,-.406,2.079),(.043,.188,4.096),'Walnut')
 for side in [-1,1]:
  for x in (4.346,5.379):
   m.cyl((x*side,-.736,15.826),.223,31.885,'Repoint',8)
   for z in (.942,6.681,12.131,23.51,29.683):m.cyl((x*side,-.769,z),.39,.419,'Relief',8,.513)
   for z in [1.52,4.776]:effigy(m,x*side,-1.057,z,.916,int(x>5))
  m.beam((side*5.507,1.207,34.319),(0,1.207,41.211),.503,.433,'Repoint')
  for j in range(4):m.box((side*1.39,-.528,.996+j*.862),(1.871,.152,.084),'Wrought' if 'Wrought' in mats else 'Steel')
 for x in grid(-4.327,4.327,9):
  lancet(m,x,-.183,7.974,.892,3.118,'Tournai','Repoint',0,.083)
  effigy(m,x,-.577,8.091,.896,round(x+5)%3,'Repoint')
  spire(m,(x,-.592,10.211),.388,1.379,'Relief',7,'Repoint',1)
 for x in grid(-5.326,5.326,15):
  rosette(m,x,-.844,12.512,.318,4)
  m.hoop((x,-.321,33.74),.319,.065,'Repoint',Y,8)
 m.face([(-5.781,1.261,33.99),(5.781,1.261,33.99),(0,1.265,41.166)],'Limestone grey')
 lancet(m,0,1.136,34.095,2.521,4.337,'Window','Relief',2,.093,1)
 m.cyl((0,1.159,41.693),.081,2.417,'Relief')
 m.rod((-.67,1.159,42.155),(.67,1.159,42.155),.078,'Relief')
 m.finish('Hawksmoor towers • great window, louvres, ten niches',g)


def ladychapel(pt,a,g):
 # Flying buttresses to the eastern chapels and the high eastern termination.
 m=Mesh();m.reset(pt(0,0),a)
 m.box((131.863,0,13.35),(33.27,21.198,19.847),'Portland')
 pyramid(m,133.274,0,22.646,24.353,35.324,21.507,32.371,5.824,'Roof lead')
 m.cyl((146.32,0,13.45),11.451,19.665,'Lime',12,s=False,phase=pi/12)
 m.cyl((146.32,0,22.794),11.306,2.461,'Roof lead',12,3.474,s=False,phase=pi/12)
 for j in range(10):
  x=123.881+j*2.431
  for sign in (-1,1):m.rod((x,sign*10.71,22.659),(x,sign*2.631,24.399),.062,'Dull lead',5)
 # Ambulatory chapels with distinct axes around the choir, not a second set of windows inside it.
 for s in (-1,1):
  for j in range(4):
   m.reset(pt(97.385,s*(19.673+j*4.428)),a+pi/2)
   lancet_lead(m,0,-.079,5.822,3.492,10.728,3)
   m.box((2.091*s,-1.19,9.87),(1.167,2.721,19.866),'Lime')
   spire(m,(2.111*s,-1.123,19.227),.71,7.413,'Relief',7,'Repoint',1)
  for x0,y0,r in [(108.118,14.241,6.77),(118.801,10.311,5.52)]:
   m.reset(pt(x0,s*y0),a)
   m.cyl((0,0,10.048),r,20.291,'Lime',10,s=False)
   m.cyl((0,0,21.333),r+.187,2.407,'Roof lead',10,.881,s=False)
   for b in grid(-1.231,1.231,4):
    m.reset(pt(x0+sin(b)*r,s*(y0+cos(b)*r)),a+(pi if s>0 else 0)-s*b)
    m.box((0,.572,16.645),(r*.549,1.481,6.859),'Limestone grey')
    lancet_lead(m,0,-.291,5.849,r*.456,12.692,2)
    for dx in (-1,1):
     m.cyl((dx*r*.279,-.114,9.949),.207,20.122,'Relief',7)
     spire(m,(dx*r*.282,-.11,19.782),.368,2.863,'Repoint',6,'Portland',0)
    m.box((0,-.258,5.318),(r*.56,.711,.725),'Hood mould')
  for j in range(4):
   m.reset(pt(99.223+5.679*j,s*8.309),a+(pi if s>0 else 0))
   lancet_lead(m,0,-.174,21.116,4.437,10.928,3)
   m.cyl((2.711,-.533,26.751),.336,12.863,'Relief',7)
   spire(m,(2.712,-.533,32.811),.329,4.114,'Repoint',7,'Portland')
  m.reset(pt(120.197,0),a+pi/2)
  lancet_lead(m,s*3.217,-.063,21.143,5.456,10.363,4)
  for k in (0,6.35):m.cyl((s*k,-.21,26.339),.29,12.857,'Relief',8)
 # The upper chapel has tall perimeter lights, open gables and a continuous paired parapet.
 def wing(pos,ang,w):
  m.reset(pos,ang)
  m.box((0,.617,11.172),(w+.15,1.487,22.641),'Portland')
  for h in (1.436,4.223,11.67,20.89,22.361):
   m.box((0,-.203,h),(w+.256,.682,.254),'Relief')
   m.box((0,-.236,h+.191),(w+.28,.496,.143),'Hood mould')
  lancet_lead(m,0,-.223,4.694,w*.782,6.789,3)
  lancet_lead(m,0,-.261,12.125,w*.828,8.489,4)
  for dx in (-w*.476,w*.476):
   for dz in (-.12,.139):m.cyl((dx+dz,-.556,11.374),.109,22.759,'Repoint',7)
   m.cyl((dx,-.584,12.345),.231,24.827,'Relief',8)
   for h in (3.823,5.299,11.783,17.728,21.366,23.476):m.cyl((dx,-.563,h),.362,.389,'Weather bed',8,.438)
   spire(m,(dx,-.462,23.293),.413,4.151,'Relief',8,'Repoint',1)
  for u in np.linspace(-w*.334,w*.334,4):
   m.box((u,-.287,21.646),(.78,.118,1.176),'Tournai')
   rosette(m,u,-.534,21.713,.397,4)
   m.cyl((u,-.42,22.743),.078,1.292,'Relief',6)
   m.ell((u,-.421,23.437),(.122,.111,.144),'Repoint',6,4)
  m.box((0,-.381,23.281),(w+.24,.55,.204),'Relief')
  for dx in (-w*.248,w*.248):lancet(m,dx,-.253,1.824,w*.397,2.089,'Hood mould','Repoint',1,.066)
 for s in [-1,1]:
  for j in range(4):wing(pt(126.78+j*5.617,s*12.399),a+(pi if s>0 else 0),5.65)
 for b in grid(-pi/2+.2244,pi/2-.2244,6):wing(pt(146.38+12.653*cos(b),12.653*sin(b)),a+b+pi/2,5.826)
 m.finish('Lady Chapel • apse, east lights and buttresses',g)


def transepts(pt,a,g):
 # Both side elevations of both transepts. The great north and south roses are different meshes.
 m=Mesh()
 for side in (-1,1):
  for cross in (-1,1):
   direction=a+cross*pi/2
   edge=83.4+cross*8.072
   outer=83.4+cross*13.801
   for j in range(4):
    y=side*(11.621+j*5.886)
    m.reset(pt(edge,y),direction)
    lancet_lead(m,0,-.184,21.211,4.149,10.587,3)
    higharch(m,0,-.326,21.243,4.538,10.813,.093,'Repoint',2)
    for h in (20.794,25.318,31.976,32.54):
     m.box((0,-.269,h),(6.018,.527,.234),'Hood mould' if h==25.318 else 'Repoint')
    for x in (-2.373,2.373):
     m.cyl((x,-.299,26.763),.201,12.842,'Relief',7)
     for z in (22.151,25.319,32.63):m.cyl((x,-.326,z),.277,.287,'Hood mould',7,.336)
    m.box((0,-2.788,17.714),(6.107,6.382,4.343),'Bath')
    m.beam((0,-.112,21.229),(0,-6.452,19.805),5.995,.239,'Dull lead')
    if j in (2,3):
     m.reset(pt(outer,y),direction)
     lancet_lead(m,0,-.193,3.682,4.161,9.963,3)
     lancet_lead(m,0,-.232,13.992,4.081,5.366,3)
     for h in (1.421,3.329,13.668,19.507):
      m.box((0,-.18,h),(5.966,.512,.278),'Repoint')
    m.reset(pt(edge,y+side*2.791),direction)
    m.box((0,-.333,26.091),(.847,1.186,13.001),'Repoint')
    spire(m,(0,-.469,32.449),.471,3.913,'Repoint',7,'Relief',0)
    m.box((0,-6.133,17.834),(.876,1.398,4.986),'Relief')
    if j==3:continue
    for h in [19.221,22.561]:
     m.beam((0,-6.372,h),(0,-.323,h+6.446),.823,.779,'Bath')
     m.beam((0,-6.72,h+.2),(0,-.513,h+6.892),.988,.161,'Weather bed')
     m.path([(0,-6.078+5.53*t*t,h-3.186+t*8.938) for t in seq(11)],.281,'Relief')
    m.box((0,-6.439,20.921),(.927,1.016,4.182),'Limestone grey')
    spire(m,(0,-6.391,22.203),.655,5.029,'Repoint',8,'Relief',1)
 for side in (-1,1):
  for j in range(10):
   m.reset(pt(12.926+j*5.936,side*8.091),a+(pi if side>0 else 0))
   for z in (32.14,32.823):m.box((0,-.213,z),(5.978,.57,.163),'Repoint')
   for u in grid(-2.53,2.53,5):m.box((u,-.225,33.146),(.74,.321,.697),'Relief')
   m.rod((-2.986,-.177,32.169),(2.988,-.177,32.169),.069,'Dull lead',7)
 m.finish('Abbey • transept side chapels, flyers and clerestory',g)

