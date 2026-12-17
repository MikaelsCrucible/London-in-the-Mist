# Pollarded London planes: segmented taper with late season branchlets, curled laminae
GTREE='80   BOTANICAL/81   London plane'
for k,c in [('Twig','514638'),('Bud','716648'),('Umber','85522d'),('Ochre','ad7f35'),('Loam','604326'),('Goldleaf','ca9748'),('Olive','777135'),('Acid','939039'),('Litter','764c28')]:
 material(k,c,.54,.012)
 if k!='Twig':
  bs=mats[k].node_tree.nodes.get('Principled BSDF')
  bs.inputs['Coat Weight'].default_value=.136
  bs.inputs['Coat Roughness'].default_value=.26
def branch(m,q,radii,ma,n=6):
 v=[];f=[]
 for j,(p,r) in enumerate(zip(q,radii)):
  d=(q[min(j+1,len(q)-1)]-q[max(0,j-1)]).normalized()
  if j==0:u=d.cross(Y if abs(d.y)<.92 else X).normalized()
  w=d.cross(u).normalized();u=w.cross(d)
  v.extend(p+(u*cos(a)+w*sin(a))*r*(1+.085*sin(a*5+j*.514)) for a in ring(n))
  if j:f.extend(tuple(i+n*(j-1) for i in row) for row in side(n))
 if getattr(m,'enclose',False):
  f.extend([tuple(range(n-1,-1,-1)),tuple(range(len(v)-n,len(v)))])
 m.add(v,f,ma,True)
def leaf(m,p,d,u,ma,fine):
 if hasattr(m,'lamina'):return platanus_leaf(m,p,d,u,ma,fine)
 if fine:
  m.add([p,p+d*.15-u*.5,p+d*.4-u*.41,p+d*.7-u*.64,p+d*.66-u*.21,p+d,p+d*.61+u*.25,p+d*.78+u*.51,p+d*.48+u*.45,p+d*.32+u*.68,p+u*.21+d*.11,p+d*.418+Z*d.length*.118],[(11,i,(i+1)%11) for i in range(11)],ma)
 else:
  m.add([p,p+d*.24-u*.572,p+d*.714-u*.465,p+d,p+d*.666+u*.561,p+d*.235+u*.413],[(0,1,2,3),(3,4,5,0)],ma)
if stage>=11:run('planebuds')
if stage>=13:run('pollard13')
def plane(index,level):
 micro=Random(138670+level*233+index)
 seed=Random(377+index+212*level);rand=seed.random;un=seed.uniform
 m=Mesh();th=un(.255,.461)
 wood=Mesh() if stage>=13 and level<2 else None
 if wood:wood.enclose=True
 if wood and not level:m.lamina=[]
 palette=seed.choice([['Olive','Bud','Ochre','Acid'],['Umber','Ochre','Goldleaf','Loam'],['Umber','Olive','Bud','Ochre'],['Loam','Bud','Olive','Umber']])
 abundant=un(.3,.9)
 def wiggle(k,z=.7):return V((un(-k,k),un(-k,k),un(-k,k)*z))
 def limb(root,direction,L,r,i):
  d=direction.normalized()
  bend=wiggle(.11);q=[root];steps=4 if i>=2 else 2
  for j in range(steps):
   d=(d+bend+wiggle(.214)+Z*(.074 if i>=1 else .021)).normalized()
   q.append(q[-1]+d*(L/steps))
  n=4 if i<2 else 6 if i<4 else 8
  target=wood if wood and i>=3 else m
  branch(target,q,[r*(1-.652*u) for u in seq(steps)],'Bark' if i>=3 else 'Twig',n)
  if i>0:
   for j in range(3 if i>1 or not level else 2):
    a=un(0,tau)+j*2.489
    k=len(q)-1 if j==0 else max(1,len(q)-1-j)
    v=d*un(.45,.97)+unit(a)*un(.66,1.19)+Z*un(.011,.636)
    limb(q[k],v,L*un(.58,.81),r*un(.412,.658),i-1)
  else:
   if stage>=11 and level<2:winter_tip(m,q,d,level,micro,palette,abundant)
   if rand()<abundant:
    color=seed.choice(palette)
    for k in range(14 if level==0 else 12 if level==1 else 8):
     length0=un(.112,.226) if not level else un(.156,.318) if level==1 else un(.281,.533)
     a=un(0,tau);v=unit(a)*length0+Z*un(-.16,.1)
     p=q[1].lerp(q[-1],rand())+wiggle(.207 if not level else .379)
     if stage>=11 and level<2:
      t=q[-1]-q[1];root=q[1]+t*clamp((p-q[1]).dot(t)/max(.0001,t.length_squared))
      m.rod(root,p,.0054 if not level else .0074,'Twig',3,.0021,caps=False)
     leaf(m,p,v,unit(a+pi/2)*length0+Z*un(-.11,.11),color if rand()<.79 else seed.choice(palette),level==0 and k%6==0)
   if level==0 and rand()<.37:
    p=q[-1]-Z*.166
    m.rod(q[-1],p,.005,'Bud',4);m.ell(p,(.036,.04,.047),'Loam',5,3)
 q=[V((0,0,-.13))]
 for j in range(1,9):q.append(q[-1]+Z*.489+wiggle(.089))
 if wood:pollard_base(wood,m,q,th,index,level)
 else:branch(m,q,[th*k for k in [1.47,1.12,1.07,1,.962,.933,.941,1.051,.879]],'Bark',12)
 for j in range(7):
  d=unit(j*.899+un(-.19,.19))
  if not wood:branch(m,[q[2],d*.328+Z*.137,d*.941-Z*.046],[th*.784,th*.613,.046],'Bark',6)
 for j in range(6 if level!=2 else 5):
  b=unit(j*2.399);root=q[seed.choice([6,7,8])]
  limb(root,b*un(.521,1.7)+Z*un(.632,1.613),un(2.62,4.087),th*un(.431,.684),4 if not level else 3 if level==1 else 2)
 if level!=2:limb(q[-1],Z+wiggle(.24),3.91,th*.577,4 if not level else 3)
 if wood:fuse_plane(m,wood,level)
 obj=m.finish('Platanus %d • LOD %d'%(index+1,level),parts)
 if not level:
  if hasattr(m,'lamina'):leaf_coordinates(obj,m)
  obj.asset_mark()
  # bend increasing with height. Independent phase per field
  mesh=obj.data;xyz=np.empty(len(mesh.vertices)*3,'f');mesh.vertices.foreach_get('co',xyz);xyz=xyz.reshape(-1,3)
  obj.shape_key_add(name='Calm')
  key=obj.shape_key_add(name='Westerly',from_mix=False);key.slider_min=-1.
  xyz[:,0]+=(xyz[:,2]/12)**2*.214;xyz[:,1]+=np.sin(xyz[:,0]*.921)*(xyz[:,2]/12)**2*.068
  key.data.foreach_set('co',xyz.ravel())
  key.driver_add('value').driver.expression=f'.58*sin(frame*.033+{index})+.24*cos(frame*.081+{index*4})'
 return obj
