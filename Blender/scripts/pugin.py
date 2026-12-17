# Horological casework after the four-metre tests. All details are geometry on the tower.
def alabaster():
 parent=B.objects['Elizabeth Tower • 96.3 m']
 glassblue='Prussian'
 ma='New gilt'
 # The six St George shields lie in the gilded band above each face. A black-letter inscription lies below it.
 face=B.fonts.load(str(ROOT/'assets/fonts/UnifrakturMaguntia-Book.ttf'),check_existing=True)
 m=Mesh();z0=55.63
 for a in ring(4):
  m.reset((0,0,0),a)
  def p(x,y,z):return (x,-6.117-y,z+z0)
  m.box(p(0,.427,-4.132),(8.33,.249,.448),'Resin shade')
  for z in [-4.322,-3.951]:
   m.box(p(0,.561,z),(8.394,.095,.062),'Dial gold')
   m.rod(p(-4.16,.613,z),p(4.16,.613,z),.024,ma,7)
  text=label('Domine • Salvam • Fac • Reginam • Nostram • Victoriam • Primam',m.at(p(0,.595,-4.13)),.32,ma,GT,name='Dedication • Victoria',rot=(pi/2,0,a),depth=.012,parent=parent)
  text.data.font=face;text.data.space_character=1.14;text.data.size=.376;text.scale.x=.739
  text.data.resolution_u=6
  for x in (-4.175,4.175):
   m.cyl(p(x,.551,.152),.124,9.453,'Cut stone',8,s=False)
   for z in grid(-3.72,3.746,21):
    m.ell(p(x,.674,z),(.037,.022,.038),ma,7,4)
    m.box(p(x,.677,z),(.031,.061,.196),'Dial gold')
   for h in [4.097,3.479,.112,-3.399,-4.249]:
    m.cyl(p(x,.597,h),.158,.149,'Dial gold',9,.192,s=False)
   spire(m,p(x,.477,4.227),.218,1.678,ma,8,ma,2)
  for z in [4.019,4.469,4.646,5.099]:
   m.box(p(0,.316,z),(8.17,.261,.092),'Dial gold' if z!=4.646 else 'Resin shade')
  for x in grid(-3.393,3.393,5):
   pts=[(x+u,z) for u,z in [(-.251,4.62),(-.221,4.241),(-.144,4.072),(0,3.981),(.144,4.072),(.221,4.241),(.251,4.62)]]
   m.face([p(u,.574,v) for u,v in pts],'White')
   m.path([p(u,.599,v) for u,v in pts+[pts[0]]],.017,'Dial gold',5)
   m.box(p(x,.604,4.318),(.105,.023,.551),'Blood red');m.box(p(x,.605,4.376),(.457,.024,.096),'Blood red')
  for j,x in enumerate(grid(-3.968,3.968,12)):
   m.cyl(p(x,.27,4.941),.023,.711,ma,6)
   m.ell(p(x,.327,5.322),(.054,.058,.092),ma,8,5)
   m.path([p(x-.303,.382,4.888),p(x,.377,5.33),p(x+.3,.382,4.888)],.034,ma,6)
   if j%2:
    q=p(x,.361,4.96)
    m.hoop(q,.244,.024,ma,Y,4)
    botanical(m,*q,.124,ma)
   else:
    for s0 in [-1,1]:m.rod(p(x,.344,4.88),p(x+s0*.191,.321,4.674),.017,ma,5)
  # Barred blinds and three levels of foliated spandrels in the clock bay
  for x in [-4.793,4.793]:
   for h in [-3.589,-1.728,.162,2.054,3.641]:
    botanical(m,*p(x,.076,h),.164,'Carving')
    m.hoop(p(x,.091,h),.234,.025,'Hood mould',Y,8)
  for x in grid(-4.716,4.716,7):
   for j in range(13):
    m.box((x,-5.396,60.976+.134*j),(1.063,.161,.082),'Dull lead')
   higharch(m,x,-5.622,60.743,1.211,3.207,.067,'Cut stone',3)
   rosette(m,x,-5.703,63.407,.238,4,'Cut stone')
   for s0 in [-1,1]:
    m.path([(x+s0*.457,-5.593,62.886),(x+s0*.407,-5.664,62.579),(x+s0*.219,-5.648,62.691),(x,-5.639,62.986)],.049,'Anston light')
  for x in grid(-3.842,3.842,7):
   for k in [-1,1]:
    m.box((x+.211*k,-6.44,49.296),(.313,.086,.314),'Anston smoke')
    botanical(m,x+.211*k,-6.491,49.301,.142,'Carving')
   m.path([(x-.326,-6.427,50.266),(x-.167,-6.426,50.211),(x,-6.421,50.412),(x+.167,-6.426,50.211),(x+.326,-6.427,50.266)],.032,'Relief')
   for h in (48.05,48.24,48.457):m.box((x,-6.386,h),(.933,.231,.065),'Cut stone')
   for h in (9.183,17.938,27.715,37.461,47.609):
    rosette(m,x,-6.178,h,.226,4,'Cut stone')
  # Profiled dressed stone, rain channels, individual surface repairs on each face of the shaft.
  rng=random.Random(int(a*51)+2162)
  for dx in (-5.494,5.494):
   for z in (2.47,10.116,18.842,28.588,38.482,48.683,51.216,60.237):
    m.cyl((dx,-5.446,z),1.048,.299,'Cut stone',8,.954,s=False)
    m.cyl((dx,-5.446,z-.196),.974,.139,'Anston smoke',8,s=False)
  for k in range(9):
   x=(k-4)*1.046
   for lo,hi in [(2.231,9.32),(10.55,18.17),(19.05,28.038),(28.997,37.804),(38.742,47.655)]:
    m.cyl((x,-6.093,(lo+hi)*.5),.046,hi-lo,'Anston light',8)
    for z in (lo+.171,hi-.342):
     m.cyl((x,-6.115,z),.131,.211,'Cut stone',7,.129)
     m.box((x,-6.076,z+.141),(.479,.348,.088),'Anston')
    for j in range(4):
     h=lo+rng.uniform(.74,hi-lo-.76)
     m.box((x+rng.uniform(-.118,.116),-6.057,h),(.126,.042,rng.uniform(.169,.311)),rng.choice(['Anston','Anston light','Cut stone']))
    if k==8:continue
    u=x+.523
    if k in [1,2,5,6]:
     for dh in range(8):
      h=lo+.889+(hi-lo-1.881)*dh/8
      m.box((u,-5.931,h),(.395,.043,.024),'Dull lead')
     m.box((u,-5.947,(lo+hi)*.5),(.022,.078,hi-lo-1.632),'Lead drop')
    else:
     m.box((u,-5.934,(lo+hi)*.5),(.218,.097,hi-lo-2.13),'Anston smoke')
    for pos in (-1,1):
     m.rod((u+.314*pos,-6.106,lo),(u+.314*pos,-6.106,hi-.923),.029,'Cut stone',6)
  for s0 in (-1,1):
   m.cyl((4.676*s0,-5.994,25.169),.084,46.531,'Lead drop',8)
   for z in grid(2.31,48.316,26):m.cyl((4.676*s0,-5.994,z),.128,.11,'Anston',7)
  for h,w in [(63.97,5.749),(70.322,3.694),(75.036,3.731)]:
   for j,x in enumerate(grid(-w,w,round(w*4.3))):
    m.path([(x-.158,-w-.031,h-.057),(x,-w-.225,h-.426),(x+.191,-w-.041,h-.096)],.042,'New gilt',5)
    if not j%2:botanical(m,x,-w-.178,h-.207,.13,'New gilt')
  for h,xmax in [(64.77,5.471),(75.652,3.296)]:
   for x in grid(-xmax,xmax,9):
    m.cyl((x,-xmax,h-.264),.036,.704,'New gilt',5)
    m.ell((x,-xmax,h+.143),(.07,.07,.098),'New gilt',7,3)
 m.finish('Elizabeth • blackletter, shields and cusped spandrels',GT,parent=parent)
