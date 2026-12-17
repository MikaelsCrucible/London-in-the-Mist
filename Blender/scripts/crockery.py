"""Working details for a tap counter, a local pastry case and stemware."""
def salver(m,x,y,z,r,rd):
 m.cyl((x,y,z+.025),r,.051,'Bone china',24,r*1.081)
 m.hoop((x,y,z+.059),r*1.063,.009,'Vellum',Z,24)
 for j in range(12):
  a=tau*j/12;t=rd.uniform(.061,.899)
  q=V((x+cos(a)*r*t,y+sin(a)*r*t,z+.088+.062*(1-t)))
  m.ell(q,(.041,.046,.038),'Seville' if j%4 else 'Goldleaf',9,6)
  m.rod(q+Z*.035,q+Z*.043,.004,'Spruce',5)
  if not j%3:leaf(m,q+Z*.039,unit(a)*.062+Z*.016,unit(a+pi*.5)*.032,'Spruce',True)
def coffee_accessories(m,x0,x1,y,z,rd):
 # Scales, spout, steam wand, drip grid and stacked cups.
 x=x1-.69
 m.box((x,y-.167,z+1.077),(.806,.513,.041),'Steel')
 m.box((x,y-.14,z+1.083),(.724,.415,.038),'Grip')
 for v in grid(-.342,.34,20):
  m.box((x+v,y-.168,z+1.106),(.017,.355,.009),'Nickel')
 for u in (-1,1):
  m.cyl((x+u*.311,y-.321,z+1.404),.025,.073,'Patent' if 'Patent' in mats else 'Grip',8)
  m.path([(x+u*.361,y-.221,z+1.382),(x+u*.374,y-.366,z+1.332),(x+u*.393,y-.394,z+1.157)],.009,'Steel',6)
  m.hoop((x+u*.349,y-.332,z+1.472),.052,.008,'Black label',Y,14)
  m.rod((x+u*.349,y-.317,z+1.474),(x+u*.349,y-.332,z+1.474),.049,'White',14)
  m.rod((x+u*.349,y-.351,z+1.475),(x+u*.357,y-.352,z+1.504),.003,'Grip',6)
 for xx in [-.226,.007,.222]:
  for k in range(3):m.hoop((x+xx+.053,y+.144,z+1.593+.061*k),.028,.007,'Ivory',Y,11,5)
  m.hoop((x+xx+.054,y-.197,z+1.155),.027,.006,'Ivory',Y,13,5)
  for k in [-1,1]:m.ell((x+xx+k*.047,y-.332,z+1.421),(.011,.006,.011),'Fired tile' if k>0 else 'Bordeaux',9,5)
 m.box((x,y+.006,z+1.557),(.79,.37,.034),'Steel')
 m.rod((x-.344,y-.209,z+1.566),(x+.344,y-.209,z+1.566),.011,'Nickel')
 # Ground coffee grinder to the left of the machine.
 if x1-x0>2.452:
  x=x1-1.417
  m.cyl((x,y,z+1.226),.107,.322,'Fired tile',14,.098)
  m.cyl((x,y,z+1.391),.121,.046,'Steel',14)
  m.cyl((x,y,z+1.521),.076,.244,'Roast',14,.169)
  m.cyl((x,y,z+1.671),.179,.051,'Black label',14)
  m.rod((x,y,z+1.331),(x,y-.162,z+1.217),.038,'Nickel',11)
  m.box((x,y-.151,z+1.106),(.161,.171,.038),'Black label')
