"""Metro interior study, Networker family. Rows facing both ways around the vestibules.
Datum in the van is +1.168 above rail. Cab instruments and the seat count are approximations.
Visual sources in refs/Coach0,1,2. Repeated fabric and light fittings share geometry by coach.
"""
glass('Coach glazing','43565c',.217)
for key,hex0,r,met,pow0 in [
 ('Seat shell','c9c2b6',.465,.052,0.),('Metro • grip','23619a',.463,.128,0.),
 ('Metro • moquette','323154',.836,.001,0.),('Metro • mat','39424b',.743,.014,0.),
 ('Fluorescent bay','ffedcf',.366,.012,3.527),('Sill liner','ede3cf',.63,.012,.052),
 ('Metro • reflector','fff2da',.58,.012,.213)]:
 material(key,hex0,r,met,pow0)
def saloon_465(m,cab,tail,q):
 end=9.124 if cab else 9.879
 # Extrude two profiles separately to leave a real void behind the windows.
 def extrusion(pts,ma):
  n=len(pts)
  m.add([(x,y,z) for x in [-9.879,end] for y,z in pts],[(j,j+n,(j+1)%n+n,(j+1)%n) for j in range(n)]+[tuple(range(n)),tuple(reversed(range(n,n*2)))],ma)
 extrusion(q[:3]+[(-1.407,1.845),(-1.331,1.845),(-1.33,1.167),(1.33,1.167),(1.331,1.845),(1.407,1.845)]+q[-3:],'Livery')
 extrusion([(-1.407,2.967)]+q[3:-3]+[(1.407,2.967),(1.32,2.967),(1.268,3.29),(.883,3.49),(-.883,3.49),(-1.268,3.29),(-1.32,2.967)],'Livery')
 mid=(end-9.879)*.5;ln=end+9.879
 m.box((mid,0,1.161),(ln,2.658,.025),'Metro • mat')
 m.box((mid,0,3.421),(ln,1.935,.098),'Metro • reflector')
 for x in [-9.84,end-.04]:
  m.box((x,0,2.301),(.169,2.693,2.331),'Sill liner')
  m.box((x+(-.106 if x>0 else .106),0,2.166),(.049,.916,2.011),'Seat shell')
  m.box((x+(-.133 if x>0 else .133),0,2.511),(.049,.708,.983),'Inky')
 win=[-8.499,-7.142,-3.679,-2.245,-.811,.623,2.057,3.491,6.932,8.293]
 # End bays, central rows, double doors and overhead diffuser grilles.
 rd=Random(24655+(1 if cab else 0)+(8 if tail else 0))
 for s in (-1,1):
  edge=-9.879
  for l,r in sorted([(x-.615,x+.615) for x in win]+[(-6.418,-4.508),(4.284,6.194)]):
   m.box(((l+edge)/2,s*1.371,2.443),(l-edge,.072,1.264),'Livery')
   edge=r
  m.box(((end+edge)/2,s*1.371,2.443),(end-edge,.072,1.264),'Livery')
  for x in win:
   for t in (-1,1):
    m.box((x+.613*t,s*1.403,2.409),(.061,.103,1.151),'Inky')
    m.box((x,s*1.403,2.409+.547*t),(1.282,.101,.053),'Inky')
    m.box((x+.588*t,s*1.366,2.41),(.022,.163,1.081),'Steel')
   m.box((x,s*1.402,2.632),(1.238,.087,.039),'Chassis')
   m.box((x,s*1.316,1.868),(1.315,.185,.051),'Sill liner')
   m.face([(x+u,s*1.411,z) for u,z in [(-.614,1.857),(.614,1.857),(.614,2.973),(-.614,2.973)]],'Coach glazing')
  m.box((mid,s*.214,3.332),(ln,.043,.123),'Metro • grip')
  for a,b in [(-9.51,-6.579),(-4.262,4.024),(6.427,end-.126)]:
   m.box(((a+b)/2,s*1.12,3.056),(b-a,.416,.044),'Seat shell')
   m.rod((a,s*.898,3.094),(b,s*.898,3.094),.027,'Steel',7)
   for x in grid(a,b,math.ceil((b-a)/1.53)):
    m.beam((x,s*.914,3.06),(x,s*1.271,3.322),.061,.044,'Sill liner')
  for j in range(12):
   x=mid+(j-5.5)*ln/12
   m.box((x,s*.116,3.348),(ln/12-.048,.139,.051),'Fluorescent bay')
   for v in range(-3,4):m.box((x+v*.208,s*.121,3.318),(.014,.181,.012),'Seat shell')
  for x in [-6.56,-4.373,4.183,6.346]:
   m.cyl((x,s*.427,2.276),.028,2.19,'Metro • grip',8)
   m.box((x,s*.877,1.584),(.049,.838,.866),'Seat shell')
   m.box((x,s*.869,2.329),(.015,.842,.719),'Coach glazing')
   m.rod((x,s*.451,2.682),(x,s*1.29,2.682),.019,'Steel',6)
  # 3+2 bays. Paired high backs on a bench support.
  rows=[-9.091,-8.32,-7.538,-6.856]+[-3.944+j*.828 for j in range(10)]+[6.761,7.532,8.325]
  if not cab:rows+=[9.126]
  for j,xx in enumerate(rows):
   facing=1 if (j<2 or 4<=j<=8 or j in (14,15)) else -1
   ys=[.725,1.12] if s>0 else [.316,.719,1.12]
   m.box((xx,s*.881,1.339),(.122,.685,.358),'Alloy')
   m.box((xx,s*np.mean(ys),1.546),(.422,len(ys)*.398,.103),'Seat shell')
   for i,yd in enumerate(ys):
    m.box((xx,yd*s,1.593),(.432,.386,.107),'Metro • moquette')
    m.beam((xx-.218*facing,s*yd,1.584),(xx-.313*facing,s*yd,2.393),.382,.068,'Seat shell')
    m.beam((xx-.161*facing,s*yd,1.639),(xx-.249*facing,s*yd,2.382),.373,.094,'Metro • moquette')
    if i==0:m.ell((xx-.27*facing,s*(yd-.152),2.344),(.061,.081,.086),'Metro • grip',8,4)
    if rd.random()>.31:continue
    # Recessed passenger silhouettes. Window frames and other seats determine visibility.
    m.reset((xx+facing*rd.uniform(-.031,.025),yd*s,1.638),0 if facing>0 else pi)
    passenger(m,(0,0,0),1 if rd.random()>.5 else -1)
    for side in (-1,1):
     m.rod((0,.102*side,.081),(.32,.099*side,.081),.073,'Coat collar',6)
     m.rod((.32,.099*side,.081),(.377,.097*side,-.375),.061,'Coat collar',6)
    m.reset()
 for x in [-5.46,5.239]:
  m.cyl((x,0,2.26),.024,2.18,'Metro • grip',8)
  m.box((x,0,3.262),(.86,.279,.12),'Inky')
def coach_light(o):
 for x in [-6.24,.0,6.24]:
  li=light('Networker • recessed pair','AREA',(x,0,3.196),57.,'fff0db',GTRAIN)
  li.parent=o;li.data.shape='RECTANGLE';li.data.size=5.94;li.data.size_y=.486
  li.visible_glossy=False;li.visible_volume_scatter=False

