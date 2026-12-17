# Westminster bridgehead & transit graphics
GTFL='11   PUBLIC REALM/11h   Transport'
for k,h,p in [('Post red','c22527',0),('Tube','102959',.025),('Printed','e6e1d3',0),('Steel band','646568',0),('Fascia','202930',0),('Stop red','e43722',3.81),('Go','5bffaa',2.37),('Wayline','eeac30',.02),('Off','15191a',0),('Neon','fdc281',1.27)]:
 material(k,h,.364,.167,p)
def streetloc(x,y):
 return pz((x,y),zstreet(x,y)+.015)
def disc_sign(m,x,y,z,r,t,mat,axis=Y):
 m.rod(V((x,y,z))-axis*t,V((x,y,z))+axis*t,r,mat,32)
def roundel(m,x,y,z,r,front=-1,writing='UNDERGROUND',g=GPC):
 p=V((x,y,z))
 # box profiles rather than a flat emblem
 for j in range(48):
  q=[p+V((cos(a)*size,d,sin(a)*size)) for d in (-.148*r,.148*r) for size,a in ((r,j*tau/48),(r,(j+1)*tau/48),(r*.641,(j+1)*tau/48),(r*.641,j*tau/48))]
  m.add(q,cube,'Post red')
 for k in [-1,1]:
  m.hoop(p+Y*k*r*.147,r,.024*r,'Marine',Y,48,6)
  m.hoop(p+Y*k*r*.147,.632*r,.026*r,'Marine',Y,48,6)
 m.box(p,(2.432*r,.389*r,.443*r),'Tube')
 if writing:
  for s in [-1,1]:
   label(writing,m.at((x,y+s*r*.212,z)),r*.262 if writing=='UNDERGROUND' else r*.389,'Backlit',g,rot=(pi/2,0,angle(m.u)+(pi if s>0 else 0)))
def station():
 m=Mesh();a=-.0184;p=V((-252.734,-319.778,6.966))
 m.reset(p,a)
 for x in ([] if stage>=11 else [0,-18.578,20.66]):
  m.cyl((x,0,1.721),.077,3.53,'Steel band',12)
  m.cyl((x,0,.431),.111,1.5,'Zinc',12)
  roundel(m,x,0,3.351,.664)
  for z in [1.013,1.493]:
   m.box((x,0,z),(.131,.352,.327),'Marine')
 for j,x in enumerate([] if stage>=11 else [-23.461,-12.366,-4.89,2.553,9.998,17.439,24.88]):
  name=['COFFEE','BAKERY','WESTMINSTER','UNDERGROUND','WESTMINSTER','NEWS','COFFEE'][j]
  tube=2<=j<=4;face='Tube' if tube else 'Emerald' if j%2 else 'Burgundy'
  m.box((x,2.16,3.122),(6.982,.483,.624),face)
  m.box((x,2.09,2.814),(6.813,.556,.031),'Interior light')
  label('   '.join(name) if not tube else name, m.at((x,1.889,3.131)),.366 if tube else .434,'Backlit',GPC,rot=(pi/2,0,a))
  for s in [-1,1]:
   m.box((x+3.221*s,4.591,1.638),(.291,1.963,3.382),'Bronze fins')
   m.box((x+3.276*s,4.591,.096),(.37,2.033,.291),'Zinc')
  if tube:
   m.box((x,5.673,1.364),(6.1,.137,3.212),'Black')
   m.box((x,4.423,.019),(5.134,2.53,.102),'Rail')
   for dx in [-2.24,-.73,.73,2.24]:
    m.box((x+dx,4.385,.592),(.218,1.661,1.236),'Steel')
    m.box((x+dx,4.46,1.233),(.252,1.72,.131),'Blackout')
    m.box((x+dx,3.554,1.161),(.121,.047,.067),'Go')
   if j!=3:
    m.box((x,5.56,2.211),(2.711,.142,.463),'Tube')
    label('District    •    Circle    •    Jubilee',m.at((x,5.45,2.215)),.158,'Backlit',GPC,rot=(pi/2,0,a))
  else:
   m.box((x,5.516,1.379),(5.992,.364,3.027),'Curtain')
   for k in range(4):
    xx=x+1.423*(k-1.5)
    m.box((xx,5.176,1.376),(1.353,.053,2.91),'Atrium glass')
    m.box((xx-.711,5.17,1.413),(.087,.203,2.953),'Marine')
  lightarea('Westminster • portico',m.at((x,3.761,3.682)),m.at((x,3.677,.961)),87,'ffdbac',3.71,1.11)
 # freestanding repeaters at the riverside exits, positioned away from stair centrelines
 for x,y,ang in [(-175.565,-306.851,.54),(-202.333,-350.706,-1.13)]:
  p=streetloc(x,y)
  m.reset(p,ang)
  m.box((0,0,.066),(.658,.527,.221),'Granite')
  m.cyl((0,0,1.401),.094,2.882,'Marine',10)
  roundel(m,0,0,3.004,.592)
 m.finish('Bridge Street entrance • portico and fare gates',GPC)
