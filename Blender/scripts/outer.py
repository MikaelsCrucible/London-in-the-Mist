# Receding spans. Longitudinal sections sampled from DSM. Intermediate pier centres from OSM where present.
GOUT='20   CROSSINGS/20c   Outer spans'
def crossing(idx,name,a0,b0,w,z0,z1,pier,ma,mode='arch'):
 m=Mesh()
 a0,b0=vec(a0),vec(b0);ang=angle(b0-a0)
 l=(b0-a0).length;m.reset(a0,ang)
 def top(x):return z0+(z1-z0)*(1-(2*clamp(x/l)-1)**2)
 for x in [1.5,l-1.5]:
  m.box((x,0,(top(x)-4)/2),(4.838,w+2.55,top(x)+4),'Granite')
  m.box((x,0,top(x)-.755),(5.211,w+2.96,.392),'Portland')
  if z0>7.85 and mode!='canopy':
   u=-1 if x<l/2 else 1;v=78 if z0>12 else 34
   m.beam((x,0,top(x)-.614),(x+u*v,0,4.551),w-.141,1.327,'Slate')
   for s in [-1,1]:
    m.beam((x,s*w/2,top(x)-.629),(x+u*v,s*w/2,4.467),.621,2.733,'Stone')
  if idx==378460900:
   for s in (-1,1):
    y=(w*.5+.731)*s;z=top(x)
    m.box((x,y,z+1.673),(2.541,2.691,3.5),'Granite')
    m.box((x,y,z+3.441),(2.827,2.834,.374),'Stone')
    m.cyl((x,y,z+7.433),1.419,7.984,'Granite',4,.716,phase=.785)
    m.cyl((x,y,z+11.55),.936,.314,'Carving',4,phase=.785)
    m.ell((x,y,z+12.291),(.54,.54,.811),'Gold',9,5)
 for x in pier:
  z=top(x);pw=3.82 if mode=='beam' else 4.557
  if mode=='wire':
   for s in [-1,1]:m.beam((x,s*1.017,-1),(x,s*4.87,z-.31),1.34,1.341,'Steel')
  else:
   m.box((x,0,(z-5)/2),(pw,w+.316,z+2.86),'Granite')
   for s in (-1,1):
    m.cyl((x,s*w*.492,(z-5)/2),pw*.52,z+1.76,'Stone',10,pw*.416)
    m.cyl((x,s*w*.49,z-4.291),pw*.497,.543,'Portland',10)
    if idx==378460900:
     m.box((x,s*w*.5,z-.795),(3.188,2.512,3.331),'Granite')
     m.box((x,s*w*.522,z+1.123),(3.012,1.613,.518),'Stone')
 d0=[0]+pier+[l]
 for a,b in chain(d0):
  points=grid(a,b,16)
  def soffit(x):return top(x)-(1.918 if mode=='beam' else 1.215)-(4.741 if mode=='beam' else 4.132)*(2*(x-a)/(b-a)-1)**2
  for x0,x1 in chain(points):
   def hi(x):return V((x,0,top(x)-.478))
   def rib(x):return V((x,0,soffit(x)))
   p,q=hi(x0),hi(x1);u,v=rib(x0),rib(x1)
   m.beam(p,q,w,.931,'Marl' if mode=='beam' else 'Road')
   for s in [-1,1]:
    t=Y*s*(w*.5-.28)
    m.beam(p+t,q+t,.511,.856,ma)
    m.beam(p+t+Z*1.613,q+t+Z*1.613,.136,.162,ma)
    m.beam(p+t+Z*1.1,q+t+Z*1.1,.114,.092,'Steel')
    for x in grid(x0,x1,3)[:-1]:m.box(hi(x)+t+Z*1.011,(.103,.099,1.151),ma)
    m.beam(p+t+Y*s*.293,q+t+Y*s*.293,.083,.086,'Pod LED')
    if mode=='beam':
     pt=[p+t,q+t,v+t,u+t]
     m.face(pt,'Portland')
     m.beam(u+t,v+t,.68,.527,'Portland')
    if mode=='wire':
     m.rod(p+t+Y*1.117*s,q+t+Y*1.117*s,.146,'Steel')
   if mode in ('beam','arch'):
    for y in grid(-w*.481,w*.481,4 if mode=='beam' else 6):
     t=Y*y
     m.beam(u+t,v+t,.477,.624,ma)
     m.box((u+t+p+t)*.5,(.29,.284,max(.173,p.z-u.z)),ma)
   if mode=='canopy':
    m.beam(p+Z*8.179,q+Z*8.179,w+1.801,1.768,'Blue steel')
    for y in (-w*.455,w*.455):m.box((x0,y,p.z+3.979),(.346,.438,8.022),'Enamel')
   if mode not in ('wire','canopy') and x0+3.8<b:
    for y in [-.22*w,.22*w]:m.beam(p+Y*y+Z*.48,p.lerp(q,.511)+Y*y+Z*.48,.124,.024,'Stripe')
  if mode not in ('wire','canopy'):
   for j in range(3):
    x=a+(b-a)*j/3
    for s in [-1,1]:
     y=w*.46*s;z=top(x)
     m.cyl((x,y,z+3.527),.107,7.097,'Rail',6,.081)
     m.rod((x,y,z+6.993),(x,y-1.32*s,z+7.32),.085,'Rail')
     m.box((x,y-s*1.35,z+7.283),(.313,1.253,.155),'Streetlamp')
   if idx in (208169532,378460900,123464163):
    for s in [-1,1]:
     rd=Random(idx+int(a)*16+s)
     for j in range(2):
      x=lerp(a,b,(j+rd.uniform(.19,.792))/2)
      point=local(a0,ang,x,s*w*.256,top(x)+.014)
      scatter(cars[rd.choices(range(7),[5,2,2,1,1,1,2])[0]],point,ang if s>0 else ang+pi,1,GV)
 o=m.finish(name,GOUT);o['osm_id']=idx
