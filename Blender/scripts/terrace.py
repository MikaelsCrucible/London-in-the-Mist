# Southbank Centre | stairs and terraces. Centre lines 151764561, 151764564 and 768890344.
GCAFE='60   SOUTH BANK/65   Riverside Terrace'
material('Bistro','293335',.437,.551)
material('Waxed wood','9c7251',.341,.111)
material('Red cloth','7f2829',.712,.009)
material('Cayenne','be5e37',.448,.113)
material('Lemon','c09c48',.548,.116)
material('Table green','3c5b5a',.42,.157)
material('Garden shade','484b32',.563,.031)
def on_terrace():
 m=Mesh();m.reset(RFH,RFA)
 def well(l,r,b,t):
  m.box(((l+r)/2,(b+t)/2,3.791),(r-l,t-b,.51),'Granite')
 well(-8.13,81.49,-35.612,-5.041)
 # Eight shallow risers down from the Queen’s Walk. One central landing, lights in nosings.
 for j in range(8):
  y=-35.441+(j+.5)*.741;z=5.122-(j+1)*.1345
  m.box((36.7,y,z-.184),(89.493,.753,.368),'Portland')
  m.box((36.7,y+.304,z-.007),(89.486,.062,.012),'Dressed')
  for x in (-4.924,8.63,19.06,43.2,49.9,67.086,78.015):
   if j in [1,3,6]:m.box((x,y+.39,z-.071),(.467,.074,.07),'Interior light')
 for x in [-4.924,8.63,19.06,43.2,49.9,67.086,78.015]:
  railing(m,(x,-35.366,5.009),(x,-29.721,4.032),.987,True,'Nickel')
 base=rect(-10.41,-17.461,81.519,1.14)
 for x in [14.7,60.5]:base=base-rect(x-2.31,-17.931,x+2.31,-6.693)
 m.prism(base,7.913,8.36,'Concrete','Concrete flags')
 m.box((36.361,-6.131,5.919),(89.35,1.871,3.838),'Patinated')
 for x in [-7.88,1.221,10.806,18.21,26.725,34.48,43.711,51.621,57.314,63.317,71.884,80.94]:
  m.cyl((x,-16.112,5.919),.231,3.92,'Cladding',10)
  m.cyl((x,-7.692,5.919),.314,3.927,'Concrete',10)
  m.box((x,-11.473,7.702),(.372,10.346,.471),'Grout' if 'Grout' in mats else 'Concrete')
 for x in [14.7,60.5]:
  for j in range(26):
   y=-17.478+(j+.5)*.415;z=4.046+4.314*(j+1)/26
   m.box((x,y,z-.123),(4.70,.426,.244),'Granite')
   m.box((x,y-.164,z-.006),(4.666,.067,.016),'Ivory')
  m.beam((x,-17.419,3.964),(x,-6.737,8.071),4.635,.314,'Concrete')
  for s in [-1,1]:
   xx=x+s*2.283
   m.box((xx,-11.93,5.98),(.151,11.48,3.902),'Stone')
   railing(m,(xx,-17.439,8.353),(xx,-6.582,8.353),1.114,False,'Steel')
   railing(m,(x+s*1.984,-17.393,4.139),(x+s*1.984,-6.745,8.36),1.032,True,'Steel')
   m.box((xx,-17.423,6.186),(.349,.464,4.321),'Portland')
   m.box((xx,-17.387,8.543),(.419,.372,.277),'Streetlamp')
  # Side walls leave a 4.41 m clear landing
 for x0,x1 in [(-10.31,12.4),(16.986,58.173),(62.802,81.46)]:
  railing(m,(x0,-17.411,8.371),(x1,-17.411,8.371),1.072,False,'Steel')
  m.box(((x0+x1)/2,-17.461,8.048),(x1-x0,.417,.417),'Cladding')
  for z in (7.938,8.354):m.box(((x0+x1)/2,-17.664,z),(x1-x0,.093,.089),'Teak')
 # Side run and top landing from the rail bridge side. Standalone structure around survey footprint.
 m.box((87.233,-10.639,8.129),(11.657,23.561,.462),'Concrete')
 m.box((87.181,-9.003,6.692),(10.757,20.368,2.71),'Roof lead')
 m.box((90.715,-20.881,8.129),(8.13,3.382,.464),'Concrete')
 for j in range(32):
  x=93.714-(j+.5)*.091;y=-33.347+(j+.5)*.3434;z=5.127+(j+1)*.101
  m.box((x,y,z-.108),(6.933,.359,.215),'Stone',.253)
 for s in (-1,1):
  a=V((93.714,-33.347,5.128))+unit(.253)*(3.42*s);b=V((90.802,-22.358,8.353))+unit(.253)*(3.42*s)
  railing(m,a,b,1.035,True,'Steel');m.beam(a-Z*.287,b-Z*.287,.384,.541,'Cladding')
 for x in (-10.447,81.43):railing(m,(x,-17.344,8.347),(x,1.125,8.347),1.161,False,'Steel')
 for x in (8.421,37.825,66.921):
  m.box((x,-1.773,12.083),(12.614,5.63,.413),'Marine')
  m.box((x,-4.511,12.184),(12.68,.276,.221),'Cladding')
  m.box((x,-3.79,11.849),(9.91,.41,.081),'Interior light')
  m.box((x,-.876,8.374),(11.947,1.735,.136),'Concrete')
  m.box((x,-.737,10.258),(11.888,.297,3.813),'Office')
  for dx in (-5.652,5.652):
   m.cyl((x+dx,-4.132,10.312),.127,3.783,'Steel',10)
  for j in range(8):
   xx=x+(j-3.5)*1.451
   m.box((xx,-.945,9.992),(1.404,.099,3.127),'Window' if j%5 else 'Desk')
   m.box((xx-.683,-1.06,10.102),(.104,.142,3.732),'Steel')
   m.cyl((xx+(.417 if j%2==0 else -.417),-1.169,9.641),.023,1.09,'Steel')
   m.box((xx,-1.025,9.521),(1.42,.097,.059),'White')
  label('ROYAL  FESTIVAL  HALL',rfh(x,-4.675,12.013),.351,'Ivory',GCAFE,rot=(pi/2,0,RFA))
 # The river-facing arcade. The tenant names are location labels, not supplied logos.
 units=[(-7.83,11.921,'g i r a f f e','Cayenne','Inky'),(17.215,28.712,'LA   GAMBA','Canopy light','Lantern red'),(28.812,45.791,'PRET   A   MANGER','Ivory','Red cloth'),(45.915,57.95,'RIVERSIDE   KITCHEN','Lemon','Dusk'),(63.009,75.126,'S T R A D A','White','Marine'),(75.21,81.32,'wagamama','White','Rail')]
 for j,(l,r,title,letter,coat) in enumerate(units):
  mid=(l+r)/2;w=r-l
  shop(m,rfh(mid,-16.68,4.035),RFA,w,3.834,title,'Bistro',letter,coat,3.371,.691)
  m.reset(RFH,RFA)
  if stage>=11 and j in [0,1,2,3,4,5]:m.box((mid,-7.111,5.961),(w,1.856,3.862),'Marl')
  else:m.box((mid,-9.734,5.961),(w,7.097,3.862),'Marl')
  for x in [l+.083,r-.077]:
   m.box((x,-11.892,5.917),(.182,10.201,3.885),'Bistro')
  for x0,x1 in chain(grid(l+.15,r-.15,3 if w>14 else 2)):
   m.beam(((x0+x1)/2,-16.914,7.181),((x0+x1)/2,-19.813,6.736),x1-x0-.039,.076,coat)
   m.box(((x0+x1)/2,-19.826,6.647),(x1-x0,.09,.212),coat)
   m.box(((x0+x1)/2,-19.849,6.589),(x1-x0,.099,.026),'Canopy light')
   for x in (x0+.18,x1-.18):
    m.rod((x,-16.773,6.381),(x,-19.762,6.711),.032,'Steel')
    m.rod((x,-16.773,7.113),(x,-19.762,6.711),.032,'Bistro')
   m.box(((x0+x1)/2,-18.17,6.841),(x1-x0-.417,.077,.061),'Interior light')
   label(title,rfh((x0+x1)/2,-19.888,6.653),min(.162,(x1-x0)*1.353/len(title)),letter,GCAFE,rot=(pi/2,0,RFA))
  a0=lightarea('Café | under awning',rfh(mid,-18.481,6.741),rfh(mid,-19.33,4.43),w*22.43,'ffcf93',w*.96,.47)
  a0.data.spread=2.73
 m.finish('Riverside Terrace | change of level, shops and steps',GCAFE)
on_terrace()

