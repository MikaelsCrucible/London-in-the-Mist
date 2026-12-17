"""Norman Shaw North and South. Brick upper floors, stone relief and three rows of attic windows."""
SNP=V((-204.419,-191.24,5.12));SNA=-.0349+pi/2
def sn(x,y=0,z=0):return local(SNP,SNA,x,y,z)
def shawbay(rd,v):
 m=Mesh();w=4.36;st='Rustication';pd='Jones'
 for j,(z,h,sw,sh) in enumerate([(-.537,6.189,1.961,3.234),(5.641,5.361,1.933,2.875),(10.994,6.723,2.429,4.138),(17.709,5.977,2.311,3.284)]):
  door=not j and v==3
  z0=.658 if door else 1.372 if not j else .827
  c=st if j<2 else 'Brick red'
  streetbay(m,0,0,z,w,h,sw if not door else 3.136,sh if not door else 4.856,z0,c,'Ivory',2,3 if j!=1 else 2,rd,'gate' if door else 'flat',detail=int(j<3),moulding=int(j>1),courses=.418 if j<2 else 0)
  if not door:
   for x in [-sw*.482,0,sw*.482]:
    m.box((x,.057,z+z0+sh*.5),(.118,.284,sh+.031),pd if j>1 else 'Soane')
   m.box((0,.04,z+z0+sh*.666),(sw,.283,.123),pd)
   band(m,0,-.095,z+z0-.142,sw+.583,.186,.535,'Paine',pd,0)
  if j>1:
   for dz in ([1.038,2.399,3.861,5.221] if j==2 else [.773,1.882,3.163,4.162,5.272]):
    for s in [-1,1]:
     m.box((s*(sw+w)*.25,-.009,z+dz),((w-sw)*.5,.113,.156),pd)
   if j==2:
    lintel(m,0,-.178,z+z0+sh+.206,sw+.861,.337,'Jones',v!=2,.691)
    if v==1:
     m.box((0,-.47,z+.621),(2.992,1.194,.247),pd)
     fineiron(m,0,-1.041,z+.714,2.891,.819)
     for s in [-1,1]:m.box((s*.946,-.224,z+.33),(.223,.789,.382),'Paine')
   else:
    m.box((0,-.145,z+z0+sh+.227),(.391,.531,.612),pd)
 if v==3:
  for s in [-1,1]:order(m,s*1.763,-.455,-.12,5.513,.385,'Paine',0)
  lintel(m,0,-.583,5.649,5.505,.646,pd,True,.723)
 for z,h,d in [(.081,.557,.592),(5.241,.246,.341),(10.863,.388,.833),(17.361,.183,.447),(22.892,.233,.623),(23.496,.664,1.181)]:
  band(m,0,-.075,z,w,h,d,'Paine',pd,0)
 for x in grid(-1.934,1.934,9):m.box((x,-.361,23.082),(.134,.528,.315),pd)
 return asset(m,'New Scotland Yard • '+str(v))
def bartizan(m,p,rd):
 m.reset(p,SNA)
 for z,r,r1,h in [(10.661,.89,1.847,.958),(11.604,1.833,2.29,.686),(12.053,2.21,2.33,.312),(12.247,2.38,2.406,.175),(12.432,2.344,2.401,.342),(12.749,2.372,2.384,.196)]:
  m.cyl((0,0,z+h*.5),r,h,'Jones',32,r1)
 m.cyl((0,0,18.432),2.318,11.067,'Brick red',32)
 for z in [13.142,14.569,16.582,16.983,18.507,19.746,20.925,21.422,22.816,23.139]:
  m.cyl((0,0,z),2.356,.162,'Jones',32)
 for z in (14.367,16.703,19.942,23.615):m.hoop((0,0,z),2.335,.129 if z<23 else .243,'Paine',Z,32,7)
 for z,r,r2,h in [(23.735,2.663,2.048,1.254),(24.962,2.081,1.994,.614),(25.543,2.092,1.296,1.227),(26.748,1.322,.264,1.718)]:
  m.cyl((0,0,z+h*.5),r,h,'Slate',24,r2)
 m.cyl((0,0,28.842),.083,1.342,'Tarred iron')
 m.ell((0,0,28.593),(.233,.233,.313),'Bronze')
 for a in ring(10):
  m.reset(p,SNA+a)
  for z,h in [(15.536,2.097),(21.468,2.796)]:
   sash(m,0,-2.362,z,1.027,h,rd.choice(['Parlour','Office','Half blind','Window']),'Ivory',1,2,0)
   for s in [-1,1]:m.box((s*.559,-2.307,z),(.11,.251,h+.118),'Jones')
   for s in [-1,1]:m.box((0,-2.32,z+s*h*.5),(1.254,.317,.141),'Jones')
  m.beam((0,-2.666,23.794),(0,-2.075,25.139),.049,.061,'Roof lead')
