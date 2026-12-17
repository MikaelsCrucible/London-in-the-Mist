"""Richmond Terrace. The retained Chawner range and the striped Whitfield office."""
def whitfield(v,rd):
 m=Mesh();w=3.384
 if v<3:
  for j in range(6):
   z=-.438+j*3.289
   streetbay(m,0,.023,z,w,3.301,2.593,2.513,.387,'Paine' if not j else 'St James red','Black bronze',3,2,rd,detail=0,moulding=0)
   for x in [-1.221,-.41,.41,1.221]:m.box((x,.055,z+1.661),(.099,.212,2.731),'Black bronze')
   band(m,0,-.099,z+3.117,w,.352,.712,'Paine','Jones',0)
   if v==1:
    m.box((1.439,-.328,z+3.052),(.231,1.017,.336),'Paine')
   if v==2:
    for x in [-1.466,1.466]:m.box((x,-.215,z+1.651),(.451,.791,3.332),'Brick red')
    for z1 in [.318,1.826]:m.box((0,-.274,z+z1),(w,.091,.149),'Soane')
 else:
  for j,(z,h,sh) in enumerate([(-.472,6.131,3.297),(5.641,5.614,3.528),(11.241,4.538,2.48),(15.759,3.531,1.775)]):
   portal=v==4 and not j
   streetbay(m,0,.016,z,w,h,1.861 if not portal else 2.036,sh if not portal else 4.069,.656 if j else 1.409 if not portal else 1.12,'Stock' if j else 'Paine','Stone sash',2,3,rd,'gate' if portal else 'flat' if j else 'arch',detail=1,moulding=2 if j==1 else 1,courses=.399 if j==0 else 0)
   if j in (0,2,3):band(m,0,-.064,z+h-.266,w,.481,.699)
   if j==1:fineiron(m,0,-.388,z+.111,w,.961)
  if v==4:
   for j in range(5):m.box((0,-.111-.286*j,.635-j*.123),(2.579,1.062,.342),'Paine')
 return asset(m,'Richmond • '+str(v))
