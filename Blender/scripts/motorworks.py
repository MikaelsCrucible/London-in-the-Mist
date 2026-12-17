# Refined London street vehicles. Distinct frames, replacement lights & running gear
glass('Triplex','223037',.32);glass('Upper deck','263239',.401)
for k,h,r,metal in [('Bordeaux','9e2935',.37,.149),('Cherry','d11e21',.236,.18),('Alloy','999892',.221,.728),('Kneeling','3d3a43',.537,.018),('Yellow poles','e7ae3f',.306,.15),('Wool seat','3f4b67',.528,.023),('Frost','c7d0cd',.239,.523),('Occupant','514238',.631,.015),('Coat collar','2f3544',.623,.025),('Leather hide','302a29',.413,.051),('Plate','e4bc44',.31,.162)]:
 material(k,h,r,metal)
for key in ['Bus red','TX','Cherry','Car white','Cobalt']:
 m=mats[key];bs=m.node_tree.nodes['Principled BSDF']
 bs.inputs['Coat Weight'].default_value=.641;bs.inputs['Coat Roughness'].default_value=.113
 bs.inputs['Metallic'].default_value=.225
 if key=='Bus red':bs.inputs['Base Color'].default_value=(*rgb('d31120'),1)
if stage>=11:run('seated')
def passenger(m,p,sign=1):
 if stage>=11:return traveller(m,p,sign)
 x,y,z=p
 m.ell((x,y,z+.383),(.144,.201,.287),'Coat collar',9,5)
 m.ell((x+.044,y,z+.722),(.102,.094,.127),'Occupant',10,6)
 m.ell((x+.02,y,z+.763),(.112,.101,.107),'Blackout' if sign>0 else 'Walnut',10,5)
 for s in [-1,1]:
  m.rod((x,y+.167*s,z+.561),(x+.093,y+.178*s,z+.229),.068,'Coat collar',7,.047)
  m.rod((x+.079,y+.178*s,z+.238),(x+.333,y+.139*s,z+.407),.049,'Coat collar',7,.033)
def padded(m,x,y,z,ma):
 m.ell((x-.08,y,z+.299),(.113,.211,.312),ma,8,5)
 m.ell((x+.082,y,z),(.238,.201,.067),ma,9,5)
 m.ell((x-.115,y,z+.643),(.071,.134,.083),ma,9,5)
