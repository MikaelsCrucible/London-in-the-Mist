# National Historic Ships UK no. 72. Fixed restaurant at the two mapped gangways.
# OSM 31200563, 221294689, 221294690. The long axis points to the bow, starboard faces the shore.
TC=V((-101.29,65.77,1.22));TAT_ANGLE=-1.7102;TCDECK=3.613
def paddle(x,y,h=0):return local(TC,TAT_ANGLE,x,y,TCDECK+h)
def floating_pub():
 G='10   RIVER /10d   Tattershall Castle';m=Mesh();rd=Random(347955)
 skin='Hull • Grimsby';white='Cill white';dark='River ink';deck='Deck • teak'
 material(skin,'536274',.366,.321)
 material(deck,'755039',.429,.072)
 material('Boot line','9e4137',.359,.247)
 material('Gangway awning','456f5f',.621)
 weathered(skin,.318,.278,.529)
 weathered(deck,.468,.081,.468)
 weathered('Boot line',.429,.287,.52)
 root=ob('PS TATTERSHALL CASTLE • 1934',None,G,TC,TAT_ANGLE)
 root['length_oa_m']=63.92;root['beam_m']=17.37
 root['source']='https://www.nationalhistoricships.org.uk/register/72/tattershall-castle'
 d=TCDECK
 # Hull sections in the ship frame. Sheer rises at the bow and stern.
 stations=[(-31.96,.081),(-31.61,1.437),(-30.7,2.634),(-28.7,3.783),(-24,4.502),(-19,4.891),(-13,5.217),(-3,5.24),(8,5.342),(15,5.066),(20,4.534),(24.7,3.617),(28.3,2.514),(30.63,1.18),(31.96,.014)]
 for (x,w),(xx,ww) in chain(stations):
  for (h0,r0,ma),(h1,r1,_) in chain([(-1.447,.65,'Chassis'),(-.25,.832,'Boot line'),(.425,.886,skin),(2.343,.983,skin),(d-.095,1.,'Chassis'),(d,1.,skin)]):
   m.add([(x0,y*w0*r,h) for h,r in [(h0,r0),(h1,r1)] for x0,y,w0 in [(x,-1,w),(xx,-1,ww),(xx,1,ww),(x,1,w)]],cube,ma)
 wing=[(-31.96,.041),(-31.661,1.383),(-30.618,2.639),(-28.747,3.797),(-24.,4.469),(-19,4.871),(-16,6.186),(-13.412,8.208),(-9.222,8.682),(5.331,8.68),(10.424,7.962),(12.769,6.943),(14.49,5.134),(19.981,4.595),(24.676,3.671),(28.238,2.535),(30.542,1.218),(31.96,.037)]
 plan=Polygon(wing+[(x,-y) for x,y in wing[::-1]])
 m.prism(plan,d-.369,d,skin,deck)
 for s in [-1,1]:
  m.box((-.427,5.992*s,1.854),(20.045,4.072,2.972),skin)
  m.box((-.415,8.029*s,1.153),(20.058,.213,.219),'Chassis')
  m.box((-.464,8.021*s,.361),(19.962,.113,.152),'Boot line')
  for x in grid(-9.621,8.891,15):
   m.box((x,8.136*s,2.376),(.993,.213,1.276),'Frost')
   m.box((x,8.197*s,2.387),(.86,.158,1.131),'Office')
   m.box((x,8.284*s,2.376),(.042,.038,1.176),white)
  # Paddle box, radiating panels and windows
  m.box((-2.663,7.612*s,d+.989),(6.666,1.984,2.871),dark)
  m.box((-2.663,8.622*s,d+1.223),(5.982,.066,1.497),white)
  m.box((-2.663,8.659*s,d+1.223),(5.699,.022,1.291),'Quayside blue')
  label('TATTERSHALL',(-2.664,8.685*s,d+1.443),.553,white,G,rot=(pi/2,0,pi if s>0 else 0),parent=root)
  label('C A S T L E',(-2.664,8.685*s,d+.949),.434,white,G,rot=(pi/2,0,pi if s>0 else 0),parent=root)
  for x in (-21.1,-18.714,16.233,18.108,20.042,21.906,23.869,25.522):
   w0=float(np.interp(x,[u for u,w in stations],[w for u,w in stations]))
   for radius,offset,ma in [(.301,.052,'Nickel'),(.238,.079,'Pilot screen')]:
    m.rod((x,(w0*.995-.175)*s,2.331),(x,(w0*.995+offset)*s,2.331),radius,ma,12)
  for (x,w),(xx,ww) in chain(wing):
   p=V((x,w*s,d));q=V((xx,ww*s,d))
   m.beam(p-Z*.151,q-Z*.151,.136,.363,skin)
   m.rod(p-Z*.412,q-Z*.412,.094,'Soft collar')
   m.rod(p+Z*.038,q+Z*.038,.056,'Nickel')
   # Gangway slots and paddle casings interrupt the deck rail.
   skip=[(-13.753,-10.813),(5.955,9.108)] if s<0 else []
   intervals=[(x,xx)]
   for low,high in skip+[(-6.03,.679)]:
    intervals=[(r1,r2) for a0,b0 in intervals for r1,r2 in [(a0,min(low,b0)),(max(high,a0),b0)] if r2-r1>.035]
   for a0,b0 in intervals:
    u=p.lerp(q,(a0-x)/(xx-x));v=p.lerp(q,(b0-x)/(xx-x))
    pierbar(m,u,v,1.06,white,False)
    m.rod(u+Z*.58,v+Z*.58,.022,white,6)
   for t in seq(max(1,round((p-q).length/2.16))):
    loc=p.lerp(q,t)
    if loc.y<-7.36 and (abs(loc.x-7.461)<1.618 or abs(loc.x+12.365)<1.579):continue
    m.cyl(loc+Z*.252,.024,.492,white,6)
  for x in [-18.832,-10.28,3.72,14.836]:
   w0=float(np.interp(x,[u for u,w in wing],[w for u,w in wing]))
   m.cyl((x,(w0-.216)*s,d+1.329),.043,2.74,white,8)
   m.ell((x,(w0-.216)*s,d+2.774),(.088,.088,.114),'Deck light',8,5)
 # Narrow deck seams terminate at the gunwale.
 for k in range(-42,43):
  yy=k*.1994
  for line in lines(plan.buffer(-.116).intersection(LineString([(-32,yy),(32,yy)]))):
   if line.length>.025:m.beam((line.bounds[0],yy,d+.001),(line.bounds[2],yy,d+.001),.006,.003,'Roast')
 # Main deck saloon, bar and the blue bridge. Keep a walkway along the west side.
 # Counter, stepped backbar and depth behind the service hatches.
 m.box((-.966,0,d+.371),(16.234,5.186,.744),dark)
 m.box((-.966,0,d+2.229),(16.234,5.186,.193),dark)
 m.box((-.966,0,d+1.36),(16.164,.156,1.889),'Varnish')
 for xx in [-8.992,7.079]:m.box((xx,0,d+1.159),(.156,5.221,2.31),skin)
 for s in (-1,1):
  for z in (.894,1.281,1.686):
   m.box((-.951,s*.351,d+z),(16.104,.467,.056),'Old oak')
   m.box((-.951,s*.559,d+z-.011),(16.179,.037,.054),'Tarnished copper')
   for k in range(71):
    x=-8.688+k*.218
    if rd.random()<.218:continue
    scale=rd.uniform(.78,1.157)
    scatter(rd.choice(bottles.styles),paddle(x,s*rd.uniform(.34,.488),z+.031),TAT_ANGLE+rd.uniform(-.69,.69)+(pi if s>0 else 0),scale,G)
  for x in [-7.366,-4.243,-1.211,1.875,4.993]:
   m.box((x,s*.819,d+2.257),(2.87,.133,.102),'Deck light')
   practical('Steamer • hatches',paddle(x,1.561*s,2.169),paddle(x,.221*s,1.453),2.217,.236,191)
   m.box((x,s*2.141,d+1.122),(.181,.223,.673),'Bronze')
   m.rod((x,s*2.141,d+1.379),(x,s*2.141,d+1.597),.037,'Old oak')
   m.ell((x,s*2.141,d+1.459),(.127,.095,.102),'Vellum',9,5)
  for x in grid(-8.201,6.374,19):
   if rd.random()>.325:stemware(m,x,s*2.711,d+.859,1)
   m.box((x,s*2.729,d+.378),(.758,.047,.647),'By the glass')
  m.rod((-8.924,2.777*s,d+.192),(7.107,2.777*s,d+.192),.031,'Tarnished copper')
  for xx in [-6.071,.697]:
   m.box((xx,7.488*s,d+1.076),(.249,1.922,2.076),skin)
   m.box((xx,7.488*s,d+1.289),(.257,1.404,1.642),white)
   m.box((xx,7.488*s,d+1.29),(.277,1.311,1.553),'Chalkboard')
   side=-1 if xx<0 else 1
   for z,tx in [(1.831,'DECK   MENU'),(1.588,'FISH    &   CHIPS'),(1.311,'STEAK   PIE'),(1.061,'SUNDAY   ROAST'),(.752,'ALES    /    WINES')]:
    label(tx,(xx+.143*side,s*7.488,d+z),.115 if z==1.831 else .085,'Vellum',G,rot=(pi/2,0,side*pi/2),parent=root)
  for xx in [-5.951,.639]:
   m.box((xx,s*7.572,d+2.443),(.421,2.16,.117),white)
   m.box((xx,s*7.576,d+2.393),(.531,2.037,.037),'Deck light')
 m.box((-.941,0,d+2.398),(16.579,5.842,.198),white)
 for s in [-1,1]:
  for j in range(11):
   x=-8.279+j*1.457
   if j not in (3,4,7):m.face([(x+u,s*2.601,d+v) for u,v in [(-.706,.815),(.706,.815),(.706,2.146),(-.706,2.146)]],'Plate • shop')
   m.box((x-.711,2.622*s,d+1.431),(.062,.187,1.71),white)
  for x in [-5.311,-3.799,-1.482,.219,2.76,5.391]:
   for j in ((-.108,.122) if x<.5 else (.049,)):
    v=rd.uniform(2.763,2.912)*s;z0=d+.859
    m.cyl((x+j,v,z0+.01),.071,.013,'Tarnished copper',17)
    m.cyl((x+j,v,z0+.102),.042,.183,'Sherry' if x<0 else 'Roast',16,.059)
    m.cyl((x+j,v,z0+.191),.058,.017,'Frost',16)
    m.cyl((x+j,v,z0+.199),.058,.005,'Bone china',16)
    m.hoop((x+j,v,z0+.205),.059,.003,'Laminated',Z,19,6)
   m.cyl((x+.336,s*2.829,d+.923),.053,.168,'Deck light',12)
   m.hoop((x+.336,s*2.829,d+1.005),.055,.007,'Bronze',Z,16)
  for x in grid(-5.173,-.013,7):
   m.box((x,s*6.587,d+1.279),(.426,.109,1.306),'Soft collar')
   for z in grid(1,1.851,7):m.box((x,s*6.519,d+z),(.429,.106,.054),skin)
  m.box((-.91,s*2.604,d+.787),(16.41,.807,.138),'Oak')
  m.box((-.841,s*2.657,d+2.214),(16.314,.088,.107),'Deck light')
 m.box((4.294,.107,d+3.401),(4.164,5.548,1.831),'Quayside blue')
 for s in [-1,1]:
  for x in [2.892,4.183,5.546]:
   m.box((x,s*2.816,d+3.613),(1.09,.197,.89),'Pilot screen')
   m.box((x-.573,s*2.841,d+3.616),(.084,.159,1.031),white)
  for y in [-2.14,-1.058,0,1.058,2.14]:
   m.box((6.389,y,d+3.636),(.101,.936,.872),'Pilot screen')
 m.box((4.183,0,d+4.362),(4.752,6.652,.215),dark)
 m.cyl((4.291,0,d+4.718),.446,.568,white,12)
 m.rod((4.312,-.726,d+5.013),(4.312,.726,d+5.013),.096,'Nickel')
 # Funnel, winch pipes and mast with the physical catenary lamp line
 def stack(z):return V((-4.791-.128*z,0,d+z))
 for a0,b0,r,ma in [(2.43,2.669,1.611,white),(2.615,7.857,1.291,dark),(7.827,8.226,1.292,'Ivory'),(8.201,10.51,1.291,'Bordeaux'),(10.451,10.671,1.329,dark)]:
  m.rod(stack(a0),stack(b0),r,ma,28)
 for y in [-1.267,1.267]:m.rod(stack(2.431)+Y*y,stack(8.17)+Y*y,.085,'Rail')
 for x,h in [(25.427,12.631),(-25.462,7.418)]:
  top=V((x-.719,0,d+h))
  m.rod((x,0,d),top,.177,white,12,.081)
  for y in [-1,1]:m.rod(top-Z*.697,(x-3.218,y*2.218,d+.297),.011,'Cable',5)
  m.rod(top-Z*2.417-Y*1.662,top-Z*2.417+Y*1.662,.062,white,7)
  m.ell(top,(.084,.084,.131),'Deck light')
  cleat(m,V((x+1.354,1.635,d)))
 # Individual fabric roof panels and suppers on either end.
 for left,right,w,h in [(-25.731,-16.217,3.321,2.738),(12.829,19.668,3.817,2.889),(-14.766,-8.814,3.362,2.871),(7.613,12.321,4.361,2.989)]:
  for s in [-1,1]:
   for x in [left,(left+right)*.5,right]:
    m.cyl((x,s*w,d+h*.5),.062,h,'Nickel')
   m.beam((left,s*w,d+h),(right,s*w,d+h),.113,.167,'Frost')
   m.rod((left,s*w,d+h-.11),(right,s*w,d+h-.11),.032,'Deck light')
   for a0,b0 in chain(grid(left,right,7)):
    m.face([(a0,0,d+h+.296),(b0,0,d+h+.296),(b0,w*s,d+h),(a0,w*s,d+h)],'Ivory' if abs(left)>11 else 'Post blue')
  for x in grid(left+1.438,right-1.726,2 if right-left>7.72 else 1):
   for y in [-1.954,1.954]:
    m.cyl((x,y,d+.427),.057,.828,'Nickel')
    m.cyl((x,y,d+.846),.498,.099,'Old oak',16)
    for side in [-1,1]:
     theta=0 if side<0 else pi
     m.reset((x+.83*side,y,d),theta)
     shipchair(m,0,0,0,'Red moquette',True)
     if rd.random()<.54:voyager(m,0,0,0,rd)
     m.reset()
    m.cyl((x,y,d+.971),.071,.176,'Deck light',9)
  for s in [-1,1]:
   def fest(t):return V((lerp(left,right,t),s*w,d+h-.07-.26*sin(pi*t)))
   m.path([fest(t) for t in seq(18)],.013,'Cable',5)
   for t in seq(14):m.ell(fest(t)-Z*.063,(.043,.043,.074),'Deck light',6,4)
 m.finish('Tattershall • hull, paddle boxes and restaurant',G,parent=root)
 # Mooring and public gangways remain fixed at the selected river datum
 m=Mesh()
 for s,x,y in [(-1,-128.581,82.5),(1,-131.216,62.859)]:
  start=V((x-.146,y,5.212));end=paddle(-12.26 if s<0 else 7.54,-7.619,.057)
  gangwalk(m,start,end,2.595,2.798)
  u=unit(angle(end-start)+pi/2)
  for r in [-1,1]:
   a0=start+r*u*1.176;b0=end+r*u*1.176
   m.rod(a0+Z*2.628,b0+Z*2.628,.044,'Pontoon lamp')
   if s>0:m.face([a0+Z*2.789,b0+Z*2.789,end+Z*3.132,start+Z*3.132],'Gangway awning')
  m.rod(start-Z*.308+u*1.721,start-Z*.308-u*1.721,.164,'Steel',12)
  for r in [-1,1]:
   pp=start+u*1.249*r
   m.cyl(pp+Z*1.57,.087,3.144,'Marine',8)
   m.cyl(pp+Z*3.204,.123,.223,'Gold')
  m.beam(start-u*1.211+Z*2.879,start+u*1.211+Z*2.879,.227,.396,'Post blue')
  label('TATTERSHALL   CASTLE',start+Z*2.885+unit(angle(start-end))*.129,.169,'Deck light',G,rot=(pi/2,0,angle(start-end)+pi/2))
 for x in [-24.,-8.66,3.855,16.47]:
  p=paddle(x,-9.399)
  m.cyl(p-Z*2.044,.396,8.482,'Chassis',14)
  m.cyl(p+Z*2.276,.427,.323,white,14,.117)
  m.cyl(p-Z*1.157,.594,2.539,'Rubber',12)
  for dx in [-1,1]:
   endx=x+dx*2.114;endw=float(np.interp(endx,[u for u,w in wing],[w for u,w in wing]))
   q=paddle(endx,-endw+.067,.137)
   m.rod(p+Z*.529,q,.046,'Cable',7)
   cleat(m,q-Z*.111)
 m.finish('Paddle steamer • twin access bridges',G)
floating_pub()