alabaster()
def lantern_crown():
 """Daylight through the central octagon, a lantern carried on corner piers and open spandrels."""
 group=GW+'/55   Central lobby';m=Mesh()
 for a in ring(8):
  m.reset((0,0,0),a)
  # A real cut-through between stone piers, with horizontal sill and hood.
  for col0,x in enumerate([-2.235,-1.954,1.954,2.235]):
   m.cyl((x,-6.312,59.415),.183 if col0 in (0,3) else .119,13.876,'Anston',8,s=False)
   for z in [53.432,55.173,61.394,63.35,65.811]:
    m.cyl((x,-6.296,z-.12),.243,.282,'Cut stone',8,.291)
  for x in (-1.069,0,1.069):
   m.cyl((x,-6.356,57.18),.099,8.419,'Carving',8)
   m.cyl((x,-6.409,61.42),.182,.401,'Anston',8,.226)
  for w0 in (3.89,4.19):higharch(m,0,-6.531,52.782,w0,11.725,.136,'Anston light',2)
  for x in grid(-2,2,3):
   m.box((x,-6.243,64.803),(1.452,.868,2.423),'Anston')
   lancet(m,x,-6.781,63.65,.862,2.237,'Recess dark','Relief',0,.071,1)
   m.path([(x-.516,-6.79,65.08),(x,-6.87,66.665),(x+.516,-6.79,65.08)],.09,'Relief')
  # Projecting corbels, pierced leaf bands, louvres and secondary flying struts
  for k in grid(-3.492,3.492,7):
   for h in (27.783,47.94):
    m.box((k,-10.093,h),(1.034,.768,1.23),'Anston')
    rosette(m,k,-10.548,h,.385,4,'Cut stone')
   m.cyl((k,-10.289,45.849),.067,2.238,'Anston light',6)
   m.rod((k,-10.328,46.29),(k,-10.77,47.001),.091,'Relief',7,.157)
  for x in (-2.267,-.768,.768,2.267):
   for z in grid(30.15,40.66,19):
    m.box((x,-10.002,z),(1.302,.191,.092),'Patinated roof')
   for h in (30.01,34.616,39.414):
    m.box((x,-10.178,h),(1.361,.328,.176),'Anston light')
  for x in grid(-2.989,2.989,4):
   for dx in (-.099,.099):
    m.rod((x+dx,-10.229,28.376),(x+dx,-10.228,41.041),.071,'Anston',7)
   m.cyl((x,-10.245,40.884),.201,.439,'Cut stone',7,.281)
  higharch(m,0,-10.193,28.77,6.429,16.941,.167,'Relief',3)
  rosette(m,0,-10.248,43.567,.848,4)
  m.cyl((4.193,-9.957,39.11),.433,20.149,'Anston light',8)
  m.cyl((6.619,-13.536,34.942),.443,14.83,'Anston',8)
  m.rod((6.613,-13.536,39.127),(4.233,-10.246,46.928),.264,'Cut stone',7)
  m.rod((6.613,-13.536,36.127),(4.233,-10.246,43.416),.188,'Anston',7)
  for h in [29,33,39.466,42.195]:
   m.cyl((6.619,-13.536,h),.567,.56,'Cut stone',8,.727)
  spire(m,(6.619,-13.536,41.77),.676,8.717,'Anston',8,'Carving',2)
  for i,t in enumerate(grid(.024,.94,26)):
   z=68+22.63*t;x=1.72*(1-t);y=-4.136*(1-t)
   p=V((x,y,z))
   q=p+V((.178,-.373,.417))*max(.44,1.-t)
   m.rod(p,q,.201*(1-.72*t),'Anston light',7,.148*(1-.54*t))
   m.ell(q,(.19*(1-.56*t),.17*(1-.61*t),.211*(1-.47*t)),'Relief',6,4)
  for v in (69.472,71.551,75.892,80.374,84.499,87.811):
   r=(90.953-v)*.184
   m.box((0,-r,v),(r*.89,.235,.287),'Anston smoke')
   if v<81:
    lancet(m,0,-r-.133,v+.264,r*.46,2.947,'Resin shade','Cut stone',0,.068,1)
    higharch(m,0,-r-.218,v+.284,r*.49,3.046,.071,'Relief',1)
 m.finish('Air & stone • Central open lantern',group,(-236.75,-505.75,5.12),BA)
