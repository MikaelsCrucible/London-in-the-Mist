"""Crossing tower study, TQ3075 plus Pal8. Coordinates along Z in metres AOD.
The primary octagon stays on the OSM axis. Repeated wall and rib assemblies share mesh data.
"""
def crossing_13():
 group=GW+'/55   Central lobby'
 axis=V((-236.75,-505.75,0.));az=-.093
 whole=ob('Crossing | ventilating tower • 83.55 m AOD',None,group,axis,az)
 whole['Traditional height']='91.4 m per UK Parliament, retained in S11 / S12'
 whole['Surface study']='2020 raw point maximum at 83.33 m AOD near axis • calibrated silhouette 83.55 m AOD'
 whole['Reference']='Pal8 · Sight07–10 · TQ3075_P_12151 and P_10768'
 def unit8(m,name,shift=0):
  o=m.finish(name,group,(0,0,0),shift,parent=whole)
  o['Facet']='1 / 8 • linked meshes'
  for j in range(1,8):
   other=clone(o,group,(0,0,0),tau*j/8+shift,parent=whole)
  return o
 def course(m,z,h,r,ma='Anston',r2=None,n=8):
  m.cyl((0,0,z+h*.5),r,h,ma,n,r2,s=False,phase=pi/n)
 def rosette13(m,x,y,z,r,n=4,ma='Relief'):
  m.hoop((x,y,z),r,r*.091,ma,Y,24,6)
  for a in ring(n):
   pt=V((x+r*.563*cos(a),y-r*.171,z+r*.563*sin(a)))
   m.path([pt+V((r*.297*cos(t),0,r*.297*sin(t))) for t in grid(a-2.31,a+2.31,8)],r*.075,ma,5)
  m.ell((x,y-.033,z),(r*.217,r*.141,r*.217),'Anston light',8,4)
 def notch(m,x,y,z,r,ma='Anston light'):
  m.box((x,y,z),(r*.71,r*.8,r*1.13),ma)
  m.box((x,y-r*.203,z+r*.107),(r*1.033,r*.88,r*.292),'Relief')
  m.cyl((x,y-r*.425,z+r*.562),r*.25,r*.433,'Cut stone',6,r*.09,s=False)
 def tip(m,x,y,z,h,s=.22,ma='Anston light',staff=0):
  m.cyl((x,y,z+.13*h),s,.26*h,'Anston',8,s*.96,s=False,phase=pi/8)
  for k,t in enumerate((.149,.224,.278)):
   m.cyl((x,y,z+t*h),s*(1.22-k*.066),.037*h,ma,8,s*(1.31-k*.079),s=False,phase=pi/8)
  m.cyl((x,y,z+.592*h),s*1.04,.661*h,ma,8,s*.076,s=False,phase=pi/8)
  for q in (.355,.461,.567,.673,.779,.878):
   rad=s*1.04*(1.-(q-.278)/.74)
   for a in ring(4,pi*.25):
    at=V((x,y,z+h*q))+unit(a)*rad*.856
    m.rod(at,at+unit(a)*s*.41+Z*s*.521,s*.157,ma,6,s*.227)
  for q in (.901,.945):
   m.cyl((x,y,z+q*h),s*.239,h*.052,'Cut stone',6,s*.131)
  m.ell((x,y,z+h*.979),(s*.126,s*.126,s*.271),'Relief',7,4)
  if staff:
   v=V((x,y,z+h*.978))
   m.rod(v,v+Z*staff,.023,'Bronze',8,.014)
   m.ell(v+Z*(staff+.071),(.062,.062,.086),'Gilt',8,5)
   m.box(v+Z*staff,(.247,.028,.052),'Gilt')
 def lancets(m,x,y,z,w,h,openwork=False):
  # Two lights per pointed head, transoms set back from the hood and a pierced tracery head.
  ns=2 if openwork else 4;spring=z+h-w*.623
  gh=(spring-z)/ns
  for k in range(ns):
   for side0 in (-1,1):
    xx=x+side0*w*.245;zz=z+gh*k
    if not openwork:
     m.box((xx,y+.133,zz+gh*.49),(w*.434,.056,gh-.056),'Window')
     for i in range(1,8):m.box((xx,y+.097,zz+gh*i/8),(w*.417,.021,.022),'Dull lead')
     for ss in [-1,1]:m.box((xx+ss*w*.093,y+.094,zz+gh*.51),(.023,.022,gh*.973),'Dull lead')
    m.path([(xx+u*w*.212,y-.074,zz+gh-.277+.26*(1-abs(u)**1.813)) for u in grid(-1,1,8)],.035,'Relief')
    if k==ns-1:
     lancet(m,xx,y+.114,zz,w*.43,gh+.399*w,None if openwork else 'Window','Cut stone',0,.047)
     if not openwork:
      for yy in [.062,.235]:
       m.box((xx,y+yy,zz+gh*.526),(.026,.024,gh*1.025),'Dull lead')
     else:
      for a in [-.14,.14]:
       m.rod((xx+w*a,y+.029,spring-.055),(xx+w*a,y+.029,spring+.382),.023,'Relief',6)
      m.hoop((xx,y+.028,spring+.278),.135,.028,'Cut stone',Y,16,6)
    else:
     m.box((xx,y-.027,zz+gh-.059),(w*.459,.253,.121),'Cut stone')
     if not openwork:
      m.box((xx,y+.071,zz+gh*.523),(w*.385,.016,.033),'Nickel')
  for dx,d in [(-.501,.071),(0,.054),(.501,.071)]:
   m.cyl((x+w*dx,y,(z+spring)/2),d,spring-z,'Cut stone',8)
   for zz in [z+.089,spring-.124]:m.cyl((x+w*dx,y,zz),d*1.341,.141,'Relief',8,d*1.531)
  m.box((x,y,z-.073),(w+.246,.497,.178),'Cut stone')
  m.box((x,y-.14,z-.161),(w+.241,.321,.055),'Anston smoke')
  for k in range(3):
   t=.48*w+.069*k
   for s in [-1,1]:
    m.path([(x+s*t*(2*sqrt(1-.75*q*q)-1),y-.083-k*.058,spring+(.631*w+.063*k)*q) for q in seq(9)],.053-.007*k,'Cut stone' if k!=1 else 'Hood mould',7)
  rosette13(m,x,y-.102,spring+w*.365,w*.124,4)
  if not openwork:
   for yy in [y-.064,y+.036]:
    for dx in (-.5,.5):
     m.box((x+dx*w,yy,(z+spring)*.5),(.141,.343,spring-z),'Anston light')
    m.rod((x,yy,z),(x,yy,spring),.043,'Cut stone',8)
 # Base plinth and stepped plenum above the lobby. Shoulder dimensions follow raw levels.
 m=Mesh()
 course(m,22.47,5.73,10.56,'Lime')
 course(m,28.12,9.162,9.144,'Roof lead',5.538)
 course(m,31.41,21.321,5.385,'Anston')
 for z,r,h,k in [(32.032,7.752,.26,'Stone'),(36.71,5.776,.39,'Anston'),(37.033,5.919,.115,'Relief'),(37.221,5.663,.112,'Cut stone'),(51.747,5.679,.183,'Anston smoke'),(51.91,5.83,.102,'Cut stone'),(52.014,5.924,.141,'Anston light'),(52.172,5.88,.158,'Relief'),(52.331,5.735,.539,'Anston'),(52.876,5.838,.135,'Cut stone')]:
  course(m,z,h,r,k)
 # Faceted cap descends from the open lantern. Fine lead treads project just beyond each slope.
 course(m,52.977,4.679,5.566,'Anston smoke',2.841)
 for k in range(12):
  t=k/12;course(m,53+t*4.59,.092,5.613-t*2.639,'Cut stone' if k%3 else 'Hood mould')
 for z,r,h,k in [(56.855,3.258,.31,'Anston'),(57.14,3.391,.122,'Cut stone'),(57.25,3.478,.091,'Anston light'),(57.33,3.288,.168,'Hood mould'),(57.49,3.149,.381,'Carving'),(57.859,3.231,.217,'Cut stone')]:
  course(m,z,h,r,k)
 m.finish('Octagon • lower shaft, lead apron & sill',group,parent=whole)

 m=Mesh()
 for s in [-1,1]:
  x=s*1.061
  lancets(m,x,-5.193,37.621,1.336,13.729)
  for side0 in [-1,1]:
   x0=x+side0*.776
   m.cyl((x0,-5.105,44.358),.084,13.691,'Anston',8)
   for z in (37.7,40.936,44.381,47.511,50.386):
    m.box((x0,-5.181,z),(.257,.35,.139),'Cut stone')
  # Louvred pointed hatch in the sloping shoulder.
  m.box((x,-3.897,55.6),(1.145,1.101,1.538),'Anston')
  for dx in [-.202,.202]:
   lancet(m,x+dx,-4.483,55.117,.308,1.531,'Recess dark','Cut stone',0,.043,1)
   for z in grid(55.236,56.241,7):m.box((x+dx,-4.511,z),(.217,.087,.047),'Dull lead')
  pyramid(m,x,-3.899,56.347,57.019,1.186,1.091,.102,1.063,'Patinated roof')
  m.path([(x-.629,-4.519,56.295),(x,-4.599,57.106),(x+.629,-4.519,56.295)],.088,'Anston light')
 for sx in [-.243,0,.243]:
  m.cyl((sx,-5.148,44.682),.106,14.221,'Anston',8)
 for z in [37.804,40.907,44.31,47.446,50.464]:
  m.box((0,-5.174,z),(.673,.653,.219),'Cut stone')
 for k,x in enumerate(grid(-1.973,1.973,7)):
  m.box((x,-5.373,52.391),(.196,.476,.795),'Anston')
  m.box((x,-5.527,52.843),(.284,.313,.147),'Cut stone')
  notch(m,x,-5.367,51.893,.246)
  if k<7:m.path([(x,-5.302,52.429),(x+.279,-5.302,52.839),(x+.573,-5.302,52.429)],.054,'Relief')
 for j in [-1,1]:
  m.rod((j*1.894,-5.202,52.955),(j*.951,-2.692,57.313),.061,'Dull lead',7)
 unit8(m,'Paired lights | lower tracery and ventilation hatches')

 # Projecting lower buttresses are centred on the arrises. Three separate planes link the pier to its pinnacle.
 m=Mesh()
 for y,z,h,w,d,ma in [(-5.498,32.67,19.73,.668,.663,'Anston'),(-5.819,34.934,14.926,.441,.542,'Cut stone'),(-6.114,36.793,14.363,.284,.408,'Anston light'),(-7.367,30.44,18.615,.538,.545,'Anston')]:
  m.box((0,y,z+h/2),(w,d,h),ma)
  for x in (-w*.439,w*.439):m.cyl((x,y-d*.453,z+h*.5),w*.104,h,'Anston light',7)
 for z in [34.118,37.175,41.766,46.412,49.332]:
  m.box((0,-5.829,z),(.819,.998,.19),'Cut stone')
  m.box((0,-5.952,z+.182),(.689,.871,.164),'Anston light')
  m.cyl((0,-7.378,z-.062),.446,.168,'Cut stone',8,.466,s=False,phase=pi/8)
  m.cyl((0,-7.378,z+.06),.479,.103,'Anston light',8,s=False,phase=pi/8)
 for z in (34.19,45.786):
  m.path([(0,-7.381,z), (0,-6.829,z+.236),(0,-6.278,z+.728),(0,-5.783,z+1.541)],.225,'Anston',8,False)
  m.rod((0,-7.318,z+.531),(0,-5.736,z+2.309),.142,'Anston light',8)
  m.rod((0,-7.335,z-.163),(0,-6.953,z+.091),.174,'Cut stone',8)
  for x in (-.235,.235):
   m.hoop((x,-6.655,z+.931),.198,.054,'Carving',X,16,6)
 for x in (-.113,.113):
  for z in (49.282,49.413):m.rod((x,-7.357,z),(x,-5.795,z+.218),.019,'Dull lead',6)
 m.box((0,-5.832,51.948),(.659,.546,1.676),'Anston')
 for dx in (-.168,.168):lancet(m,dx,-6.159,51.287,.243,1.263,'Anston smoke','Relief',0,.043)
 m.path([(-.415,-6.189,52.212),(0,-6.199,52.941),(.415,-6.189,52.212)],.056,'Relief')
 for z in [49.136,51.619,52.784]:m.box((0,-5.78,z),(.787,.892,.189),'Cut stone')
 m.cyl((0,-5.712,53.249),.352,1.196,'Anston light',8)
 tip(m,0,-7.378,49.443,2.841,.318)
 tip(m,0,-5.697,53.346,4.089,.326,staff=.998)
 m.rod((0,-5.708,53.884),(0,-4.737,53.389),.136,'Anston',8)
 m.rod((0,-5.781,52.733),(0,-4.044,54.469),.136,'Anston light',7)
 m.rod((0,-5.697,54.943),(0,-3.641,55.84),.021,'Steel',6)
 m.rod((0,-5.731,55.182),(0,-3.515,55.983),.021,'Nickel',6)
 unit8(m,'Crocketed fins | lower flying buttresses',pi/8)

 # The upper octagon has actual open lights. The small spandrel over each is a solid profile.
 m=Mesh()
 course(m,64.197,.361,3.186,'Cut stone')
 course(m,64.54,.135,3.311,'Anston light')
 course(m,64.66,.531,3.011,'Anston')
 course(m,65.223,2.941,2.774,'Anston',2.018)
 course(m,68.14,.315,2.106,'Cut stone',2.031)
 course(m,68.401,.183,2.201,'Carving')
 course(m,68.579,.245,1.935,'Hood mould',1.854)
 # Cut stone spire with crocketed annular stops, a gilt boss, orb and finial.
 course(m,68.766,12.114,1.839,'Anston',.223)
 for k in range(23):
  z=68.809+k*.513
  rad=1.839-1.616*(z-68.766)/12.114
  course(m,z,.035,rad+.015,'Cut stone')
 for z in [72.151,76.311]:
  rad=1.85-1.616*(z-68.766)/12.114
  for h,rr,dh,ma in [(-.182,.071,.151,'Anston smoke'),(-.072,.123,.118,'Cut stone'),(.021,.171,.081,'Anston light')]:
   course(m,z+h,dh,rr+rad,ma)
 for z,h,ra,rb,ma in [(80.799,.222,.223,.324,'Cut stone'),(80.989,.191,.315,.398,'Gilt'),(81.171,.207,.409,.321,'Gilt'),(81.35,.116,.328,.124,'Gilt'),(81.448,.895,.079,.053,'Gilt'),(82.316,.078,.155,.156,'New gilt'),(82.662,.766,.039,.034,'Gilt')]:
  course(m,z,h,ra,ma,rb)
 m.ell((0,0,82.555),(.185,.185,.198),'Gilt',20,10)
 for a in ring(8):
  u=unit(a)
  m.rod(u*.134+Z*81.024,u*.444+Z*81.331,.041,'Gilt',8,.092)
  m.ell(u*.417+Z*81.403,(.086,.086,.083),'New gilt',8,5)
 for a in [0,pi/2]:
  m.rod(unit(a)*.198+Z*83.222,-unit(a)*.198+Z*83.222,.039,'Gilt',8)
 m.ell((0,0,83.439),(.083,.083,.111),'New gilt',12,7)
 for k in (0,1):
  m.rod((0,0,81.891+k*.548),(0,0,82.575+k*.549),.044,'Gilt')
 m.finish('Spire | stepped freestone and gilt finial',group,parent=whole)

 m=Mesh()
 for s in (-1,1):
  m.cyl((s*.968,-2.684,61.071),.197,6.879,'Anston',8,.154,s=False,phase=pi/8)
  for h in (58.176,60.824,63.105):
   m.cyl((s*.968,-2.685,h),.221,.116,'Cut stone',8,.243,phase=pi/8)
 lancets(m,0,-2.691,58.022,1.693,5.986,True)
 for s in (-1,1):
  # Solid hood between the arch curve and the overlying cornice.
  for q0,q1 in chain(grid(0,1,12)):
   x1=s*q0*.862;x2=s*q1*.862
   def arc(x):return 62.927+1.077*sqrt(max(0.,1-((abs(x)/.862+1)/2)**2))/.86603
   lo0=arc(x1);lo1=arc(x2)
   m.add([(xx,y,h) for y in [-2.873,-2.228] for xx,h in [(x1,lo0),(x2,lo1),(x2,64.373),(x1,64.373)]],cube if s<0 else [f[::-1] for f in cube],'Anston')
 for x in [-.913,-.469,0,.469,.913]:
  notch(m,x,-2.914,64.343,.211)
  m.cyl((x,-2.793,65.069),.052,.87,'Carving',7)
 for z in [64.779,65.133,65.489]:m.rod((-1.082,-2.793,z),(1.082,-2.793,z),.044,'Anston light')
 for x in (-.472,.472):
  m.box((x,-2.381,66.608),(.511,.362,.872),'Hood mould')
  rosette13(m,x,-2.591,66.649,.249,4,'Anston light')
 for s in [-1,1]:
  m.rod((s*.968,-2.806,64.604),(s*.711,-1.931,68.496),.046,'Cut stone')
 unit8(m,'Open tracery | pierced mullions and spandrels')
 m=Mesh()
 m.cyl((0,-3.002,61.001),.233,6.678,'Cut stone',8,.179,s=False,phase=pi/8)
 m.cyl((0,-3.206,60.942),.109,6.37,'Anston light',7)
 for z in [58.46,60.79,62.041,63.771,64.372]:
  m.cyl((0,-3.021,z),.289,.142,'Relief',8,.318,s=False,phase=pi/8)
 m.cyl((0,-3.551,59.622),.118,6.963,'Anston light',8,s=False)
 m.cyl((0,-3.551,56.907),.241,1.861,'Anston',8,.191,s=False)
 m.rod((0,-3.563,56.424),(0,-3.237,57.211),.228,'Cut stone',8)
 for z in (56.919,57.526,58.326,61.997,62.963):
  m.cyl((0,-3.551,z),.189,.113,'Cut stone',8,.213,s=False)
 m.rod((0,-3.597,56.566),(0,-5.643,54.469),.093,'Anston light',8)
 m.rod((0,-3.577,56.285),(0,-5.611,54.111),.077,'Anston',8)
 for z in [58.293,60.814,61.917]:
  m.box((0,-3.363,z),(.137,.559,.163),'Cut stone')
 tip(m,0,-3.566,62.893,1.713,.169)
 for z in (58.47,61.814):
  m.rod((0,-3.583,z),(0,-3.071,z+.484),.077,'Anston',7)
  m.rod((0,-3.583,z+.34),(0,-2.971,z+.841),.043,'Cut stone',7)
 for z in [63.341,63.457]:m.rod((0,-3.559,z),(0,-3.037,z+.153),.019,'Steel',6)
 m.rod((0,-3.137,64.255),(0,-2.014,68.431),.094,'Anston',7)
 tip(m,0,-2.989,64.361,2.161,.201,staff=.813)
 m.rod((0,-2.631,65.27),(0,-1.948,68.556),.087,'Anston light',8,.068)
 m.rod((0,-1.879,68.527),(0,-.204,80.912),.085,'Cut stone',8,.041)
 # Small carved leaves project on the eight arrises of the spire.
 for j,z in enumerate(grid(68.908,80.58,28)):
  f=(z-68.766)/12.114;rr=1.849-1.616*f
  u=V((0,-rr,z));q=u+V((0,-.147,.151))*(1-f*.601)
  m.rod(u,q,.072*(1-f*.517),'Anston light',6,.103*(1-f*.536))
  m.ell(q,(.088-f*.041,.062-f*.023,.078-f*.042),'Relief',6,4)
  if abs(z-72.151)<.213 or abs(z-76.311)<.214:
   m.rod(u-Y*.083,u-Y*.342+Z*.327,.104,'Cut stone',7,.029)
 unit8(m,'Upper buttresses | flags and crockets',pi/8)
 log('Crossing • eight linked elevations • 83.55 m AOD')
crossing_13()
