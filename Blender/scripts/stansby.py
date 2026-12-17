"""Parliament Street, corner range, Derby Gate and Bridge Street. Riverward side of Parliament Square."""
GPST=WH+'/59o   Bridge Street'
def terrace_units(m,p,ang,w,n,h,levels0,rd,style,chief=False,shop=False):
 m.reset(p,ang)
 sw=w/n
 ma=['Soane','Paine','St James coal','Jones','Victorian','Rustication','Jones'][style]
 for j in range(n):
  x=sw*(j+.5-n*.5)
  for k in range(1 if shop else 0,levels0):
   z0=-.363 if not k else 5.428+(k-1)*(h-5.428)/(levels0-1)
   ht=5.797 if not k else (h-5.428)/(levels0-1)+.008
   gateway=not k and j==n//2 and chief
   arches=style in [1,4] and k<3 or style in [0,6] and not k
   shape='gate' if gateway else 'arch' if arches else 'flat'
   trim='Black bronze' if not k else 'Stone sash'
   big=(style in [0,6] and k in [1,2,3])
   c=ma if k else 'Rustication' if style==1 else 'Paine' if style!=2 else 'St James coal'
   ww=min(sw*.659,2.538 if big else 1.816)
   if gateway:ww=min(sw*.784,2.629)
   if style==2:ww=min(sw*.546,1.729)
   if not k and style in (0,6):ww=.727*sw
   wh=4.442 if gateway else ht*(.669 if k!=levels0-1 else .557)
   base=.39 if gateway else .571 if k else .971
   streetbay(m,x,0,z0,sw+.005,ht,ww,wh,base,c,trim,2 if style in [2,3] else 1,3 if style in [2,3] else 2,rd,shape,detail=int(k<2 or chief),moulding=int(style!=2 and k!=0)+int(k==1 and style==3 and j==1),courses=.411 if (k==0 and style!=2 or style==5) else 0)
   if big:
    for dx in [-ww*.171,ww*.171]:m.box((x+dx,.021,z0+base+.5*wh),(.119,.246,wh+.232),'Soane')
    m.box((x,.056,z0+base+wh*.674),(ww,.199,.143),'Jones')
   if k and style in (0,1,4,6):
    for s in [-1,1]:
     xx=x+(sw*.5-.221)*s
     if style==4:
      m.cyl((xx,-.043,z0+ht*.5),.139,ht,'Redding',9)
      for zz0 in [z0+.191,z0+ht-.238]:m.box((xx,-.052,zz0),(.356,.422,.316),'Jones')
     elif style in (0,6) and (j in [0,n-1] or n<4):
      m.box((xx,-.068,z0+ht*.5),(.342,.414,ht),'Soane')
      for zz0 in [.46,ht-.324]:
       m.box((xx,-.139,z0+zz0),(.399,.427,.224),'Paine')
     elif style==1 and s==-1:
      order(m,xx,-.088,z0+.159,ht-.363,.201,'Soane',int(k==1),0)
   if style in [3,6] and (k==1 or k==2 and style==6):
    band(m,x,-.455,z0+.336,sw,.238,1.341)
    fineiron(m,x,-1.017,z0+.419,sw,1.104)
    for k1 in [-1,1]:
     x2=x+sw*.338*k1
     m.box((x2,-.331,z0+.017),(.217,.856,.377),'Paine')
     rosette(m,x2,-.755,z0,.145,6,'Jones')
   if k==1 and style==6:lintel(m,x,-.256,z0+wh+base+.339,ww+.908,.623,'Soane',True,.624)
   if gateway:
    for s in [-1,1]:
     walllamp(m,x+s*sw*.425,-.231,2.799,.731)
    if style in (1,4):lintel(m,x,-.263,4.898,sw+.471,.512,'Jones',True,.543)
  if style==1:
   m.box((x,-.109,14.637),(.366,.241,.579),'Paine')
   rosette(m,x,-.249,14.649,.142,6,'Soane')
 for z0 in [0,4.446,4.833,5.442]+[5.428+j*(h-5.428)/(levels0-1) for j in range(1,levels0)]:
  if z0>5.46 and z0<h-.1 and style in (2,3):continue
  band(m,0,-.119,z0,w,.299 if z0<h-.2 else .561,.712 if z0<h-.2 else 1.138,'Soane','Paine',int(chief))
 for xx in grid(-w*.493,w*.493,round(w/.45)):m.box((xx,-.349,h-.477),(.153,.52,.289),'Paine')
 if style in (0,6):
  for j in range(n):
   x=sw*(j+.5-n*.5)
   if j in [0,n-1]:m.box((x,-.051,4.782),(.812,.464,.742),'Jones');rosette(m,x,-.332,4.789,.287,9,'Paine')
 for xx in [-w*.499,w*.499]:
  pipe(m,xx,-.078,h-.354,-.293)
  m.box((xx,.098,h*.5),(.294,.58,h+.027),ma)
