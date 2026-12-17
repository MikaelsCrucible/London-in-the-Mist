from random import Random
detail_windows={}
def window(style,variant,lod):
 key=style,variant,lod
 if key not in detail_windows:
  m=Mesh()
  ma=['Window','Office','Reflect','Half blind','Desk','Lit','Curtain','Glints'][variant]
  if style in (0,1,4):
   if lod==0:sash(m,0,-.071,0,1.598,2.219,ma,'Dressed' if style==0 else 'Reveals',1,2,1)
   else:
    m.box((0,-.056,0),(1.69,.102,2.268),ma)
    m.box((0,-.138,-1.159),(2,.364,.124),'Stone')
    m.box((0,-.139,0),(.079,.149,2.347),'Reveals')
   if style==0 and not lod:
    for sign in [-1,1]:m.box((sign*.986,-.151,0),(.147,.381,2.733),'Portland')
    m.box((0,-.147,1.309),(2.449,.582,.19),'Dressed')
    m.box((0,-.159,1.447),(2.518,.617,.111),'Stone')
    m.box((0,-.156,1.56),(2.382,.39,.136),'Portland')
   if style==4 and not lod:
    m.path([(1.021*cos(u),-.227,1.231+.489*sin(u)) for u in grid(0,pi,10)],.108,'Lime')
   if not lod and variant in (3,4,5,6):
    for i in range(7 if variant==3 else 3):m.box((0,-.191,.991-.147*i),(1.549,.036,.081),'Reveals' if variant<4 else 'Curtain')
  else:
   m.box((0,-.104,0),(1.651,.157,2.382),ma)
   m.box((-.819,-.21,0),(.066,.198,2.397),'Cable' if style==2 else 'Steel')
   m.box((0,-.202,-1.138),(1.69,.18,.098),'Rail')
   if not lod:
    m.box((0,-.219,.542),(1.683,.164,.072),'Nickel')
    m.box((.004,-.221,0),(.054,.113,2.39),'Rail')
    if style==3:m.box((-.802,-.34,0),(.152,.28,2.428),'Portland')
  proto=m.finish(f'Fenestration {style} · {variant} · L{lod}',parts)
  detail_windows[key]=proto
 return detail_windows[key]
