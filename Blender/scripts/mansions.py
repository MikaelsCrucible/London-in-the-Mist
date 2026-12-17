"""Whitehall Court, the National Liberal Club, the Old War Office and the former Scotland Yard.
The long elevations run around real plan loops. Court-facing elevations have a reduced order."""
VP=V((-203.263,109.691,5.12));VA=pi/2-.2221
OWP=V((-354.11,112.321,5.12));OWA=.2821
def wc(u,v,z=0):return local(VP,VA,u,v,z)
def ow(u,v,z=0):return local(OWP,OWA,u,v,z)
def whole(g):
 return max(polys(g),key=lambda p:p.area)
def envelope(i,grp,basema,h,mods,width,rd,decide=None,extra=0,chamfer=(),shapefn=None):
 p=whole(buildings[i][1].simplify(.32))
 if shapefn:p=shapefn(p)
 for u,a,r in chamfer:
  q=Polygon([local(u,a,x,y)[:2] for x,y in [(r,-18),(33,-18),(33,18),(r,18)]])
  p=whole(p.difference(q))
 m=Mesh();inner=p.buffer(-.551,join_style=2)
 m.prism(inner,1.176,5.12+h,basema,'Roof lead')
 m.prism(p.buffer(-.273,join_style=2),5.12+h-.256,5.12+h+.292,'Paine','Slate')
 # Return inside windows at corners. Ring one onwards also has windows.
 for k,r0 in enumerate([orient(p).exterior,*orient(p).interiors]):
  if k and r0.length<25:continue
  for c0,c1 in chain(list(r0.simplify(.38).coords)):
   d=V((*c1,0))-V((*c0,0));w=d.length
   if w<.162:continue
   a=atan2(d.y,d.x);pivot=V((*c0,5.12))+d*.5
   m.reset(pivot,a)
   if w<width*.553:
    m.box((0,.237,h*.5-.181),(w+.087,.788,h+.47),basema)
    continue
   num=max(1,int(round(w/width)))
   pattern,num=decide(pivot,a,w,num,k) if decide else (None,num)
   if not num:continue
   for j in range(num):
    pos=pivot+d*((j+.5)/num-.5)
    v=pattern(j) if pattern else rd.randrange(0,min(3,len(mods)))
    putbay(mods[v],pos,a,w/num/width,grp,h)
   if not k:
    m.box((-w*.5,.118,h*.486),(.411,.59,h*1.033),basema)
    if w>11:
     for x in [-w*.5+.344,w*.5-.344]:pipe(m,x,-.021,h-.311,-.386)
     if extra:
      for ix in range(1,num,extra):
       x=w*((ix+.5)/num-.5)
       m.box((x,2.31,h+.939),(1.41,1.128,2.349),basema)
       band(m,x,2.31,h+2.091,1.543,.264,1.277,detail=0)
       for xx in [-.433,0,.433]:m.cyl((x+xx,2.261,h+2.557),.139,.719,'Teak',7)
 m.finish('OSM '+str(i)+' • fabric and lightwells',grp)