def terrace_roof(m,x0,x1,y0,y1,h,t,rd,style=0):
 p=rl((x0+x1)*.5,y0);m.reset(p,LRA)
 w=x1-x0;d=y1-y0
 m.box((0,d*.5,h*.5+.126),(w-.243,d-1.368,h+.104),'Paine')
 m.box((0,d*.5,h+.127),(w,d,.331),'Rustication')
 pyramid(m,0,d*.5,h+.214,h+t,w-.237,d-.677,max(2.5,w-3.934),max(2,d-8.636),'Slate')
 m.box((0,d*.5,h+t),(max(2.64,w-3.83),max(2.141,d-8.449),.137),'Roof lead')
 for u in [-1,1]:
  yc=rd.uniform(3,6)
  m.box((u*(w*.5-.59),yc,h+t*.649),(1.179,1.69,t+1.271),'Victorian' if style!=2 else 'Brick')
  band(m,u*(w*.5-.59),yc,h+1.147*t+.674,1.256,.212,1.915)
  for j in [-1,0,1]:m.cyl((u*(w*.5-.57),yc+j*.518,h+t*1.147+1.076),.184,.741,'Cedar',9,.124)
 n=max(1,round(w/3.218))
 for j in range(n):
  x=w*((j+.5)/n-.5)
  m.box((x,2.113,h+1.267),(1.738,3.131,2.01),'Roof lead')
  sash(m,x,.452,h+1.307,1.436,1.737,'Office','Stone sash',1,2,0)
  m.box((x,1.726,h+2.338),(1.947,3.133,.133),'Jones')
  if style in (1,4):lintel(m,x,.424,h+2.474,2.093,.438,'Jones',False,.471)
def oldunits(m,rd):
 # 47, 45-46 and the two Georgian fronts. The lots are distinguished by the measured ridges.
 for x0,x1,y0,y1,h,t,n,k,idx in [(13.34,30.61,-.419,23.441,21.918,3.632,5,5,1),(30.61,42.74,-.596,23.781,26.127,3.522,4,6,5),(42.74,50.177,-.711,23.822,16.123,2.73,3,4,3),(50.177,57.617,-.784,23.912,12.817,3.279,3,3,2),(57.617,66.921,-.827,24.141,20.645,2.919,3,5,4),(66.921,88.713,-.799,24.452,20.564,3.939,7,5,0)]:
  x=(x0+x1)*.5
  terrace_roof(m,x0,x1,y0,y1,h,t,rd,idx)
  terrace_units(m,rl(x,y0),LRA,x1-x0,n,h,k,rd,idx,True)
  terrace_units(m,rl(x,y1),LRA+pi,x1-x0,n,h,k,rd,2 if idx==2 else 5)
  for x2,u in [(x0,-1),(x1,1)]:
   if x2 in [13.34,42.74,57.617] and (u>0 or x2!=42.74):
    terrace_units(m,rl(x2,(y0+y1)*.5),LRA+u*pi*.5,y1-y0,7,h,k,rd,1 if x2==13.34 else 5)
  if idx in [2,3]:
   m.reset(RL,LRA)
   for zz in [0,.964]:m.box((x,y0-1.077,zz),(x1-x0,.14,.17),'Tarred iron')
   fineiron(m,x,y0-1.079,.028,x1-x0,1.371,True)
 # Carved envelope on the return at No 1 Derby Gate.
 p=rl(13.206,11.221);a=LRA-pi*.5;m.reset(p,a)
 for x in [-3.351,-1.827,1.827,3.351]:
  order(m,x,-.364,.058,8.733,.337,'Jones',1)
  m.box((x,-.334,.123),(.771,.991,.624),'Paine')
 streetbay(m,0,-.628,-.117,3.978,7.522,2.804,5.997,.356,'Paine','Tarred iron',2,4,rd,'gate')
 for u in [-1,1]:
  m.path([(u*(1.232+.512*cos(t)),-1.106,5.821+1.011*sin(t)) for t in grid(-1.363,1.838,15)],.139,'Soane',7)
  stonefigure(m,u*1.333,-.796,7.012,1.539)
  rosette(m,u*1.492,-.997,5.353,.222,7,'Jones')
 for r in [.746,.928]:m.hoop((0,-.843,7.134),r,.122,'Jones',Y,27,7)
 m.rod((0,-.732,7.134),(0,-.834,7.134),.628,'Parlour',24)
 walllamp(m,0,-.742,4.797,.95)
 for j in range(3):m.box((0,-.547-j*.293,.176-.084*j),(3.913,1.537,.263),'Paine')
 for x in [-3.481,-1.221,1.221,3.481]:m.cyl((x,-2.217,.51),.134,1.001,'Tarred iron',12,.102)
