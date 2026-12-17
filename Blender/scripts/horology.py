# Separate cast hands and tracery. Motion at 24 fps, 16 h 38 local art direction.
def clockworks():
 base=B.objects['Elizabeth Tower • 96.3 m']
 for k,h,r,me in [('New gilt','efb844',.277,.751),('Dial gold','b47b29',.327,.644),('Prussian','13315b',.227,.356),('Face stone','c6ac7a',.637,.066)]:
  material(k,h,r,me)
 m=Mesh()
 for s in [-1,1]:
  for q in [-1,1]:
   # the openwork spandrels
   pts=[(s*3.792,-.281,q*3.792),(s*3.792,-.281,q*.552)]
   pts.extend([(s*3.755*cos(t),-.286,q*3.755*sin(t)) for t in grid(.138,pi/2-.138,19)])
   pts.append((s*.553,-.281,q*3.792));m.face(pts,'Dial gold')
   p=V((s*3.142,-.396,q*3.142))
   for r in [.478,.519,.579]:m.hoop(p,r,.024,'New gilt',Y,29,6)
   m.rod(p-Y*.039,p+Y*.016,.421,'Recess',24)
   for a in ring(5,pi*.5):
    d=V((cos(a),0,sin(a)));u=V((-sin(a),0,cos(a)))
    v=p+d*.224-Y*.062
    m.hoop(v,.151,.027,'New gilt',Y,16,5)
    m.rod(v+Y*.025,v-Y*.029,.123,'Prussian',12)
    m.path([v+u*.093,v+d*.082,v-u*.068,v-d*.062,v+u*.078],.016,'Gilt',5)
   m.ell(p-Y*.121,(.132,.043,.132),'New gilt',11,6)
   for k in range(2):
    for j in range(4):
     x=.876+.451*j;z=3.652-.23*j*j/7;rc=.084+.051*j
     def crosspt(x,y,z):return (s*(x if k else z),y,q*(z if k else x))
     m.hoop(crosspt(x,-.363,z),rc,.023,'New gilt',Y,15,6)
     m.path([crosspt(x+rc*cos(u)*(.92-u*.042),-.387,z+rc*sin(u)*(.92-u*.042)) for u in grid(0,tau*2,26)],.013,'Gilt',5)
   for j in grid(-3.977,3.977,42):
    if s==1:m.ell((j,-.423,q*3.897),(.057,.037,.053),'New gilt',7,4)
    if q==1:m.ell((s*3.891,-.429,j),(.053,.037,.058),'New gilt',7,4)
 for j in range(60):
  a=j*tau/60
  def pt(a,r,y):return V((sin(a)*r,y,cos(a)*r))
  for u in [-.014,.014]:
   m.rod(pt(a+u,3.104,-.316),pt(a+u,3.453,-.316),.011,'Prussian',5)
  if not j%5:
   for s in [-1,1]:
    m.path([pt(a+s*.024,3.166,-.353),pt(a,3.096,-.353),pt(a-s*.032,3.132,-.353)],.022,'Prussian',5)
    m.rod(pt(a+s*.016,1.952,-.329),pt(a+s*.016,2.381,-.329),.021,'Prussian',6)
   m.ell(pt(a,3.278,-.34),(.044,.039,.044),'Prussian',9,5)
  else:
   m.ell(pt(a,3.334,-.337),(.025,.025,.025),'Blue steel',7,4)
  m.ell(pt(a,3.682,-.37),(.058,.032,.058),'New gilt',8,5)
 for j in range(12):
  a=j*tau/12
  m.path([pt(a,.716,-.351),pt(a+.093,.986,-.351),pt(a+.217,1.345,-.351),pt(a+.179,1.612,-.351),pt(a,1.938,-.351)],.012,'New gilt',5)
  m.path([pt(a,.716,-.351),pt(a-.093,.986,-.351),pt(a-.217,1.345,-.351),pt(a-.179,1.612,-.351),pt(a,1.938,-.351)],.012,'New gilt',5)
 for s in [-1,1]:
  for j in range(6):
   z=(j-2.5)*1.506
   x=s*4.836
   for xx in [x-.206,x+.206]:
    m.path([(xx,-.507,z-.494),(xx+.199,-.512,z-.16),(xx,-.512,z+.426),(xx-.199,-.512,z-.16),(xx,-.507,z-.494)],.041,'Carving',6)
    m.hoop((xx,-.512,z-.111),.145,.028,'Face stone',Y,12,6)
   m.box((x,-.418,z-.643),(1.16,.16,.139),'Face stone')
   m.box((x,-.489,z-.536),(1.199,.22,.064),'Carving')
  for j in range(9):
   x=(j-4)*1.033
   if s<0:
    m.box((x,-.377,-4.28),(.947,.325,.151),'New gilt')
    m.path([(x-.48,-.428,-4.41),(x,-.491,-4.572),(x+.48,-.428,-4.41)],.032,'Gilt',6)
    m.cyl((x,-.473,-4.623),.109,.259,'Carving',8,.031)
   else:
    m.box((x,-.483,4.229),(.923,.198,.113),'New gilt')
    for u in [-.38,.38]:m.cyl((x+u,-.46,4.669),.029,.682,'New gilt',6)
 deco=m.finish('Elizabeth • gilded spandrels',parts)
 hands=[]
 for minutes in [0,1]:
  r=3.295 if minutes else 2.016;y=-.036
  m=Mesh();ma='Prussian';sz=.071 if minutes else .099
  m.rod((0,0,-.726),(0,0,r),sz,ma,12,.028)
  m.rod((0,.04,0),(0,-.09,0),.176,ma,24)
  m.hoop((0,-.09,0),.119,.02,'New gilt',Y,18,6)
  m.ell((0,0,-.579),(.109,.071,.228),ma,13,7)
  for s in [-1,1]:
   m.path([(0,y,-.872),(.084*s,y,-.619),(0,y,-.33)],.031,ma,6)
   m.path([(0,y,r*.472),(.083*s,y,r*.522),(.139*s,y,r*.655),(.11*s,y,r*.737),(0,y,r*.882)],.034,ma,6)
   m.path([(0,y,r*.774),(.122*s,y,r*.8),(0,y,r*.96)],.027,ma,6)
   m.path([(0,y,r*.606),(.151*s,y,r*.624),(.172*s,y,r*.689)],.023,ma,6)
  m.ell((0,y,r*.706),(.088,.036,.229),'Prussian',12,6)
  hands.append(m.finish('Minute pointer' if minutes else 'Hour pointer',parts))
 for i,a in enumerate(ring(4)):
  p=-unit(a+pi/2)*6.117+Z*55.63
  clone(deco,GT,p,a,parent=base)
  for j,o in enumerate(hands):
   h=clone(o,GT,p-unit(a+pi/2)*(.506+.147*j),a,parent=base)
   angle0=radians(38*6 if j else 4*30+38*.5);rate=tau/((3600 if j else 43200)*24)
   tween(h,'rotation_euler',[(1,(0,angle0,a)),(1585,(0,angle0+1584*rate,a))])
clockworks()

