"""Metropolitan support surface and distant structures. Real parallax at the study boundary."""
def outer_ground():
 land,plots,crossing,br,roof=pickle.load(open(ROOT/'build/surround.bin','rb'))
 group='30   CITY /30h   Metropolitan edge'
 def grade(x,y):
  edge=max(0,x-2150,-2150-x,-2150-y,y-1600)
  height=land[max(0,min(399,int((5000-y)*.04))),max(0,min(399,int((x+5500)*.04)))]
  return 5.11+(max(2.443,float(height))-5.11)*min(edge/312.,1.)
 # Never clip the river to the edge of a rendering camera.
 mo=Mesh()
 material('Outer yards','626663',.647,.015)
 m=mats['Outer yards'];t=m.node_tree;bs=t.nodes['Principled BSDF']
 w=node(t,'ShaderNodeNewGeometry',-1055,0)
 patches=noise(t,w,-837,118,.0163,4,.638)
 color=ramp(t,patches,-511,151,[(.214,'626350'),(.376,'55533f'),(.489,'4a4d46'),(.543,'52514b'),(.669,'62605b'),(.872,'5c5e53')],'Districts')
 wire(t,color,bs,0,'Base Color')
 for g in plots:mo.prism(g,None,grade,'Outer yards')
 mo.finish('Greater London • DTM 100 m',group)
 sides=Mesh()
 for line in lines(crossing):
  for a,b in chain(list(line.coords)):
   if (vec(a)-vec(b)).length<.02:continue
   sides.face([pz(a,.0),pz(b,.0),pz(b,grade(*b)+.16),pz(a,grade(*a)+.16)],'Slate')
   sides.beam(pz(a,grade(*a)-.263),pz(b,grade(*b)-.263),1.461,.641,'Stone')
 sides.finish('Distant tide walls',group)
 sectors={};rd=Random(7731)
 for i,g,h in roof:
  if i in (367654912,):continue
  q=centre(g)
  tile=sectors.setdefault((floor(q.x/1120),floor(q.y/1120)),Mesh())
  ma='Beyond • '+rd.choice(['Stone','Fawn','Clay','Stone','Pier','Ivory','Lead'])
  tile.prism(g,-.214,h,ma,'Roof lead' if i%3 else 'Slate')
 for (i,j),m in sectors.items():m.finish('Roof clusters • %+d / %+d'%(i,j),group)
 m=Mesh()
 for i,n,g in br:
  if i==378541210:continue
  # Remote deck LOD. Piers inferred from deck cross-sections.
  rect0=g.minimum_rotated_rectangle;corners=list(rect0.exterior.coords)
  a,b,c=map(vec,corners[:3]);v=b-a;u=c-b
  if v.length<u.length:v,u=u,v
  L=v.length;w=u.length;top=12.2 if i in (378493707,96718195) else 10.67
  m.prism(g.simplify(.63),top-2.27,top,'Steel' if i!=378493707 else 'Stone','Pavement')
  cen=centre(rect0);m.reset(cen,angle(v))
  nspan={378493707:3,378295022:5,96718195:5,257000703:3,378295023:3,536483831:4}.get(i,4)
  xs=grid(-.5*L,.5*L,nspan)
  for x in xs[1:-1]:
   m.box((x,0,top*.5-.69),(4.331,w+1.922,top+.35),'Granite')
   m.box((x,0,top-2.735),(5.267,w+2.416,.873),'Stone')
  for sign in (-1,1):
   y=w*sign*.479
   m.box((0,y,top+.429),(L,.243,.88),'Chassis')
  m.reset()
 m.finish('Outer crossings • decks and cutwaters',group)
 log('Topography •',len(plots),'tiles,',len(roof),'additional roof shells')
outer_ground()

