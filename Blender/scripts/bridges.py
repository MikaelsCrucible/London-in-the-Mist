GWb='20   CROSSINGS/21   Westminster Bridge';GJ='20   CROSSINGS/22   Golden Jubilee';GH='20   CROSSINGS/23   Hungerford'
material('Mint','679484',.38,.31);material('Rib','4b736a',.45,.43)
material('Cast','34524b',.41,.5);material('Granite','a38e82',.55)
material('Streetlamp','ffe1b0',.32,.08,5.2,'ffdb95');material('Signal','e2b150',.41,.02,.19)
material('Stripe','ddd8c9',.59);material('Rust','885440',.71,.18)
material('Light grey','aaaead',.43,.53)
material('Cerulean','275689',.42)
def lantern(m,p,s=1,ma='Teal'):
 x,y,z=p
 for h,r,r2,d,material0 in [(-.07,.079,.125,.117,ma),(.04,.159,.186,.103,ma),(.347,.151,.242,.528,'Streetlamp'),(.616,.268,.263,.054,ma),(.735,.291,.063,.186,ma),(.852,.094,.069,.067,'Gilt'),(.938,.046,.012,.164,'Gilt')]:
  m.cyl((x,y,z+h*s),r*s,d*s,material0,8,r2*s,s=False,phase=pi/8)
 for a in ring(8,pi/8):
  m.rod(V(p)+Z*.036*s+unit(a)*.156*s,V(p)+Z*.602*s+unit(a)*.246*s,.014*s,ma,6)
  m.rod(V(p)+Z*.657*s+unit(a)*.285*s,V(p)+Z*.839*s+unit(a)*.074*s,.012*s,'Bronze',5)
 m.ell(V(p)+Z*.954*s,(.059*s,.059*s,.09*s),'Gilt')
def gothic_lamp(m):
 for z,r,h,r2,ma in [(0,.414,.14,.381,'Cast'),(.29,.324,.469,.291,'Rib'),(.789,.252,.612,.216,'Rib'),(1.31,.147,.726,.142,'Cast'),(2.006,.137,.781,.119,'Teal'),(2.438,.205,.134,.247,'Gilt'),(2.561,.242,.154,.182,'Rib'),(2.877,.136,.561,.066,'Gilt')]:
  m.cyl((0,0,z),r,h,ma,8,r2,s=False,phase=pi/8)
 for a in ring(8,pi/8):
  m.rod(unit(a)*.3+Z*.248,unit(a)*.215+Z*1.148,.033,'Mint',6)
  m.cyl(unit(a)*.216+Z*1.15,.047,.19,'Gilt',6,.006)
 for s in [-1,1]:
  q=[(s*.834*(1-cos(k)),0,2.522+.78*sin(k)) for k in grid(.049,pi*.5,15)]
  m.path(q,.061,'Rib',8)
  for x,y,z in q[3:-2:2]:m.ell((x,0,z-.093),(.043,.053,.072),'Gilt',7,4)
  m.path([(s*.826*cos(k),0,3.39+.731*(1-cos(k))) for k in grid(0,pi/2,10)],.053,'Cast')
  lantern(m,(s*.801,0,3.445),1.178,'Cast')
 m.hoop((0,0,3.347),.343,.039,'Gilt',Y,32)
 quatre(m,0,0,3.347,.314,.029,'Gilt')
 lantern(m,(0,0,4.105),1.227,'Cast')
def trefoil(width):
 # filled cast iron web using an actual three-lobed aperture
 m=Mesh()
 disc=lambda x,y:Point(x,y).buffer(.121,quad_segs=8)
 cut=sh.union_all([disc(.108,-.064),disc(-.108,-.064),disc(0,.092)])
 geo0=rect(-width*.5,-.243,width*.5,.243).difference(cut)
 m.prism(geo0,-.082,.082,'Mint')
 for loop in [cut.exterior]:
  for y in [-.091,.091]:m.path([(x,z,y) for x,z in loop.coords],.015,'Rib',5)
 m.v=[(x,-z,y) for x,y,z in m.v]
 return m