def cab(ma,taxi):
 m=Mesh()
 h=1.795 if taxi else 1.503
 # TX-series saloon. Front hood, haunches and rolled fender mouldings
 profile=[(-2.312,.458,.414,.913),(-2.259,.742,.314,1.051),(-2.13,.861,.257,1.153),(-1.901,.907,.214,1.179),(-1.581,.925,.187,1.151),(-.698,.927,.192,1.118),(.762,.92,.192,1.102),(1.187,.927,.195,1.027),(1.688,.912,.192,.959),(2.043,.883,.22,.933),(2.198,.802,.24,.887),(2.277,.619,.317,.817),(2.302,.377,.342,.785)]
 body(m,profile,ma,.183,True)
 if stage>=11:
  # Drop the floor inside the side rails. Bodywork ends below the side windows.
  m.box((-.416,0,.416),(2.398,1.609,.074),'Vinyl')
  for s in [-1,1]:
   m.box((-.407,s*.751,.76),(2.391,.062,.716),'Leather hide')
   m.box((-.407,s*.748,1.092),(2.401,.077,.067),'Vinyl')
  m.box((-1.583,0,.761),(.048,1.635,.779),'Vinyl')
  m.box((.785,0,.727),(.097,1.615,.767),'Vinyl')
  m.box((.763,0,1.069),(.198,1.501,.093),'Vinyl')
 body(m,[(.877,.489,.931,1.082),(1.115,.602,.901,1.091),(1.381,.597,.913,1.053),(1.983,.513,.859,.965),(2.197,.411,.785,.892),(2.266,.37,.756,.87)],ma,.082)
 # laminated cabin, sloped windscreen and rear glazing
 for x in [-1.097,.31]:
  for s in [-1,1]:padded(m,x,.413*s,.761 if taxi else .632,'Leather hide')
 passenger(m,(.212,-.405,.735 if taxi else .592))
 m.hoop((.674,-.427,1.192 if taxi else 1.116),.178,.017,'Blackout',V((.881,0,.44)),24)
 m.rod((.914,-.409,.929),(.682,-.426,1.141),.034,'Blackout',10)
 body(m,[(-2.175,.589,.918,1.124),(-2.116,.713,.926,1.252),(-1.872,.804,.938,h-.213),(-1.637,.779,.973,h-.082),(-.589,.783,.985,h-.049),(.185,.779,.975,h-.062),(.438,.758,.965,h-.112),(.907,.831,.931,1.116),(.965,.77,.956,1.047)],'Triplex',.096)
 body(m,[(-1.968,.586,h-.279,h-.201),(-1.797,.719,h-.183,h-.077),(-1.467,.785,h-.107,h-.026),(-.627,.794,h-.078,h+.011),(.233,.789,h-.114,h),(.426,.731,h-.145,h-.038),(.53,.656,h-.14,h-.079)],ma,.052)
 # Large grille, bright surround and wraparound chrome
 m.box((2.308,0,.644),(.055,.791,.472),'Alloy')
 m.box((2.346,0,.644),(.042,.732,.41),'Blackout')
 for y in grid(-.33,.33,15):m.box((2.369,y,.641),(.029,.011,.394),'Nickel')
 m.box((2.378,0,.694),(.023,.126,.069),'Gold')
 for x in [-2.283,2.301]:
  s=1 if x>0 else -1
  m.path([(x-s*.278,-.786,.398),(x,-.681,.398),(x+.056*s,-.456,.398),(x+.056*s,.456,.398),(x,.681,.398),(x-.278*s,.786,.398)],.066,'Rubber',8)
  m.path([(x-s*.124,-.774,.425),(x+.067*s,-.627,.425),(x+.116*s,-.456,.425),(x+.116*s,.456,.425),(x+.067*s,.627,.425),(x-.124*s,.774,.425)],.023,'Alloy',7)
 m.box((2.441,0,.359),(.031,.514,.128),'Printed' if 'Printed' in mats else 'White')
 m.box((-2.337,0,.693),(.03,.514,.13),'Plate')
 m.box((-2.331,0,.774),(.025,.591,.026),'Nickel')
 for s in [-1,1]:
  for x in [-1.462,1.44]:
   m.rod((x,s*.827,.344),(x,s*.944,.344),.389,'Blackout',22)
   wheelset(m,x,s*.864,.341,.341)
   m.path([(x+.412*cos(a),s*.921,.316+.407*sin(a)) for a in grid(0,pi,18)],.051,ma,8)
   m.path([(x+.39*cos(a),s*.958,.302+.399*sin(a)) for a in grid(0,pi,18)],.012,'Rubber',6)
  # curved corner posts and rain channels
  m.path([(-2.141,s*.738,1.062),(-1.952,s*.779,1.271),(-1.849,s*.761,h-.232),(-1.656,s*.722,h-.122),(-1.29,s*.769,h-.082),(.161,s*.764,h-.089),(.458,s*.716,h-.116),(.966,s*.821,1.026)],.062,ma,9)
  m.path([(-1.946,s*.831,1.139),(-1.778,s*.828,h-.243),(-1.566,s*.818,h-.142),(-1.276,s*.796,h-.134),(.27,s*.807,h-.12),(.456,s*.774,h-.142),(.917,s*.858,1.064)],.012,'Alloy',6)
  m.path([(-2.127,s*.816,1.068),(-1.812,s*.877,1.136),(-.727,s*.864,1.089),(.931,s*.844,1.061)],.025,'Nickel',7)
  for x,dx in [(-1.461,.116),(-.407,0),(.463,.41)]:
   m.rod((x,s*.79,h-.112),(x+dx,s*.844,1.057),.046 if x<-.5 else .038,ma,9)
   m.rod((x-.035,s*.817,h-.141),(x+dx-.035,s*.861,1.078),.009,'Nickel',6)
  for x in [-1.347,-.406,.723]:
   m.path([(x-.033,s*.861,1.041),(x,s*.923,.936),(x,s*.931,.488),(x+.04,s*.912,.374)],.008,'Black',6)
  for x in [-1.151,-.174]:
   m.ell((x,s*.913,.947),(.117,.024,.042),'Black',8,5)
   m.box((x,s*.949,.949),(.156,.022,.029),'Alloy')
  m.box((-.011,s*.927,.292),(2.019,.119,.113),'Grip' if 'Grip' in mats else 'Blackout')
  m.box((-.011,s*.969,.362),(2.032,.079,.019),'Steel')
  m.path([(.765,s*.737,1.044),(.734,s*.994,1.139)],.031,ma)
  m.ell((.729,s*1.012,1.164),(.083,.123,.071),ma,12,6)
  m.ell((.682,s*1.012,1.17),(.038,.109,.053),'Reflect')
  m.ell((2.201,s*.648,.716),(.106,.149,.139),ma,16,9)
  m.rod((2.22,s*.649,.712),(2.29,s*.649,.712),.121,'Black',20)
  m.hoop((2.291,s*.649,.712),.114,.014,'Nickel',X,22)
  m.ell((2.287,s*.649,.713),(.037,.102,.101),'Frost',16,9)
  m.ell((2.318,s*.649,.713),(.021,.07,.069),'Headlight',12,6)
  m.box((2.253,.647*s,.517),(.086,.154,.059),'Signal')
  for z,mat in [(.918,'Tail light'),(.832,'Signal'),(.743,'Frost'),(.651,'Tail light')]:
   m.ell((-2.223,s*.677,z),(.075,.121,.056),mat,12,5)
  m.path([(.934,.289*s,1.091),(.829,.341*s,1.24),(.733,.618*s,1.369)],.012,'Black',6)
  m.rod((.886,.07*s,1.136),(.763,.682*s,1.344),.009,'Rubber',5)
 body(m,[(-.112,.225,h-.034,h+.043),(-.032,.257,h-.026,h+.151),(.18,.244,h-.026,h+.142),(.242,.217,h-.029,h+.076)],'Blackout',.029)
 m.box((.228,0,h+.071),(.058,.413,.118),'Destination')
 return m