def traffic_lamp(red=False):
 m=Mesh()
 m.cyl((0,0,1.712),.062,3.572,'Wrought',12,.057);m.cyl((0,0,.418),.096,.967,'Marine',12)
 m.box((0,.049,2.893),(.561,.057,1.214),'White')
 m.box((0,0,2.893),(.504,.067,1.153),'Off')
 m.box((0,-.066,2.892),(.328,.294,1.013),'Black')
 for i,z in enumerate([3.208,2.894,2.578]):
  disc_sign(m,0,-.214,z,.133,.023,'Wrought')
  disc_sign(m,0,-.246,z,.104,.006,'Stop red' if i==0 and red else 'Go' if i==2 and not red else 'Off')
  for j in range(12):
   aa=grid(-.246,pi+.246,12)
   m.add([(.128*cos(aa[k]),-.232-y*(.118+.064*sin(aa[k])),z+.128*sin(aa[k])) for k,y in [(j,0),(j,1),(j+1,1),(j+1,0)]],[(0,1,2,3)],'Marine')
 m.box((0,.07,1.109),(.182,.236,.351),'Signal')
 m.box((0,.186,1.103),(.145,.031,.292),'Black')
 disc_sign(m,0,.211,1.107,.041,.009,'Steel')
 return asset(m,'Signal • '+('stop' if red else 'proceed'))
def callbox():
 m=Mesh();ma='Post red'
 m.box((0,0,.102),(.953,.943,.277),'Black')
 m.box((0,0,.229),(.926,.915,.166),ma)
 m.box((0,0,2.371),(.948,.938,.399),ma)
 m.ell((0,0,2.555),(.623,.618,.177),ma,20,8)
 m.box((0,.366,1.387),(.512,.103,.871),'Rail')
 m.box((0,.298,1.436),(.39,.076,.364),'Nickel')
 for a in ring(4):
  m.reset((0,0,0),a)
  m.box((-.407,-.409,1.376),(.109,.11,2.247),ma)
  m.box((0,-.447,2.38),(.869,.052,.249),'Backlit')
  for j in range(8):
   z=.419+j*.229
   m.box((0,-.416,z),(.714,.05,.213),'Atrium glass')
   m.box((0,-.452,z-.114),(.749,.048,.023),ma)
  for x in [-.343,-.179,.179,.343]:m.box((x,-.455,1.205),(.032,.047,1.832),ma)
  m.box((0,-.437,.283),(.77,.084,.156),ma)
  for k in [-1,0,1]:m.cyl((k*.049,-.479,2.568),.019,.053+(.036 if k==0 else 0),'Gold',6)
 m.reset();m.rod((.282,-.506,1.022),(.282,-.506,1.261),.019,'Nickel')
 return asset(m,'K6 • telephone kiosk')
def busstandard():
 m=Mesh();m.cyl((0,0,1.582),.052,3.258,'Post red',10)
 m.cyl((0,0,.554),.057,1.113,'Steel',10)
 m.box((0,0,2.796),(.568,.082,.825),'Porcelain')
 for s in [-1,1]:
  m.hoop((0,s*.054,2.916),.167,.039,'Red',Y,24,7)
  m.box((0,s*.072,2.916),(.466,.027,.087),'Red')
  m.box((0,s*.057,2.489),(.548,.044,.172),'Post red')
  m.box((0,s*.044,1.442),(.395,.05,.562),'White')
  for k in range(12):m.box((0,s*.078,1.211+k*.037),(.32,.024,.011),'Guide black' if k%5 else 'Red')
 disc_sign(m,0,0,3.479,.238,.051,'Post red')
 m.box((0,0,2.084),(.568,.084,.477),'White')
 return asset(m,'London bus stop • flag')
def waiting():
 m=Mesh()
 for x in [-2.296,0,2.296]:
  m.box((x,0,1.287),(.083,.126,2.57),'Rail')
  m.box((x,-.542,2.606),(.101,1.551,.104),'Marine')
 for s in [-1,1]:
  m.box((s*1.125,0,1.284),(2.164,.076,2.172),'Atrium glass')
  m.box((s*2.266,-.616,1.24),(.084,1.21,2.31),'Atrium glass')
  m.box((s*2.29,-1.18,1.311),(.089,.088,2.541),'Rail')
  m.box((s*1.117,-.156,1.471),(.883,.111,.741),'Printed')
  for j in range(14):m.box((s*1.117,-.224,1.147+j*.05),(.791,.022,.011),'Marine' if j%4 else 'Tube')
 m.box((0,-.564,2.681),(5.291,1.944,.116),'Rail')
 m.box((0,-1.497,2.656),(5.352,.156,.171),'Post red')
 for s in [-1,1]:
  m.box((0,-.581+s*.254,2.581),(3.811,.116,.041),'Interior light')
  m.box((s*1.708,-.381,.284),(.083,.343,.566),'Rail')
 m.box((0,-.378,.582),(3.85,.394,.124),'Post red')
 return asset(m,'Shelter • two bays')