if stage<13:lantern_crown()
else:run("lantern13")
def sovereign():
 pos=V((-277.9,-624.86,5.12));A=-.075;group=GW+'/54   Victoria Tower'
 m=Mesh()
 for a in ring(4):
  m.reset((0,0,0),a)
  for j in [-1,0,1]:
   x=j*4.39
   for z,w,h in [(40.43,3.847,12.128),(57.441,3.87,13.582),(23.05,3.847,7.676)]:
    for k in range(4):m.box((x+(k-1.5)*.927,-10.517,z+(h-3.061)*.5),(.79,.153,h-3.061),'Room A' if j>0 and k%2 else 'Office')
    for t in grid(-1.848,1.848,4):m.box((x+t,-10.732,z+(h-3.064)*.5),(.109,.331,h-3.064),'Anston light')
    for i in range(15):
     m.box((x,-10.656,z+.105+i*(h-3.249)/14),(3.798,.043,.04),'Dull lead')
    for i in (1,2):
     m.box((x,-10.773,z+i*(h-2.917)/3),(3.814,.253,.147),'Cut stone')
    higharch(m,x,-10.76,z,3.957,h+.061,.116,'Anston',3)
    rosette(m,x,-10.809,z+h-1.823,.579,4,'Relief')
   for z in (33.968,37.245,55.185,73.217,82.164):
    for q in (-1.437,-.461,.461,1.437):
     rosette(m,x+q,-10.862,z,.428,4,'Cut stone')
  for j in grid(-6.621,6.621,3):
   for s in [-1,1]:
    m.rod((j+s*.246,-10.976,11.79),(j+s*.246,-10.976,83.46),.09,'Anston light',7)
   for z in [23.59,41.127,58.067,76.593]:spire(m,(j,-11.09,z),.224,4.597,'Anston',6,'Relief',1)
   for z in (39.4,52.925,56.836,71.354,80.719,83.381):
    m.cyl((j,-11.056,z),.489,.437,'Cut stone',8,.567)
    m.box((j,-11.237,z+.096),(1.1,.457,.227),'Anston')
  for z in (22.21,31.93,39.35,53.44,56.861,71.276,81.042):
   for j,x in enumerate(grid(-7.62,7.62,26)):
    m.rod((x,-10.679,z-.726),(x,-10.981,z-.283),.127,'Anston',6,.213)
    if j%2==1:botanical(m,x,-11.07,z-.147,.18,'Relief')
  for x in grid(-7.35,7.35,8):
   m.cyl((x,-10.582,83.91),.162,2.29,'Cut stone')
   spire(m,(x,-10.582,84.59),.211,2.27,'Cut stone',6,'New gilt',1)
   m.path([(x-.918,-10.637,83.8),(x,-10.639,85.03),(x+.919,-10.637,83.8)],.104,'Anston light',6)
  for j in range(11):
   x=(j-5)*1.291
   lancet(m,x,-10.81,82.087,1.073,1.631,'Resin shade','Relief',0,.076,1)
  for k in [-1,1]:
   x=k*9.311
   for j,z in enumerate([34.21,42.143,59.219,78.34,86.62]):
    for v in (-.713,0,.713):lancet(m,x+v,-11.786,z,.553,3.627,'Hood mould','Cut stone',0,.058)
 m.reset()
 pyramid(m,0,0,83.493,88.137,16.2,16.2,8.376,8.376,'Patinated roof')
 for x in [-9.311,9.311]:
  for y in [-9.311,9.311]:
   for t in ring(8,pi/8):
    v=V((x,y,82.775))+unit(t)*2
    m.cyl(v,.173,7.254,'Anston',7)
    spire(m,v+Z*3.501,.264,4.7,'Cut stone',6,'Carving',1)
   for h in (84.489,87.825,89.474):
    m.cyl((x,y,h),2.301,.346,'Cut stone',8,s=False,phase=pi/8)
    m.cyl((x,y,h+.216),2.502,.132,'Anston light',8,s=False,phase=pi/8)
 m.finish('Victoria • mullions, trussed crown & crockets',group,pos,A)
sovereign()