old_saloon=sedan
def sedan(ma,taxi):
 if taxi:return cab(ma,True)
 m=old_saloon(ma,False)
 for y in (-1,1):
  m.path([(-1.775,y*.78,1.024),(-1.028,y*.768,1.403),(.341,y*.762,1.407),(1.312,y*.839,1.044)],.023,'Alloy',7)
  m.box((-.314,y*.932,.914),(2.007,.013,.016),'Alloy')
  m.box((-.24,y*.935,.424),(2.032,.019,.037),ma)
  m.ell((2.193,.624*y,.712),(.065,.168,.065),'Frost',14)
  m.ell((2.24,.579*y,.704),(.049,.119,.047),'Headlight',10)
  m.ell((-2.248,.581*y,.788),(.047,.169,.049),'Tail light',10)
  m.path([(1.335,y*.066,1.079),(1.202,y*.341,1.146),(1.107,y*.564,1.19)],.012,'Black')
 for z in (.556,.604,.652,.703):m.box((2.297,0,z),(.026,.762,.012),'Nickel')
 m.box((2.305,0,.441),(.058,.557,.181),'Blackout')
 m.box((-2.27,0,.434),(.031,.624,.182),'Rubber')
 m.box((-2.288,0,.679),(.021,.954,.029),'Alloy')
 return m
def upper_saloon(m,z):
 # Thin cantilevered seat shells and a curved grab rail, repeated along the aisle.
 for s in [-1,1]:
  for j in range(12):
   x=4.344-j*.765
   if s==1 and (x< -3.1 or z<1 and (x>3.31 or abs(x)<.85)):continue
   if z<1 and x>3.5:continue
   for y in [.555,1.003]:
    m.box((x,s*y,z+.415),(.417,.411,.137),'Wool seat')
    m.beam((x-.189,s*y,z+.438),(x-.294,s*y,z+1.024),.423,.099,'Wool seat')
   m.box((x-.236,s*.779,z+.737),(.078,.025,.506),'Kneeling')
   m.box((x,s*.739,z+.17),(.109,.116,.433),'Inky')
   m.path([(x-.241,s*.391,z+.957),(x-.308,s*.391,z+1.081),(x-.307,s*.581,z+1.083),(x-.239,s*.576,z+.981)],.016,'Yellow poles',5)
   if (j+(3 if s>0 else 1)+(2 if z<1 else 0))%4==1:
    passenger(m,(x,s*(.993 if j%3 else .571),z+.437),1 if j%3 else -1)
  hrail=1.298 if stage>=11 and z>1 else 1.671
  m.box((-.11,.428*s,z+hrail),(9.821,.064,.031),'Pod LED')
  m.rod((-4.95,.327*s,z+hrail-.091),(4.898,.327*s,z+hrail-.091),.026,'Yellow poles')
  for x in [-4.2,-2.,-1.08,1.17,3.48,4.908]:
   m.cyl((x,s*.364,z+hrail*.482),.019,hrail*.963,'Yellow poles',7)
