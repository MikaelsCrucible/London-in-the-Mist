"""Brydon and Tanner. Parliament Square, Whitehall, Great George St, King Charles St."""
def treasurybay(v,rd):
 w=5.47;m=Mesh();angle=v==2;central=v==3;portal=v==4
 # Ground floor and mezzanine. Major bays are rusticated, with blocks staggered on the jambs.
 streetbay(m,0,0,-.592,w,6.832,3.092 if portal else 2.139,5.579 if portal else 3.409,.78 if portal else 2.001,'Soane','Tarred iron' if portal else 'Stone sash',2,4,rd,'gate' if portal else 'arch' if angle else 'flat',courses=.412,moulding=1)
 if portal:
  for s in [-1,1]:
   order(m,s*2.037,-.626,.055,5.612,.263,'Soane',1)
   walllamp(m,s*1.745,-.331,3.348,.841)
  lintel(m,0,-.478,6.013,4.948,.901)
  for j in range(2):m.box((0,-.681+j*.403,.014+.065*j),(3.743,.516,.206+.119*j),'Granite')
 else:
  for s in [-1,1]:
   blockrow(m,s*2.247,-.121,-.215,.974,6.243,'Paine',.436,.728,True)
  m.box((0,-.162,.329),(w,.491,.624),'Victorian')
  for j in range(-3,4):m.box((.303*j,-.144,5.119),(.269,.322,.427 if j else .816),'Jones')
  for u in range(7):m.cyl(((u-3)*.312,-.127,1.864),.023,1.097,'Tarred iron',5)
  m.box((0,-.156,2.202),(2.337,.091,.103),'Tarred iron')
 streetbay(m,0,0,6.223,w,3.733,1.876,1.818,.626,'Paine','Stone sash',2,2,rd,courses=.422)
 streetbay(m,0,0,9.941,w,7.266,2.021,3.511,1.491,'Soane','Stone sash',2,5,rd,moulding=3 if v==1 else 2)
 streetbay(m,0,0,17.202,w,6.176,1.957,2.672,.209,'Soane','Stone sash',2,3,rd,moulding=1)
 for z,h,d in [(1.183,.266,.547),(5.769,.269,.736),(6.094,.341,.882),(9.021,.361,.692),(9.676,.737,1.283),(10.271,.217,1.282),(10.87,.154,.48),(20.939,.234,.619),(21.688,.879,.973),(22.46,.512,1.157),(23.021,.597,1.736),(23.496,.198,1.531)]:
  band(m,0,-.216,z,w,h,d,'Jones','Paine',0)
 for j in range(14):m.box(((j-6.5)*.389,-.697,22.648),(.197,.533,.379),'Jones')
 if angle:
  for s in (-1,1):
   for u in [1.642,2.317]:
    m.box((u*s,-.251,15.552),(.484,.753,10.917),'Jones')
    for z0 in [10.371,20.537,20.781]:band(m,u*s,-.293,z0,.692,.264,.938)
    rosette(m,u*s,-.683,20.329,.191,6,'Jones')
   blockrow(m,s*2.169,-.3,5.796,.95,9.228,'Soane',.441,.658,True)
  upperhead(m,0,-.231,7.802,.686)
 else:
  if v in (0,1):
   order(m,-2.269,-.247,10.129,10.823,.431,'Jones',2)
   order(m,2.269,-.247,10.129,10.823,.431,'Jones',2)
  else:
   for s in [-1,1]:
    m.box((s*2.289,-.053,15.642),(.74,.501,10.973),'Soane')
  for s in [-1,1]:
   m.box((s*1.178,-.161,19.983),(.402,.377,.553),'Jones')
   rosette(m,s*1.229,-.468,20.042,.236,7,'Paine')
  decorated_rail(m,0,-.144,23.608,w-.041,1.072,'Jones',0)
  m.box((0,-.127,24.166),(.794,.877,1.317),'Jones')
  band(m,0,-.154,24.81,.891,.169,.89)
 return asset(m,'Treasury • '+['triangular','segmental','quoin','recess','carriage arch'][v])
def tjunction(m,p,a,w,group,rd,north=False):
 # Square end belvederes, with an Ionic frame on each face of the upper stage.
 m.reset(p,a)
 m.box((0,.046,26.653),(8.271,8.266,6.653),'Soane')
 for direction in ring(4):
  m.reset(p,a+direction)
  streetbay(m,0,-4.756,23.701,8.691,7.667,2.216,4.152,1.418,'Soane','Tarred iron',1,3,rd,'arch')
  for s in (-1,1):
   for u in (2.461,3.507):
    order(m,u*s,-4.816,24.391,6.116,.307,'Jones',1)
   m.box((s*3.422,-4.172,32.273),(1.423,1.538,1.946),'Jones')
   lintel(m,s*3.422,-4.544,33.408,1.541,.399,proj=.902)
   band(m,s*3.422,-4.244,32.951,1.613,.353,1.796)
  band(m,0,-4.606,24.216,9.32,.771,1.139)
  band(m,0,-4.682,30.601,9.673,.423,1.177)
  band(m,0,-4.373,31.34,9.936,.829,1.761)
  decorated_rail(m,0,-4.139,31.758,5.934,1.126,'Jones',0)
  lintel(m,0,-4.841,29.417,3.041,.611,'Jones',True)
 m.reset(p,a)
 m.box((0,0,31.297),(8.417,8.391,.579),'Roof lead')