def trees():
 alltrees={}
 count=[0,0,0]
 se=Random(786277)
 for i,t,(x,y),high in geo['nodes']:
  if t.get('natural')!='tree' or not (-907<x<741 and -995<y<670):continue
  if -359<y<-319 and -303<x<158:continue
  if 100<x<164 and -99<y<-11:continue
  if 86<x<138 and -318<y<-91:continue
  if -425<x<-404 and -436<y<-397:continue
  if -132<x<-70 and 296<y<323:continue
  if stage>=10 and terrace_cut.buffer(.7).contains(Point(x,y)):continue
  if roadarea.contains(Point(x,y)) or river.contains(Point(x,y)):continue
  z=roadbase(x,y)
  level=0 if -202<x<-77 and -308<y<310 or 124<x<216 and -68<y<230 or -503<x<-311 and -476<y<-309 else 1 if extent((x,y))<.84 else 2
  if level==2 and se.random()<.3:continue
  height=clamp(high-z if 7<high-z<24 else se.uniform(9.96,17.5),7.77,19.93)
  if x>0 and x<290 and -73<y<106:height*=.837
  if stage>=11 and i in (3079332764,3079332771,11903526064):height={3079332764:4.11,3079332771:3.923,11903526064:4.773}[i]
  fac=height/13.1
  key=se.randrange([5,5,4][level]),level
  if key not in alltrees:alltrees[key]=plane(*key)
  count[level]+=1
  scatter(alltrees[key],(x,y,z-.02),se.uniform(-pi,pi),(fac*se.uniform(.821,1.23),fac*se.uniform(.874,1.145),fac),GTREE+f'/Trees • L{level}')
 m=Mesh()
 for j in range(2920):
  a=se.random()
  if a<.53:
   x=se.uniform(-120,121);sign=se.choice([-1,1]);y=sign*se.choice([se.uniform(11.85,12.38),se.uniform(8.92,9.84),se.uniform(9.36,12.25)])
   p=wp(x,y,.1332 if stage>=10 else .144)
  elif a<.77:
   y=se.uniform(-294,117);x=(119+.104*(y+20) if y<0 else 125+.212*y)+se.uniform(1.6,8)
   p=V((x,y,5.144))
  else:
   y=se.uniform(-211,182);x=-146+.121*(y+75)+se.uniform(-6,1)
   if river.contains(Point(x,y)):continue
   p=V((x,y,5.171))
  a=se.uniform(0,tau);size=se.uniform(.057,.171)
  ma=se.choice(['Loam','Ochre','Umber','Goldleaf','Olive'])
  if stage>=10:
   if p.z<6:
    q=Point(p.x,p.y)
    if river.contains(q) or terrace_cut.contains(q):continue
    p.z=roadbase(p.x,p.y)+(.073 if roadarea.contains(q) else .0363 if walkarea.contains(q) else .0132)
   leaf(m,p,unit(a)*size+Z*.004,unit(a+pi/2)*size,ma,True)
  else:leaf(m,p,unit(a)*size+Z*.013,unit(a+pi/2)*size,ma,True)
 m.finish('Leaf fall • windrows',GTREE)
 log('London plane GIS • LODs',count)
sh.prepare(roadarea);sh.prepare(river);sh.prepare(walkarea)
trees()
