"""Revised boarding works in spindle coordinates. Underside, landing, threshold and
stair nosings use separate physical datums. The roof edge follows the south-bank LiDAR transect.
"""
def landing_13():
 m=Mesh()
 r=base_eye['orbit_m'];bed=4.015-EYE.z;deck=-r-1.111;walk=5.136-EYE.z
 # Concrete table over the ebb. Full-depth piles and a secondary return to the bank face.
 for y in grid(-27.565,27.565,8):
  for x in (-10.311,-3.71,4.731,11.24):
   m.cyl((x,y,bed-5.822),.698,9.542,'Damp',16)
   m.cyl((x,y,bed-1.861),.787,1.923,'Chassis',16)
   m.rod((x,y,bed-2.131),(x+2.88,y,bed-1.211),.221,'Steel')
 block=rect(-11.649,-28.57,14.511,28.57)
 m.prism(block,bed-1.509,bed-.315,'Granite')
 m.prism(block,bed-.34,bed,'Chassis','Pavement')
 for x in grid(-11.317,14.348,10):
  m.box((x,0,bed-1.524),(.287,56.86,.586),'Blue steel')
  for s in [-1,1]:m.box((x,28.586*s,bed-.765),(.339,.216,1.509),'Ivory')
 for z,ma in [(bed-1.539,'Rail'),(bed-.196,'Ivory')]:
  m.box((-11.651,0,z),(.252,57.217,.224),ma)
  for s in [-1,1]:m.box((1.433,28.585*s,z),(26.352,.281,.207),ma)
 railing(m,(-11.442,-28.381,bed),(-11.442,28.381,bed),1.121,False,'Ivory')
 for s in [-1,1]:
  railing(m,(-11.45,s*28.371,bed),(14.112,s*28.371,bed),1.122,False,'Ivory')
  for y in grid(5.321,27.305,6):
   m.box((14.314,s*y,walk-.72),(.422,.546,1.506),'Stone')
   m.beam((14.239,s*y,bed-1.47),(16.546,s*y,walk-.224),.498,.389,'Granite')
  m.box((14.489,s*16.91,walk-.791),(.536,23.433,1.733),'Slate')
  for y in grid(5.849,27.978,15):m.box((14.803,s*y,walk-.456),(.186,1.43,.93),'Stone')
 # Twin island landings and chamfered nosings at both ends of the cabin.
 for s in [1,-1]:
  x0,x1=(4.392,10.487) if s>0 else (-10.057,-4.392)
  for x in [x0+.217,x1-.197]:
   for y in grid(-13.071,13.071,6):
    m.box((x,y,(deck+bed)/2),(.293,.383,deck-bed),'Ivory')
    m.beam((x,y-.79,deck-.187),(x,y+.643,bed),.107,.107,'Steel')
   m.box((x,0,deck-.373),(.211,26.648,.54),'Enamel')
  m.box(((x1+x0)/2,0,deck-.235),(x1-x0,26.77,.324),'Ivory')
  m.box(((x1+x0)/2,0,deck-.059),(x1-x0,26.782,.118),'Anti-slip')
  m.box((4.246*s,0,deck-.094),(.596,25.913,.172),'Steel')
  for j in range(87):
   y=(j-43)*.294
   m.box((4.268*s,y,deck-.009),(.632,.284,.023),'Anti-slip')
   m.box((4.521*s,y,deck+.005),(.076,.261,.008),'Warning')
  for x in grid(x0+.231,x1-.219,28):m.box((x,0,deck+.001),(.008,26.318,.006),'Steel')
  for y in grid(-13.271,13.271,24):m.box(((x0+x1)/2,y,deck+.002),(x1-x0-.187,.013,.008),'Chassis')
  if s<0:railing(m,(x0+.088,-13.254,deck),(x0+.088,13.254,deck),1.163,False,'Ivory')
  for sign in [-1,1]:
   railing(m,(s*4.618,sign*11.317,deck),(s*4.618,sign*13.239,deck),1.105,False,'Ivory')
   railing(m,(x0+.075,sign*13.246,deck),(x1-.076,sign*13.246,deck),1.105,False,'Ivory')
   if s>0:
    railing(m,(10.359,sign*5.201,deck),(10.359,sign*13.239,deck),1.121,False,'Ivory')
    for y in grid(1.54,10.724,4):
     m.cyl((5.388,sign*y,deck+.512),.034,1.032,'Nickel')
     m.cyl((5.388,sign*y,deck+.046),.184,.067,'Steel')
     m.cyl((5.388,sign*y,deck+.993),.069,.098,'Post blue')
    m.box((5.388,sign*6.132,deck+.993),(.02,9.204,.067),'Post blue')
    m.box((6.167,sign*1.896,deck+.494),(.089,.432,1.036),'Ivory')
    m.box((6.167,sign*1.897,deck+1.09),(.211,.419,.157),'Black')
    m.box((6.281,sign*1.896,deck+1.092),(.021,.229,.081),'Destination')
 # A river-side service stair is independent of the passenger route.
 for i in range(18):
  y=-13.54-i*.282;h=deck-i*(deck-bed)/18
  m.box((-6.179,y,h-.086),(1.814,.285,.172),'Chassis')
  m.box((-6.179,y-.109,h-.005),(1.802,.031,.011),'Warning')
 for x in [-5.26,-7.066]:
  a=V((x,-13.488,deck));b=V((x,-18.516,bed))
  m.beam(a-Z*.125,b-Z*.125,.161,.213,'Steel')
  for t in seq(6):
   at=a.lerp(b,t)
   m.rod(at-Z*.121,at+Z*.974,.041,'Ivory')
  m.rod(a+Z*.966,b+Z*.966,.04,'Ivory')
 # Short, stone-faced return to the granite promenade.
 step=(deck-walk)/13
 for j in range(13):
  x=10.624+j*.359;h=deck-j*step
  m.box((x,0,h-.128),(.364,10.253,.256),'Portland')
  m.box((x+.147,0,h-.008),(.066,10.217,.013),'Ivory')
  for y in (-4.751,4.751):m.box((x+.081,y,h-.033),(.181,.498,.062),'Warning')
 for y in [-5.123,-1.724,1.724,5.123]:
  a=V((10.513,y,deck));b=V((15.159,y,walk))
  m.beam(a-Z*.284,b-Z*.284,.238,.328,'Steel')
  for t in seq(5):
   at=a.lerp(b,t)
   m.rod(at-Z*.285,at+Z*1.039,.039,'Nickel')
  for z in (.598,1.046):m.rod(a+Z*z,b+Z*z,.037,'Nickel')
 # The inboard canopy stops short of the running gear. Its separate leaves remain translucent.
 for a,b,limit in [(-13.207,-5.149,13.471),(-5.145,5.145,15.217),(5.149,13.207,13.471)]:
  x0=5.289
  def roof(x,y):return V((x,y,10.328-EYE.z+.178*(x-9.72)/(limit-x0)-.062*((x-limit)/(limit-x0))**2))
  for x in grid(x0,limit,6):
   m.beam(roof(x,a),roof(x,b),.069,.086,'Nickel')
  for y in grid(a,b,6):
   m.beam(roof(x0,y),roof(limit,y),.096,.132,'Ivory')
   if y<b-.02:
    y1=y+(b-a)/6
    m.face([roof(x0,y),roof(limit,y),roof(limit,y1),roof(x0,y1)],'Toughened • roofs')
   if y>=a+.201 and y<=b-.201:
    m.beam(roof(5.761,y)-Z*.079,roof(10.135,y)-Z*.079,.104,.018,'Pod LED')
  for y in [a,b]:
   for x in [5.823,10.277,13.101]:
    foot=deck if x<10.4 else bed
    m.rod((x,y,foot-.051),roof(x,y),.097,'Enamel',12)
    m.rod((x,y,roof(x,y).z-.984),roof(x-.469 if x>12 else x+.84,y),.063,'Ivory',7)
 # Standard / fast-track split and stanchions. The foreground handrails use the old queue spacing.
 for s in [-1,1]:
  for y in [s*5.145,s*10.126]:
   m.cyl((20.198,y,walk+2.173),.119,4.395,'Stanchion')
  m.box((20.213,s*7.627,walk+3.945),(.489,5.177,.717),'Post blue')
  m.box((20.201,s*7.627,walk+3.532),(.411,5.047,.071),'Pod LED')
  label('FAST TRACK' if s<0 else 'STANDARD',(20.469,s*7.628,walk+3.97),.415,'Ivory',GD,rot=(pi/2,0,pi/2),parent=base_eye)
  for y in [2.63,4.45]:
   x=21.746
   m.box((x,y*s,walk+.568),(.911,.219,1.163),'Nickel')
   m.box((x,y*s,walk+1.194),(.939,.202,.071),'Inky')
   m.box((x+.371,y*s,walk+1.249),(.138,.138,.037),'Destination')
  m.box((20.168,s*5.199,walk+2.471),(.269,.309,4.961),'Ivory')
  m.rod((20.168,s*5.199,walk+4.14),(15.084,s*5.139,walk+5.194),.085,'Enamel')
  m.rod((19.973,s*5.199,walk+3.031),(14.108,s*5.139,walk+5.194),.079,'Enamel')
 for j in range(6):
  x=21.809+j*1.06
  for y in grid(-10.1,10.1,7):
   m.cyl((x,y,walk+.524),.033,1.092,'Nickel')
   m.cyl((x,y,walk),.19,.048,'Chassis')
   m.cyl((x,y,walk+1.026),.053,.129,'Post blue')
  m.box((x,0,walk+1.039),(.017,20.212,.059),'Post blue')
 m.box((20.17,0,walk+4.235),(.423,10.65,1.239),'Post blue')
 label('L O N D O N    E Y E',(20.405,0,walk+4.239),.844,'Pod LED',GD,rot=(pi/2,0,pi/2),parent=base_eye)
 m.finish('Waterloo plinth | lower pier • two aprons and glass canopy',GD,parent=base_eye)
landing_13()