def bus():
 m=Mesh();red='Bus red'
 # 11.23 m crossover body. Cant rail and skirting follow the rounded black corner glass.
 def shell(z0,z1,k,r=.071):
  body(m,[(-5.638,1.036,z0+.065,z1-.07),(-5.521,1.209,z0+.025,z1-.021),(-5.293,1.266,z0,z1),(4.88,1.268,z0,z1),(5.157,1.244,z0+.012,z1-.022),(5.439,1.113,z0+.056,z1-.066),(5.548,.824,z0+.075,z1-.077)],k,r)
 shell(.286,.971,red,.177);shell(2.219,2.934,red,.093);shell(4.106,4.404,red,.121)
 m.box((0,0,.353),(10.653,2.319,.122),'Kneeling')
 m.box((0,0,2.691),(10.616,2.427,.239),'Kneeling')
 m.box((0,0,2.172),(10.639,2.473,.146),'Ivory')
 m.box((0,0,4.36),(9.76,2.106,.137),'Car white')
 m.box((-3.412,0,4.435),(2.761,1.926,.102),'Ivory')
 for x in grid(-4.47,-2.357,15):m.box((x,0,4.492),(.056,1.771,.038),'Chassis')
 upper_saloon(m,2.817);upper_saloon(m,.416)
 # Rounded rear and front stops framing windows (single optical surface).
 for z,h in [(1.596,1.326),(3.513,1.282)]:
  z0=z-h*.5;z1=z+h*.5
  for s in [-1,1]:
   pts=[(-5.636,0),(-5.632,.982),(-5.542,1.171),(-5.293,1.262),(-4.95,1.271),(4.88,1.271),(5.152,1.258),(5.361,1.191),(5.502,.996),(5.542,.766),(5.557,0)]
   for j,((x1,y1),(x2,y2)) in enumerate(zip(pts,pts[1:])):
    ma='Blackout' if j in (1,2,6,7) or z<2 and j==0 else 'Upper deck'
    v=[(x1,y1*s,z0),(x2,y2*s,z0),(x2,y2*s,z1),(x1,y1*s,z1)]
    m.face(v if s<0 else v[::-1],ma)
   for az in [z0,z1]:
    m.path([(x,s*y,az) for x,y in pts],.071,'Blackout',7)
    m.box((-.133,s*1.263,az), (10.377,.045,.118),'Blackout')
   for j in range(9):
    x=(j-4)*1.247
    m.box((x,s*1.257,z),(.104 if j in (0,8) else .081,.078,h),'Blackout')
    m.box((x,s*1.301,z),(.023,.008,h-.036),'Cable')
    if j in (1,3,5,7):
     m.box((x-.618,s*1.302,z+.24),(1.168,.028,.048),'Rubber')
     m.box((x-.611,s*1.303,z+.43),(.039,.033,.345),'Cable')
   for x,y in [(5.513,1.006),(-5.634,.973)]:
    m.box((x,y*s,z),(.067,.089,h),'Blackout')
  m.box((5.557,0,z),(.039,.042,h),'Blackout')
 # Cab, wheel and mirror glass
 m.box((5.165,-.609,1.05),(.647,.973,.29),'Blackout')
 m.rod((5.183,-.539,1.065),(4.972,-.544,1.287),.034,'Rubber')
 m.hoop((4.992,-.544,1.255),.22,.021,'Black',V((.679,0,.788)),24)
 passenger(m,(4.562,-.577,.962));padded(m,4.554,-.578,.963,'Wool seat')
 m.box((-5.278,.011,1.263),(.612,2.259,1.891),'Kneeling')
 for s in [-1,1]:
  m.box((0,s*1.263,.431),(10.241,.078,.126),'Bordeaux')
  m.box((0,s*1.273,2.409),(10.122,.062,.052),'Maroon')
  m.box((-2.217,s*1.286,2.611),(5.293,.059,.431),'Ivory')
  m.box((.053,s*1.293,4.24),(9.994,.038,.041),'Maroon')
  for x in [-3.352,2.666]:
   m.rod((x,s*1.213,.497),(x,s*1.296,.497),.573,'Rubber',28)
   wheelset(m,x,s*1.213,.504,.504,True)
   m.path([(x+.621*cos(a),s*1.324,.476+.619*sin(a)) for a in grid(0,pi,17)],.045,red,8)
   m.box((x-.628,s*1.212,.296),(.059,.312,.339),'Black')
  for x in [-5,-4.218,-2.48,1.9,3.389,5.024]:
   m.box((x,s*1.307,.775),(.113,.041,.042),'Signal')
  for x in [-1.781,1.763]:
   m.hoop((x,s*1.333,.688),.159,.027,'White',Y,24)
   m.box((x,s*1.344,.689),(.483,.042,.073),'Ivory')
  m.path([(5.03,s*1.117,2.25),(5.474,s*1.421,2.338),(5.54,s*1.434,2.103)],.032,'Black',7)
  m.ell((5.552,s*1.443,1.963),(.096,.135,.247),'Blackout',10,8)
  m.ell((5.492,s*1.443,1.965),(.054,.107,.192),'Frost',10,8)
  m.box((5.544,s*.802,.667),(.091,.412,.193),'Blackout')
  for x in [5.596,-5.647]:
   for y in [.715,.902]:
    m.rod((x,s*y,.649),(x+(.041 if x>0 else -.041),s*y,.649),.073,'Headlight' if x>0 else 'Tail light',16)
   m.box((x,s*.982,.819),(.091,.089,.043),'Signal')
  m.rod((5.634,.723*s,.966),(5.634,.287*s,1.487),.018,'Black',6)
  m.rod((5.641,.366*s,1.026),(5.641,.21*s,1.968),.023,'Rubber',6)
 for x in [4.23,.024,-4.549]:
  for dx in [-.293,.293]:
   m.box((x+dx,1.328,.681),(.562,.051,.695),'Blackout')
   m.box((x+dx,1.36,.771),(.479,.021,.41),'Office')
   m.box((x+dx,1.363,1.048),(.478,.035,.061),'Signal')
   for j in [-1,1]:
    m.box((x+dx+j*.257,1.329,1.326),(.055,.048,2.015),'Blackout')
    m.box((x+dx+j*.182,1.259,1.521),(.026,.049,.927),'Yellow poles')
 m.box((5.576,0,2.458),(.072,2.146,.474),'Black')
 m.box((-5.677,0,2.417) if stage>=11 else (-5.631,0,2.311),(.076,1.98,.469),'Black')
 for k in range(14):m.box((-5.621,0,.914+k*.069),(.073,1.49,.032),'Blackout')
 m.box((5.561,0,.526),(.068,.631,.142),'Ivory')
 m.box((-5.662,0,.521),(.038,.638,.142),'Plate')
 m.box((5.542,0,.789),(.014,.702,.027),'Alloy')
 return m