def roadside():
 go=traffic_lamp();stop=traffic_lamp(True);k6=callbox();bus0=busstandard();shelter=waiting()
 rd=Random(659);service=json.loads((ROOT/'build/stops.json').read_text(encoding='utf8'))
 canon=[(i,t,LineString(p),w) for i,t,p,w in traffic if extent(p[0])<1.38]
 stripm=Mesh()
 for i,t,(x,y),v in geo['nodes']:
  if extent((x,y))>.894:continue
  if stage>=11 and ('coach drop' in t.get('description','').lower() or i==10984812026):continue
  k=t.get('highway');p=streetloc(x,y)
  if k not in ('traffic_signals','bus_stop') and t.get('amenity')!='telephone':continue
  pt=Point(x,y)
  d,i0=min((l.distance(pt),j) for j,(_,_,l,w) in enumerate(canon))
  i1,t1,line,w=canon[i0];u=line.project(pt);ab=line.interpolate(min(u+1,line.length));cd=line.interpolate(max(0,u-1));a=angle(vec(ab.coords[0])-vec(cd.coords[0]))
  if t.get('amenity')=='telephone':
   if -359<y<-319 and -204<x<226 or x>0 or d<2:continue
   a+=pi*(rd.randrange(2))
   scatter(k6,p,a,1,GTFL)
   if extent(p)<.67:
    for k0 in ring(4):
     label('TELEPHONE',local(p,a+k0,0,-.482,2.385),.128,'Black',GTFL,rot=(pi/2,0,a+k0))
  elif k=='traffic_signals':
   if (-359<y<-307 and -315<x<208) or d>10:continue
   point0=vec(line.interpolate(u).coords[0]);s=1 if (p-point0).dot(unit(a+pi/2))>0 else -1
   pos=local(point0,a,0,s*(w*.5+.516));pos.z=roadbase(*pos[:2])+.04
   scatter(go if i%3 else stop,pos,a-s*pi/2,1,GTFL)
  else:
   on=-358<y<-313 and -302<x<245
   if on:
    s=1 if y>-338 else -1
    lx=local(WB,WA,x+37,9.421*s)
    p=streetloc(*lx[:2]);a=WA+(pi if s<0 else 0)
   else:
    point0=vec(line.interpolate(u).coords[0]);s=1 if (p-point0).dot(unit(a+pi/2))>0 else -1
    a+=pi*(s<0)
    p=local(point0,a,0,w*.5+.976);p.z=roadbase(*p[:2])+.027
   scatter(bus0,p,a,1,GTFL)
   if t.get('shelter')!='no':
    h=local(p,a,-4.46,2.057)
    h.z=zstreet(*h[:2])-.005
    scatter(shelter,h,a,1,GTFL)
   letter=str(t.get('local_ref','•'))[:2]
   for s in [-1,1]:
    r=(pi/2,0,a+(pi if s>0 else 0))
    label(letter,local(p,a,0,.058*s,3.483),.278,'White',GTFL,rot=r)
    label('BUS STOP',local(p,a,0,.091*s,2.922),.076,'White',GTFL,rot=r)
    label('   '.join(service.get(str(i),['London'])[:2]),local(p,a,0,.056*s,2.103),.093,'Black',GTFL,rot=r)
    label(t.get('name','Westminster')[:25],local(p,a,0,.09*s,2.49),.049 if len(t.get('name',''))>17 else .066,'White',GTFL,rot=r)
   # bus cages
   if on:continue
   q=local(p,a,-3.43,-2.622)
   q.z=roadbase(*q[:2])+.085
   stripm.reset(q,a)
   for s in [-1,1]:
    for j in range(12):stripm.box((j*1.131-6.127,1.334*s,0),(.721,.105,.011),'Signal')
   for dx,txt in [(-1,'BUS'),(1,'STOP')]:
    tx=label(txt,local(q,a,dx,0,.007),.883,'Signal',GTFL,rot=(0,0,a-pi/2));tx.scale.y=1.832
 cut0=len(stripm.v)
 for x in [-272,-218,-151,149,205,247]:
  for s in [-1,1]:
   c=local(WB,WA,x+s*-3.478,s*9.172)
   p=streetloc(*c[:2]);a=WA+(pi if s<0 else 0)
   scatter(go,p,a-pi/2,1,GTFL)
   stripe=local(WB,WA,x,s*4.379);stripe.z=zstreet(*stripe[:2])+.017
   stripm.reset(stripe,a)
   for y in grid(-4.02,4.02,14):stripm.box((-2.11,y,.005),(.247,.181,.009),'Stripe')
   stripm.box((-3.245,0,(.067 if (x*s<0) else -.068)),(.206,5.933,.013),'Stripe')
   if abs(x)>179:
    m=label('LOOK RIGHT',local(stripe,a,0,5.064,.141),.378,'Stripe',GTFL,rot=(0,0,a+pi))
    m.rotation_euler.y=(-.021 if x*s<0 else .023)*-1
 if stage>=10:
  for j in range(cut0,len(stripm.v)):
   x,y,z=stripm.v[j]
   stripm.v[j]=(x,y,zstreet(x,y)+.0074+.003*(j%8>=4))
 stripm.finish('Cages, crossing studs & paint',GTFL)
station();roadside()
log('Tube and urban transport')

