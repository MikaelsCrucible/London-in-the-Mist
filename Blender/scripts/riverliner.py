"""Independent twin-hull service and open sightseeing boat. Local +X points to the bow.
Waterbus particulars 35.37 m by 8.3 m, the Wight Shipyard class. Roof and fittings inferred.
Open upper deck riverliner uses the sight-seeing craft photographed from the foreshore as a guide.
"""
material('Deck light','fbe6c4',.321,.114,1.044,'ffe1b5')
material('Keel stripe','942820',.362,.144)
material('Side lights • port','dc241b',.201,.32,2.331,'ff2612')
material('Side lights • starboard','11a875',.201,.32,2.32,'1ae977')
material('River ink','232735',.226,.487)
material('Soft collar','37302a',.771)
material('Hydrofoil','f3f1e7',.27,.307)
material('Navy moquette','273d4c',.582,.057)
material('Red moquette','8b3535',.51,.059)
glass('Pilot screen','172531',.303);glass('Wraparound','354955',.453)
def ferrybottom(m,cat):
 # A smooth transverse section at each station, including the chine, rubbing strip and lower lip.
 stations=([-17.68,-17.53,-16.286,-14.479,-9.324,2.532,8.378,11.71,13.79,15.44,16.619,17.323,17.69] if cat
           else [-14.6,-14.342,-13.81,-10.066,-5.021,1.225,5.011,7.557,9.05,10.689,12.117,13.555,14.6])
 widths=([.862,.893,.985,1,1,1,.969,.861,.738,.565,.375,.213,.035] if cat
         else [.777,.881,.964,1,1,1,.99,.958,.919,.832,.694,.496,.18])
 w=1.231 if cat else 4.159;span=2.874 if cat else 0
 def shape(k,centre):
  factor=widths[k];x=stations[k];z=1.386
  toe=.63-abs((x+1)/18)**2*.111
  if cat:toe=.884
  outline=[(.00,-1.03 if cat else -1.28),(.379,-.996),(.697,-.781),(.879,-.418),(.952,-.148),(.972,.047),(.973,.147),(.977,.26),(.997,.689),(.999,1.021),(1,z)]
  q=[(x+((.664 if x<0 else -.176)*max(0,1.18-h)*abs(x/18)**7),centre+w*(dy if h>.16 else dy*toe/.91)*factor,h+.261*(max(x,0)/18)**4) for dy,h in outline]
  return q+[(x,2*centre-u,v) for x,u,v in q[:0:-1]]
 for dy in ([-span,span] if cat else [0]):
  shapes=[shape(k,dy) for k in range(len(stations))]
  m.face(shapes[0][::-1],'Rail')
  for j in range(len(shapes[-1])//2):
   k=shapes[-1]
   m.face([k[j],k[j+1],k[-j-1],k[-j]] if j else [k[j],k[j+1],k[-1]],'Keel stripe' if j<9 else 'Hydrofoil')
  for k,(r,t) in enumerate(chain(shapes)):
   for j in range(len(r)):
    jj=(j+1)%len(r)
    z=(r[j][2]+r[jj][2])*.5
    colour='Rail' if z<0 else ('Keel stripe' if z<(.131 if cat else .992) else 'Hydrofoil')
    m.add([r[j],r[jj],t[jj],t[j]],[(0,1,2,3)],colour,z<.953)
  for s in [-1,1]:
   if dy*s<0:continue
   for z,rad,ma in ([(.531,.051,'Quay scuff'),(.839,.056,'Inky')] if cat else [(.623,.092,'Rubber'),(1.128,.081,'Black')]):
    m.path([(x,dy+w*s*fac,z+(max(x,0)/18)**4*.306) for x,fac in zip(stations,widths)],rad,ma)
 if cat:
  m.box((-1.279,0,1.091),(30.752,6.111,.466),'Rail')
  m.box((-1.277,0,1.344),(31.785,7.741,.152),'Hydrofoil')
  m.box((-2.111,0,1.422),(29.802,7.673,.034),'Walkway')
  for s in [-1,1]:
   m.beam((-17.227,s*3.78,1.584),(-13.64,s*3.96,1.585),.309,.583,'Hydrofoil')
   m.box((-2.515,s*3.998,1.594),(23.06,.228,.552),'Hydrofoil')
   m.box((-.359,s*3.991,1.966),(19.485,.218,.374),'Hydrofoil')
   m.box((-10.424,s*4.107,.979),(7.669,.04,.158),'Rubber')
   # Forward cut-outs for the public landing.
   m.beam((9.418,s*4.025,1.8),(13.741,s*3.732,1.795),.149,.793,'River ink')
   m.beam((13.741,s*3.732,1.795),(17.662,s*2.904,1.932),.148,.516,'Hydrofoil')
   m.face([(13.75,s*3.74,1.511),(17.679,s*2.956,1.599),(17.638,s*2.763,1.591),(13.529,s*2.12,1.437)],'Walkway')
   m.rod((17.66,s*2.76,1.632),(17.66,s*2.964,1.632),.147,'Quay cover',9)
   m.rod((17.221,s*2.943,1.743),(17.248,s*2.953,2.46),.036,'Nickel')
   m.rod((13.307,s*3.71,2.136),(17.596,s*2.963,2.088),.028,'Nickel')
   m.beam((12.684,s*3.082,1.366),(15.61,s*1.452,1.448),.774,.135,'Ivory')
  m.box((15.425,0,1.225),(1.602,5.913,.327),'Ivory')
  m.box((15.429,0,1.429),(1.662,5.91,.101),'Walkway')
  pierbar(m,(16.2,-2.712,1.452),(16.2,2.713,1.451),.931,'Steel',False)
  m.box((-17.005,0,1.136),(.591,6.972,.433),'Hydrofoil')
 else:
  m.box((-3.266,0,1.385),(21.49,8.184,.126),'Chassis')
  for s in [-1,1]:
   m.box((-3.219,s*4.085,1.613),(21.715,.142,.693),'Hydrofoil')
   m.beam((7.568,s*4.061,1.641),(11.113,s*3.386,1.696),.129,.503,'Hydrofoil')
   m.beam((11.113,s*3.386,1.696),(14.59,s*.738,1.714),.129,.459,'Hydrofoil')
def shipchair(m,x,y,z,ma='Navy moquette',stool=False):
 m.box((x-.013,y,z+.238),(.164,.138,.451),'Steel')
 m.box((x,y,z+.471),(.516,.483,.119),ma)
 m.beam((x-.191,y,z+.488),(x-.307,y,z+(.862 if stool else 1.078)),.469,.117,ma)
 m.rod((x-.291,y-.234,z+.773),(x-.291,y+.234,z+.773),.028,'Steel',6)
def voyager(m,x,y,z,rd):
 # Seated silhouettes with bent legs, collar and hair. Kept inside or on the upper deck.
 ma=rd.choice(['Marine','Navy moquette','Wool seat','Bordeaux','Old oak','Ferry blue','Mullion','Marl'])
 skin=rd.choice(['Occupant','Walnut','Bascule','Teak']);a=rd.uniform(-.066,.094)
 for s in (-.119,.119):
  m.rod((x,y+s,z+.618),(x+.344,y+s,z+.593),.079,'Inky',6)
  m.rod((x+.344,y+s,z+.593),(x+.378,y+s,z+.152),.071,'Inky',6,.046)
  m.ell((x+.426,y+s,z+.107),(.134,.081,.062),'Rubber',7,4)
  m.rod((x-.073,y+1.423*s,z+.927),(x+.216,y+1.427*s,z+.672),.07,ma,7,.061)
  m.rod((x+.216,y+1.434*s,z+.672),(x+.339,y+s,z+.728),.061,ma,7,.049)
 m.ell((x-.036,y,z+.826),(.179,.209,.342),ma,8,5)
 m.ell((x-.031+a*.318,y+a,z+1.089),(.088,.084,.129),skin,8,4)
 m.ell((x+.011,y+a,z+1.222),(.089,.099,.128),skin,9,6)
 m.ell((x-.019,y+a,z+1.277),(.097,.108,.11),rd.choice(['Blackout','Old oak','Soft collar','Reveals']),9,5)
def deckshop(m,cat,rd):
 p0,p1=(-10.362,10.678) if cat else (-8.83,7.446)
 z0,z1=(2.167,3.697) if cat else (1.896,3.951)
 w,b=(4.073,3.764) if cat else (4.124,3.963)
 for s in [-1,1]:
  # The glazing leans in towards the canopy, mullions follow the rake.
  n=14 if cat else 11
  def corner(xi,h):return (xi,s*lerp(w,b,(h-z0)/(z1-z0)),h)
  for j,(x,y) in enumerate(chain(grid(p0,p1,n))):
   q=[corner(x,z0),corner(y,z0),corner(y,z1),corner(x,z1)]
   m.face(q[::-1] if s>0 else q,'Wraparound')
   m.beam(corner(x,z0),corner(x,z1),.074,.082,'River ink')
   m.beam(corner(x+.063,z0),corner(x+.063,z1),.018,.037,'Rubber')
   m.beam(corner(x,z1),corner(y,z1),.097,.142,'River ink')
   m.beam(corner(x,z0),corner(y,z0),.099,.124,'River ink')
   if not cat:m.beam(corner(x,z0+.682),corner(y,z0+.682),.083,.054,'Steel')
  m.beam(corner(p1,z0),corner(p1,z1),.139,.119,'River ink')
  m.box(((p0+p1)*.5,s*3.286,z1-.095),(p1-p0,.121,.082),'Deck light')
  m.box(((p0+p1)*.5,s*3.241,z1-.028),(p1-p0,.211,.072),'Inky')
  for x in grid(p0+.093,p1-.079,5):m.cyl((x,s*2.041,2.626),.041,2.418,'Nickel')
  if cat:
   m.face([(-16.784,s*3.976,1.78),(-15.895,s*4.077,2.582),(-10.391,s*3.746,3.806),(-10.391,s*4.081,2.166),(-11.535,s*4.068,1.727)],'River ink')
   m.path([(-16.784,s*3.972,1.784),(-15.881,s*4.071,2.582),(-10.368,s*3.751,3.829)],.036,'Nickel',6)
   m.box((-10.899,s*3.963,1.977),(1.116,.261,.314),'Chassis')
   m.box((-11.727,s*3.972,2.18),(.276,.241,1.128),'Hydrofoil')
   m.beam((10.619,s*3.782,z1),(13.232,s*3.611,2.06),.154,.326,'Hydrofoil')
   m.face([(10.42,s*4.059,2),(10.63,s*3.755,z1),(13.232,s*3.611,2.06)],'Wraparound')
  else:
   m.box((-11.626,s*4.075,2.809),(5.016,.133,2.593),'Hydrofoil')
   m.box((-11.517,s*4.154,2.386),(4.193,.042,.638),'Tangerine')
   m.box((-11.618,s*4.111,4.481),(5.042,.144,1.381),'Hydrofoil')
   m.box((-8.552,s*4.057,2.864),(.619,.21,2.609),'Hydrofoil')
   m.face([(-8.926,s*4.145,1.511),(-6.801,s*4.139,3.891),(-8.926,s*4.118,3.882)],'Hydrofoil')
   m.box((7.146,s*4.043,2.484),(.553,.171,2.171),'Hydrofoil')
   m.beam((7.188,s*4.106,3.961),(11.21,s*3.295,1.699),.169,.297,'Hydrofoil')
   m.face([(7.19,s*4.047,1.828),(7.234,s*4.064,3.906),(11.197,s*3.292,1.816)],'Wraparound')
 m.box(((p0+p1)*.5,0,z1+.072),(p1-p0+.386,b*2+.402,.174),'Hydrofoil')
 for x in [p0,p1]:
  end=x==p1
  lo=13.178 if end and cat else 11.193 if end else x
  w0=3.611 if cat else 3.262
  if not end:w0=b
  m.box((lo,0,1.794 if cat else 1.684),(.132,w0*2,.762 if cat else .573),'River ink' if cat else 'Hydrofoil')
  for v,u in chain(grid(-1,1,7)):
   m.face([(lo,v*w0,z0),(lo,u*w0,z0),(x,u*b,z1),(x,v*b,z1)],'Pilot screen')
   m.beam((lo,v*w0,z0),(x,v*b,z1),.091,.079,'Nickel')
  m.beam((lo,w0,z0),(x,b,z1),.089,.104,'River ink')
  m.box((x,0,z1),(.197,b*2,.243),'River ink')
 z=1.447
 for s in [-1,1]:
  for i,x in enumerate(grid(p0+.641,p1-.891,18 if cat else 14)):
   for j,y in enumerate([.793,1.337,2.417,2.936,3.445]):
    if not cat and j==4:continue
    if i%3==1 and not cat:continue
    shipchair(m,x,s*y,z,'Navy moquette' if cat else 'Bordeaux')
    if (j<2 or j>=3) and rd.random()<(.259 if cat else .21):voyager(m,x,s*y,z,rd)
  for x in grid(p0+.323,p1-.368,7):m.rod((x,s*1.831,z1-.103),(x+.968,s*1.831,z1-.104),.041,'Deck light',6)

def pilothouse(m,cat):
 cx,cz,w,L=(4.744,3.862,2.056,4.133) if cat else (5.631,4.132,2.334,3.359)
 m.reset((cx,0,cz))
 h=1.341 if cat else 1.721
 m.box((0,0,.239),(L,2*w,.604),'Hydrofoil')
 m.box((-.069,0,.447),(L+.094,2*w+.029,.118),'River ink')
 m.box((.07,0,h+.044),(L+.636,2*w+.409,.135),'Cill white')
 m.box((0,0,h-.029),(L+.431,2*w+.369,.085),'River ink')
 m.box((.496,0,h-.114),(L*.622,.184,.059),'Deck light')
 for s in [-1,1]:
  x=L*.5*s
  m.face([(-L/2,w*s,.441),(L/2,w*s,.441),(L/2+.241,(w+.081)*s,h),(-L/2-.119,(w+.081)*s,h)],'Pilot screen')
  for f in [.061,.412,.828]:m.beam(((f-.5)*L,s*w,.441),((f-.5)*L+.084,s*(w+.081),h),.081,.083,'River ink')
  for u,v in chain(grid(-w,w,6)):
   m.face([(x,u,.47),(x,v,.47),(x+s*.24,v*1.041,h),(x+s*.24,u*1.041,h)],'Pilot screen')
   m.beam((x,u,.438),(x+s*.24,u*1.041,h),.081,.087,'Ivory')
   if s==1:
    m.rod((x+.071,v-.22,.49),(x+.247,v-.072,h-.127),.013,'Rubber',5)
    m.rod((x+.147,v-.286,.478),(x+.074,v-.224,.672),.017,'Rubber',5)
  m.beam((x,w,.431),(x+s*.24,w*1.041,h),.113,.121,'River ink')
  m.cyl((-.111,s*(w+.126),h+.163),.092,.217,'Side lights • port' if s==1 else 'Side lights • starboard',9)
  m.cyl((-1.263,s*(w-.343),h+.188),.197,.266,'Ivory',11)
  m.ell((-1.263,s*(w-.343),h+.303),(.201,.201,.169),'Ivory',10,5)
  m.rod((-1.391,s*1.136,h+.071),(-1.464,s*1.136,h+.904),.019,'Black',6,.013)
  m.box((L*.5-.362,s*.644,.572),(.433,1.146,.286),'Inky')
 passenger(m,(.182,-.217,h-.945))
 m.cyl((-1.126,0,h+.753),.056,1.489,'Steel',8,.041)
 m.box((-1.126,0,h+.875),(.136,1.184,.067),'Ivory')
 m.cyl((-1.127,0,h+1.471),.079,.158,'Streetlamp',8)
 m.box((-1.121,0,h+.323),(.247,2.447,.172),'Ivory')
 m.reset()
def upperdeck(m,cat,rd):
 if cat:
  for s in (-1,1):
   # Accessible standing area above the twin waterjets, sweep along the roofline and lockers.
   m.box((-11.524,s*2.818,3.831),(2.652,1.581,.121),'Hydrofoil')
   m.box((-4.468,s*2.758,3.832),(13.741,1.791,.152),'Cill white')
   for j in range(5):
    x=-9.77+1.784*j
    m.box((x,s*2.721,3.962),(1.479,1.202,.117),'Quay scuff')
    for k in range(6):m.box((x-.511+k*.196,s*2.729,4.028),(.056,1.069,.062),'Frost')
   m.beam((-14.728,s*3.526,2.431),(-11.984,s*3.326,3.783),.118,.123,'Cill white')
   m.cyl((-11.642,s*2.573,2.611),.044,2.327,'Steel')
   m.box((8.214,s*2.258,3.906),(4.419,1.141,.203),'Ferry blue')
   for j in range(3):
    m.cyl((8.866-j*2.52,s*3.242,4.156),.198,.439,'Ivory',10,.179)
   m.box((-14.289,s*3.361,1.817),(3.243,.42,.613),'Cill white')
   for j in range(4):
    m.rod((-15.712+.73*j,s*3.289,2.201),(-15.062+.73*j,s*3.289,2.201),.179,'Ivory',9)
   orange_ring(m,(-12.883,s*3.049,2.257))
   # Well around the bow
   m.rod((13.227,s*3.629,2.408),(17.473,s*2.934,2.421),.043,'Steel',7)
   m.rod((17.436,s*2.94,1.678),(17.473,s*2.934,2.44),.036,'Steel')
   for x in [-14.289,14.032]:cleat(m,(x,s*2.321,1.47))
  pierbar(m,(-16.824,-3.588,1.392),(-16.824,3.588,1.392),.938,'Ivory',False)
  m.box((-13.781,0,1.693),(1.617,2.053,.446),'Cill white')
  for u in grid(-3.206,3.201,4):m.box((-.043,u,3.88),(17.621,.206,.126),'Steel tubes')
 else:
  m.box((-3.404,0,4.091),(20.871,8.212,.221),'Walkway')
  m.box((-13.819,0,2.802),(.161,8.107,2.731),'Hydrofoil')
  m.box((-13.919,0,4.761),(.222,8.201,1.178),'Hydrofoil')
  # Aft glazing, exhaust grilles, navigation fittings and a rubber-faced boarding edge.
  m.reset((-14.062,0,0),-pi/2)
  m.box((0,.09,2.838),(8.148,.136,2.993),'Cill white')
  m.box((0,-.111,1.396),(8.27,.465,.417),'Quay cover')
  m.box((0,-.328,1.213),(8.339,.261,.149),'Rubber')
  m.box((0,-.093,4.261),(8.228,.494,.216),'Inky')
  m.box((0,-.166,2.873),(1.329,.139,2.319),'Hydrofoil')
  m.box((0,-.251,3.093),(1.169,.054,1.441),'Pilot screen')
  m.cyl((-.488,-.362,2.66),.029,1.114,'Nickel',7)
  for s in [-1,1]:
   m.box((s*1.766,-.052,3.182),(1.875,.076,1.532),'Wraparound')
   m.box((s*1.766,-.011,3.182),(1.817,.027,1.487),'Inky')
   m.box((s*1.796,-.069,3.117),(.072,.098,1.523),'Frost')
   m.box((s*3.208,-.054,2.526),(1.253,.123,.967),'Quay cover')
   for k in range(7):m.box((s*3.213,-.157,2.147+.12*k),(1.202,.127,.062),'Steel')
   m.cyl((s*3.566,-.218,3.703),.073,1.151,'Steel')
   m.box((s*3.57,-.247,3.631),(.306,.138,.207),'Tail light')
   m.box((s*3.577,-.239,3.899),(.275,.152,.188),'Deck light')
   orange_ring(m,(s*1.849,-.208,2.723))
   m.box((s*.812,-.163,2.89),(.119,.319,2.818),'Hydrofoil')
   m.path([(s*3.872,-.241,1.401),(s*3.711,-.419,2.061),(s*3.45,-.413,2.227),(s*3.178,-.298,1.403)],.059,'Mooring line')
   m.ell((s*2.431,-.286,1.425),(.216,.172,.451),'Rubber',8,5)
  for x in grid(-3.932,3.912,4):
   m.box((x,-.076,4.751),(.062,.201,1.132),'Cill white')
  m.box((0,-.099,5.334),(8.161,.227,.131),'Nickel')
  m.reset()
  for sy in [-1,1]:
   m.box((-1.311,sy*4.039,4.661),(14.964,.14,1.148),'Hydrofoil')
   m.box((-1.264,sy*4.042,5.261),(15.124,.157,.075),'Nickel')
   m.box((-1.311,sy*4.116,4.092),(15.117,.109,.166),'River ink')
   for j in [0,1,2]:
    x=-8.891+.274*j
    for k in range(8):m.box((x,sy*4.189,2.566+.083*k),(.277,.114,.059),'Frost')
   for x in grid(-12.144,6.306,6):
    m.hoop((x,sy*4.207,1.619),.187,.043,'Mooring line',Y,11,5)
    m.rod((x+.213,sy*4.203,1.291),(x,sy*4.182,1.887),.027,'Mooring line')
   for x in (-6.148,6.491):orange_ring(m,(x,sy*4.252,4.647))
   for k in range(2):
    x=-9.444-k*1.717
    m.rod((x+.801,sy*3.242,5.229),(x-.819,sy*3.242,5.229),.344,'Cill white',12)
    for dx in [-.53,.53]:m.rod((x+dx-.054,sy*3.242,5.229),(x+dx+.058,sy*3.242,5.229),.351,'Nickel',10)
   # The ladder and floor opening sit to port.
   for k in range(16):
    x=-10.794+.926*k
    for y in [.842,1.356,1.867,2.379,2.89,3.402]:
     if k<4 and y>1.609 or k>13 and y<2.525:continue
     if sy==1 and 4<=k<=8 and y>2.291:continue
     shipchair(m,x,y*sy,4.198,'Red moquette' if k%4==0 else 'Navy moquette',True)
     if rd.random()<.187:voyager(m,x,y*sy,4.198,rd)
  for yy in [2.186,3.527]:
   pierbar(m,(-7.912,yy,4.166),(-3.221,yy,4.166),.997,'Steel',False)
  # Access head, vent louvers, front visitor rail and coaming.
  m.box((-5.601,2.859,4.298),(4.567,1.297,.174),'Quay cover')
  for dx in grid(-7.632,-3.65,8):m.box((dx,2.863,4.391),(.094,1.164,.055),'Frost')
  pierbar(m,(6.807,-4.051,4.143),(6.807,4.051,4.143),1.044,'Steel',False)
  for sx in [-1,1]:
   m.rod((11.052,sx*3.231,1.633),(11.148,sx*3.262,2.492),.039,'Steel')
   m.rod((11.148,sx*3.262,2.492),(14.599,sx*.744,2.443),.048,'Nickel')
   cleat(m,(12.193,sx*1.476,1.543))
  m.rod((14.593,-.781,1.838),(14.589,.781,1.839),.123,'Rubber')
 pilothouse(m,cat)

def foamtrain(ship,cat,seed,speed):
 # Kelvin branches / diverging crests. Train attached to translation, cellular foam in world space.
 rd=Random(seed*1913);m=Mesh();length=17.524 if cat else 14.281
 for s in [-1,1]:
  # Crescents along the flanks, then narrow turbulent streams from the stern.
  for k in range(5):
   start=length-(1.117+k*6.961);reach=speed*(10.573+rd.random()*6.03)
   starting=3.478 if not k else 4.077
   def crest(t,dy):
    u=t*reach;d=(.199+.061*k)*u
    h=(.103+.029*cos(t*38+k))*(1.-t**1.54)-.286*(abs(dy)/.963)**1.834
    return (start-u,s*(starting+d+dy+.221*sin(t*29+1.527*k)),h)
   points=[crest(t,dx) for t in grid(0,1,91) for dx in grid(-.963,.963,8)]
   edges=[(i,i+1,i+10,i+9) for j in range(91) for i in range(j*9,j*9+8)]
   m.add(points,edges if s>0 else [q[::-1] for q in edges],'Water',True)
   for t,u in chain(grid(.001,1,54)):
    if rd.random()<.7:
     for r in range(1 if k else 2):
      pos=V(crest(rd.uniform(t,u),rd.uniform(-.325,.257)))+Z*rd.uniform(.01,.038)
      m.ell(pos,(rd.uniform(.191,.648),rd.uniform(.071,.309),rd.uniform(.023,.074)),'Foam' if k in (0,4) else 'Wake',5,3)
  for i in range(223):
   t=rd.random()**1.645
   d=t*speed*14.881
   off=(2.843 if cat else 1.724)+rd.uniform(-1,1)*(.743+3.37*t)+.32*sin(t*46)
   loc=(-length-d+rd.uniform(-.546,.465),s*off,rd.uniform(.01,.124)*(1-t)-.052*t)
   m.ell(loc,(rd.uniform(.216,.812)+t*.517,rd.uniform(.102,.321)+t*.182,rd.uniform(.047,.196)*(1-t*.717)),'Foam' if rd.random()>.34*t else 'Wake',6,3)
  for j in range(110):
   x=rd.uniform(-length*.904,length*.959)
   edge=(4.07-.811*(x/length)**4) if cat else (4.183-2.147*max(0,x/length)**3)
   for k in range(2):
    m.ell((x,s*(edge+rd.uniform(-.241,.572)),rd.uniform(.016,.128)),(rd.uniform(.152,.836),rd.uniform(.056,.237),rd.uniform(.021,.081)),'Foam' if k else 'Wake',5,3)
  for j in range(66):
   d=rd.uniform(1.781,5.242);h=rd.uniform(.059,.323)
   m.ell((length-d,s*(3.303+.31*d+rd.uniform(-.305,.304) if cat else 1.441+.467*d+rd.uniform(-.092,.455)),h),(.038+rd.random()*.173,.042+rd.random()*.049,.057+rd.random()*.081),'Foam',5,3)
 foam=m.finish('Kelvin train • splayed wash and eddies',GBO,parent=ship)
 foam.driver_add('location',2).driver.expression=f'.022*cos(frame*.077+{seed})'
 # A small quadrature pulse along the foam surface to break uniform translation.
 keys=foam.shape_key_add(name='Ebb');n=len(keys.data)
 base=np.empty(n*3,'f');keys.data.foreach_get('co',base);base=base.reshape(-1,3)
 for j in range(2):
  key=foam.shape_key_add(name='Stir / '+str(j))
  key.slider_min=-1.
  pts=base.copy();theta=pts[:,0]*1.274+pts[:,1]*.99+j*pi*.5
  pts[:,2]+=.046*np.sin(theta);pts[:,1]+=.102*np.cos(theta)
  key.data.foreach_set('co',pts.ravel())
  key.driver_add('value').driver.expression=f'cos(frame*.168+{j*pi*.5+seed})'
def mooring(m,cat,root,pos,angle0,side):
 # Freeboard to landing. Wires flex a few centimetres with the hull while the apron stays fixed.
 start=pos.copy();start.z=TIDE;m.reset(start,angle0)
 w=4.136;d=5.979
 # Port (positive Y) points west. A short step goes out at the cabin entrance.
 q=8.599 if not cat else -10.944
 m.beam((q,side*3.668,1.475),(q,side*d,1.526),1.425,.126,'Walkway')
 for x in [q-.66,q+.66]:
  m.beam((x,side*3.673,1.545),(x,side*d,1.609),.097,.018,'Signal')
  m.rod((x,side*3.801,1.492),(x,side*3.801,2.561),.034,'Steel')
  m.rod((x,side*d,1.58),(x,side*d,2.629),.036,'Steel')
  m.rod((x,side*3.801,2.561),(x,side*d,2.629),.036,'Steel')
 for s in [-1,1]:
  x=13.148*s if cat else 11.446*s
  y=(3.194 if s==1 else 3.771)*side
  u=V((x,y,1.863));v=V((x+s*5.052,side*5.786,1.599))
  cleat(m,(u.x,u.y,1.547));cleat(m,(v.x,v.y,1.453))
  for d0 in [-.084,.084]:
   m.path([u.lerp(v,t)+V((d0,0,-.201*sin(t*pi))) for t in seq(13)],.023,'Mooring line',6)
def fleet():
 vessels={};m0=Mesh()
 p=de(-9.589,-11.66);q=dw(9.893,-34.323)
 for j,(x,y,a,scale,rate,cat,name) in enumerate([(-17,36,-1.628,1,4.175,True,'River service • south'),(-79,-213,1.503,1,3.78,False,'Excursion • north'),(p.x,p.y,DA+pi/2,1,0,False,'Waterloo • alongside'),(q.x,q.y,DB+pi/2,1,0,True,'Westminster • alongside'),(-3.421,-524,1.548,.953,3.634,False,'Lambeth run')]):
  root=ob(name,None,GBO,(x,y,TIDE),a);root.scale=(scale,)*3
  root['Service metres per second']=rate
  if rate:
   tween(root,'location',[(1,root.location.copy()),(1584,root.location+unit(a)*(rate*1583/24))])
   foamtrain(root,cat,j+1,rate)
  else:mooring(m0,cat,root,root.location.copy(),a,-1 if j==2 else 1)
  if cat not in vessels:
   m=Mesh();rd=Random(33365+j);ferrybottom(m,cat);deckshop(m,cat,rd);upperdeck(m,cat,rd)
   ship=vessels[cat]=m.finish(name+' • hull',GBO,parent=root)
   ship.asset_mark()
  else:ship=clone(vessels[cat],GBO,(0,0,0),parent=root)
  ship.driver_add('rotation_euler',0).driver.expression=f'{.012 if rate else .006}*sin(frame*.039+{j})'
  ship.driver_add('location',2).driver.expression=f'{.054 if rate else .032}*cos(frame*.076+{j})'
  for s in [-1,1]:
   r=(pi/2,0,pi if s==1 else 0)
   if cat:
    label('River Bus',(-.166,s*4.139,1.558),1.287,'River ink',GBO,rot=r,parent=ship)
    label('THAMES',(-13.935,s*4.114,2.134),.308,'White',GBO,rot=r,parent=ship)
    label('London',(-3.707,s*4.146,.41),.193,'Ferry blue',GBO,rot=r,parent=ship)
   else:
    label('River Cruises',(-.311,s*4.143,4.646),.881,'Bordeaux',GBO,rot=r,parent=ship)
    label('CITY    •    LONDON',(-11.577,s*4.17,3.173),.398,'Quayside blue',GBO,rot=r,parent=ship)
    label('LONDON',(-11.723,s*4.161,1.636),.183,'River ink',GBO,rot=r,parent=ship)
  if not cat:
   label('River Cruises',(-14.219,0,4.784),.744,'Bordeaux',GBO,rot=(pi/2,0,-pi/2),depth=.016,parent=ship)
   label('LONDON',(-14.381,0,1.944),.239,'River ink',GBO,rot=(pi/2,0,-pi/2),depth=.009,parent=ship)
  for x0 in [-4.962,4.17]:
   li=shield(light('Cabin • downlights','AREA',(x0,0,3.471),79,'ffe3ba',GBO))
   li.data.shape='RECTANGLE';li.data.size=6.829;li.data.size_y=3.816;li.data['watts']=141;li.parent=ship
 m0.finish('Lines, cleats and boarding plates',GBO)
 for x,y in [(-64,115),(-95,-87),(-119,-127),(18,-211),(12,135),(24,-399)]:
  m=Mesh()
  for z,r,h,b,ma in [(.037,.581,.697,.339,'Signal'),(.442,.297,.292,.177,'Signal'),(.637,.148,.077,.144,'Black'),(.987,.048,.751,.051,'Bronze')]:
   m.cyl((0,0,z),r,h,ma,14,b)
  m.ell((0,0,1.391),(.074,.071,.111),'Streetlamp')
  m.hoop((0,0,.781),.176,.029,'Bronze',Z,12)
  t=m.finish('Fairway • buoy',GBO,(x,y,TIDE))
  t.driver_add('rotation_euler',1).driver.expression=f'.069*cos(.07161*frame+{y})'
  t.driver_add('location',2).driver.expression=f'{TIDE}+.037*cos(frame*.05172+{x})'
 log('Riverliner • two linked masters, five vessels')
fleet()