def overgate(m,rd):
 # The covered link towards Richmond House. The lane remains visible through the arch.
 p=rl(5.259,24.917);m.reset(p,LRA)
 streetbay(m,0,.1,-.391,18.201,8.143,9.398,7.449,.133,'Rustication','Black bronze',3,4,rd,'void',1,courses=.487)
 vault(m,0,.213,.016,9.398,7.173,3.941,'Paine',24)
 for ang,y in [(LRA,0),(LRA+pi,4.281)]:
  m.reset(rl(5.259,24.917+y),ang)
  for dx in [-6.681,6.681]:
   m.box((dx,1.842,3.692),(3.946,4.008,7.96),'Rustication')
   for z in np.arange(.31,6.884,1.007):m.box((dx,-.113,z),(4.296,.332,.239),'Paine')
   walllamp(m,dx,-.276,3.347,.796)
  for x in grid(-7.139,7.139,4):streetbay(m,x,0,7.582,3.67,4.941,1.461,2.271,1.052,'Brick red','Stone sash',2,2,rd)
  for z in [7.418,7.961,10.974,12.109,12.511]:band(m,0,-.097,z,18.432,.291,.628)
 m.reset(p,LRA)
 m.box((0,2.179,10.064),(18.183,3.243,5.147),'Brick red')
 m.box((0,2.127,12.617),(18.672,4.868,.271),'Roof lead')
 fineiron(m,0,1.219,0,9.517,3.691,True)
 for x in [-4.691,4.691]:
  m.box((x,.897,1.987),(.936,1.289,4.166),'Paine')
  band(m,x,.903,3.919,1.362,.429,1.542)
  skyurn(m,x,.89,4.127,1.236)
  walllamp(m,x,.216,3.141,.904)

def bookcase(m,x,y,rd):
 m.box((x,y+.113,1.669),(1.714,.253,2.999),'Maroon')
 for dx in [-.863,.861]:m.box((x+dx,y,1.642),(.068,.489,3.039),'Old oak')
 for j in range(7):
  z=.194+j*.438
  m.box((x,y,z),(1.718,.464,.042),'Old oak')
  m.box((x,y-.131,z-.028),(1.653,.037,.021),'Interior light')
  u=x-.816
  while u<x+.719:
   w=rd.uniform(.038,.142);h=rd.uniform(.227,.369)
   m.box((u+w*.5,y-.098,z+h*.5+.019),(w-.005,rd.uniform(.126,.219),h),rd.choice(['Burgundy','Tarnished copper','Maroon','Civic cream','Cornflower','Bar tiles','Drape','Vellum']))
   m.box((u+w*.5,y-.211,z+h*.724),(w-.01,.02,.021),'Gold')
   u+=w