def plate(m,x,y,z,s):
 m.box((x,y,z),(.721,.119,.786),'Gilt')
 m.box((x,y+s*.072,z),(.665,.042,.732),'Red')
 m.box((x,y+s*.114,z),(.157,.041,.725),'Gilt')
 m.box((x,y+s*.13,z),(.658,.058,.15),'Gilt')
 for dx in [-.165,.165]:
  for dz in [-.188,.19]:m.ell((x+dx,y+s*.117,z+dz),(.097,.073,.106),'Cerulean' if dx*dz>0 else 'Gilt',8,5)
 m.hoop((x,y+s*.045,z),.572,.047,'Gilt',Y,24)
def line_box(m,x0,x1,y,w,lo,hi,mat):
 m.add([(x,yy,WZ(x)+z) for z in (lo,hi) for x,yy in ((x0,y-w*.5),(x1,y-w*.5),(x1,y+w*.5),(x0,y+w*.5))],cube,mat)
if stage>=10:run('iron')
PIERS=[-124.45,-93.08,-57.68,-19.66,20.04,58.33,93.19,124.54]
def bridge():
 m=Mesh()
 for j,x in enumerate(PIERS):
  p=wp(x,0,0);h=p.z
  m.reset((p.x,p.y,0),WA)
  if j in (0,7):
   m.box((0,0,(h-3)/2),(4.091,26.74,h+3),'Granite')
  else:
   for b,t,w,w1,ma in [(-4,1.619,5.15,4.29,'Damp'),(1.619,3.72,4.29,3.896,'Moss'),(3.72,4.28,3.9,3.72,'Damp'),(4.28,5.26,3.72,3.654,'Stone'),(5.26,h-1.14,3.38,3.16,'Granite')]:
    pyramid(m,0,0,b,t,w,25.79,w1,25.79,ma)
   for sign in [-1,1]:
    for z0,z1,r0,r1,ma in [(-4,1.661,3.17,2.76,'Damp'),(1.661,3.04,2.76,2.58,'Moss'),(3.04,4.42,2.58,2.334,'Damp'),(4.42,5.15,2.334,1.32,'Granite'),(5.15,h-.98,1.32,1.127,'Granite')]:
     m.cyl((0,sign*12.83,(z1+z0)/2),r0,z1-z0,ma,8,r1,s=False,phase=pi/8)
    for z in [2.27,3.027,3.664,4.31,5.27,5.61,6.17,6.72]:
     rr=2.67-(z-2.27)*.144 if z<4.412 else 1.301
     m.cyl((0,sign*12.83,z),rr,.032,'Reveals',8,s=False,phase=pi/8)
  for sign in [-1,1]:
   m.cyl((0,sign*12.72,h-.354),1.036,3.247,'Granite',8,s=False,phase=pi/8)
   for z,r,t,ma in [(h-1.53,1.18,.166,'Stone'),(h-.2,1.093,.14,'Recess'),(h-.09,1.132,.14,'Granite'),(h+1.22,1.102,.154,'Stone'),(h+1.32,1.165,.151,'Granite')]:
    m.cyl((0,sign*12.72,z),r,t,ma,8,s=False,phase=pi/8)
 m.finish('Masonry • splayed cutwaters',GWb)
 m=Mesh();m.reset(WB,WA)
 for idx,(x0,x1) in enumerate(chain(PIERS)):
  a=x0+1.417;b=x1-1.417
  mid=(a+b)*.5;w=(b-a)*.5
  def az(x):
   u=(x-mid)/w
   return 4.32+(WZ(x)-5.823)*sqrt(max(0.,1-u*u))
  q=[mid+w*sin(t) for t in grid(-pi/2,pi/2,48)]
  for l,r in chain(q):
   for y in grid(-11.524,11.524,11):
    for z,d,t in [(.28,.212,.454),(.068,.399,.077),(.525,.34,.09)]:
     m.beam((l,y,az(l)+z),(r,y,az(r)+z),d,t,'Rib' if z!=.28 else 'Chassis')
   for sign in [-1,1]:
    y=sign*12.763
    m.add([(x,yy,z) for yy in (y-.186,y+.186) for x,z in [(l,az(l)),(l,az(l)+.795),(r,az(r)+.795),(r,az(r))]],cube,'Mint')
    for e in [.016,.188,.762]:
     m.beam((l,y+sign*.169,az(l)+e),(r,y+sign*.169,az(r)+e),.209,.089,'Rib')
    if az(l)+.704<WZ(l)-1.27:
     m.box((l,y,WZ(l)*.5+az(l)*.5-.182),(.091,.263,WZ(l)-az(l)-1.92),'Cast')
  for x in grid(a,b,18):
   m.box((x,0,WZ(x)-1.215),(.241,25.162,.317),'Chassis')
   for y in grid(-11.524,11.524,11):
    if az(x)+.55<WZ(x)-1.35:m.box((x,y,(az(x)+WZ(x)-.67)*.5),(.16,.207,WZ(x)-az(x)-1.61),'Rib')
  for s in [-1,1]:
   for x,d in [(a,1),(b,-1)]:
    if stage>=10:
     haunch(m,x,d,s,w,az)
     continue
    plate(m,x+1.131*d,12.93*s,WZ(x)-2.021,s)
    for dx in grid(1.97,min(7.81,w*.59),6):
     if stage>=10 and dx<2.317:continue
     xx=x+d*dx;lo=az(xx)+.82;hi=WZ(xx)-1.115
     if hi-lo>.199:
      rr=min(.424,(hi-lo)*.48)
      m.hoop((xx,s*12.899,(lo+hi)/2),rr,.049,'Mint',Y,16)
      quatre(m,xx,s*12.917,(lo+hi)/2,rr*.924,.035,'Rib',5)
 m.finish('Seven elliptical spans • twelve ribs each',GWb)
 m=Mesh();m.reset(WB,WA)
 for x0,x1 in chain(grid(PIERS[0],PIERS[-1],167)):
  line_box(m,x0,x1,0,25.713,-1.11,-.19,'Chassis')
  line_box(m,x0,x1,0,17.641,-.238,0,'Road')
  line_box(m,x0,x1,0,.139,.001,.007,'Stripe')
  for s in [-1,1]:
   line_box(m,x0,x1,s*10.8,4.02,-.28,.131,'Pavement')
   line_box(m,x0,x1,s*8.87,.243,-.15,.148,'Stone')
   for y,w in [(6.392,.118),(8.651,.085)]:line_box(m,x0,x1,s*y,w,.004,.011,'Stripe')
   for w,z,h,ma in [(.452,-1.056,.695,'Mint'),(.557,-.472,.141,'Cast'),(.423,-.292,.459,'Mint'),(.408,.116,.146,'Rib'),(.319,.228,.145,'Mint'),(.237,.339,.102,'Rib'),(.296,.857,.127,'Mint'),(.423,.965,.118,'Teal'),(.293,1.079,.086,'Mint')]:
    line_box(m,x0,x1,s*12.705,w,z,z+h,ma)
 for x in range(-123,123,6):
  for s in [-1,1]:
   line_box(m,x,x+2,s*3.151,.123,.004,.012,'Stripe')
   z=WZ(x)
   m.cyl((x,s*6.735,z+.363),.066,.719,'Inky',10,.051)
   m.cyl((x,s*6.735,z+.62),.059,.058,'Stripe')
   m.box((x,8.52*s,z+.017),(.521,.341,.021),'Inky')
   for j in range(10):m.box((x+(j-4.5)*.047,8.52*s,z+.036),(.022,.326,.015),'Light grey')
 if stage>=10:
  for s in [-1,1]:
   for y,z,r,ma in [(12.711,1.163,.113,'Parapet'),(12.586,1.077,.053,'Mint'),(12.846,1.055,.046,'Cast'),(12.907,-.962,.054,'Rib'),(12.536,.901,.022,'Parapet'),(12.593,.368,.026,'Mint')]:
    m.path([(x,y*s,WZ(x)+z) for x in grid(PIERS[0],PIERS[-1],167)],r,ma,10)
 m.finish('Carriageway • kerbs, drains & cycle tracks',GWb)
 proto=None;lm=None
 for s in [-1,1]:
  for j,x in enumerate(PIERS):
   place=wp(x,s*12.72,1.424)
   if lm is None:
    m=Mesh();gothic_lamp(m);lm=m.finish('Barry • triple lantern',GWb,place,WA);lm.asset_mark()
   else:clone(lm,GWb,place,WA)
   li=light('Pier light','POINT',place+Z*4.061,119,'ffda9a',GWb);li.data.shadow_soft_size=.657
  for a,b in chain(PIERS):
   n=round((b-a-1.43)/.544);w=(b-a-1.43)/n
   for j in range(n):
    x=a+.715+w*(j+.5);p=wp(x,12.713*s,.632)
    if not proto:
     proto=trefoil(.544).finish('Trefoil panel',GWb,p,WA);proto.asset_mark();o=proto
    else:o=clone(proto,GWb,p,WA)
    o.scale.x=w/.544;o.rotation_euler.y=3.64*x/124.5**2
 m=Mesh();m.reset(WB,WA)
 for x in grid(-123,123,512):
  for s in [-1,1]:
   m.ell((x,s*12.991,WZ(x)-.347),(.051,.042,.068),'Gilt',6,4)
   m.rod((x,12.941*s,WZ(x)-.773),(x,13.034*s,WZ(x)-.773),.031,'Mint',6)
 m.finish('Iron pins & gilt rosettes',GWb)
