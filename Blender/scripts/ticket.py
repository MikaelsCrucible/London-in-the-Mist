# OSM 489689381. Footprint and use from OSM, roof AOD 7.87 from DSM.
# The current operator is unknown. The counter layout and information graphics are interpretations.
def ticket_window():
 G='40   LONDON EYE/46   Queen’s Walk tickets'
 base=ob('489689381 • river ticket kiosk',None,G,(102.797,-170.862,5.108),-.09185)
 m=Mesh()
 glass('Booth • laminated','798989',.133)
 material('Travel • cased blue','184271',.287,.117)
 material('Travel • tide','73b2ba',.375,.103)
 material('Travel • sail','e5ebe1',.435,.033)
 m.box((0,0,.039),(3.223,7.458,.143),'Chassis')
 m.box((0,0,.117),(3.198,7.393,.032),'Oak')
 m.box((0,0,2.597),(3.142,7.358,.191),'Ivory')
 m.box((0,0,2.716),(3.434,7.594,.071),'Steel')
 m.box((0,0,2.76),(3.324,7.505,.028),'Roof lead')
 def wall(x,y,a,L,count,end=False,front=False):
  m.reset((x,y,0),a)
  m.box((0,0,2.491),(L+.104,.123,.353),'Post blue')
  m.box((0,-.056,2.336),(L+.081,.046,.035),'Travel • tide')
  m.box((0,-.063,2.636),(L+.116,.03,.014),'Nickel')
  for x in grid(-L/2,L/2,count):
   m.box((x,0,1.198),(.072,.084,2.334),'Inky')
   m.box((x,-.049,1.204),(.041,.018,2.294),'Steel')
  for i in range(count):
   xc=-L/2+(i+.5)*L/count;wid=L/count
   isdoor=end and i==0
   for z,w,h,ma in [(.129,.118,.11,'Nickel'),(2.291,.104,.048,'Nickel'),(.226,.082,.084,'Inky')]:
    m.box((xc,0,z),(wid,w,h),ma)
   low=.245 if isdoor else .926
   m.face([(xc-wid*.5,0,low),(xc+wid*.5,0,low),(xc+wid*.5,0,2.319),(xc-wid*.5,0,2.319)],'Booth • laminated')
   m.box((xc,-.014,low),(wid,.065,.063),'Nickel')
   if isdoor:
    m.cyl((xc+.444,-.141,1.138),.018,.451,'Nickel',9)
    for h in [.939,1.342]:m.rod((xc+.444,-.143,h),(xc+.444,.028,h),.017,'Nickel',8)
    m.box((xc,.021,1.631),(.483,.012,.163),'Post blue')
   else:
    m.box((xc,0,.579),(wid-.034,.071,.692),'Travel • cased blue')
    m.box((xc,-.041,.316),(wid-.085,.014,.079),'Travel • tide')
    if front:
     m.box((xc,-.056,.981),(wid-.048,.231,.045),'Nickel')
     m.box((xc,-.014,1.073),(.385,.032,.133),'Chassis')
     for xs in [-.218,.218]:
      m.box((xc+xs,-.021,1.109),(.019,.03,.232),'Nickel')
     for z in (1.368,1.994):m.box((xc,0,z),(wid,.051,.019),'Steel')
   for xx in [-.419,.419]:
    for h in (.277,.847,2.407):
     m.rod((xc+wid*xx,-.065,h),(xc+wid*xx,-.076,h),.009,'Nickel',6)
   if i%2==0:m.box((xc,.252,2.474),(.754,.092,.025),'Pod LED')
 for s in [-1,1]:
  wall(1.598*s,0,pi/2*s,7.397,5,False,s>0)
  wall(0,3.703*s,pi if s>0 else 0,3.205,2,True)
  label('RIVER   CRUISES     •     TICKETS',(0,3.773*s,2.491),.188,'Pod LED',G,rot=(pi/2,0,pi if s>0 else 0),parent=base)
  label('TICKETS          •          RIVER    CRUISES          •          INFORMATION',(1.672*s,0,2.498),.209,'Pod LED',G,rot=(pi/2,0,pi/2*s),parent=base)
  label('S T A F F',(-.801*(1 if s<0 else -1),3.691*s,1.635),.079,'Travel • sail',G,rot=(pi/2,0,pi if s>0 else 0),parent=base)
  # Map on a lightbox, an actual branching route rather than a photograph.
  m.reset((0,3.588*s,0),pi if s>0 else 0)
  m.box((.802,.031,1.646),(1.044,.09,1.171),'Nickel')
  m.box((.802,-.025,1.646),(1.009,.038,1.132),'Travel • sail')
  m.box((.802,-.051,2.061),(.991,.021,.283),'Travel • cased blue')
  path=[(.45,1.209),(.483,1.383),(.647,1.692),(.73,1.687),(.844,1.515),(.941,1.515),(1.147,1.78)]
  m.path([(u,-.055,v) for u,v in path],.033,'Travel • tide')
  for u,v in path:
   m.rod((u,-.077,v),(u,-.099,v),.025,'Travel • cased blue')
   m.box((u+.008,-.076,v+.064),(.124,.018,.017),'Inky')
  label('ON THE THAMES',(-s*.8,3.659*s,2.057),.092,'Ivory',G,rot=(pi/2,0,pi if s>0 else 0),parent=base)
 m.reset()
 for j,y in enumerate(grid(-2.961,2.961,4)):
  m.box((1.19,y,.577),(.711,1.457,.861),'Oak')
  m.box((1.208,y,.982),(.821,1.463,.049),'Ivory')
  m.box((1.208,y+.283,1.017),(.243,.19,.046),'Inky')
  m.cyl((1.208,y+.283,1.133),.027,.246,'Steel')
  m.box((1.232,y+.283,1.317),(.042,.416,.309),'Chassis')
  m.box((1.206,y+.283,1.316),(.026,.399,.267),'Destination')
  m.box((.961,y+.199,1.023),(.14,.371,.043),'Inky')
  for k in range(8):m.box((1.227,y-.293,1.012+k*.012),(.169,.117,.011),'Travel • tide' if k%3==2 else 'White')
  if j%2==1:continue
  m.cyl((.447,y,.351),.04,.467,'Steel')
  m.cyl((.447,y,.167),.228,.055,'Inky')
  m.cyl((.447,y,.589),.271,.138,'Chassis')
  m.box((.163,y,.866),(.104,.458,.401),'Chassis')
 for y in [-1.858,0,1.858]:
  m.box((-1.037,y,.602),(.722,1.841,.931),'Portland')
  m.box((-1.037,y,1.086),(.762,1.85,.061),'Oak')
  for j in range(3):m.box((-1.165,y+(j-1)*.47,1.28),(.279,.45,.336),'Travel • cased blue')
 m.finish('River information • cash desks, signed glazing and route maps',G,parent=base)
ticket_window()