def richmond():
 rd=Random(31117518);grp=WH+'/59n   Richmond Terrace'
 m=Mesh();v=[whitfield(n,rd) for n in range(5)]
 def plan(p):
  # Remove the projections of the four stair towers from the perimeter template.
  p=p.difference(Polygon([rl(x,y)[:2] for x,y in [(-53,-2),(-26,-2),(-26,1.723),(-53,1.723)]]))
  return whole(p)
 def layout(p,a,w,n,k):
  u=(p-RL).dot(unit(LRA));t=(p-RL).dot(unit(LRA+pi*.5))
  if u<-92 or u<-77 and t<9 or t>69 and u<-76:
   return (lambda j:4 if j==n//2 and (t<10 or w>9) else 3),n
  return (lambda j:rd.choice([0,1,1]) if w>=6 else 2),n
 envelope(31117518,grp,'Rustication',19.243,v,3.384,rd,layout,shapefn=plan)
 # The long front is split by the shallow steps of the end houses and the middle group.
 m.reset(rl(-95.13,41.034),LRA-pi*.5)
 for x in grid(-8.281,8.281,5)+[-34.723,-31.262,31.262,34.723]:
  order(m,x,-.296,5.731,9.341,.411,'Soane',1)
 lintel(m,0,-.381,15.411,18.331,1.907,'Jones',False,1.212)
 for s in [-1,1]:fineiron(m,20.091*s,-2.113,0,37.663,1.221,True)
 m.reset(RL,LRA)
 for x in [-94.671,-73.973]:m.box((x,1.441,1.41),(.541,.764,2.88),'Paine')
 fineiron(m,-84.311,1.441,.171,20.697,1.29,True)
 for x,y,h,r in [(-50.396,.472,19.647,1.267),(-45.013,.262,20.218,1.177),(-39.73,.166,20.627,1.28),(-34.436,.278,21.27,1.334),(-31.213,.151,23.496,1.417),(-29.67,1.232,23.686,1.541),(-50.947,49.019,21.613,2.391),(-24.026,46.159,20.207,2.528),(-6.441,22,22.347,2.276),(-60.83,61.192,21.912,2.691)]:
  m.reset(rl(x,y),LRA)
  m.box((0,1.046,8.982),(2*r*.971,2.272,18.87),'Rustication')
  for z0,z1,ma in [(-.621,5.729,'Paine'),(5.711,h,'Stock')]:
   m.cyl((0,0,(z0+z1)*.5),r,z1-z0,ma,8,s=False,phase=pi/8)
  for dz in np.arange(5.781,h-.261,1.214):m.cyl((0,0,dz),r+.033,.376,'Soane',8,s=False,phase=pi/8)
  m.cyl((0,0,h),r+.075,.193,'Jones',8,s=False,phase=pi/8)
  for a in ring(8):
   m.reset(rl(x,y),LRA+a)
   m.box((0,-r*.931,h-1.277),(.223,.093,2.285),'Inky')
   m.box((0,-r*.937,h-1.281),(.263,.103,.038),'Jones')
   if y<2:
    for z in grid(.507,5.5,10):m.box((0,-r*.924,z),(.787*r,.033,.017),'Rustication')
 for j,xx in enumerate([-47.741,-42.418,-37.101]):
  p=rl(xx,.413);m.reset(p,LRA)
  m.box((0,.924,10.596),(3.244,1.524,17.559),'Paine')
  m.box((0,1.1,2.049),(3.419,.941,4.621),'Inky')
  doorleaf(m,0,-.118,.071,2.142,3.413,'Black bronze','By the glass')
  m.box((0,.094,3.229),(2.519,.089,1.219),'Parlour')
  for z0,h,w,d in [(4.027,.724,3.151,2.031),(4.711,.218,3.416,2.416),(13.174,.811,3.413,2.401),(13.814,.336,3.247,2.313)]:
   m.box((0,.319,z0),(w,d,h),'Soane')
  for dx,a,w in [(-1.285,-.819,1.216),(0,0,1.764),(1.285,.819,1.216)]:
   m.reset(local(p,LRA,dx,-.331 if dx else -.754),LRA+a)
   sash(m,0,0,8.832,w,7.906,rd.choice(['Parlour','Office']),'Black bronze',1,1,0)
   for x in [-w*.48,0,w*.48]:m.box((x,-.017,8.826),(.118,.389,8.252),'Jones')
   m.box((0,-.014,9.174),(w,.396,.182),'Jones')
  m.reset(p,LRA)
  sash(m,0,-.023,15.317,2.879,1.961,'Office','Black bronze',4,2,1)
  m.box((0,.496,20.468),(4.718,2.429,.219),'Roof lead')
  for x in grid(-1.967,1.967,5):m.box((x,.348,20.169),(.249,2.818,.523),'Paine')
  walllamp(m,1.26,-.119,2.641,.643)
 m.reset(RL,LRA)
 for x in [-31.553,-29.48]:
  m.box((x,-1.223,11.178),(.491,.14,10.993),'Inky')
  for t in [-.238,0,.238]:m.box((x+t,-1.32,11.183),(.103,.247,11.241),'Soane')
 for t,z in [('RICHMOND HOUSE',2.718),('79 WHITEHALL',2.454)]:
  labelfront(t,RL,LRA,-34.436,-1.039,z,.177,'Black bronze',grp)
 for x in [-48.04,-42.698,-37.174,-32.037]:m.cyl((x,-1.618,.466),.089,.944,'Black bronze',12)
 # Join to the two retained commercial units.
 m.box((-27.31,5.672,9.373),(3.146,11.332,19.511),'Soane')
 for z in np.arange(3.361,18.98,3.846):
  sash(m,-27.33,-.067,z-.71,1.512,2.229,'Office','Stone sash',2,3,1)
  band(m,-27.346,-.034,z+.587,3.316,.229,.486)
 m.finish('Whitehall • facet towers & oriels',grp)
richmond()