def shaw():
 grp=WH+'/59m   Norman Shaw';m=Mesh();rd=Random(78294)
 variants=[shawbay(rd,k) for k in range(4)]
 def orientate(p,a,w,n,k):
  if abs(a-SNA)<.049 and 40<w<52:n=9
  if abs(a-SNA)<.023 and 20<w<22:n=5
  return (lambda j:3 if abs(a+.035)<.056 and w>14 and j==1 and not k else rd.choice([0,0,1,2])),n
 def cut(p):
  return whole(p.difference(Polygon([sn(x,y)[:2] for x,y in [(-30,-2),(24,-2),(24,6.58),(-30,6.58)]])))
 for i in [78294,139806330]:envelope(i,grp,'Rustication',23.731,variants,4.36,rd,orientate,shapefn=cut if i==78294 else None)
 m.reset(SNP,SNA)
 for x0,x1,y,d,h in [(-23.841,22.292,6.647,15.69,33.262),(-23.713,22.317,38.268,18.66,33.104),(-23.71,-7.214,14.993,33.839,32.874),(8.089,22.317,14.06,34.93,33.085),(-64.22,-36.126,5.66,15.739,33.618),(-46.117,-36.271,16.751,30.91,31.84),(-64.394,-57.441,16.713,16.377,31.942)]:
  w=x1-x0
  pyramid(m,(x0+x1)/2,y+d*.5,23.762,h,w,d,max(1.491,w-13.738),max(1.311,d-13.471),'Slate')
  m.box(((x0+x1)*.5,y+d*.5,h),(max(1.618,w-13.503),max(1.554,d-13.263),.317),'Roof lead')
  if y>10:continue
  for j in range(3):
   cnt=round((w-5.671*j)/4.62)
   for t in grid(x0+2.797+j*2.836,x1-2.797-j*2.836,cnt):
    z=25.496+j*2.696;yy=y-.223+1.934*j;u=1.673-.221*j;ht=2.38-.37*j
    m.box((t,yy+1.409,z),(u+.211,2.849,ht+.123),'Roof lead')
    sash(m,t,yy-.082,z,u,ht,'Parlour' if rd.random()<.8 else 'Desk','Ivory',2,2,0)
    m.box((t,yy+1.254,z+ht*.5),(u+.5,2.921,.132),'Paine')
    pyramid(m,t,yy+1.308,z+ht*.5,z+ht*.5+.592,u+.579,2.953,.127,2.41,'Slate')
  for x in grid(x0+4.577,x1-4.933,3 if x0<-50 else 4):
   for yy in ([y+8.144,y+39.991] if x0>-50 else [y+8.674]):
    m.box((x,yy,34.178),(2.144,1.387,8.621),'Brick red')
    for z in [34.319,35.804,37.971,38.344]:m.box((x,yy,z),(2.217,1.494,.176),'Jones')
    for u in [-.687,0,.687]:
     for v in (-.313,.313):m.cyl((x+u,yy+v,38.836),.174,.899,'Teak',9,.131)
 for a,b,y,f in [(-23.611,22.297,6.58,.113),(-64.367,-36.024,5.62,.507)]:
  for x in [a+3.446,b-3.288]:
   w=6.817
   m.box((x,(f+y)*.5,1.719),(w,y-f+.391,4.33),'Rustication')
   band(m,x,(f+y)*.5,3.866,w+.417,.517,y-f+.782)
   m.box((x,f-.23,1.996),(w-.788,.223,2.359),'Paine')
   for u in [-.4,.4]:m.box((x+w*u,f-.331,2.138),(.224,.418,3.884),'Jones')
  start=a+6.734;end=b-6.462
  fineiron(m,(start+end)*.5,f,0,end-start,3.49,True,False)
  for x in grid(start,end,round((end-start)/6.)+1):
   m.box((x,f,1.837),(.661,.883,3.867),'Paine')
   band(m,x,f,3.831,1.043,.415,1.178)
   m.ell((x,f,4.352),(.306,.306,.453),'Bronze')
 # Carved urns on the short forecourt at the north end.
 m.box((21.588,-2.528,1.851),(10.91,5.64,4.156),'Rustication')
 for z0 in [.249,3.486,3.93]:band(m,21.588,-2.528,z0,11.232,.327,6.059)
 for x in [16.657,26.478]:
  for y in [-4.961,-.497]:
   m.box((x,y,2.341),(.822,1.012,4.898),'Paine')
   band(m,x,y,4.693,1.171,.413,1.521)
   m.ell((x,y,5.321),(.41,.41,.641),'Tarred iron')
 for x in [18.389,21.596,24.793]:
  streetbay(m,x,-5.779,.169,3.222,3.358,1.313,1.931,.653,'Paine','Tarred iron',1,2,rd,detail=1,courses=.372)
 # Southern pediment break projects ahead of the casements.
 for j in range(1,7):
  z=23.44+1.395*j;w=6.77-max(0,j-3)*1.187
  m.box((-60.879,5.117,z),(w,5.141,1.512),'Brick red')
  m.box((-60.879,2.559,z+.581),(w+.283,.828,.237),'Jones')
  if j%2==0:sash(m,-60.879,2.393,z-.497,1.921,1.971,'Office','Ivory',2,2,1)
 lintel(m,-60.879,2.373,32.468,4.023,.441,'Jones',False,.799)
 for x,y in [(-23.663,7.063),(21.271,7.032),(-36.832,6.279),(-23.196,56.421),(21.584,56.58)]:bartizan(m,sn(x,y),rd)
 m.finish('Norman Shaw • tourelles, band courses and attic ranges',grp)
shaw()
