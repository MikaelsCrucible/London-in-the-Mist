"""Waterloo station roofscape. Nine transverse ridges from the 1 m DSM along a N 39.5° E transect.
The western terminal is a separate varying-width, curved train shed. Exterior and skyline LOD.
"""
def waterloo_roofs():
 gp='60   SOUTH BANK/67   Waterloo station'
 g=buildings[4245075][1].simplify(.686)
 m=Mesh();rd=Random(7821)
 material('Train shed • daylight','8e999d',.29,.16,.112,'eedec1')
 material('Train shed • patina','536774',.352,.324)
 # Integrated viaduct and platforms are produced by trainfan.py
 p=V((447.4,-178.5,0));a=.881;d=unit(a);w=Z.cross(d)
 localg=Polygon([((vec(q)-p).dot(d),(vec(q)-p).dot(w)) for q in g.exterior.coords]).buffer(0)
 m.reset(p,a)
 main=localg.intersection(rect(11.447,-151.351,174.706,8.181))
 if not main.is_empty:
  m.prism(main,23.005,23.532,'Dark glass','Vent')
  for edge in polys(main):
   for start,end in chain(list(edge.exterior.coords)):
    nrun=max(1,round(math.dist(start,end)/6.))
    for j in range(nrun):
     x,y=vec(start).lerp(vec(end),j/nrun)[:2]
     m.cyl((x,y,17.626),.236,11.681,'Rail',8)
    m.beam(vec(start)+Z*22.635,vec(end)+Z*22.635,.537,.993,'Alloy')
  for j in range(9):
   x=11.447+j*18.14
   def height(u,v):return 24.368+4.946*(1.-abs((u-x)/9.07-1.))
   for t in [-1,1]:
    a1=x+9.07+9.07*min(t,0);b=a1+9.07
    cap=main.intersection(rect(a1,-155,b,9))
    if cap.is_empty:continue
    m.prism(cap,23.491,height,'Alloy','Train shed • daylight' if t<0 else 'Steel')
    for z in grid(-151,7.5,66):
     if not main.contains(Point((a1+b)*.5,z)):continue
     m.beam((a1,z,height(a1,z)+.027),(b,z,height(b,z)+.027),.108,.117,'Rail')
   for v in grid(-142,1.516,8):
    if main.contains(Point(x+9.07,v)):
     m.box((x+9.07,v,29.373),(.703,17.78,.339),'Train shed • patina')
     m.box((x+9.07,v,29.663),(.191,17.86,.399),'Alloy')
 # Terminal front and concourse, including wing blocks along the return.
 for q in polys(localg.intersection(rect(163.43,-221,276.14,70))):
  if q.area<15:continue
  m.prism(q,11.684,26.849,'Lime','Roof lead')
  m.prism(q.buffer(.281,join_style=2),26.681,27.312,'Portland','Slate')
  for aa,bb in chain(list(orient(q).exterior.coords)):
   e=vec(bb)-vec(aa)
   if e.length<2:continue
   m.reset(p+aa[0]*d+aa[1]*w,a+angle(e))
   num=max(1,round(e.length/3.809))
   for j in range(num):
    x=e.length*(j+.5)/num
    for z in (18.334,22.409):m.box((x,-.143,z),(1.76,.369,2.931),'Window')
    m.box((x-e.length*.5/num,-.27,21.511),(.703,.736,10.883),'Portland')
   m.reset(p,a)
 # West-side arcs follow the continuously narrowing western train paths.
 m.reset()
 key=[(-416.6,398.514,433.1,20.861),(-294.,396.77,435.97,21.673),(-225.,395.12,436.76,23.141),(-188.,394.91,444.29,24.291),(-150.,402.51,453.94,25.184),(-114.,415.96,470.,25.124),(-84.,432.13,489.2,25.57),(-53.,454.111,519.23,26.44),(-20.,478.5,539.3,30.152)]
 yy,xx,rr,zz=np.asarray(key).T
 def arch(k,y):
  x=float(np.interp(y,yy,xx));r=float(np.interp(y,yy,rr));z=float(np.interp(y,yy,zz))
  return V((x+k*(r-x),y,16.276+(z-16.276)*max(0.,1.-abs(k*1.424-.652)**2*1.717)))
 for j,(a1,b) in enumerate(chain(grid(-416.6,-20.,36))):
  for k,k2 in chain(grid(0.,1.,16)):
   q,r,s,t=arch(k,a1),arch(k2,a1),arch(k2,b),arch(k,b)
   m.face([q,r,s,t],'Train shed • patina' if .15<k<.62 else 'Train shed • daylight')
   m.rod(q+Z*.079,r+Z*.079,.148,'Alloy',6)
   m.rod(q,t,.044,'Enamel',6)
   if k>.68:m.rod(q,s,.073,'Steel',6)
  for k in [0.,1.]:
   q=arch(k,a1);r=arch(k,b)
   m.face([q,r,V((r.x,r.y,15.76)),V((q.x,q.y,15.76))],'Dark glass')
   m.rod(q,V((q.x,q.y,10.361)),.381,'Train blue',7)
   if k==0:
    m.rod(q,r,.209,'Steel')
    m.rod(V((q.x,q.y,12.613)),V((r.x,r.y,12.613)),.193,'Steel')
    m.face([q,r,V((r.x,r.y,11.769)),V((q.x,q.y,11.769))],'Frit')
 m.finish('Waterloo • nine ridges and international train shed',gp)
waterloo_roofs()
