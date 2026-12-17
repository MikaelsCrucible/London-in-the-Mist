"""The main block beside Whitehall Gardens. Cleaned ashlar, bronze reveals and set-back cross wings."""
MNP=V((-257.44,88.484,5.12))
def mn(x,y,z=0):return MNP+V((x,y,z))
def ministry_bay(n,rd):
 w=4.121;m=Mesh()
 for j in range(8):
  z=-.368+j*3.664
  c='Paine' if j in (0,1) else 'Soane'
  streetbay(m,0,.031,z,w,3.683,1.862 if j>0 else 1.761,2.52 if j<3 else 2.31,.752 if j else .976,c,'Bronze',2,3,rd,detail=int(j<=2),moulding=0,courses=.448 if j<2 else 0,light='Desk' if (j+n*2)%11==0 else rd.choice(['Half blind','Parlour','Office','Window','Window','Desk' if n==2 else 'Parlour']))
  if j>1:
   for s in [-1,1]:m.box((s*1.483,-.047,z+1.843),(.917,.413,3.693),'Jones')
  if j in [1,7]:
   band(m,0,-.079,z+3.411,w,.674,.833,'Jones','Paine',0)
  if not j:m.box((0,-.093,.136),(w,.291,.644),'Rustication')
 return asset(m,'Vincent Harris • window line '+str(n))
def highband():
 m=Mesh()
 m.box((0,.067,4.081),(4.177,.405,8.249),'Soane')
 for j in [1.426,5.151]:
  sash(m,0,-.199,j+.666,2.684,3.204,'Parlour','Bronze',2,4,0)
 m.box((-2.044,-.168,3.851),(.578,.904,7.74),'Jones')
 for z in (.146,7.939,8.277):band(m,0,-.211,z,4.189,.427,1.01,detail=0)
 return asset(m,'Vincent Harris • colonnade')
def mainoffice():
 group=WH+'/59l   Whitehall Gardens';m=Mesh();rd=Random(30656117)
 variants=[ministry_bay(j,rd) for j in range(4)]
 def layout(p,a,w,num,k):
  if w>134:return (lambda j:rd.randrange(4)),38
  if 30<w<44:return (lambda j:rd.randrange(3)),9
  return (lambda j:rd.randrange(4)),num
 # The street floor follows the OSM wedge. Gaps in the DSM between the high roof bands mark light courts.
 def courtcut(p):
  p=p.intersection(rect(-330,88.484-159.226,-178,88.484-.673))
  for x,y,w,d in [(-270,60,4.81,23.81),(-233,56.911,4.114,19.41),(-229,9.881,3.881,22.16),(-269,-37,5.511,21.51),(-230,-39.731,3.611,21.91)]:
   p=p.difference(rect(x-w*.5,y-d*.5,x+w*.5,y+d*.5))
  return p
 envelope(30656117,group,'Soane',28.961,variants,4.121,rd,layout,shapefn=courtcut)
 upper=highband()
 for y0 in [-7.71,-56.18,-102.141,-154.041]:
  x0=-43.78-.049*y0;x1=45.463+.114*y0;w=x1-x0;x=(x1+x0)*.5
  z=29.141
  a0=.005 if y0<-30 else -.028
  p0=mn(x,y0);m.reset(p0,a0)
  m.box((0,0,z+4.161),(w-.532,13.592,8.353),'Paine')
  m.box((0,0,z+8.494),(w+.961,15.427,.641),'Roof lead')
  for s in [-1,1]:
   n=round(w/4.176)
   for j in range(n):scatter(upper,local(p0,a0,w*((j+.5)/n-.5),s*7.11,z),a0+(pi if s>0 else 0),(w/n/4.177,1,1),group)
   p=local(p0,a0,w*.498*s)
   m.reset(p,a0+s*pi*.5)
   for dx in [-5.392,-1.799,1.798,5.398]:
    streetbay(m,dx,0,z,3.618,8.533,1.913,5.794,.861,'Jones','Bronze',2,5,rd,moulding=0,detail=0)
   for dx in [-6.991,-3.594,0,3.594,6.991]:m.box((dx,-.302,z+3.761),(.763,.791,7.569),'Jones')
   band(m,0,-.217,z+7.948,15.043,.926,1.117)
   lintel(m,0,-.182,z+8.541,15.496,1.177,'Jones',False,1.541)
 # The Chesterfield piers enclose a portico on the north and south elevations.
 for p,a in [(mn(.669,5.551),pi-.026),(mn(-4.966,-165.327),-.021)]:
  m.reset(p,a)
  for s in [-1,1]:
   m.box((s*7.571,1.903,4.945),(3.051,4.954,10.691),'Jones')
   for z,h in [(.512,.785),(8.129,.632),(9.741,.724),(10.487,.372)]:band(m,s*7.571,1.767,z,3.256,h,5.586)
   # Abstract sculptural groups on either side. Silhouette only.
   stonefigure(m,s*7.663,1.366,10.534,3.187)
   m.ell((s*7.719,1.414,11.617),(1.126,1.407,.773),'Paine',12,6)
   m.rod((s*7.711,1.143,12.431),(s*8.163,2.451,13.691),.452,'Jones',9,.061)
  for x in [-4.62,-1.531,1.531,4.62]:
   order(m,x,.132,0,7.816,.323,'Soane',0)
  band(m,0,1.662,8.016,14.257,.721,3.848)
  m.box((0,3.749,3.924),(14.281,4.951,8.328),'Paine')
  for u in [-2.313,2.313]:
   doorleaf(m,u,.747,.443,2.81,4.067,'Bronze','Tarred iron')
   walllamp(m,u,1.22,5.061,1.166)
  for u in range(3):m.box((0,.476-u*.392,.213-.079*u),(11.803,.874,.473-.142*u),'Paine')
  for s in [-1,1]:fineiron(m,18.819*s,2.723,0,19.32,1.283)
 m.finish('Whitehall Gardens • colonnades and sculpted piers',group)
mainoffice()
