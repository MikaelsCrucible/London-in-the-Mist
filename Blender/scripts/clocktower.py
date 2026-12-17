GW='50   WESTMINSTER'
GT=GW+'/51   Elizabeth • dial works'
def dial():
 m=Mesh()
 m.box((0,0,0),(8.18,.42,8.25),'Ashlar')
 for k in [-1,1]:
  for j in range(3):
   r=3.77+.15*j;t=.078+.024*j;y=-.24-j*.052
   m.box((0,y,k*r),(2*r,.14,t),'Gilt' if j!=1 else 'Recess')
   m.box((k*r,y,0),(t,.14,2*r),'Gilt' if j!=1 else 'Recess')
  for l in [-1,1]:
   for a in [0,pi/2,pi,pi*1.5]:
    m.hoop((k*3.21+cos(a)*.237,-.317,l*3.21+sin(a)*.237),.199,.037,'Gilt',Y,16)
   m.hoop((k*3.2,-.271,l*3.2),.515,.06,'Gilt',Y,24)
   m.ell((k*3.2,-.313,l*3.2),(.144,.105,.144),'Blue steel')
   for j in [-1,1]:
    x,z=3.27+.38*j,3.27-.38*j
    m.path([(k*x,-.29,l*z),(k*(x+j*.21),-.31,l*(z-j*.43)),(k*(x+j*.22),-.32,l*(z-j*.81))],.034,'Gilt')
 m.rod((0,-.21,0),(0,-.264,0),3.51,'Opal',128)
 for r,t,mat in [(3.71,.082,'Carving'),(3.607,.063,'Gilt'),(3.48,.062,'Blue steel'),(3.31,.032,'Blue steel'),(3.04,.042,'Blue steel'),(2.45,.045,'Blue steel'),(2.18,.041,'Blue steel'),(2.05,.033,'Gilt'),(1.96,.038,'Blue steel'),(.71,.035,'Gilt'),(.34,.03,'Blue steel')]:
  m.hoop((0,-.287,0),r,t,mat,Y,96,8)
 def d(a,r,y=-.296):return V((sin(a)*r,y,cos(a)*r))
 for i,a in enumerate(ring(60)):
  m.rod(d(a,3.03),d(a,3.456),.041 if i%5==0 else .025,'Blue steel',6)
  m.rod(d(a,3.44),d(a,3.51),.04,'Gilt',6)
  if not i%5:m.rod(d(a,1.96),d(a,2.46),.03,'Blue steel',6)
  if not i%3:
   m.path([d(a,.34),d(a+.165,.78),d(a,1.16),d(a-.126,1.62),d(a,1.96)],.019,'Gilt',5)
   m.path([d(a,.34),d(a-.165,.78),d(a,1.16),d(a+.126,1.62),d(a,1.96)],.018,'Traceries',5)
 # individual cast Roman symbols on a radial baseline
 for a,roman in zip(ring(12),['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
  for j,ch in enumerate(roman):
   widths=[.183 if c=='I' else .273 for c in roman]
   angle0=a+(sum(widths[:j])+widths[j]*.5-sum(widths)*.5)/2.764
   def stroke(x,z):return d(angle0+x/2.78,z,-.32)
   for z in (2.481,3.011):m.rod(stroke(-.095,z),stroke(.095,z),.022,'Blue steel',6)
   for a1,a2 in ([(0,0)] if ch=='I' else [(-.116,.112),(.119,-.109)] if ch=='X' else [(-.121,0),(.121,0)]):
    m.rod(stroke(a1,3.013),stroke(a2,2.47),.042,'Blue steel',8)
 for a,r,y,sz in ([] if stage>=10 else [(radians(16*30+38*.5),2.15,-.435,.087),(radians(38*6),3.23,-.524,.057)]):
  m.rod(d(a,-.56,y),d(a,r,y),sz,'Blue steel',10,.038)
  u=d(a+pi/2,1,0)
  m.add([d(a,ri,y)+u*w*sz for ri,w in [(-.86,0),(-.51,1.55),(.41,.83),(r*.7,1.42),(r,0),(r*.7,-1.42),(.41,-.83),(-.51,-1.55)]],[range(8)],'Blue steel')
  for sign in (-1,1):m.path([d(a,r*.68,y),d(a,r*.79,y)+u*sign*.138,d(a,r*.893,y)],.03,'Blue steel')
 m.rod((0,-.25,0),(0,-.63,0),.212,'Blue steel',24);m.ell((0,-.64,0),(.074,.055,.074),'Gilt')
 return m
def elizabeth():
 base=ob('Elizabeth Tower • 96.3 m',None,GT,BEN,BA);base['clock_time']='16:38'
 m=Mesh()
 for lo,hi,w,ma in [(-1,1.89,12.65,'Stone'),(1.89,48.75,11.68,'Lime'),(48.75,51.32,12.04,'Ashlar'),(51.32,60.28,11.96,'Ashlar'),(60.28,64.25,10.48,'Recess'),(70.37,75.28,6.43,'Inky')]:
  m.box((0,0,(lo+hi)/2),(w,w,hi-lo),ma)
 for x in (-1,1):
  for y in (-1,1):
   m.cyl((x*5.49,y*5.49,25.01),.894,47.11,'Ashlar',8,s=False,phase=pi/8)
   m.cyl((x*5.43,y*5.43,54.67),.872,11.61,'Ashlar',8,s=False,phase=pi/8)
   for a in ring(8,pi/8):
    p=V((x*5.49,y*5.49,30))+unit(a)*.878
    m.cyl(p,.064,59,'Carving',6)
   spire(m,(x*5.46,y*5.46,59.6),.57,4.61,'Ashlar',8,'Carving',2)
   spire(m,(x*5.06,y*5.06,63.6),.264,3.55,'Gilt',6,'Gilt')
   spire(m,(x*3.27,y*3.27,74.88),.183,4.05,'Gilt',6,'Gilt')
 for z,w in [(1.82,12.44),(9.86,12.16),(18.57,12.28),(28.46,12.14),(38.21,12.15),(48.59,12.52),(51.32,12.69),(60.25,12.61),(64.05,11.64),(70.47,7.35),(75.23,7.09)]:
  for i in range(3):
   width=w+i*.164
   m.box((0,0,z+i*.124-.12),(width,width,[.22,.084,.09][i]),['Recess','Carving','Traceries'][i] if z<64 else ['Blue steel','Gilt','Bronze'][i])
 m.finish('Tower shaft • buttresses & string courses',GT,parent=base)
 m=Mesh()
 for a in ring(4):
  m.reset(-unit(a+pi/2)*5.84,a)
  for j in range(-4,5):
   x=j*1.046
   m.box((x,-.073,24.85),(.37,.26,47.59),'Ashlar')
   for k in [-1,1]:m.cyl((x+k*.149,-.237,24.85),.049,47.46,'Carving',7)
   for z in [9.71,18.4,28.35,38.11,48.47]:
    m.box((x,-.247,z),(.576,.48,.18),'Ashlar')
    m.cyl((x,-.245,z-.28),.22,.41,'Carving',8,.333,s=False)
  for j in range(8):
   x=(j-3.5)*1.046
   for row,(lo,hi) in enumerate([(2.4,9.74),(10.22,18.44),(18.96,28.35),(28.82,38.01),(38.59,48.47)]):
    lancet(m,x,-.051,lo+.68,.52,hi-lo-2.21,'Inky' if j in (1,2,5,6) else 'Recess','Ashlar',0,.078)
    quatre(m,x,-.141,hi-.79,.255,.035,'Carving')
    m.box((x,-.069,lo+.31),(.69,.145,.083),'Carving')
    m.box((x,-.037,hi-1.319),(.59,.15,.109),'Ashlar')
   lancet(m,x,-.28,49.07,.772,1.89,'Inky' if j%2 else 'Recess','Carving',1,.062,1)
   spire(m,(x+.48,-.39,48.86),.147,2.44,'Carving',6,'Traceries',0)
  for s in [-1,1]:
   m.cyl((s*4.07,-.627,56.35),.174,9.66,'Carving')
   for j in range(4):m.cyl((s*(4.32+j*.218),-.35,55.78),.078,8.15,'Carving',8)
   spire(m,(s*4.076,-.635,59.98),.283,2.712,'Carving',8,'Gilt',2)
  for x in ([] if stage>=10 else grid(-3.57,3.57,8)):
   m.box((x,-.427,60.095),(.861,.186,.65),'Opal')
   m.box((x,-.535,60.095),(.199,.026,.65),'Red')
   m.box((x,-.535,60.095),(.856,.026,.159),'Red')
   m.path([(x-.41,-.52,60.53),(x,-.52,61.14),(x+.41,-.52,60.53)],.055,'Gilt')
   m.cyl((x,-.49,61.12),.057,.36,'Gilt',6)
  belfry(m,a,10.49,60.86,8,2.99,.53)
  belfry(m,a,6.43,70.619,6,4.21,.43)
  m.reset(-unit(a+pi/2)*3.21,a)
  for x in grid(-3.12,3.12,6):
   m.cyl((x,-.22,73),.083,4.59,'Gilt',8)
   quatre(m,x,-.289,74.51,.281,.041,'Gilt')
  for z,w in [(64.18,5.64),(70.65,3.64),(75.39,3.49)]:
   m.reset(-unit(a+pi/2)*w,a)
   for x in grid(-w,w,int(w*4)):
    m.box((x,0,z+.23),(.035,.035,.54),'Gilt')
    m.cyl((x,0,z-.214),.126,.231,'Gilt',6,.174)
   m.box((0,0,z+.383),(2*w,.053,.042),'Gilt')
 m.finish('Perpendicular masonry • tracery, iron & crowns',GT,parent=base)
 m=Mesh()
 for lo,hi,w,w2 in [(64.1,70.55,11.18,6.45),(75.36,80.3,6.73,4.14),(80.3,86.7,4.14,1.57),(86.7,91.31,1.57,.529)]:
  pyramid(m,0,0,lo,hi,w,w,w2,w2,'Roof lead')
  for a in ring(4):
   m.reset((0,0,0),a)
   for j,x in enumerate(grid(-.5,.5,16)):
    m.rod((x*w,-w*.5,lo),(x*w2,-w2*.5,hi),.052 if j%16==0 else .022,'Gilt' if not j%16 else 'Steel',6)
   for u in grid(.04,.93,7):
    z=lerp(lo,hi,u);h=lerp(w,w2,u)/2
    m.box((0,-h,z),(h*2,.062,.045),'Bronze')
  m.reset()
 for a in ring(4):
  m.reset((0,0,0),a)
  for row,(z,d,n) in enumerate([(65.31,5.32,4),(67.51,4.45,3),(77.07,3.094,3),(79,2.57,2),(81.65,1.82,1)]):
   for j in range(n):
    x=(j-(n-1)/2)*(2.07 if row<2 else 1.61)
    m.box((x,-d+.42,z),(.571,1,.792),'Rail')
    m.box((x,-d-.113,z),(.354,.064,.59),'Black')
    m.path([(x-.41,-d-.27,z+.25),(x,-d-.28,z+.88),(x+.41,-d-.27,z+.25)],.062,'Gilt')
    spire(m,(x,-d-.27,z+.67),.086,.856,'Gilt',5,'Gilt',0)
 m.reset();m.cyl((0,0,93.64),.116,5.29,'Gilt',12,.053)
 for z,r in [(91.32,.58),(91.73,.4),(93.28,.18),(94.849,.25),(96.139,.16)]:m.ell((0,0,z),(r,r,r),'Gilt')
 for a in ring(4):
  m.rod(Z*94.36,Z*94.18+unit(a)*.773,.06,'Gilt')
  m.ell(Z*94.18+unit(a)*.773,(.113,.113,.178),'Gilt')
 m.finish('Two-stage roof • Ayrton lantern & gilt vane',GT,parent=base)
 d=dial()
 for i,a in enumerate(ring(4)):
  p=-unit(a+pi/2)*6.117+Z*55.63
  if not i:proto=d.finish('Dial • 7 m • south',GT,p,a,base);proto.asset_mark()
  else:clone(proto,GT,p,a,parent=base)
  if stage<10:label('DOMINE  SALVAM  FAC  REGINAM  NOSTRAM  VICTORIAM  PRIMAM',p-Z*4.073-unit(a+pi/2)*.41,.172,'Gilt',GT,rot=(pi/2,0,a),parent=base)
elizabeth()
log('Elizabeth • four dials')