bridge()
log('Seven spans')

def stair(p,q,width,n,group,name,mat='Pavement',solid=False):
 p,q=vec(p),vec(q)
 m=Mesh();a=angle(q-p);w=hypot(*(q-p)[:2]);m.reset(p,a);d=q.z-p.z
 for j in range(n):
  h=d*(j+1)/n;dep=h+.19 if solid else .438
  m.box(((j+.5)*w/n,0,h-dep/2),(w/n+.007,width,dep),mat)
  m.box((j*w/n+.032,0,h+.003),(.055,width,.018),'Light grey')
 for s in [-1,1]:
  y=s*(width*.5-.049)
  m.beam((0,y,-.17),(w,y,d-.17),.103,.353,'Steel')
  for u in grid(0,1,max(4,n//3)):
   m.cyl((w*u,y,u*d+.455),.043,1.161,'Light grey',7)
  for z in [.38,.68,1.02]:m.rod((0,y,z),(w,y,d+z),.041,'Steel',8)
 return m.finish(name,group)
def approaches():
 m=Mesh();m.reset(WB,WA)
 for s,end,z in [(1,269.15,5.1),(-1,297.41,5.12)]:
  for y,w,d,h,mat in [(0,25.651,-4,-.102,'Stone'),(0,17.63,-.146,0,'Road'),(0,.14,0,.009,'Stripe')]+[(side*yy,w,d,h,mat) for side in [-1,1] for yy,w,d,h,mat in [(10.824,4.18,-.16,.135,'Pavement'),(8.87,.22,0,.157,'Stone'),(6.392,.103,.002,.012,'Stripe')]]:
   x0=124.36*s;x1=end*s
   m.add([(x,yy,zz+u) for u in (d,h) for x,yy,zz in [(x0,y-w/2,WZ(124.36)),(x1,y-w/2,z+.041),(x1,y+w/2,z+.041),(x0,y+w/2,WZ(124.36))]],cube if s>0 else [tuple(reversed(f)) for f in cube],mat)
  for x in grid(125.4,end-2.2,int((end-126)/6)):
   h=lerp(WZ(124.36),z+.041,(x-124.36)/(end-124.36))
   for k in (-1,1):
    m.beam((x*s,k*3.171,h+.014),((x+2)*s,k*3.171,h-.028),.137,.012,'Stripe')
    if 147<x<174 or 217<x<228:continue
    m.cyl((s*x,6.73*k,h+.368),.072,.725,'Inky',10,.058)
    m.cyl((s*x,6.73*k,h+.619),.066,.081,'Stripe')
  for k in (-1,1):
   x0=151 if s<0 else 142
   for j in range(11):
    x=x0+j*1.54
    h=lerp(WZ(124.36),z+.041,(x-124.36)/(end-124.36))
    m.box((s*x,k*12.681,h+.557),(1.54,.472,1.16),'Granite')
    m.box((s*x,k*12.681,h+1.145),(1.54,.563,.12),'Pavement')
 m.finish('Bridge Street • twin gradients',GWb)
 stair((92.99,-312.49,5.109),(91.59,-327.73,8.799),7.164,23,GWb,'County Hall stairs',solid=True)
 stair((100.6,-312.47,5.104),(99.18,-327.75,8.613),7.11,23,GWb,'South Bank stairs',solid=True)
 stair((-165.11,-305.88,5.13),(-165.27,-323.77,8.821),5.726,25,GWb,'Embankment steps',solid=True)
 stair((-171.14,-305.96,5.13),(-171.24,-323.8,8.699),5.122,24,GWb,'Westminster Pier stairs',solid=True)
 stair((-173.69,-363.74,5.13),(-173.78,-348.48,8.631),5.33,22,GWb,'Boudicca stairs',solid=True)
 stair((-271.22,-345.53 if stage>=10 else -344.14,5.12),(-271.13,-343.10 if stage>=10 else -341.71,6.627),6,10,GWb,'Station crossing • south',solid=True)
 # Pedestrian descent to the north and south of Bridge Street
 for x0,x1,y0,y1,s in [(-279,-229,-346.83,-352.33,-1),(-301,-199,-321.33,-313.49,1),(-245,-186,-321.7,-306.21,1),(102,142,-327,-316.4,1),(95,146,-354.55,-366.2,-1)]:
  if stage>=11 and x0==-301:continue
  if stage>=11 and x0==-245:x0=-214.701
  m=Mesh()
  def za(x):return 5.118+3.72*(clamp((x+334.4)/173) if x<0 else clamp((232-x)/145))+.131
  def y(x):return (-338.32-(x+37)*.0184)+s*12.88
  n=max(11,round((za((x0+x1)/2)-5.115)/.157))
  for j in range(n):
   ab=[]
   for x,u in [(x0,j/n),(x1,j/n),(x1,(j+1)/n),(x0,(j+1)/n)]:
    ab.append((x,lerp(y(x),y1,u),lerp(za(x),5.133,j/n)))
   m.add([(x,b,4.92) for x,b,z in ab]+ab,cube if s>0 else [tuple(reversed(f)) for f in cube],'Pavement')
  m.finish('Street transitions',GWb)
approaches()
def railing(m,a,b,height=1.157,thin=False,mat='Steel'):
 a,b=vec(a),vec(b);w=(b-a).length
 for u in grid(0,1,max(1,int(w/1.696))):
  p=a.lerp(b,u);m.rod(p,p+Z*height,.037,mat,6)
 for z in [height,height-.226,.128]:m.rod(a+Z*z,b+Z*z,.046 if z==height else .027,mat,8)
 if not thin:
  for z in grid(.228,height-.31,6):m.rod(a+Z*z,b+Z*z,.009,'Cable',5)
def jubilee():
 m=Mesh();m.reset(J0,JA)
 m.box((150.51,24.01,9.46),(486,31.19,1.74),'Rail')
 for dy in grid(12.9,35.21,5):
  m.box((151,dy,10.34),(487,3.732,.22),'Chassis')
  for y in [-.719,.719]:m.box((151,dy+y,10.576),(487,.14,.22),'Nickel')
  for x in grid(-89,390,300):m.box((x,dy,10.444),(.197,2.52,.16),'Walnut')
 for y in [8.83,39.45]:
  for z in [8.36,11.36,13.61]:m.box((150,y,z),(487,.649,.422),'Rail')
  for j,x in enumerate(grid(-90,391,184)[:-1]):
   m.beam((x,y,8.36),(x+2.614,y,13.61),.283,.33,'Chassis')
   m.beam((x,y,13.61),(x+2.614,y,8.36),.279,.33,'Chassis')
   if j%3==0:m.box((x,y,10.88),(.393,.438,5.29),'Rail')
 for x in [6,53.31,100.55,147.76,195.02,242.32,289.62,336.96,384.22,-42,-86]:
  for y in [12,35]:
   m.cyl((x,y,2.61),2.469,11.91,'Damp',16,1.874)
   for z in [3.66,5.14,7.66]:m.cyl((x,y,z),2.33,.284,'Chassis',16)
  m.box((x,23.98,8.17),(3.881,32,.837),'Chassis')
 m.finish('Charing Cross • six railway tracks',GH)
 m=Mesh();m.reset(J0,JA)
 for i,(y,sgn) in enumerate([(0,-1),(48.2,1)]):
  m.box((162.5,y,11.442),(325,4.815,.756),'Light grey')
  m.box((162.5,y,11.809),(325,4.673,.058),'Pavement')
  for dy in [-1.83,0,1.83]:m.box((162.5,y+dy,10.961),(325,.328,.739),'Steel')
  for v in [-1,1]:
   x0=0;x1=320.59 if i==0 and v<0 else 324.77
   railing(m,(x0,y+v*2.36,11.82),(x1,y+v*2.36,11.82),1.36)
   for x in grid(.52,323.65,72):
    m.rod((x,y+v*2.319,11.76),(x,y+v*2.668,13.104),.051,'Light grey',6)
    m.box((x,y+v*2.295,12.84),(.276,.074,.149),'Pod LED')
  for x in grid(.1,324.9,180):
   m.box((x,y,11.839),(.028,4.68,.007),'Reveals')
  for j,x in enumerate([12.913,60.112,107.38,154.62,201.887,249.15,296.416]):
   foot=V((x,y+sgn*4.528,4.348));top=V((x+(-1)**j*4.225,y-sgn*2.76,34.775))
   m.cyl((x,y+sgn*5.472,.632),2.658,7.389,'Granite',24,2.441)
   m.cyl((x,y+sgn*5.472,1.683),2.691,3.356,'Damp',24)
   m.rod(foot,top,.763,'Enamel',16,.356)
   for u in [.063,.182,.47,.82,.951]:
    m.rod(foot.lerp(top,u),foot.lerp(top,u+.007),.841-.42*u,'Steel',16)
   m.ell(top,(.462,.473,.819),'Enamel')
   for sign in [-1,1]:
    for k in [1,2,3,4,5]:
     tie=(x+sign*k*4.461,y+sgn*2.71,11.151)
     if tie[0]<.182 or tie[0]>324:continue
     anchor=top-Z*k*.326
     m.rod(anchor,tie,.058,'Ivory',8)
     m.rod(tie,V(tie).lerp(anchor,.104),.113,'Light grey',8,.082)
     m.beam((tie[0],y-sgn*2.37,11.241),tie,.174,.269,'Light grey')
   for u in [-1,1]:
    m.rod(top,(x+u*3.84,y-sgn*6.98,6.752),.099,'Ivory',8)
    m.rod((x+u*3.84,y-sgn*6.98,6.752),(x,y-sgn*9.651,8.417),.286,'Steel',8)
  for x in grid(6.23,316.81,14):
   m.cyl((x,y-sgn*2.293,13.93),.069,4.21,'Steel',10,.055)
   m.rod((x,y-sgn*2.293,15.991),(x,y-sgn*.694,15.722),.059,'Steel',6)
   m.ell((x,y-sgn*.625,15.73),(.218,.579,.117),'Streetlamp',10,6)
 m.box((322.81,0,11.48),(4.37,4.848,.719),'Pavement')
 m.box((3.31,48.2,11.48),(8,6.69,.719),'Pavement')
 m.finish('Twin walks • fan stays and raking masts',GJ)
 stair((176.959,153.236,5.143),jp(322.427,-2.358,.026),3.98,39,GJ,'Lambeth • 39 treads')
 stair((-128.362,313.221,5.164),jp(.05,0,.026),4.451,40,GJ,'Embankment station • western landing')
 stair((216.709,211.253,5.147),jp(324.923,48.27,.021),4,38,GJ,'Festival Hall • stair')
 stair((-103.62,364.454,5.163),jp(.08,48.228,.021),4.268,38,GJ,'Villiers Street • stair')
jubilee()
log('Twin footbridges')

