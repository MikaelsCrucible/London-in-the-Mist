# Hospitality props • slatted steel folding chairs, oak tops, parasols and service settings
def seat(i):
 src=cast[i];xyz=body_arrays(src)[0]
 q=xyz/xyz[:,2].max()
 x,y,z=q.T
 shin=1-smooth((z-.213)/.101);trunk=smooth((z-.393)/.118)
 w=smooth((z-.221)/.089)*(1-smooth((z-.456)/.089))
 legx=.025+(x-.003)*1.672;legz=.524+(z-.49)*1.715
 dx=.012+(.491-z)*1.73
 dz=.542+(x-.012)*1.673
 # Two adjoining hinges and a slight lean to break symmetry.
 pelvis=.508 if i!=10 else .495
 shut=smooth((z-.363)/.144)
 mixx=(.448+(x+.019)*1.762)*shin+dx*(1-shin)
 mixz=(.004+z*1.814)*shin+dz*(1-shin)
 ax=mixx*(1-shut)+(x*1.686-.036+.047*smooth((z-.611)/.252))*shut
 az=mixz*(1-shut)+(pelvis+(z-.501)*1.716)*shut
 ay=y*1.61+.01*np.tanh(33*y)*shin
 out=np.stack([ax,ay,az],axis=1)
 o,_=piece(src,out,z>=0,'Londoner • coffee %02d'%i);return o
def chair(colour):
 m=Mesh()
 for y in [-.207,.207]:
  m.path([(.216,y,.009),(.011,y,.242),(-.183,y,.493),(-.224,y,.718),(-.231,y,.888)],.012,'Bistro',8)
  m.rod((-.218,y,.015),(.186,y,.42),.014,'Bistro')
  m.rod((-.187,y,.427),(.204,y,.427),.015,'Bistro')
  m.rod((-.009,y-.015,.244),(-.009,y+.015,.244),.022,'Nickel')
  for x in [-.212,.212]:m.cyl((x,y,.029),.021,.049,'Grip',8)
 for z in [.584,.681,.781,.857]:
  m.box((-.204-(z-.609)*.076,0,z),(.019,.443,.067),colour)
  for y in [-.201,.201]:m.rod((-.223,y,z),(-.18,y,z),.008,'Steel',6)
 for x in grid(-.174,.187,5):
  m.box((x,0,.445),(.058,.453,.023),colour)
 for x,z in [(.189,.051),(-.182,.052),(.19,.411)]:m.rod((x,-.209,z),(x,.209,z),.013,'Bistro',7)
 o=m.finish('Fold • '+colour,parts);o.asset_mark();return o
def cafe_table(k):
 m=Mesh()
 m.cyl((0,0,.032),.181,.061,'Bistro',14,.129)
 for a in ring(4,.798):
  m.beam(Z*.071,unit(a)*.369+Z*.024,.068,.034,'Bistro')
  m.cyl(unit(a)*.323+Z*.013,.026,.02,'Rubber',8)
 for z,r,h,ma in [(.112,.084,.124,'Bistro'),(.414,.039,.601,'Bistro'),(.696,.151,.051,'Bistro'),(.731,.374,.041,'Bistro'),(.751,.371,.014,'Nickel')]:
  m.cyl((0,0,z),r,h,ma,32)
 for y in grid(-.321,.321,8):
  w=2*sqrt(.364**2-y*y)
  m.box((0,y,.761),(w,.076,.021),'Waxed wood' if k<2 else 'Teak')
 if k:
  for s in [-1,1]:
   v=V((.16*s,.064*s,.78))
   m.cyl(v,.099,.013,'Vellum',16)
   m.cyl(v+Z*.056,.037,.096,'Ivory',16,.048)
   m.cyl(v+Z*.101,.041,.006,'Walnut',16)
   m.hoop(v+Z*.104,.047,.004,'White',Z,16,5)
   m.hoop(v+X*s*.042+Z*.052,.028,.007,'White',Y,12,5)
   m.rod(v+Y*.067-X*.07,v+Y*.061+X*.061,.004,'Steel')
 for x in (-.036,.036):
  m.cyl((x,.244,.814),.026,.088,'Ivory' if x>0 else 'Walnut',8)
  m.cyl((x,.244,.868),.027,.022,'Nickel',8)
 m.box((-.038,.275,.799),(.137,.051,.032),'Bistro')
 m.box((-.038,.275,.887),(.119,.012,.161),'Vellum')
 for z in [.931,.892,.871]:m.box((-.038,.266,z),(.094,.002,.006),'Marl')
 o=m.finish('Bistro setting %d'%k,parts);o.asset_mark();return o