def tcupola(m,p,rd):
 m.reset(p,TA)
 m.box((0,0,25.889),(8.499,8.584,4.919),'Soane')
 for a in ring(4):
  m.reset(p,TA+a)
  blockrow(m,0,-4.285,23.411,8.553,28.41,'Jones',.461)
  m.rod((0,-4.239,25.986),(0,-4.364,25.986),1.144,'Tarred iron',27)
  m.hoop((0,-4.413,25.986),1.268,.164,'Jones',Y,24,7)
  for s in [-1,1]:rosette(m,s*1.921,-4.471,25.743,.317,6,'Paine')
  for x in [-3.131,3.131]:
   m.box((x,-3.267,31.251),(.959,1.119,6.027),'Paine')
   for jj in [-1,1]:
    order(m,x+jj*.453,-3.812,28.344,5.939,.339,'Jones',1)
   for q in grid(28.824,33.443,8):m.box((x,-3.551,q),(1.454,1.153,.209),'Soane')
   skyurn(m,x,-3.258,34.712,1.119)
  band(m,0,-3.949,28.192,8.919,.631,1.462)
  band(m,0,-3.651,34.303,8.332,.819,1.231)
  roman(m,0,-2.858,28.421,3.062,5.576,.227,'Jones','Window')
 m.reset(p,TA)
 m.cyl((0,0,31.286),2.662,5.813,'Slate',16)
 for z,h,r,ma in [(28.375,.315,5.61,'Paine'),(34.784,.52,5.067,'Jones'),(37.312,4.787,2.922,'Soane'),(39.824,.668,3.829,'Jones'),(41.26,2.133,2.957,'Soane'),(42.595,.364,3.061,'Paine')]:
  m.cyl((0,0,z),r,h,ma,8,phase=pi/8,s=False)
 for a in ring(8):
  m.reset(p,TA+a)
  roman(m,0,-2.832,35.29,1.387,3.862,.164,'Jones','Slate')
  for x in [-1.076,1.076]:order(m,x,-3.178,35.044,4.444,.207,'Jones',1)
  m.rod((0,-2.766,41.446),(0,-2.944,41.446),.523,'Inky',16)
  m.hoop((0,-2.991,41.446),.632,.106,'Jones',Y,18)
 m.reset(p,TA)
 crowncap(m,0,0,42.702,3.129,2.951,'Soane',24)
 skyurn(m,0,0,45.816,1.452)
def tcportico(m,p,a,main,rd):
 m.reset(p,a);w=16.994 if main else 17.517
 # Aedicule on a blind attic. The four main shafts are arranged in two pairs.
 m.box((0,2.043,25.003),(w+.854,5.198,4.712),'Soane')
 for s in [-1,1]:
  for x in (5.76,7.382):
   order(m,s*x,-1.134,10.151,11.113,.672,'Jones',2)
   m.box((s*x,-.746,9.894),(1.927,2.655,.593),'Jones')
  m.box((s*6.594,-.731,21.798),(3.441,2.598,.922),'Soane')
  m.box((s*6.513,-.923,24.881),(2.063,1.382,3.458),'Paine')
  blockrow(m,s*7.507,-1.921,-.216,1.623,9.722,'Paine',.531,2.962,True)
 band(m,0,-.944,22.349,w+.971,1.416,2.551)
 lintel(m,0,-1.581,23.721,w+1.061,3.527,'Jones',False,.923)
 upperhead(m,0,-1.637,24.997,.893)
 for s in [-1,1]:
  for x in [1.841,2.791,3.754,4.684,5.647]:
   stonefigure(m,x*s,-1.863,23.703,2.437-x*.313)
 m.box((0,-.201,9.973),(w+.923,3.483,.66),'Jones')