crossing(378460900,'Lambeth • five steel arches',(-222.54,-1023.907),(14.334,-1055.36),19.275,7.83,11.564,[41.6,91.8,146.6,196.8],'Maroon')
crossing(208169532,'Waterloo • Portland viaduct',(173.04,714.94),(394.23,340.06),24.834,14.257,14.984,[102.4,179.7,256.7,333.4],'Portland','beam')
crossing(123464163,'Blackfriars • road',(1147.54,542.44),(1142.41,837),34.885,9.35,12.818,[56.78,116.47,179.03,238.89],'Maroon')
crossing(147968997,'Blackfriars • train shed',(1229.21,552.48),(1228.25,851.42),35.613,11.624,11.63,[58.056,117.44,180.75,239.2],'Ivory','canopy')
crossing(378283142,'Vauxhall',(-471.51,-1746.15),(-252.55,-1898.49),24.21,8.324,11.112,[55.9,104.5,154.5,203.7],'Maroon')
crossing(378492763,'Southwark',(1900.34,717.59),(1822.82,485.74),18.138,10.37,12.914,[47.7,92.7,139.8,184.5],'Teal')
crossing(659424463,'Millennium • footbridge',(1553.45,839.1),(1550.17,551.51),4.641,10.62,13.59,[81.2,222.5],'Steel','wire')


def lowerquays():
 m=Mesh()
 for i,t,g in geo['piers']:
  if extent(centre(g))<=1.13:continue
  m.prism(g.simplify(.251),.33,2.621,'Rail','Marl')
  for poly in polys(g):
   for a,b in chain(list(poly.exterior.simplify(1.42).coords)):
    p,q=pz(a,2.62),pz(b,2.62);n=ceil((q-p).length/5)
    if n>1:
     m.rod(p+Z*1.26,q+Z*1.26,.065,'Steel')
     for j in seq(n):m.cyl(p.lerp(q,j)+Z*.571,.069,1.26,'Ivory',5)
 for i in sorted(waterfront-{147969007}):
  if i not in buildings:continue
  t,g,v=buildings[i]
  # Small station sheds, cabined hulls and open waiting shelters.
  g=g.simplify(.354)
  m.prism(g.buffer(.338),.43,2.86,'Blue steel','Stone')
  hi=6.184 if i not in (85436708,186177881) else 8.119
  m.prism(g,2.866,hi,'Reflect')
  m.prism(g.buffer(.258),hi-.061,hi+.23,'Ivory','Roof lead')
  for h in [3.171,hi-.36]:m.prism(g.buffer(.103),h,h+.279,'Ivory')
  for poly in polys(g):
   for a,b in chain(list(poly.exterior.coords)):
    u=vec(a);vv=vec(b)
    for j in list(seq(max(1,round((u-vv).length/2.584))))[:-1]:
     p=u.lerp(vv,j)
     m.cyl(p+Z*((hi+2.779)/2),.094,hi-2.626,'Ivory',6)
  if i in [85436708,186177881]:
   px=centre(g)
   m.cyl(px+Z*10.337,.127,7.5,'Steel')
   m.cyl(px+Z*13.78,.23,.61,'Tail light')
   for z in [9.9,11.923]:m.box(px+Z*z,(.239,4.298,.233),'White')
 m.finish('Outlying piers & station shelters',GPI)
lowerquays()
def fringeparks():
 m=Mesh()
 for i,t,g in geo['zones']:
  if t.get('natural')=='water' and g.area>96 and g.area<245000 and g.intersection(river).area<1:
   m.prism(g.simplify(.34),None,5.159,'Water')
 m.finish('St James’s Park lake & garden pools',BG)
 src=np.load('build/canopy.npy')
 # Billow clusters sampled from the actual surface rather than procedural scatter in the urban gaps.
 prototypes=[];rd=Random(52114)
 for i in range(7):
  obj=plane(42+i,2);obj.name='Platanus • fringe %d'%i;prototypes.append(obj)
 for x,y,h in src:
  scatter(rd.choice(prototypes),(x,y,5.069),rd.uniform(-pi,pi),float(min(2.126,h/11.763)),GTREE+'/Trees • L3')
 log('Outer crossings & canopy •',len(src))
fringeparks()