def courtbay(rd,v):
 m=Mesh();w=4.168
 for j,(z,h) in enumerate([(-.413,6.146),(5.723,4.246),(9.955,4.245),(14.185,4.244),(18.417,4.231),(22.636,4.046),(26.67,4.038),(30.697,3.913)]):
  full=v>1;portal=not j and v==4
  style='gate' if portal else 'arch' if j in (0,6,7) or v==2 and j in (2,4) else 'flat'
  sw=2.58 if not j else 2.219 if full else 1.94
  streetbay(m,0,0,z,w,h,sw,h*(.693 if j else .76 if portal else .59),.617 if portal or j else 1.452,'Victorian' if j in (0,1) else 'Soane','Stone sash',2 if full else 1,2,rd,style,detail=int(j<2 or full),moulding=1 if j!=5 else 2,courses=.487 if not j else 0)
  if j in (1,4,6) or full:
   for s in [-1,1]:
    m.box((s*1.711,-.194,z+h*.5),(.398,.511,h-.136),'Jones')
    if full:
     order(m,s*1.497,-.388,z+.184,h-.253,.153,'Jones',0,0)
    for v0 in [.261,h-.214]:m.box((s*1.693,-.198,z+v0),(.619,.714,.232),'Paine')
  if j not in (2,3):band(m,0,-.149,z+h-.062,w,.342 if j!=7 else .761,.651 if j!=7 else 1.182,'Jones','Paine',0)
  if full and j in [1,4,6]:decorated_rail(m,0,-.52,z+.127,2.773,.565,'Jones',0)
 if v==4:
  m.beam((0,-.072,4.213),(0,-2.581,3.769),w+.02,.093,'Crown glass')
  for s in (-1,1):
   m.beam((s*1.892,-.071,4.233),(s*1.892,-2.592,3.78),.069,.141,'Tarred iron')
   m.rod((s*1.896,-.192,2.676),(s*1.896,-2.539,3.784),.044,'Bronze',7)
   walllamp(m,s*1.589,-.318,2.866,.851)
  m.box((0,-2.538,3.721),(4.212,.137,.239),'Wrought')
 if v<3:
  if v==1:
   m.box((0,.743,35.637),(2.314,1.696,2.841),'Paine')
   streetbay(m,0,-.142,34.71,2.319,2.719,1.173,1.769,.376,'Jones','Stone sash',1,2,rd,detail=0)
   lintel(m,0,-.196,37.471,2.467,.901)
   for s in (-1,1):skyurn(m,s*1.011,-.186,37.425,.676)
  else:
   decorated_rail(m,0,-.022,34.773,w,.772,'Paine',0)
 return asset(m,'Archer • mansion window '+str(v))
def slate_steeple(m,x,y,z,h,w,d,ma='Slate'):
 pyramid(m,x,y,z,z+h,w,d,w*.113,d*.113,ma)
 for s in [-1,1]:
  for t in [-1,1]:
   m.rod((x+w*.5*s,y+d*.5*t,z),(x+w*.058*s,y+d*.058*t,z+h),.064,'Steel',6)
  for a in grid(-.412,.412,5):
   m.rod((x+w*a,y+d*.5*s,z),(x+w*.119*a,y+d*.058*s,z+h),.028,'Dull lead',5)
 m.cyl((x,y,z+h+.943),.047,2.533,'Bronze',6,.029)
 m.ell((x,y,z+h+.351),(.243,.241,.224),'Bronze',8,4)
 m.ell((x,y,z+h+1.721),(.091,.094,.103),'Gilt',8,4)
def pavilioncourt(m,x,y,w,d,z,h,full,rd):
 m.reset(VP,VA)
 m.box((x,y,z+1.077),(w,d,3.621),'Soane')
 band(m,x,y,z+2.724,w+.526,.499,d+.451)
 slate_steeple(m,x,y,z+2.958,h-3.083,w+.276,d+.318,'Slate')
 # The château lantern rises above the four lead hips.
 if full:
  for z0,r,t,ma,r1 in [(h-.11,1.291,.498,'Steel',1.207),(h+.739,.724,1.338,'Slate',.77),(h+1.543,.888,.264,'Bronze',1.021),(h+2.631,1.013,2.034,'Dull lead',.086)]:
   m.cyl((x,y,z+z0),r,t,ma,8,r1,s=False)
  for q in ring(8):m.cyl((x+.855*cos(q),y+.855*sin(q),z+h+.732),.071,1.425,'Jones',7)
  m.cyl((x,y,z+h+4.361),.048,1.952,'Bronze',8,.017)
 for q in range(4):
  a=VA+q*pi/2;bw=w if not q%2 else d;bd=d if not q%2 else w
  m.reset(local(wc(x,y),a,0,-bd*.5),a)
  if not q%2 or full:
   m.box((0,.906,z+3.343),(bw*.331,1.975,5.802),'Jones')
   streetbay(m,0,-.237,z+.311,bw*.379,5.291,bw*.218,3.417,1.266,'Soane','Stone sash',2,3,rd,'arch',detail=0)
   lintel(m,0,-.461,z+5.644,bw*.422,1.693,'Jones',False,.766)
   rosette(m,0,-.519,z+6.321,.38,8,'Paine')
   for s in (-1,1):
    x0=s*bw*.163
    order(m,x0,-.417,z+.256,5.442,.206,'Soane',1,0)
    skyurn(m,x0,-.381,z+5.951,.957)
   skyurn(m,0,-.362,z+7.536,1.142)
  for s in [-1,1]:
   order(m,s*bw*.428,-.211,z+.071,3.072,.217,'Jones',0,0)
   if not q%2:
    for z0,r,t,r1,ma in [(2.541,.909,4.814,.913,'Soane'),(5.093,.961,.372,1.016,'Jones'),(6.599,1.012,2.791,.128,'Slate')]:
     m.cyl((s*bw*.451,-.047,z+z0),r,t,ma,8,r1,s=False)
    m.cyl((s*bw*.451,-.047,z+8.256),.041,.976,'Bronze',6)
    skyurn(m,s*bw*.451,-.047,z+7.943,.457,'Steel')