def treasury():
 group=WH+'/59h   HM Treasury';m=Mesh();rd=Random(78284)
 g=buildings[78284][1].simplify(.561)
 m.prism(g.buffer(-.578,join_style=2),1.57,28.614,'Paine','Slate')
 m.prism(g.buffer(-3.174,join_style=2),28.486,30.013,'Paine','Roof lead')
 mods=[treasurybay(j,rd) for j in range(5)]
 perimeter(g,TR,TA,group,lambda x,y,l,ang: y<2.751 or y<183.1 and abs(x)>41.31 and abs(sin(ang-TA))>.897,'Brydon',rd)
 # 17 bays on the east. 5 + 5 side lights, five to projecting centre, 1 at each belvedere.
 for lo,hi,n,d,v in [(-48.378,-39.673,1,.015,2),(-39.701,-12.742,5,2.046,0),(-12.773,12.771,5,.067,3),(12.749,39.711,5,2.049,0),(39.679,48.453,1,-.019,2)]:
  w=(hi-lo)/n
  for j in range(n):
   x=lo+(j+.5)*w
   y=-1.737 if abs(x)<8.9 else d
   putbay(mods[j%2 if not v else 4 if abs(x)<1 else v],tr(x,y),TA,w/5.47,group,23.48)
   if abs(x)>9.06:
    m.reset(TR,TA);decorated_rail(m,x,d-1.806,.297,w,1.079,'Soane',0)
    m.box((x,d-1.812,.125),(w+.076,.468,.493),'Paine')
 tcportico(m,tr(0,-1.774),TA,True,rd)
 # The two Great George Street cupolas are high points at 51.3 m AOD in the DSM.
 for s in [-1,1]:
  a=TA+s*pi*.5
  for lo,hi,n,d,v in [(0,8.731,1,48.357,2),(8.71,58.889,10,46.387,0),(58.816,67.632,1,48.379,2),(67.538,115.667,9,42.622,3),(115.604,124.383,1,48.398,2),(124.317,174.553,10,46.368,0),(174.507,183.219,1,48.428,2)]:
   w=(hi-lo)/n
   for j in range(n):
    y=lo+w*(j+.5);port=v==3 and 3<=j<=5
    putbay(mods[4 if port else j%2 if not v else v],tr(s*d,y),a,w/5.47,group,23.48)
    if not port:
     m.reset(tr(s*d,y),a)
     decorated_rail(m,0,-2.341,.294,w,1.128,'Paine',0)
     m.box((0,-2.347,.103),(w+.078,.472,.518),'Paine')
     m.box((0,-1.164,.134),(w+.009,2.106,.231),'Recess')
     if j%2==1:m.box((w*.5,-2.346,.882),(.514,.539,1.557),'Jones')
  for y in [4.384,178.873]:tjunction(m,tr(s*44.113,y),a,8.664,group,rd)
  tcportico(m,tr(s*42.686,91.596),a,False,rd)
  m.reset(TR,TA)
  for y in [63.26,120.016]:
   if s==-1:tcupola(m,tr(-43.997,y),rd)
   else:
    m.reset(TR,TA);m.box((43.918,y,25.511),(8.825,8.742,4.647),'Soane')
    band(m,43.918,y,27.932,9.311,.674,9.297)
  m.reset(TR,TA)
  for y in [13.45,24.2,36.771,49.327,129.873,141.261,155.262,168.283]:
   m.box((s*40.719,y,25.048),(2.116,2.393,4.116),'Soane')
   for h in [26.133,26.737,27.124]:band(m,s*40.719,y,h,2.717,.298,2.83,'Jones','Paine',0)
   for u in [-.627,0,.652]:m.cyl((s*40.719,y+u,27.627),.128,.834,'Slate',8)
 m.finish('Brydon • belvederes, cupolas and basement courts',group)
 awash('Treasury • portico',tr(-43,-7,4.011),tr(-42.14,2.19,19.127),9.614,7.602,2014)
 archstreet(group)
def archstreet(group):
 m=Mesh();rd=Random(547238381)
 p=tr(57.831,8.641)
 for u in range(2):
  m.reset(p+unit(TA+pi/2)*u*4.536,TA+u*pi)
  for x,w,h,sx in [(0,11.176,8.768,8.576),(-8.162,5.172,5.912,3.062),(8.162,5.172,5.912,3.062)]:
   streetbay(m,x,0,-.377,w,10.208,sx,h+.361,.021,'Soane','Cedar',2,3,rd,'void',courses=.472)
   if not u:vault(m,x,.096,-.392,sx,h+.36,4.423,'Paine')
  for s in [-1,1]:
   for x in [4.979,6.137,9.924]:
    order(m,s*x,-.348,.033,8.008,.389,'Paine',0)
  band(m,0,-.158,8.552,21.418,.533,.951)
  band(m,0,-.149,9.595,21.472,.342,1.071)
  m.box((0,.052,10.253),(21.258,.517,1.318),'Jones')
  band(m,0,-.242,10.979,21.697,.374,1.134)
  for s in [-1,1]:
   stonefigure(m,s*5.371,-.233,11.149,2.252)
   stonefigure(m,s*8.911,-.233,11.149,1.634)
  upperhead(m,0,-.373,10.351,.671)
 m.reset(p,TA)
 m.box((0,2.228,10.079),(21.743,4.673,1.938),'Soane')
 m.finish('King Charles Street • three through arches',group)
treasury()