def urban():
 special={30656117:(0,8,38.9),5485985:(0,8,35),256497249:(4,6,28.4),46250966:(3,26,108),5987419:(2,6,27.3),822377413:(1,5,22.5),822377409:(3,13,54),39811548:(0,5,24.55),31117060:(3,8,35.6),1455597382:(2,15,62.41),535308533:(3,19,79.32),1455593628:(2,11,49.4),31117518:(1,5,24),78294:(1,7,30.91),5485995:(0,8,37),369231406:(1,7,35)}
 for i,(t,g,v) in buildings.items():
  if i in hero or g.is_empty:continue
  if stage>=11 and i in (133153176,133153169,1395753962,1395753985,1395753986,140470549,31117836,31119923,1902531,1105485949,78291,78284,547238381,547238388,547238386,547238387,5485985,369231406,78616,30656117,78294,139806330,114715673,1487538304,31117518,46138969,114715680):continue
  if stage>=11 and i in (162513945,1425352825,1149973649,1149973675,364238694,1149973677,367642700,367642724,367642699,5465171):continue
  if stage>=11 and i in (4245075,1455597382,535308528,1455593628,822377409,489689381,1453910402,1453910403,1453910404):continue
  if stage>=11 and 1486351451<=i<=1486351469:continue
  if stage>=10 and (i in waterfront or i in (27038418,151744360)):continue
  if stage>=9 and i in (256497249,5987419,46250966):continue
  c=centre(g);r=extent(c)
  if r>=1.13 or g.area<6 or t.get('building') in ['bridge','pier','floating_home','ship'] or (g.area<16 and not t.get('name')):continue
  h=block_height(t,v,g.area)
  rd=Random(i);x,y=c[:2]
  modern=x>185 and y>-164 or h>48 or t['building'] in ['office','apartments','hotel'] and rd.random()>.48
  style=rd.choice([2,2,3]) if modern else rd.choice([0,0,1,4])
  if g.area<111:style=1
  try:n=int(float(t.get('building:levels')))
  except:n=round((h-5)/(3.86 if modern else 4.131))
  if n<1 or not 2.57<(h-5)/max(1,n)<5.54:n=max(1,round((h-5)/3.97))
  style,n,h=special.get(i,(style,n,h))
  if g.area<39:h=min(h,10.49);n=1
  if t.get('building') in ('kiosk','shed','garage'):h=min(9.15,h);n=1
  h=max(h,7.77)
  name=t.get('name') or 'OSM '+str(i)
  trim=rd.choice(['Stone','Portland','Dressed','Marl']) if style in (0,1,4) else 'Steel'
  ma={0:rd.choice(['Portland','Lime','Portland','Stone']),1:rd.choice(['Stock','Brick','Brick red','Marl']),2:'Inky',3:rd.choice(['Portland','Slate','Marl']),4:rd.choice(['Stock','Brick','Portland'])}[style]
  if i==256497249:ma='Brick';trim='Stone'
  if i==46250966:ma='Portland'
  if i==5485985:ma='Portland'
  group=district(g)
  detailed=(r<.79 and abs(x)<425 and -568<y<332 and g.area>55 or i in special)
  m=Mesh()
  shape0=g.simplify(.243 if detailed else .746)
  m.prism(shape0,min(2.64,h-3),h,ma,'Slate')
  if n>=2 and detailed:
   m.prism(shape0.buffer(.393,join_style=2,mitre_limit=2),h-.37,h+.166,trim,'Roof lead')
   m.prism(shape0.buffer(.186,join_style=2,mitre_limit=2),h-.67,h-.442,'Reveals')
  for poly in polys(shape0):
   for ir,wall in enumerate([orient(poly).exterior,*orient(poly).interiors]):
    if ir and not detailed:continue
    for p,q in chain(list(wall.coords)):
     d=vec(q)-vec(p);length=d.length
     if length<2.012:continue
     a=angle(d);m.reset(pz(p,5.11),a)
     spacing=rd.uniform(3.13,4.16) if style in (0,1,4) else rd.uniform(2.98,4.9)
     num=max(1,round(length/spacing));dw=length/num
     dh=(h-5.13)/n
     sg=0 if detailed and not ir else 1
     if detailed and n>2:
      if style in (0,1,4):
       for z in [dh,dh*2,h-6.01]:m.box((length/2,-.129,z),(length+.089,.42,.215),trim)
       for j in range(0,num,3 if style==0 else 5):
        x0=j*dw+.117
        if style==0:
         m.box((x0,-.124,(h-5.12)/2),(.406,.32,h-5.12),'Dressed')
         m.box((x0,-.278,dh*1.02),(.547,.51,.41),trim)
        if j%2==0:m.cyl((x0+.214,-.201,(h-5.12)/2),.061,h-5.12,'Bronze',6)
       if length>7.4 and style!=4:
        for j in range(0,num,4):
         x0=(j+.42)*dw
         m.box((x0,1.42,h-4.01),(.986,1.461,2.68),ma)
         m.box((x0,1.42,h-2.661),(1.191,1.643,.186),trim)
         for s in [-1,1]:m.cyl((x0,1.42+s*.322,h-2.196),.223,.77,'Walnut',8)
      else:
       for k in range(n):
        m.box((length/2,-.075,dh*k),(length,.388,.256 if style==2 else .541),trim)
     offices={}
     for j in range(num):
      x0=(j+.5)*dw
      if dw<1.89:continue
      for k in range(n):
       z=(k+.5)*dh
       if z<1.22:continue
       unitkey=(k,j//(3 if style in (2,3) else 2))
       if unitkey not in offices:offices[unitkey]=rd.random() < (.139 if k<2 else .093 if style in (2,3) else .058)
       lit=offices[unitkey] and rd.random()<.895
       variant=rd.choices([4,5,6] if lit else [0,1,2,3,7],weights=[49,16,35] if lit else [42,27,10,5,16])[0]
       wscale=clamp(dw*.478,1,2.2)/1.61 if style in (0,1,4) else dw/1.68
       if k==0 and detailed and not ir and style in (1,4) and length>7 and i!=256497249 and rd.random()>.41:
        m.box((x0,-.164,dh*.453),(dw*.91,.32,dh*.823),'Shopfront')
        m.box((x0,-.377,dh*.826),(dw,.535,.674),rd.choice(['Rail','Teal','Walnut','Bronze']))
        for dx in [-.403,0,.403]:m.box((x0+dw*dx,-.356,dh*.394),(.085,.13,dh*.724),'Nickel')
       else:scatter(window(style,variant,sg),m.at((x0,0,z)),a,(wscale,1,dh*(.271 if style in (0,1,4) else .391)),group+'/Windows')
     if detailed and i in (5485985,5485995,369231406,78294,39811548,31117518) and length>5:
      z=h-5.121
      pyramid(m,length/2,4.35,z,z+6.741,length,8.76,length-.862,3.71,'Roof lead')
      for j in range(num):
       dormer(m,dw*(j+.5),.29,z+1.72,1.39,1.839)
      for j in [0,num-1]:
       spire(m,((j+.45)*dw,2.1,z),1.72,13.62 if i==5485985 else 9.55,ma,8,'Slate',1)
     if i==256497249 and length>9:
      for j in range(max(1,round(length/9))):
       x0=(j+.5)*length/max(1,round(length/9));z=h-5.12
       m.box((x0,3.42,z+2.242),(4.56,6.91,4.81),'Inky')
       pyramid(m,x0,3.416,z+4.64,z+8.641,4.66,6.83,2.181,3.52,'Rail')
       m.box((x0,3.42,z+9.381),(2.74,4.27,1.52),'Chassis')
       for u in range(5):m.box((x0,3.42,z+8.79+u*.278),(2.912,4.49,.079),'Cable')
       m.box((x0,-.41,dh*.648),(.775,.916,dh*1.29),'Granite')
  m.reset()
  if t.get('building')!='kiosk' and g.area>250:
   if modern or style in (2,3):
    for j in range(min(16,round(g.area/370))):
     x0=rd.uniform(g.bounds[0],g.bounds[2]);y0=rd.uniform(g.bounds[1],g.bounds[3])
     if not g.contains(Point(x0,y0)):continue
     m.box((x0,y0,h+.92),(3.32,4.23,1.91),'Slate')
     m.box((x0,y0,h+1.93),(3.491,4.381,.17),'Steel')
     if detailed:m.cyl((x0,y0,h+2.169),1.116,.424,'Chassis',12)
   else:
    for q in polys(g.buffer(-2.5).simplify(1.2)):
     m.prism(q,h-.35,h+1.95,'Slate','Roof lead')
     m.prism(q.buffer(-2.68),h+1.53,h+3.73,'Slate','Roof lead')
  o=m.finish(name,group)
  if o:o['osm_id']=str(i);o['roof_AOD']=h
 # Civic landmarks and the performance hall
 if stage<9:
  m=Mesh();m.reset((296.5,223.5,0),-.542)
  m.box((0,0,30.141),(50.27,37.237,11.15),'Portland')
  m.box((0,0,36.106),(51.11,38.182,.94),'Roof lead')
  for x in [-24.1,24.1]:
   m.box((x,0,29.32),(2.8,44.1,8.417),'Pavement')
   for y in grid(-15.9,15.9,5):m.cyl((x,y,35.84),.526,5.48,'Light grey')
  m.box((0,38,13.392),(71,5.8,.69),'Portland')
  for x in grid(-32,32,8):m.cyl((x,37.54,9.11),.52,8.46,'Stone',10)
  m.finish('Festival Hall | auditorium & terrace','60   SOUTH BANK/62   Southbank Centre')
  label('R O Y A L   F E S T I V A L   H A L L',(317.11,257.56,22.6),1.251,'Ivory','60   SOUTH BANK/62   Southbank Centre',rot=(pi/2,0,pi-.542))
 if stage>=10:return
 m=Mesh();m.reset((-377,-453,5.12),-.0664)
 for b in ring(4):
  m.reset(local((-377,-453,5.12),-.0664,-17,6.1,0),b-.0664)
  for z in [6.2,13.2,18.33,23.25,31.8]:
   m.box((0,0,z),(8.98,8.981,.339),'Ashlar')
  for z in [14.02,24.38]:
   for x0 in [-1.61,1.61]:lancet(m,x0,-4.49,z,2.451,6.12,'Window','Dressed',2,.15,1)
  m.rod((0,-4.316,21.405),(0,-4.58,21.405),1.252,'Blue steel',24)
  m.hoop((0,-4.57,21.405),1.253,.083,'Gilt',Y)
  m.path([(-.79,-4.62,21.97),(0,-4.62,21.405),(.645,-4.62,21.135)],.067,'Gilt',5)
 m.finish('St Margaret’s | belfry',GW+'/56   Westminster Abbey')
urban()
log('Districts • fenestration')
run('paving')