def cakes(m,x,y,z,rd):
 m.box((x,y,z+.039),(.933,.579,.078),'Teak')
 for k in [0,.298,.572]:
  m.box((x,y,z+k+.077),(.912,.551,.024),'Nickel')
  m.box((x,y-.256,z+k+.089),(.904,.038,.013),'Interior light')
 for s in (-1,1):
  for t in (-1,1):
   m.box((x+s*.441,y+t*.261,z+.352),(.018,.036,.597),'Tarnished copper')
  m.face([(x+s*.436,y+y0,z+zz) for y0,zz in [(-.244,.08),(.244,.08),(.244,.621),(-.244,.621)]],'Plate • shop')
 m.face([(x+u,y-.25,z+k) for u,k in [(-.426,.114),(.426,.114),(.426,.624),(-.426,.624)]],'Plate • shop')
 for j in range(2):
  for k in range(3):
   xx=x+(k-1)*.261;yy=y+rd.uniform(-.04,.04);zz=z+.091+j*.298
   m.cyl((xx,yy,zz+.01),.126,.018,'Bone china',14)
   for i,col in enumerate(['Old oak','Vellum','Grounds','Vellum' if (k+j)%2==0 else 'Roast']):
    m.cyl((xx,yy,zz+.035+i*.028),.104,.029,col,16)
   for a in ring(7):m.ell((xx+.071*cos(a),yy+.071*sin(a),zz+.134),(.021,.021,.02),'Bordeaux' if j==0 else 'Ivory',8,4)
   m.box((xx,yy-.171,zz+.044),(.149,.023,.068),'Chalkboard')
   m.box((xx,yy-.187,zz+.047),(.109,.007,.008),'Vellum')
def stemware(m,x,y,z,up):
 m.cyl((x,y,z+.009*up),.047,.009,'Laminated',11)
 m.rod((x,y,z+.011*up),(x,y,z+.113*up),.006,'Laminated',7)
 rings=[(.104,.009),(.122,.041),(.148,.053),(.178,.057),(.232,.042)]
 for (a,r),(b,s) in chain(rings):
  m.rod((x,y,z+up*a),(x,y,z+up*b),r,'Plate • shop',11,s,caps=False)
 m.hoop((x,y,z+.233*up),.043,.002,'Ivory',Z,13,4)
def bar_details(m,p,a,x0,x1,y,z,rd,group):
 base=z+1.069
 mid=(x0+x1)*.5
 salver(m,mid-.041,y-.219,base,.183,rd)
 for x in grid(x0+.141,x0+.765,4):stemware(m,x,y-.244,base,1)
 # A rack of upside-down wine glasses. Only spans the counter itself.
 for x in [x0+.199,x1-.221]:
  m.rod((x,y+.55,2.354),(x,y+.55,3.554),.019,'Bronze',7)
 for dy in [-.051,.051]:m.rod((x0,y+.55+dy,2.343),(x1,y+.55+dy,2.343),.018,'Gold',8)
 for xx in grid(x0+.327,x1-.379,max(3,round((x1-x0-.62)/.185))):
  if .13<rd.random():stemware(m,xx,y+.55,2.351,-1)
 # Stool and foot rail.
 for u in grid(x0+.383,x1-.271,max(2,round((x1-x0)/1.291))):
  v=y-.932
  m.cyl((u,v,.866),.188,.097,'Hearth',18,.194)
  m.cyl((u,v,.796),.163,.066,'Teak',16)
  for q in ring(4,.274):m.rod(V((u,v,.774))+unit(q)*.127,V((u,v,.091))+unit(q)*.237,.029,'Old oak',8)
  m.hoop((u,v,.31),.197,.014,'Tarnished copper',Z,18,6)
 # A bottle apron and a small till.
 m.box((x0+1.061,y-.073,base+.077),(.296,.217,.068),'Grip')
 m.box((x0+1.061,y-.034,base+.178),(.083,.121,.18),'Bronze')
 m.box((x0+1.061,y-.061,base+.309),(.379,.047,.243),'Black label')
 m.box((x0+1.061,y-.089,base+.309),(.339,.021,.189),'Desk')
 cafelabel('LA GAMBA',p,a,x0+1.061,y-.111,base+.313,.036,'White',group)
 # Two steel ice buckets at the service end.
 for dx in [-1.848,-2.164]:
  x=x1+dx
  m.cyl((x,y-.051,base+.109),.106,.214,'Nickel',18,.124)
  m.hoop((x,y-.051,base+.221),.123,.011,'Steel',Z,16)
  m.cyl((x,y-.051,base+.222),.102,.017,'Plate • shop',16)
  bottles.set(local(p,a,x,y-.052,base+.091),a,2)