def courtandclub():
 group='30   CITY /33   Whitehall Court';m=Mesh();rd=Random(5485985)
 mods=[courtbay(rd,i) for i in range(5)]
 def decide(p,a,w,n,k):
  x,y=(p-VP).dot(unit(VA)),(p-VP).dot(unit(VA+pi/2))
  if not k and y<10 and abs(sin(a-VA))<.192:
   return (lambda j:3 if (y>3 and w>14 and (j in [1,2,3] or x<87 and j in [4,5])) else 2 if j in [0,n-1] else j%2),n
  if not k and y>43:return (lambda j:4 if j in [4,13,22] else 1 if j%2 else 0),n
  return (lambda j:rd.randrange(2)),n
 for i in [5485985,369231406]:envelope(i,group,'Soane',34.387,mods,4.168,rd,decide,4)
 m.reset(VP,VA)
 for x,y,w,d,h in [(57.22,38.284,103.514,12.93,4.471),(15.64,14.272,27.599,11.891,3.861),(75.211,14.169,69.671,13.413,4.95),(134.874,14.689,47.427,12.311,3.087)]:
  pyramid(m,x,y,34.183,34.181+h,w,d,w-5.292,2.447,'Slate')
 for x in [12.711,29.097,46.456,62.83,77.01,83.48,95.571]:
  m.box((x,20.101,34.441),(8.51,15.119,1.811),'Slate')
 for x,y,w,d,h,t in [(6.381,11.732,10.776,10.261,9.983,False),(36.173,13.892,9.909,11.255,8.621,False),(52.959,15.74,16.662,15.221,15.026,True),(76.689,13.894,10.61,11.53,10.158,False),(101.211,14.186,15.714,14.564,15.809,True),(73.423,37.614,13.71,12.332,13.327,True)]:
  pavilioncourt(m,x,y,w,d,34.209,h,t,rd)
  m.reset(VP,VA)
  for s in [-1,1]:
   u=x+s*w*.319;v=y+d*.358;th=h*.65
   m.box((u,v,34.14+th/2),(1.731,1.927,th),'Paine')
   band(m,u,v,34.131+th,2.008,.514,2.221)
 # Waterhouse's conical belfry, on the splay above Embankment gardens.
 p=wc(156.442,10.097);m.reset(p,VA)
 for z,r,d,t,ma in [(34.545,4.176,2.132,4.271,'Paine'),(38.374,3.671,6.104,3.672,'Jones'),(41.551,4.03,.711,4.111,'Paine'),(45.589,4.092,7.639,.411,'Slate')]:
  m.cyl((0,0,z),r,d,ma,8,t,s=False,phase=pi/8)
 for a in ring(8):
  m.reset(p,VA+a)
  for u in [-.576,.576]:lancet(m,u,-3.478,35.948,1.011,4.737,'Window','Jones',1,.144,0)
  order(m,1.398,-3.386,35.514,5.679,.224,'Soane',0,0)
  m.rod((1.531,-3.788,41.534),(.108,-.392,49.364),.05,'Steel',7)
  skyurn(m,1.451,-3.541,41.963,1.137)
 m.reset(p,VA);m.cyl((0,0,50.293),.164,2.499,'Bronze',10,.039)
 m.ell((0,0,51.112),(.228,.229,.311),'Gilt')
 for x in [114.217,129.471,143.416]:
  m.reset(wc(x,5.991),VA)
  gable(m,0,-.241,33.881,7.331,5.763,rd)
  m.box((0,.891,34.917),(5.501,1.91,2.412),'Victorian')
  roman(m,0,-.41,34.028,2.379,2.811,.148,'Jones','Window')
 m.finish('Château lanterns • club belfry, gables, chimneys',group)
if stage>=13:run('rivercourt')
else:courtandclub()