def stfront(m,p,a,w,n,rd,kind=0):
 tavern=kind==2;sw=w/n
 m.reset(p,a)
 m.box((0,1.938,4.829),(w,4.392,1.232),'Paine')
 m.box((0,2.106,4.058),(w,4.26,.137),'Teak')
 m.box((0,1.838,-.043),(w,4.127,.229),'Old oak' if tavern else 'Granite')
 m.box((0,3.174,2.084),(w,.311,4.321),'By the glass' if tavern else 'Drape')
 for j in range(n):
  x=sw*(j+.5-n/2)
  if tavern:
   basket(m,x,.133,.017,sw,3.951,'Maroon',j==n//2)
   m.box((x,.311,3.442),(sw,.274,.563),'Parlour')
   rack(m,p,a,x-sw*.466,x+sw*.466,2.732,1.028,rd)
   for dx in [-sw*.457,sw*.457]:
    m.box((x+dx,-.071,2.184),(.289,.418,4.498),'Rustication')
    for z in [.264,.752,2.793,3.601]:m.box((x+dx,-.093,z),(.363,.521,.219),'Paine')
   if j in (0,n-1):walllamp(m,x,-.187,2.819,.787)
  else:
   streetbay(m,x,-.049,-.121,sw,4.743,sw*.684,3.957,.214,'Soane','Tarred iron',1,2,rd,'void',1,courses=.411)
   t=sw*.684
   for dx in [-1,1]:
    m.box((x+dx*t*.5,1.366,1.994),(.117,2.894,4.092),'Rustication')
    m.box((x+dx*t*.493,.369,1.997),(.074,.426,3.961),'Black bronze')
   if not j and kind!=3:
    m.box((x,.504,1.912),(t,.053,3.847),'Plate • shop')
    m.box((x,.434,1.743),(.059,.116,3.451),'Tarred iron')
    for dx in [-1,1]:m.cyl((x+.137*dx,.322,1.193),.019,.531,'Old gilt',8)
   else:
    m.box((x,.37,.359),(t,.369,.654),'Bar tiles' if not kind else 'Inky')
    m.box((x,.369,.722),(t,.561,.097),'Aberdeen granite')
    m.box((x,.466,2.292),(t,.027,3.146),'Plate • shop')
    m.box((x,1.026,.531),(t,1.136,.626),'Teak')
    for dx in [-.433,0,.433]:
     m.box((x+dx,1.101,1.069),(.338,.183,.464),rd.choice(['Vellum','Cornflower','Maroon','Burgundy','Gold']))
     m.box((x+dx,.991,1.129),(.244,.049,.043),'Ivory')
     m.box((x+dx,1.089,.871),(.39,.26,.071),'Old gilt')
   m.box((x,.334,2.853),(t,.127,.106),'Black bronze')
   if kind!=1:bookcase(m,x,2.521,rd)
   else:
    for z in np.arange(.517,3.311,.342):
     m.box((x,2.713,z),(2.122,.443,.097),'Ivory')
     for u in grid(x-.973,x+.975,11):m.box((u,2.691,z+.168),(.126,.217,.229),rd.choice(['Cornflower','Civic cream','Ivory','Burgundy']))
  pendant(m,x,1.672,4.086,2.721 if tavern else 3.261,1)
  if j%2==0:practical('Bridge Street',local(p,a,x,1.218,3.776),local(p,a,x,2.091,1.391),sw*1.339,1.63,254)
 cap='By the glass' if tavern else 'Inky' if kind==1 else 'Bar tiles'
 m.box((0,-.479,4.158),(w,.457,.537),cap)
 for z in [3.866,4.437]:m.box((0,-.619,z),(w+.014,.252,.071),'Old gilt')
 text0=['HOUSES OF PARLIAMENT   •   SHOP','BOOTS',"ST STEPHEN’S TAVERN",'PARLIAMENT   SHOP'][kind]
 labelfront(text0,p,a,0,-.719,4.141,min(.317,w/(len(text0)*.779)),'Cafe gold' if kind!=1 else 'Civic cream',GPST)
 if kind==3 and w>5:plate(m,p,a,-w*.344,-.451,5.201,'PARLIAMENT','STREET   SW1',GPST)
def stansby(m,rd):
 # Chamfer, right and left returns use the same measured footprint, including the curve of no. 10.
 p=rl(103.383,2.324)
 m.reset(RL,LRA)
 m.box((94.74,12.129,14.214),(12.641,20.771,20.092),'Soane')
 m.box((96.841,11.834,4.479),(11.268,18.714,9.451),'Paine')
 m.box((102.649,12.239,13.49),(5.143,19.771,18.469),'Paine')
 m.box((96.512,12.442,24.183),(17.683,23.891,.781),'Roof lead')
 pyramid(m,96.61,12.423,23.803,26.514,16.531,23.878,11.71,17.391,'Slate')
 # Turn north behind the tavern.
 terrace_units(m,rl(97.218,24.809),LRA+pi,16.971,6,22.876,5,rd,2)
 for pos,a,w,n,kind,h,style in [(rl(96.092,-.813),LRA,14.781,5,3,24.025,0),(rl(104.888,.672),LRA+.8,4.162,1,3,24.025,0),(rl(106.24,7.636),LRA+pi*.5,11.26,4,0,24.025,0),(rl(106.284,14.814),LRA+pi*.5,3.18,1,1,24.025,0),(rl(105.678,20.564),LRA+pi*.5,8.512,3,2,20.987,6)]:
  terrace_units(m,pos,a,w,n,h,5 if kind!=2 else 4,rd,style,False,True)
  stfront(m,pos,a,w,n,rd,kind)
  m.reset(pos,a)
  for x in [-w*.447,w*.447]:
   for z in [5.036,h]:
    m.box((x,-.229,z),(.767,.901,.477),'Jones')
   if w>5:
    m.box((x,.22,3.094),(.241,.541,5.911),'Soane')
  if w>7:
   x=w*.237 if a==LRA else -.073
   if kind==2:
    m.box((0,4.612,23.184),(w,9.041,4.331),'Soane')
    for j in range(3):
     streetbay(m,(j-1)*2.627,.038,21.014,2.645,3.212,2.074,2.431,.246,'Soane','Stone sash',0,1,rd,detail=1)
    band(m,0,-.147,24.334,8.733,.449,1.034)
    pyramid(m,0,3.621,24.541,27.742,8.227,7.493,5.339,4.576,'Slate')
    streetbay(m,0,-.141,24.461,3.751,3.231,1.639,2.136,.394,'Soane','Stone sash',1,2,rd,'arch')
    gable(m,0,-.273,27.454,4.112,1.478,rd,'Soane')
    for xx in (-3,3):skyurn(m,xx,.886,26.849,1.311,'Soane')
    fineiron(m,0,1.616,27.737,5.348,.791,True)
   else:
    for dx in grid(-w*.409,w*.389,round(w/3.26)):
     m.box((dx,1.525,h+1.127),(1.689,2.691,2.118),'Roof lead')
     sash(m,dx,.133,h+1.167,1.279,1.573,'Parlour','Stone sash',1,2,1)
     band(m,dx,.136,h+2.077,2.118,.209,.473)
    xx=-w*.266 if a==LRA else w*.362
    m.box((xx,.634,h+1.196),(4.929,2.37,2.691),'Soane')
    band(m,xx,-.333,h+2.268,4.759,.362,.833)
    gable(m,xx,-.518,h+2.342,4.412,2.437,rd,'Soane')
    for dx in [-1.199,0,1.199]:
     sash(m,xx+dx,-.611,h+1.174,.953,1.563,'Window','Stone sash',1,2,1)
 # Octagonal corner turret, oriel returns and lantern.
 m.reset(p,LRA)
 for z,r,h in [(4.97,3.231,18.967),(23.939,3.191,2.197),(26.117,2.997,.574)]:
  m.cyl((0,0,z+h*.5),r,h,'Soane',8,s=False,phase=pi/8)
 for z in [5.451,9.941,14.676,19.381,23.921,26.491]:m.cyl((0,0,z),3.559,.366,'Jones',8,s=False,phase=pi/8)
 for a in [-.785,0,.785,pi/2,2.356]:
  m.reset(p,LRA+a)
  for z in [7.731,12.279,16.996,21.731]:
   sash(m,0,-3.017,z,1.754,2.879,'Office','Stone sash',2,2,1)
   m.box((0,-3.124,z+.557),(1.838,.188,.136),'Jones')
   for dx in [-1.039,1.039]:order(m,dx,-3.019,z-2.011,4.091,.158,'Jones',0,0)
  m.rod((0,-2.932,25.282),(0,-3.191,25.282),.447,'Inky',18)
  m.hoop((0,-3.207,25.282),.472,.088,'Jones',Y,16,7)
 m.reset(p,LRA)
 crowncap(m,0,0,26.618,4.651,3.168,'Roof lead',24)
 for a in ring(8):
  m.reset(p,LRA+a)
  order(m,0,-.597,30.826,1.797,.069,'Jones',0,0)
  sash(m,0,-2.574,28.467,.634,1.117,'Inky','Roof lead',0,0,0)
 m.reset(p,LRA)
 m.cyl((0,0,31.751),.433,1.734,'Inky',12)
 crowncap(m,0,0,32.391,.871,.828,'Roof lead',16)
 m.cyl((0,0,33.594),.038,1.159,'Old gilt')
 for yy in [4,11,16.978]:
  m.reset(RL,LRA)
  m.box((102.464,yy,26.168),(1.132,1.151,5.426),'Paine')
  band(m,102.464,yy,28.871,1.441,.382,1.457)
def parlstreet():
 m=Mesh();rd=Random(47643);prior=set(B.objects)
 oldunits(m,rd)
 overgate(m,rd)
 stansby(m,rd)
 def raise_by(x,y,z):return shop_grade(x,y)*clamp((19.22-z)/9.322) if y<-304 and x<-295 else 0.
 m.v=[(x,y,z+raise_by(x,y,z)) for x,y,z in m.v]
 for ob0 in set(B.objects)-prior:
  x,y,z=ob0.location
  if not ob0.parent:ob0.location.z+=raise_by(x,y,z)
 m.finish('Parliament Street • Georgian to Railway Estates',GPST)
parlstreet()