def parasol(open0,tone):
 m=Mesh()
 m.box((0,0,.042),(.578,.542,.077),'Granite')
 m.cyl((0,0,.143),.071,.23,'Bistro',10)
 m.cyl((0,0,1.514),.037,2.981,'Bronze',10)
 m.ell((0,0,3.042),(.061,.061,.079),'Bistro',10)
 for a0 in ring(10):
  b=a0+tau/10
  if open0:
   p0=Z*2.99
   p=unit(a0)*1.733+Z*2.241;q=unit(b)*1.733+Z*2.241
   m.add([p,q,p0,p-Z*.123,q-Z*.123],[(0,1,2),(0,3,4,1)],tone)
   m.rod(p0,p,.014,'Waxed wood',6)
   m.rod(Z*2.105,p0.lerp(p,.62),.009,'Waxed wood',6)
   m.rod(p-Z*.124,q-Z*.124,.008,'Canopy light',6)
  else:
   pts=[]
   for i,(z,r) in enumerate([(2.975,.041),(2.671,.113),(2.235,.139),(1.699,.164),(1.451,.099),(1.197,.203),(1.11,.216)]):
    for n in (0,1,2):pts.append(unit(lerp(a0,b,n/2)-.031*i)*r*(1 if n!=1 else .714)+Z*(z-.057*(i==6 and n!=1)))
   m.add(pts,[(j,j+3,j+4,j+1) for j in [i*3+k for i in range(6) for k in [-0,1]]],tone)
   m.path(pts[::3],.005,'Bistro',5)
 if not open0:m.cyl((0,0,1.515),.119,.069,'Bistro',12)
 o=m.finish(('Open' if open0 else 'Stowed')+' shade • '+tone,parts);o.asset_mark();return o
def boxwood():
 m=Mesh();rd=Random(941)
 m.box((0,0,.316),(1.824,.593,.537),'Corten')
 m.box((0,0,.53),(1.868,.633,.071),'Bronze')
 m.box((0,0,.553),(1.792,.56,.061),'Dirt')
 for h in (.163,.441):m.box((0,0,h),(1.83,.599,.021),'Walnut')
 for s in (-1,1):
  m.box((s*.613,0,.042),(.194,.511,.086),'Rail')
 for j in range(63):
  p=V((rd.uniform(-.886,.887),rd.uniform(-.284,.284),.573))
  end=p+V((rd.uniform(-.116,.116),rd.uniform(-.103,.101),rd.uniform(.164,.595)))
  m.rod(p,end,.009,'Garden shade',4)
  for k in range(5):
   a=rd.random()*tau;t=p.lerp(end,(k+1)/5)
   leaf(m,t,unit(a)*.096+Z*rd.uniform(.014,.114),unit(a+pi/2)*.091,rd.choice(['Garden shade','Olive','Bud','Spruce']),False)
 o=m.finish('Trough • bay and ivy',parts);o.asset_mark();return o