def plate(o,i,j,s):
 number=137+((j+10)*357+abs(i+3)*29+(1 if s<0 else 0)*131)%851
 text='LP '+('2'+str(abs(j)%4))+'  '+''.join('KLVSRPZA'[int(n)%8] for n in str(number))
 for sign,x,z in [(1,5.605 if i==6 else 2.463 if i==0 else 2.364,.526 if i==6 else .36 if i==0 else .462),(-1,-5.692 if i==6 else -2.36 if i==0 else -2.311,.521 if i==6 else .693 if i==0 else .462)]:
  label(text,(x,0,z),.111 if i==6 else .096,'Black',GM,rot=(pi/2,0,sign*pi/2),parent=o)


def district_markings(m,i):
 # Bake vector type into district prototypes so the plate and destination do not
 # disappear when GN duplicates these vehicles. Moving vehicles have per-car text.
 codes=['LM 22 CWY','LF 16 KDP','LP 21 VZR','LY 23 BFT','LT 19 VKP','LW 18 LRB','LX 20 LMK']
 glyph=[]
 for sign,x,z in [(1,5.601 if i==6 else 2.46 if i==0 else 2.357,.526 if i==6 else .36 if i==0 else .462),(-1,-5.686 if i==6 else -2.355 if i==0 else -2.308,.521 if i==6 else .693 if i==0 else .462)]:
  glyph.append((codes[i],(x,0,z),.104 if i==6 else .091,'Black',sign))
  for s in [-1,1]:m.rod((x-.015*sign,s*.24,z),(x+.002*sign,s*.24,z),.007,'Steel',5)
 if i==0:glyph.append(('TAXI',(.26,0,1.869),.094,'Black',1))
 if i==6:glyph.extend([('148       White City',(5.629,0,2.461),.163,'Destination',1),('148',(-5.725,0,2.418),.312,'Destination',-1)])
 for string,pt,h,ma,s in glyph:
  o=label(string,pt,h,ma,'00   VIEWFINDER',rot=(pi/2,0,pi/2*s),depth=0)
  c=o.data;c.resolution_u=2
  e=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
  me=e.to_mesh()
  m.add([e.matrix_world@a.co for a in me.vertices],[tuple(f.vertices) for f in me.polygons],ma)
  e.to_mesh_clear()
  B.objects.remove(o,do_unlink=True)
  if not c.users:B.curves.remove(c)