def eastern_gateway():
 # OSM 378541210, 367652741, 367652746 • two tower cores at DSM peaks.
 # The 33.5 m difference between road and bridgewalk follows the exhibition authority.
 c=V((3171.13,264.69,0));a=1.20131;walk=46.41
 mat='Bridge blue';material(mat,'76b4c9',.362,.367)
 m=Mesh();m.reset(c,a)
 m.box((0,0,11.615),(321,17.546,2.595),'Chassis')
 for side in [-1,1]:
  x=side*41.359
  m.box((x,0,2.463),(21.98,34.47,7.673),'Granite')
  m.box((x,0,5.622),(22.63,36.081,1.012),'Portland')
  for j in [-1,1]:
   m.ell((x,17.376*j,2.673),(10.942,9.223,3.619),'Granite',18,7)
   m.box((x,8.183*j,31.143),(14.497,5.313,50.311),'Stone')
   m.box((x,8.214*j,33.891),(15.06,5.917,1.328),'Portland')
   m.box((x,7.88*j,49.316),(15.663,6.741,1.443),'Dressed')
   for off in grid(-4.912,4.911,4):
    for z in (17.331,26.441,39.473,45.78):
     m.box((x+off,10.916*j,z),(1.31,.397,3.691),'Chassis')
  m.box((x,0,41.714),(14.29,21.426,28.347),'Portland')
  m.box((x,0,55.2),(15.776,22.41,1.39),'Stone')
  m.box((x,0,56.835),(13.621,20.572,2.79),'Portland')
  m.add([(x+dx*w,dy*v,z) for z,w,v in [(57.803,7.628,11.623),(68.58,1.23,4.807)] for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]],cube,'Slate')
  for s in [-1,1]:
   m.cyl((x,s*3.802,69.185),.17,3.38,'Gold')
   for j in [-1,1]:
    p=V((x+s*6.212,j*9.321,0))
    m.cyl(p+Z*31.468,2.362,51.294,'Stone',8)
    m.cyl(p+Z*55.553,2.721,1.561,'Portland',8)
    m.cyl(p+Z*58.544,2.303,5.132,'Dressed',8)
    m.cyl(p+Z*63.512,2.851,6.298,'Slate',8,.262)
    m.cyl(p+Z*67.184,.188,2.37,'Gold')
    for z in [24.73,41.21,51.085,60.671]:m.cyl(p+Z*z,2.511,1.138,'Portland',8)
   for y in grid(-4.37,4.37,4):
    for z in [36.177,44.099,52.71]:m.box((x+s*7.21,y,z),(1.028,1.41,4.112),'Chassis')
  # Suspension spans with hangers. Side arches below the tower support road.
  for j in [-1,1]:
   y=j*7.622
   def chainat(u):return V((side*(41.41+99.633*u),y,14.073+30.536*(1-u)**2.386))
   m.path([chainat(u) for u in seq(32)],.733,mat,7)
   m.path([chainat(u)+Z*.893 for u in seq(32)],.229,'Ivory',6)
   for u in seq(19):m.rod(chainat(u),pz(chainat(u),12.066),.21,mat,6)
   p=V((side*140.7,y,0))
   m.box(p+Z*16.49,(8.731,5.68,32.977),'Stone')
   m.cyl(p+Z*33.335,3.941,6.296,'Slate',4,.38)
   m.box((side*100.411,y,12.64),(121.942,.698,1.573),mat)
   m.box((side*20.45,y,12.167),(40.882,.714,1.205),mat)
  m.box((side*140.7,0,26.62),(8.38,19.397,7.1),'Portland')
 for j in [-1,1]:
  y=j*6.939
  m.box((0,y,47.494),(78.481,5.381,3.631),'Beyond • Milk')
  for z in [45.916,50.24]:m.box((0,y,z),(79.941,5.43,1.009),mat)
  for x0,x1 in chain(grid(-36,36,19)):
   m.beam((x0,y+j*2.756,46),(x1,y+j*2.756,49.99),.374,.428,'Ivory')
   m.beam((x1,y+j*2.756,46),(x0,y+j*2.756,49.99),.374,.428,'Ivory')
 m.finish('Tower Bridge • downstream LOD','30   CITY /30h   Metropolitan edge')
eastern_gateway()