def wet_terraces():
 shade=[parasol(o,c) for c in ['Linen','Red cloth','Dusk'] for o in (0,1)]
 stools=[chair(c) for c in ['Waxed wood','Cayenne','Table green','Lemon','Ivory']]
 tables=[cafe_table(i) for i in range(3)];hedge=boxwood()
 people=[seat(i) for i in [7,9,10]]
 rd=Random(655155)
 def table(q,a,col0,occupied=False):
  scatter(rd.choice(tables[1:]) if occupied else tables[0],q,a,1,GCAFE)
  for j,s in enumerate((-1,1)):
   p=local(q,a,rd.uniform(.663,.714)*s,rd.uniform(-.064,.085))
   bearing=a+rd.uniform(-.114,.112)+(pi if s>0 else 0)
   if not occupied:bearing+=rd.uniform(-.23,.25)
   scatter(stools[col0],p,bearing,1,GCAFE)
   if occupied:
    scatter(people[(int(4.28*q.x)+j)%3],p,bearing,1,GCAST)
 # Gaps between outdoor seating zones coincide with stairs and door axes.
 for j,(x0,x1,c) in enumerate([(-6.118,10.31,1),(18.315,27.133,0),(30.847,43.972,2),(47.426,55.916,3),(65.451,78.378,4)]):
  for s in [x0-.22,x1+.267]:
   scatter(hedge,rfh(s,-20.021,4.047),RFA+pi/2,1,GCAFE)
   scatter(hedge,rfh(s,-22.571,4.047),RFA+pi/2,1,GCAFE)
  count=max(1,int((x1-x0)/2.592))
  for k,x in enumerate(grid(x0+1.211,x1-1.211,count-1) if count>1 else [(x0+x1)/2]):
   for yy in [-19.48,-22.319]:
    if (count//2==k and count>=4) or rd.random()<.159:continue
    table(rfh(x,yy+rd.uniform(-.074,.126),4.049),RFA+rd.uniform(-.088,.073),c,yy>-21 and rd.random()<.422)
   if not k%2:scatter(shade[2*(j%3)+(1 if (j+k)%4==2 else 0)],rfh(x,-21.014,4.053),RFA,1,GCAFE)
  for qx in grid(x0+.811,x1-.814,max(2,int((x1-x0)/3.116))):
   if rd.random()<.774:scatter(hedge,rfh(qx,-23.376,4.049),RFA,1,GCAFE)
 for j,x in enumerate([.44,4.117,8.711,22.248,26.17,30.511,34.127,40.518,44.417,48.21,52.427,65.226,69.62,75.11]):
  table(rfh(x,-15.365,8.362),RFA-.357,rd.choice([0,2]),j in (1,6,11))
  scatter(hedge,rfh(x,-16.77,8.361),RFA,1,GCAFE)
  if j in (1,3,5,8,10,12):scatter(shade[j%3*2],rfh(x,-13.47,8.361),RFA,1,GCAFE)
 # Zen Cafe, next to the north gate of County Hall
 for j,y in enumerate([206.976,209.392,212.52,214.674]):
  table(ch(-4.797,y,.036),CA-pi/2,0,j==2)
  if j in (0,3):scatter(hedge,ch(-5.891,y,.04),CA+pi/2,1,GCAFE)
  if j in (1,3):scatter(shade[0],ch(-5.731,y,.043),CA,1,GCAFE)
 # People pausing at menus, terraces and a coffee queue
 faces=[0,10,7,5,13,6,11,14,8,1,10,7,8,15,0,9,1,10,14,11,13,7,15,0,8,7];face=0
 for x,y,z in [(32.6,-17.965,4.052),(29.88,-18.449,4.051),(5.566,-17.538,4.047),(42.311,-18.091,4.058),(46.751,-21.382,4.05),(72.282,-17.624,4.047),(40.336,-26.816,4.053),(20.711,-26.721,4.051),(8.88,-25.42,4.048),(35.486,-7.911,8.36),(24.319,-8.273,8.362),(63.466,-10.326,8.364),(49.426,-10.683,8.362)]:
  for j in range(rd.choice([1,2,2])):
   face+=1
   lookout(faces[face%len(faces)],rfh(x+.859*j,y+.221*j,z),RFA+rd.uniform(.411,2.184)+pi*j,0,rd.uniform(.958,1.043))
 def menu(p,a,title):
  m=Mesh();m.reset(p,a)
  for x in [-.298,.298]:
   for s in [-1,1]:m.beam((x,s*.255,0),(x,0,1.208),.034,.044,'Waxed wood')
  for z in (.207,1.127):
   m.box((0,-.203*(1.189-z),z),(.661,.049,.038),'Waxed wood')
  m.beam((0,-.211,.217),(0,-.018,1.119),.568,.029,'Dusk')
  for s in range(7):m.box((-.023,-.263+.203*(.304+s*.068),.304+s*.068),(.343+.05*(s%3),.007,.009),'Ivory')
  for text,z,h in [(title,.997,.076),('COFFEE',.873,.041)]:
   label(text,local(p,a,0,-.274+.206*z,z),h,'White',GCAFE,rot=(pi/2-.212,0,a))
  m.finish('Chalkboard • '+title,GCAFE)
 for x in (10.72,29.131,43.767,57.544,64.119):
  menu(rfh(x,-23.71,4.04),RFA+rd.uniform(-.581,.463),'MENU')
 menu(ch(-5.416,205.649,.033),CA-2.033,'ZEN CAFÉ')
wet_terraces()
log('Hospitality • river bistros & seating')

