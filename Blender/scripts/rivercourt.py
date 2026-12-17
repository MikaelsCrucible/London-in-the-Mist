"""Whitehall Court and Waterhouse's National Liberal Club, garden frontage.

U increases north, V inland. All Zs in this file are AOD. The parcel line in OSM encloses
the low terraces as well as the upper blocks. TQ3080 profiles separate the two heights.
Court01/03/04/06/08 constrain the order of roof pavilions, loggias and cresting.
Inner courts and rear faces continue to use the perimeter kit. No photographs are used as textures.
"""
def rivercourt13():
 group='30   CITY /33   Whitehall Court'
 live=group+'/33a   River front • Archer and Green'
 club=group+'/33b   National Liberal Club • Waterhouse'
 high=group+'/33c   Pavilions and roof lanterns'
 rd=Random(5485985);alt=Random(18551769)
 def at(u,v,h=0):return wc(u,v,h-5.12)
 def frame(m,x=0.,y=0.,off=0.):
  m.reset(at(x,y),VA+off);return m
 def wall(m,x,y,z,b,h,ma,d=.67):
  if b>.001 and h>.001:m.box((x,y+d*.5,z+h*.5),(b,d,h),ma)
 def box(m,x,y,z,w,d,h,ma):m.box((x,y,z),(w,d,h),ma)
 def under(m,x,y,z,w,h,d,t='Paine'):
  # Quarter-round console under a projecting sill.
  f=[(-.032,-h),(-.174*d,-h),(-.21*d,-.792*h),(-.344*d,-.557*h),(-.737*d,-.28*h),(-d,-.154*h),(-d,0),(0,0)]
  q=[(x+s*w*.5,y+a,z+b) for s in (-1,1) for a,b in f]
  m.add(q,side(len(f))+[tuple(range(len(f)-1,-1,-1)),tuple(range(len(f),2*len(f)))],t)
 def glazing():
  # Thin exterior pane over real reveals, with a mild uneven reflection. No view-space interiors.
  ma=material('Court • drawn glass','73817d',.111,.043)
  t=ma.node_tree;bs=t.nodes['Principled BSDF'];out=t.nodes['Material Output']
  geom=node(t,'ShaderNodeNewGeometry',-1176,-314)
  film=noise(t,geom,-891,-315,1.148,2)
  b=bump(t,film,-612,-355,.014,.26)
  metal=node(t,'ShaderNodeBsdfAnisotropic',-121,175,'Wavy reflection');metal.inputs['Color'].default_value=(.892,.918,.94,1)
  metal.inputs['Roughness'].default_value=.112;wire(t,b,metal,0,'Normal')
  fr=node(t,'ShaderNodeFresnel',-329,633,'Old glass');fr.inputs['IOR'].default_value=1.523;wire(t,b,fr,0,'Normal')
  base=op(t,'ADD',-33,627,.058);wire(t,fr,base);base.use_clamp=True
  clear=node(t,'ShaderNodeBsdfTransparent',-113,374,'Through to curtains');clear.inputs[0].default_value=(.812,.889,.92,1.)
  mix0=node(t,'ShaderNodeMixShader',248,404);wire(t,base,mix0);wire(t,clear,mix0,0,1);wire(t,metal,mix0,0,2)
  out.location=(493,419);wire(t,mix0,out);t.nodes.remove(bs)
  for name,color,rough in [('Court • damask','837768',.85),('Court • voile','b0a68e',.92),('Court • mahogany','432a1d',.41),('Court • enamel','404950',.298),('Court • room','252a2c',.77),('Court • dormer','4d5156',.47)]:
   material(name,color,rough,.364 if 'enamel' in name else .023)
  weathered('Court • dormer',.43,.261,.365)
 glazing()
 # A single window contains an outer casement, the two stops, the glazed face, an inner lining
 # and either roller blinds, gathered curtains or a reading lamp. Local nominal opening 1 x 2 m.
 def pane_variant(i):
  m=Mesh()
  for sign in (-1,1):
   box(m,.484*sign,.093,1,.044,.144,2.017,'Court • mahogany')
   box(m,.466*sign,.069,1,.028,.082,1.986,'Stone sash')
   box(m,.43*sign,.079,1,.018,.045,1.971,'Cedar')
  for z in (.024,.062,1.961,1.996):box(m,0,.096,z,1,.107,.039,'Stone sash')
  for z in ((.627,1.457) if i%4==0 else (1.136,)):
   box(m,0,.105,z,.91,.079,.031,'Court • mahogany')
   box(m,0,.082,z+.022,.919,.062,.033,'Stone sash')
  if i in (1,2,4,6,8):box(m,0,.116,1,.035,.057,1.941,'Stone sash')
  m.face([(-.481,.133,0),(.482,.133,0),(.482,.137,2),(-.481,.133,2)],'Court • drawn glass')
  back=['Parlour','Court • room','Office','Court • room','Court • room','Desk','Court • room','Parlour','Curtain','Parlour'][i]
  box(m,0,.506,.997,1.053,.082,2.069,back)
  for s in (-1,1):
   box(m,.517*s,.299,1,.048,.427,2.071,'Paine')
   box(m,0,.261,1+s*1.027,1.041,.479,.061,'Rustication')
  if i in (0,3,4,8):
   width=alt.uniform(.104,.296)
   for s in [-1,1]:
    edge=width*alt.uniform(.717,1.035)
    for j in range(9):
     u=(j+.5)/9;w=.035*sin(pi*j*.776)
     def pleat(t,z):
      return (s*(.488-edge*t*(1-.35*max(0,1-abs(z-.842)))),.388+.037*sin(t*7*pi)+w*.19,z)
     m.face([pleat(q,z) for q,z in [(u-.058,.017),(u+.058,.017),(u+.058,.826),(u-.058,.826)]],'Court • voile')
     m.face([pleat(q,z) for q,z in [(u-.058,.826),(u+.058,.826),(u+.058,1.983),(u-.058,1.983)]],'Court • voile')
    box(m,s*(.477-edge*.32),.327,.808,edge*.81,.041,.057,'Court • damask')
  elif i in (1,6,7):
   count={1:5,6:12,7:21}[i]
   for j in range(count):box(m,0,.299,1.94-j*.077,.969,.067,.063,'Drape' if i!=7 else 'Court • damask')
   for s in (-1,1):
    m.rod((s*.381,.253,1.99),(s*.381,.253,1.969-count*.077),.0067,'Cedar',4)
   box(m,0,.291,1.958-count*.077,.965,.094,.042,'Cedar')
  elif i in (2,5):
   box(m,.096,.35,.357,.757,.223,.083,'Court • mahogany')
   m.cyl((-.123,.334,.542),.022,.348,'Bronze',6)
   m.cyl((-.123,.334,.759),.146,.156,'Lamp bay' if i==5 else 'Drape',9,.101)
   for j in range(4):box(m,.281+j*.038,.336,.471,.033,.102,.156+(.04 if j%2 else 0),'Cedar')
  return asset(m,'Archer • glazed sash %02d'%(i+1))
 windows=[pane_variant(i) for i in range(10)]
 def pane(m,x,y,z,w,h,g,seed=-1):
  if seed<0:seed=alt.choice([0,0,1,2,3,3,4,4,5,6,7,8,9,9,2,3,0,1,4,9])
  pos=m.at((x,y,z));scatter(windows[seed],pos,atan2(m.u.y,m.u.x),(w,1,h*.5),g)
 # A mullioned opening in a continuous masonry bay. The glass lies inside the reveal.
 def bay(m,x,y,z,w,top,n,g,ma='Soane',sill=.546,head=.514,depth=.718,arch=False,order0=0):
  t=z+sill;H=top-head
  if H<=t+.16:return
  flank=min(w*.182,.539);mull=.201 if w>3.47 else .154
  opening=(w-2*flank-(n-1)*mull)/n
  if opening<.26:return
  wall(m,x,y,z,w,sill,ma,depth);wall(m,x,y,H,w,top-H,ma,depth)
  for s in (-1,1):wall(m,x+s*(w-flank)*.5,y,t,flank,H-t,ma,depth)
  for j in range(n):
   a=x+(opening+mull)*(j-(n-1)*.5);rad=opening*.5
   if j>0:wall(m,a-rad-mull*.5,y-.051,t,mull,H-t,'Jones',depth+.051)
   lint=H-rad if arch else H
   if arch:
    for q0,q1 in chain(grid(0,pi,10)):
     c0,c1=[(a+rad*cos(v),lint+rad*sin(v)) for v in (q0,q1)]
     m.add([(u,df,k) for df in (y,y+depth) for u,k in (c0,c1,(c1[0],H+.013),(c0[0],H+.013))],cube,ma)
    m.path([(a+rad*cos(v),y-.039,lint+rad*sin(v)) for v in grid(0,pi,12)],.051,'Jones',6)
    m.face([(a+rad*cos(v),y+.246,lint+rad*sin(v)) for v in grid(0,pi,12)],'Window')
    box(m,a,y+.101,lint,opening,.194,.092,'Stone sash')
   pane(m,a,y+.048,t,opening+.006,lint-t,g)
   box(m,a,y-.036,lint-.257*(lint-t),opening+.18,.166,.103,'Jones')
  for s in (-1,1):
   edge=x+s*(w*.5-flank*.828)
   if order0:order(m,edge,y-.097,t-.037,H-t,.089 if w<3.49 else .116,'Jones',0,0)
   else:box(m,edge,y-.024,(H+t)*.5,.14,.129,H-t,'Paine')
  box(m,x,y-.099,t-.119,w-.126,.313,.157,'Jones')
  if w>1.56:runoff(m,x,y-.004,t-.216,w-.321,alt.random())
 def chimney(m,x,y,h,w=1.56,d=2.774,z=39.03):
  wall(m,x,y-d*.5,z,w,h-z-.228,'Paine',d)
  for s in (-1,1):
   box(m,x+s*(w*.5-.032),y,(h+z)*.5,.089,d+.044,h-z-.092,'Soane')
  for f,ww,k in [(.728,.193,.139),(.39,.253,.186),(.137,.37,.212)]:
   box(m,x,y,h-f,w+ww,d+ww,k,'Jones')
  pyramid(m,x,y,h-.063,h+.288,w+.291,d+.294,w*.733,d*.722,'Roof lead')
  for j in range(3):
   q=y+d*.291*(j-1)
   box(m,x,q,h+.299,w*.582,.287,.048,'Dull lead')
   if h>=48:
    for s in (-1,1):
     box(m,x+s*w*.273,q,h+.437,.117,.438,.423,'Paine')
    box(m,x,q,h+.413,w*.477,.247,.245,'Recess')
  if h>=48:
   # Twin weathered stone slopes above the ventilated flue.
   pyramid(m,x,y,h+.609,h+1.193,w+.172,d+.188,.156,d+.112,'Jones')
   for s in (-1,1):
    band(m,x,y+d*.489*s,h-.186,w+.298,.362,.211,'Paine')
    m.rod((x-w*.591,y+s*d*.497,h+.633),(x,y+s*d*.497,h+1.182),.069,'Jones',6)
    m.rod((x+w*.591,y+s*d*.497,h+.633),(x,y+s*d*.497,h+1.182),.069,'Jones',6)
    for off in (-1.,1.):
     box(m,x+off*w*.396,y+s*d*.499,h-2.754,.174,.127,4.679,'Soane')
   box(m,x,y,h+1.191,.251,d+.376,.168,'Roof lead')
 def crest(m,x,y,z,w,h,ma='Jones',ar=False):
  lintel(m,x,y,z,w,h,ma,ar,.43)
  for s in (-1,1):
   angle=atan2(h,w*.5)
   if not ar:
    for depth,rad,mat in [(-.03,.068,'Paine'),(-.193,.066,ma)]:
     m.rod((x+s*w*.496,y+depth,z+.03),(x,y+depth,z+h+.037),rad,mat,6)
   skyurn(m,x+s*(w*.5-.121),y,z,.742)
  upperhead(m,x,y-.184,z+h*.323,.226 if w<3.62 else .413)
  skyurn(m,x,y,z+h,1.052 if w<4.61 else 1.297)
 def belvedere(m,x,y,z,top,r,ma='Dull lead',count=8):
  # Two genuinely open rings between a pyramidal roof and the iron finial.
  t=top-z
  m.cyl((x,y,z+t*.096),r*.852,t*.298,ma,count,r*.693,s=False,phase=pi/count)
  for f in (.031,.176,.239):m.cyl((x,y,z+f*t),r*.958,t*.019,'Nickel',count,r*.938,s=False,phase=pi/count)
  for h,rad,f,k,co in [(0.,r*1.129,.098,r*.862,'Steel'),(.113,r*.791,.065,r*.791,ma),(.191,r*.891,.06,r,ma),(.253,r,.037,r*.987,'Nickel'),(.536,r*1.072,.061,r*1.149,ma),(.577,r*1.083,.023,r*1.018,'Nickel'),(.719,r*1.089,.286,.112,'Roof lead')]:
   m.cyl((x,y,z+h*t),rad,f*t,co,count,k,s=False,phase=pi/count)
  for a in ring(count,pi/count):
   v=unit(a);p=V((x,y,z))+v*.867*r
   m.rod(p+Z*.226*t,p+Z*.526*t,r*.096,ma,8,r*.072)
   for h1 in (.299,.481):m.cyl(p+Z*h1*t,.128*r,t*.041,'Steel',7)
   m.rod(p+v*r*.136+Z*.576*t,V((x,y,z+t*.831))+v*.141,r*.032,'Nickel',5)
  m.cyl((x,y,z+t*.909),r*.063,t*.192,'Tarred iron',8,.011)
  for a in ring(count,pi/count):
   v=unit(a)
   p=V((x,y,z))+v*r*.886
   m.rod(p+Z*t*.266,p+Z*t*.524,.038,'Nickel',6)
   m.rod(p+Z*t*.573+v*r*.166,V((x,y,z+t*.864))+v*.095,.039,'Steel',5)
   # Projecting hipped panel at the plinth, with a little iron roundel on each face.
   d0=V((x,y,z+.158*t))+v*r*.774
   m.rod(d0-v*.121,d0+v*.039,.149*r,'Dull lead',10)
   m.hoop(d0+v*.039,.147*r,.029*r,'Nickel',v,12,5)
  for h2 in (.856,.895,.936):m.ell((x,y,z+h2*t),(r*.101,r*.101,r*.143),'Bronze',8,4)
 def slateroof():
  # One projected metre per UV. A small stagger and a dark overlap on every course.
  m=material('Court • Welsh slate','44484d',.523,.071);UVKEY.add(m.name)
  t=m.node_tree;bs=t.nodes.get('Principled BSDF');bs.location=(703,283);t.nodes['Material Output'].location=(995,327)
  uv=node(t,'ShaderNodeUVMap',-1643,238,'Planar course • m');uv.uv_map='Metres'
  tiles=node(t,'ShaderNodeTexBrick',-1304,242,'Headlap');tiles.offset=.5;tiles.offset_frequency=2
  wire(t,uv,tiles);tiles.squash=1
  for j,h in [(1,'383734'),(2,'575961'),(3,'25252a')]:tiles.inputs[j].default_value=(*rgb(h),1.)
  for j,val in [(4,1.),(5,.0049),(6,.187),(7,.027),(8,.278),(9,.189)]:tiles.inputs[j].default_value=val
  geo=node(t,'ShaderNodeNewGeometry',-1514,-255)
  weathering=noise(t,geo,-1155,-242,.979,4,.673)
  chalk=ramp(t,weathering,-882,-211,[(.28,'8f8986'),(.475,'c9c7bd'),(.659,'faf7ec'),(.798,'a5ac78')],'Oxidation and runoff')
  wet=mix(t,-497,318,tiles,chalk,.57,'MULTIPLY')
  grain=noise(t,geo,-1212,661,14.39,3,.62)
  lips=ramp(t,grain,-926,722,[(.274,.791),(.641,1.143)])
  green=mix(t,-86,491,wet,lips,.751,'MULTIPLY')
  wire(t,green,bs,0,'Base Color')
  rough=ramp(t,grain,-679,846,[(.25,.31),(.67,.62)])
  wire(t,rough,bs,0,'Roughness')
  relief=bump(t,grain,-242,-357,.004,.277)
  lap=node(t,'ShaderNodeBump',43,-148,'Slate edge');lap.invert=True
  lap.inputs['Distance'].default_value=.013;lap.inputs['Strength'].default_value=.44
  wire(t,tiles,lap,1,'Height');wire(t,relief,lap,0,'Normal');wire(t,lap,bs,0,'Normal')
  bs.inputs['Coat Weight'].default_value=.118;bs.inputs['Coat Roughness'].default_value=.267
 slateroof()
 def coursed(m,x,y,b,t,w,d,w2,d2):
  # Slight steps in the silhouette make the ridge readable from below.
  count=max(2,round((t-b)/.189));z0=b
  for j in range(count):
   f=j/count;f1=(j+1)/count
   z1=b+(t-b)*f1
   pyramid(m,x,y,z0-.015,z1,w*(1-f)+w2*f+.034,d*(1-f)+d2*f+.034,w*(1-f1)+w2*f1,d*(1-f1)+d2*f1,'Court • Welsh slate')
   z0=z1
 def spire(m,x,y,b,t,w,d):
  # The lower roof breaks onto a steeper cap.
  mid=b+(t-b)*.341
  coursed(m,x,y,b,mid,w,d,w*.618,d*.626)
  coursed(m,x,y,mid,t,w*.622,d*.63,max(1.38,w*.171),max(1.37,d*.167))
  for u in (-1,1):
   for v in (-1,1):
    m.path([(x+w*.5*u,y+d*.5*v,b),(x+w*.309*u,y+d*.313*v,mid),(x+max(.683,w*.0855)*u,y+max(.681,d*.0835)*v,t)],.081,'Roof lead',7)
  for s in (-1,1):
   for j in (-2,-1,1,2):
    m.rod((x+w*.141*j,y+d*.501*s,b+.032),(x+w*.087*j,y+d*.315*s,mid+.031),.026,'Dull lead',5)

 # Retain the true OSM side and back loops. The long terrace is lower than the main envelope.
 mods=[courtbay(rd,i) for i in range(5)]
 def sidepattern(p,a,w,n,k):
  x,y=(p-VP).dot(unit(VA)),(p-VP).dot(unit(VA+pi/2))
  if not k and y<9.28 and abs(sin(a-VA))<.06:return None,0
  if not k and y>43:return (lambda j:4 if j in [4,13,22] else 1 if j%2 else 0),n
  return (lambda j:rd.randrange(2)),n
 def inset(p):
  mask=Polygon([at(x,y).xy[:] for x,y in ((-6.,9.084),(158.314,9.084),(158.314,81.),(-6.,81.))])
  return whole(p.intersection(mask))
 for i in [5485985,369231406]:envelope(i,group,'Soane',33.813,mods,4.168,rd,sidepattern,0,shapefn=inset)
 # Garden plinth and balustraded terrace. Existing party walls, stair recesses and exclusions remain in plan.
 for i,g,deck in [(5485985,live,9.665),(369231406,club,8.903)]:
  perimeter=whole(buildings[i][1].simplify(.381))
  mask=Polygon([at(x,y).xy[:] for x,y in [(-6.,-4.),(175.,-4.),(175.,10.476),(-6.,10.476)]])
  base=perimeter.intersection(mask)
  m=Mesh()
  m.prism(base,1.827,deck-.363,'Rustication')
  m.prism(base.buffer(.102),deck-.376,deck-.074,'Paine')
  m.prism(base.buffer(.048),deck-.071,deck,'Dressed','Pavement')
  for poly in polys(base):
   for slot in poly.interiors:
    # Basement lights are below a real metal grille. Do not leave ground-level punched holes open.
    poly0=Polygon(slot)
    if poly0.area<.3:continue
    m.prism(poly0.buffer(.026),deck-1.384,deck-.714,'Rustication','Slate')
    for left,right in chain(list(slot.coords)):m.beam((*left,deck+.018),(*right,deck+.018),.106,.083,'Tarred iron')
    x1,y1,x2,y2=slot.bounds
    direction=unit(VA)
    across=Z.cross(direction)
    centre=V(((x1+x2)*.5,(y1+y2)*.5,0))
    for tilt,step,rad,high0 in [(direction,.131,.015,.013),(across,.637,.039,-.017)]:
     b0=Z.cross(tilt)
     for delta in np.arange(-4,4.01,step):
      p0=centre+b0*float(delta)
      cut=LineString([(p0+tilt*i)[:2] for i in (-5,5)]).intersection(poly0.buffer(.014))
      for line in lines(cut):
       if line.length>.08:m.beam((*line.coords[0],deck+high0),(*line.coords[-1],deck+high0),rad*2,rad*1.4,'Court • enamel')
   for pa,pb in chain(list(orient(poly).exterior.coords)):
    p,q=V((*pa,0.)),V((*pb,0.));v=q-p;length=v.length
    if length<.647 or (p.lerp(q,.5)-VP).dot(unit(VA+pi/2))>9.8:continue
    frame0=p.lerp(q,.5);m.reset(frame0,atan2(v.y,v.x))
    for z,depth in [(deck-.455,.267),(deck-1.036,.124),(5.492,.262)]:
     box(m,0,-.043,z,length+.017,.329,depth,'Paine')
    n=max(1,round(length/3.82))
    for j in range(n):
     x=length*((j+.5)/n-.5);w=length/n
     if w>2.47:
      sash(m,x,-.092,(deck+4.967)*.5,w*.548,1.94,'Parlour','Jones',2,2)
      box(m,x,-.244,deck-1.214,w*.549+.422,.322,.162,'Paine')
     for u in [-w*.5+.139,w*.5-.139]:
      wall(m,x+u,-.132,4.962,.226,deck-5.,'Soane',.26)
      wall(m,x+u,.041,deck,.32,1.071,'Paine',.372)
      box(m,x+u,.198,deck+1.067,.386,.481,.132,'Jones')
     if w>.96:decorated_rail(m,x,.227,deck+.142,w-.402,.837,'Soane',0)
  m.finish(('Club' if i!=5485985 else 'Court')+' • basement windows, parapets and terrace',g)
 # Iron balconies. Burnished caps and a moulded corbel make each projection legible in raking light.
 def balcony(curved):
  m=Mesh()
  shape=[(1.358*cos(k),-.046-1.149*sin(k)) for k in grid(0,pi,18)] if curved else [(1.392,-.051),(1.392,-.891),(-1.392,-.891),(-1.392,-.051)]
  for a,b,k in [(-.278,-.218,'Paine'),(-.223,-.046,'Soane'),(-.076,.021,'Jones')]:m.prism(Polygon(shape),a,b,k)
  if curved:
   for h,r,r2 in [(-.988,.138,.239),(-.749,.225,.595),(-.472,.601,.938),(-.321,.936,1.081)]:
    m.cyl((0,-.041,h),r,.341 if h<-.37 else .174,'Paine',14,r2)
   for t in grid(.105,pi-.105,12):
    d=V((cos(t),-.792*sin(t),0))
    m.path([V((0,-.02,-1.107))+d*(.132+1.185*u*u)+Z*(.833*u**1.35) for u in seq(7)],.061,'Jones',6)
   # Do not let the central console pass through the backing wall into the next opening.
  else:
   for s in [-1,1]:under(m,s*.826,-.044,-.163,.301,.79,.786)
  for a,b in chain(shape):
   start=V((*a,.0));end=V((*b,.0));w=(end-start).length
   side0=(end-start).normalized()
   for h,r,mat in [(.102,.021,'Tarred iron'),(.657,.016,'Wrought'),(.877,.031,'Court • enamel')]:m.rod(start+Z*h,end+Z*h,r,mat,6)
   n=max(1,round(w/.221))
   for k in range(n):
    p=start.lerp(end,k/n)
    m.rod(p,p+Z*.868,.022,'Wrought',6)
    m.cyl(p+Z*.672,.039,.081,'Tarred iron',6)
    o=p+side0*(w/n*.5)+Z*.336
    m.path([o+side0*(w/n*.442*cos(t))+Z*.173*sin(t) for t in grid(0,tau,9)],.012,'Tarred iron',4)
  for x in [-1.37,1.37]:box(m,x,-.064,.443,.068,.118,.916,'Tarred iron')
  return asset(m,'Archer • '+('bowed iron balcony' if curved else 'stone consoles and rail'))
 balconies=[balcony(False),balcony(True)]
 def put_balcony(m,x,y,z,w,curved,grp):
  scatter(balconies[int(curved)],m.at((x,y,z)),atan2(m.u.y,m.u.x),(min(w*.311,1.182),1.,1.),grp)
 def loggia(m,x,y,w,z,h,depth,n,g):
  # An arch, recessed wall and soffit occupy the full section. Openings remain real from both sides.
  width=w/n
  for j in range(n):
   a=x+w*((j+.5)/n-.5);size=width*.777
   streetbay(m,a,y,z,width+.016,h,size,h-.429,.008,'Paine','Stone sash',1,2,rd,'void',1,moulding=0)
   vault(m,a,y+.432,z+.021,size+.086,h-.444,depth-.42,'Soane',12)
   bay(m,a,y+depth+.003,z,width+.009,z+h,max(1,round(width/2.071)),g,'Victorian',.272,.566,arch=False)
   for s in (-1,1):
    v=a+s*(size*.5+.03)
    order(m,v,y-.057,z,h-.482-size*.48,.133 if w>4 else .099,'Jones',2,0)
    wall(m,a+s*(width-.156)*.5,y+.471,z,.159,h-.13,'Victorian',depth-.342)
   box(m,a,y+depth*.5,z+h-.111,width+.011,depth+.327,.211,'Jones')
   box(m,a,y+depth*.5,z+.026,width+.011,depth+.302,.083,'Paine')
  band(m,x,y-.092,z+h-.168,w,.389,.521)
 def pier(m,x,y,lo,top,width=.471):
  h=top-lo
  box(m,x,y-.043,(lo+top)*.5,width,.306,h,'Jones')
  box(m,x,y-.204,(lo+top)*.5,width*.681,.066,h-.443,'Soane')
  for t in [lo+.218,top-.319]:band(m,x,y-.041,t,width+.181,.283,.497,'Jones','Paine',0)
 def tier(m,x,y,z,w,j,g,full=False):
  h=[3.84,3.3,3.826,3.697][j]
  bay(m,x,y,z,w,z+h+.016,3 if w>3.763 else 2,g,'Soane' if j>1 else 'Paine',.481,.612,arch=False,order0=int(j%2))
  for s in [-1,1]:
   if j in (0,2):under(m,x+s*w*.297,y-.026,z+h-.19,.179,.746,.32,'Jones')
   if j in (1,3):box(m,x+s*w*.178,y-.146,z+h-.506,.386,.237,.11,'Paine')
  if j in (1,3):
   band(m,x,y-.069,z+h-.122,w,.391,.627,'Jones','Paine')
   for s in [-1,1]:
    for u in [.243,.346]:
     k=x+s*w*u
     box(m,k,y-.249,z+h-.446,.194,.39,.227,'Soane')
  if j==1:put_balcony(m,x,y-.074,z+.39,w,False,g)
  if j==3 and not full:put_balcony(m,x,y-.091,z+.39,w,True,g)
 def pediment(m,x,y,z,w,h,g,kind=0):
  bay(m,x,y,z,w,z+h*.712,3 if w>4.11 else 2,g,'Paine',.417,.302,arch=kind==1)
  for s in [-1,1]:pier(m,x+s*w*.457,y,z-.052,z+h*.679,.284)
  if kind==2:
   gable(m,x,y-.077,z+h*.648,w*1.073,h*.379,rd)
   skyurn(m,x,y-.055,z+h*1.024,.803)
  else:crest(m,x,y-.014,z+h*.713,w+.231,h*.279,'Jones',kind==1)
  # The rear return is carried into the roof plane.
  box(m,x,y+1.238,z+h*.325,w,1.174,h*.664,'Paine')
  pyramid(m,x,y+.871,z+h*.621,z+h*.891,w,1.831,.193,1.729,'Slate')
 # Identify the curved building line by the actual stepped profiles. Wings consume a full set of floor plates.
 courses=[17.274,21.114,24.414,28.24,31.937]
 def wing(lo,hi,y,count,g,deck=9.665,kind=0,tall=False):
  x=(lo+hi)*.5;W=hi-lo;module=W/count;m=frame(Mesh(),x,y);d=9.618-y
  full=bool(kind==1 or tall)
  for s in (-1,1):
   wall(m,s*(W*.5-.144),-.119,4.619,.337,34.886,'Paine',d+.483)
   box(m,s*(W*.5-.274),-.177,12.6,.48,.389,9.31,'Victorian')
  for height in [deck,17.251,21.063,24.323,28.193,31.937,38.917]:
   box(m,0,d*.5,height-.107,W+.068,d+.52,.214,'Paine')
  for j in range(count):
   a=W*((j+.5)/count-.5)
   # Lower storey complete down to paving even where the terrace plan returns into the facade.
   if deck>5.95:
    bay(m,a,.211,4.35,module+.019,deck,2,g,'Rustication',.969,.532)
   if full:
    bay(m,a,.063,deck-.042,module+.012,17.248,2,g,'Paine',.659,.656,order0=1)
    for off in (-.465,.465):pier(m,a+off*module,.002,deck,17.32,.317)
    band(m,a,-.108,13.098,module,.391,.391,'Paine')
   else:
    loggia(m,a,-.497,module,deck,17.267-deck,1.97,1,g)
    if j%2==0:walllamp(m,a-module*.468,-.621,12.411,.721)
   if j%2==1 and not full:
    for k in (0,1,2,3):tier(m,a,.007,courses[k],module,k,g,full)
   else:
    for k in (0,1,2,3):tier(m,a,.043,courses[k],module,k,g,full)
   if j or kind==1:
    for b,t in [(17.251,24.357),(24.394,31.79)]:pier(m,a-module*.5,.063,b,t,.305 if not full else .491)
   if tall:
    loggia(m,a,-.017,module,31.903,7.57,1.251,1,g)
    box(m,a,.637,35.436,module,1.331,.153,'Paine')
    box(m,a,-.153,35.45,module,.471,.213,'Jones')
   elif kind==2: # Club gables, upper loggia and inset openings between the pavilions.
    if j in (1,5,9):
     bay(m,a,-.136,31.847,module+.009,36.193,2,g,'Paine',.564,.441)
     pediment(m,a,-.144,36.179,module,5.62,g,2)
    elif j in (3,7):loggia(m,a,-.081,module,31.943,3.855,1.375,1,g)
    else:
     bay(m,a,.052,31.824,module+.021,35.846,2,g,'Jones',.542,.32)
     pediment(m,a,.418,35.711,module*.672,3.445,g,0)
    # A small vertical return closes each gap between the dormers.
    box(m,a,1.811,37.539,module,1.276,3.679,'Slate')
   else:
    if j%3==1 or kind==1:
     loggia(m,a,-.107,module,31.935,4.256,1.21,2,g)
     decorated_rail(m,a,-.301,32.116,module-.343,.619,'Paine',0)
     if kind!=1:pediment(m,a,.042,36.261,module,5.142,g,0 if j%2 else 1)
    else:
     bay(m,a,0,31.941,module+.011,35.84,3 if module>4.892 else 2,g,'Paine',.486,.437)
     pediment(m,a,.534,35.765,module*.598,3.593,g,0)
    box(m,a,1.649,37.636,module,1.036,3.722,'Court • dormer')
  if kind==1 and not tall:
   pediment(m,0,-.251,36.064,W*.559,7.423,g,0)
   for side in (-1,1):
    for ratio in (.151,.221):
     order(m,side*W*ratio,-.481,36.352,4.761,.171,'Paine',2,0)
    m.rod((side*1.036,-.568,40.941),(side*1.889,-.521,41.699),.114,'Jones',7,.049)
    upperhead(m,side*1.677,-.542,41.632,.291)
   band(m,0,-.314,36.284,W*.582,.344,.911,'Jones')
   for s in [-1,1]:
    a=s*W*.389
    box(m,a,.571,36.766,W*.181,1.293,1.736,'Paine')
    upperhead(m,a,-.092,36.961,.434)
    skyurn(m,a,-.047,37.641,.968)
  for h,t in [(17.192,.487),(24.341,.512),(31.941,.425),(39.434,.557) if tall else (35.842,.386)]:
   band(m,0,-.217,h,W,t,.614,'Jones','Paine')
   if h>=24.:
    for dx in grid(-W*.5+.24,W*.5-.24,round(W/.463)):box(m,dx,-.331,h-.314,.176,.313,.181,'Paine')
  if full:
   for side0 in (-1,1):
    x1=side0*(W*.5-.433)
    pier(m,x1,-.141,17.341,31.777,.637)
    if tall:order(m,x1,-.343,31.976,7.073,.224,'Jones',2,1)
   for h in (17.407,24.52,32.157):decorated_rail(m,0,-.479,h,W-.836,.684,'Jones',0)
  if lo>1:pipe(m,-W*.5+.07,deck+.042,21.83,-.356)
  roof_z=39.793 if tall else 38.951
  box(m,0,d*.5+1.416,roof_z-.046,W,d+1.142,.192,'Slate')
  if not tall:
   # Slated intermediate pitches with lead flashings. Do not cross the court.
   spine=38.858 if kind==2 else 39.431
   for a0,a1 in chain(grid(-W*.5,W*.5,3)):
    m.add([(u,y0,z0) for y0,z0 in [(0.,35.824),(2.057,spine)] for u in (a0,a1)],[(0,1,3,2)],'Court • dormer')
   for a0 in grid(-W*.5+.089,W*.5-.089,max(3,round(W/.971))):m.rod((a0,-.011,35.861),(a0,2.073,spine+.052),.029,'Roof lead',5)
  else:decorated_rail(m,0,-.171,39.717,W-.564,.987,'Soane',1)
  m.finish(('Waterhouse' if kind==2 else 'Archer & Green')+' | %05.1f • gallery & casements'%x,g)
 for lo,hi,y,n,k,b in [
  (-.02,11.9,5.99,3,1,False),(11.9,42.93,6.969,6,0,False),
  (42.93,61.13,6.061,5,1,True),(61.13,71.74,7.247,2,0,False),
  (71.74,81.65,6.741,2,1,False),(81.65,92.11,7.215,2,0,False),
  (92.11,110.289,5.806,5,1,True)]:
  wing(lo,hi,y,n,live,9.654,k,b)
 wing(110.289,153.686,7.12,11,club,8.948,2,False)

 # Slated pavilion roofs. Stepped returns, corner dormers and high chimney stacks on all four faces.
 def great(x,y,front):
  m=frame(Mesh(),x,y)
  w,d=(17.689,16.64) if front else (16.94,13.244)
  top=56.596 if front else 54.67
  box(m,0,0,39.246,w,d,1.002,'Paine')
  band(m,0,0,39.645,w+.187,.446,d+.143,'Jones','Soane')
  spire(m,0,0,39.798,top,w-.189,d-.27)
  if front:
   box(m,0,0,56.522,3.031,2.958,.291,'Roof lead')
   belvedere(m,0,0,56.749,66.16,1.193)
  else:
   box(m,0,0,54.739,3.28,2.29,.238,'Roof lead')
   m.cyl((0,0,55.94),.123,2.564,'Steel',8,.029)
   for s in (-1,1):belvedere(m,6.826*s,4.97,48.92,53.334,.829)
  for sign in [-1,1]:
   if front:
    # Front and rear flues are two contiguous parallel ridges at distinct heights.
    # Set eaves first; the weather caps finish 1.275 m above the top string course.
    cx={(True,-1):43.594,(True,1):60.40,(False,-1):93.4,(False,1):109.5}[(x<60,sign)]
    apex={(True,-1):51.447,(True,1):51.42,(False,-1):51.31,(False,1):51.4}[(x<60,sign)]
    chimney(m,cx-x,19.504-y,48.849,1.946,4.733)
    chimney(m,cx-x,14.934-y,apex-1.275,1.907,4.532)
    # Survey returns separate the taller, inward pair from the two long capped ranges.
    inner=(50.02 if x<60 else 100.18) if sign<0 else (53.437 if x<60 else 103.413)
    size=1.978 if (x<60)==(sign<0) else 1.154
    h0=55.043 if x<60 else 54.927
    box(m,inner-x,21.018-y,(47.2+h0)*.5,size,2.84,h0-47.2,'Paine')
    for cap in (.161,.537):box(m,inner-x,21.018-y,h0-cap,size+.221,3.079,.177,'Jones')
    box(m,inner-x,21.018-y,h0,size+.156,3.024,.087,'Roof lead')
   else:
    chimney(m,sign*8.258,1.94,49.873,1.617,3.896)
    chimney(m,sign*4.103,-5.271,49.28,1.363,2.253)
  for i in range(4):
   span,de=(w,d) if not i%2 else (d,w)
   ang=i*pi*.5
   offset=de*.5
   frame(m,x+sin(ang)*offset,y-cos(ang)*offset,ang)
   # A tall central pediment carried on pilaster strips, ocular light and two balcony balusters.
   wid=5.277 if i%2 else 5.746
   if front:
    # Two superimposed openings. The central window springs into an arch between paired orders.
    bay(m,0,.009,39.713,wid,43.393,2,high,'Paine',.524,.626)
    bay(m,0,.009,43.384,wid,48.437,1,high,'Paine',1.016,.482,arch=True)
    band(m,0,-.254,43.589,wid-.341,.558,.661,'Jones')
    band(m,0,-.146,48.356,wid+.257,.422,.862,'Jones')
    # Continuous cheeks, a ridge returning into the slate and an ornamental keystone.
    for s in (-1,1):
     wall(m,s*(wid*.5-.247),.539,39.679,.501,8.762,'Soane',4.174)
     for scale,z0,z1,diam in [(1.,40.184,47.984,.251),(.71,43.682,46.818,.172)]:
      order(m,s*wid*.379*scale,-.343,z0,z1-z0,diam,'Jones',1,0)
     box(m,s*wid*.393,.917,43.65,wid*.212,2.446,7.859,'Soane')
     for j in range(6):box(m,s*wid*.455,-.137,40.794+j*1.286,.58,.266,.201,'Soane')
     under(m,s*wid*.296,-.304,43.276,.257,.721,.431)
     for j in range(4):
      x=s*(1.552+j*.222);h=47.696-.283*j
      m.rod((x,-.414,h),(x+s*.347,-.396,h-.573),.089,'Paine',7,.041)
     rosette(m,s*wid*.298,-.487,47.091,.342,6,'Jones')
     upperhead(m,s*wid*.425,-.397,47.664,.264)
    # A solid tympanum carried back four metres, not a vertical flag.
    coursed(m,0,2.846,48.146,51.129,wid+.117,5.426,.251,5.057)
    crest(m,0,-.197,48.421,wid+.124,2.732)
    m.rod((0,.123,51.223),(0,5.167,51.239),.109,'Roof lead',8)
    m.hoop((0,-.452,49.518),.481,.101,'Jones',Y,24,7)
    m.rod((0,-.215,49.518),(0,-.419,49.518),.4,'Recess',23)
    rosette(m,0,-.457,49.512,.349,6,'Paine')
    # A carved apron in front of the spandrel.
    box(m,0,-.607,43.834,2.341,.235,.734,'Paine')
    for xx in [-.854,-.441,0,.441,.854]:upperhead(m,xx,-.752,43.844,.167)
   else:
    pediment(m,0,.017,39.713,wid,8.924,high,0)
    band(m,0,-.266,43.577,wid-.259,.358,.694,'Jones')
    for s in (-1,1):
     order(m,s*wid*.331,-.267,40.048,5.647,.204,'Jones',1,0)
     for j in range(4):box(m,s*wid*.45,-.099,40.794+j*1.185,.566,.244,.191,'Soane')
     under(m,s*wid*.296,-.217,43.376,.241,.686,.28)
     m.rod((s*.198,-.282,46.313),(s*.911,-.139,46.124),.064,'Jones',8)
     rosette(m,s*wid*.279,-.229,46.368,.216,6,'Paine')
    m.hoop((0,-.286,45.764),.581,.099,'Jones',Y,18,5)
    m.rod((0,-.143,45.762),(0,-.379,45.762),.495,'Window',22)
   # Slender side gables. The steep slate caps are vertical projections in the photos, not flat silhouettes.
   if i%2==0:
    for sign in (-1,1):
     u=sign*(span*.5-1.962)
     bay(m,u,0.,39.597,3.717,45.39,2,high,'Soane',.481,.429,order0=1)
     box(m,u,2.012,42.336,3.695,2.678,5.476,'Paine')
     band(m,u,1.508,45.114,4.093,.541,3.371,'Jones')
     pyramid(m,u,1.607,45.289,49.4,4.077,4.02,.474,.521,'Court • Welsh slate')
     for s in (-1,1):
      m.rod((u+s*2.018,-.346,45.368),(u+s*.235,1.368,49.433),.053,'Steel',6)
      skyurn(m,u+s*1.421,-.163,45.46,.74)
     skyurn(m,u,1.61,49.297,.724,'Paine')
     m.cyl((u,1.618,50.096),.039,1.07,'Bronze',6,.009)
     band(m,u,-.138,43.038,3.353,.284,.397,'Paine','Jones')
     for sx in (-1,1):order(m,u+sx*1.393,-.157,39.738,5.147,.171,'Jones',0,0)
     lintel(m,u,-.231,45.017,2.493,1.136,'Jones',False,.342)
   if i==0 and front:
    for sign in (-1,1):
     # The central dormer is flanked by returning masonry above the balcony.
     xc=sign*3.881
     box(m,xc,.812,42.014,2.126,1.322,4.618,'Paine')
     band(m,xc,.544,44.386,2.133,.454,1.789,'Jones')
     box(m,xc,.114,42.031,1.537,.133,3.269,'Jones')
     box(m,xc,.021,42.069,1.369,.129,3.017,'Soane')
   if i!=0:decorated_rail(m,0,-.093,39.813,span-.36,.794,'Jones',0)
  m.finish(('South lantern' if x<60 else 'North lantern')+' • cupola, dormer and flues' if front else 'Street pavilion • bell and stacks',high)
 great(51.95,15.06,True);great(101.17,14.96,True);great(71.76,37.59,False)
 def smallroof(x,y,w,d,b,top,ridge,front):
  m=frame(Mesh(),x,y)
  box(m,0,0,b-.269,w,d,.611,'Paine')
  band(m,0,0,b+.061,w+.099,.361,d+.091,'Jones')
  if ridge:
   # The intermediate gable has a long lead ridge running back towards the court.
   coursed(m,0,0,b,top,w,d,1.316,d*.718)
   for s in (-1,1):
    for p in (-1,1):m.rod((s*w*.5,p*d*.5,b),(.665*s,p*d*.361,top),.066,'Roof lead',6)
   box(m,0,0,top+.061,1.366,d*.723,.266,'Roof lead')
   for side in (-1,1):
    m.rod((side*.549,-d*.349,top+.759),(side*.549,d*.349,top+.759),.054,'Steel',7)
    for j in grid(-d*.349,d*.349,19):
     m.rod((side*.55,j,top+.119),(side*.55,j,top+.801),.028,'Bronze',6)
     m.hoop((side*.55,j,top+.462),.169,.027,'Steel',X,10,5)
   for s in (-1,1):m.cyl((0,s*d*.334,top+.799),.118,1.884,'Steel',8,.023)
  else:
   spire(m,0,0,b,top-1.818,w,d)
   m.cyl((0,0,top-1.147),.114,2.59,'Steel',8,.013)
   m.cyl((0,0,top-1.767),1.06,.149,'Roof lead',8,.982)
   m.cyl((0,0,top-1.559),.591,.342,'Nickel',8,.203)
   for h in (-1.681,-1.455,-1.176):m.ell((0,0,top+h),(.221,.221,.146),'Bronze',9,4)
  for sign in (-1,1):
   chimney(m,sign*(w*.423),.023,min(top-1.,b+6.99),1.321,2.889,b-.29)
   if not front and sign>0:
    frame(m,x,y+sign*d*.5,0 if sign<0 else pi)
    pediment(m,0,.039,b-.047,w*.574,5.795,high,0)
    for s in (-1,1):
     box(m,s*w*.391,1.071,b+1.708,w*.174,2.162,3.468,'Soane')
     pyramid(m,s*w*.391,1.017,b+3.318,b+5.99,w*.193,2.267,.158,.194,'Slate')
     skyurn(m,s*w*.391,1.017,b+5.944,.637)
    frame(m,x,y)
  m.finish('Roof • %03d %02d'%(round(x),round(y)),high)
 for spec in [(5.853,11.617,11.431,11.416,39.179,52.54,False,True),(76.77,15.49,10.873,15.666,39.247,49.631,True,True),(5.622,39.073,11.038,11.778,39.173,51.963,False,False),(38.691,39.416,11.789,11.529,39.18,52.461,False,False),(104.557,39.557,10.384,11.117,39.166,51.953,False,False)]:
  smallroof(*spec)
 m=frame(Mesh())
 # Mixed flat and pitched roofscape. Purlins run along the river between the two higher mansards.
 # The narrow service ranges in between the light wells run the other way.
 def leaddeck(x,y,w,d,h,z=38.861,lantern=False):
  t=h-.264
  if t>z+.064:
   box(m,x,y,(z+t)*.5,w-.09,d-.127,t-z,'Victorian' if lantern else 'Dull lead')
  box(m,x,y,h-.159,w+.033,d+.037,.307,'Roof lead')
  # The seams lap over the corners and the perimeter gutter.
  for s in (-1,1):
   box(m,x+s*(w*.5-.051),y,h+.046,.088,d,.119,'Dull lead')
   box(m,x,y+s*(d*.5-.053),h+.043,w,.092,.117,'Dull lead')
   if lantern and t-z>1:
    n=max(2,round(w/1.619))
    for j in range(n):
     a=x-w*.5+(j+.5)*w/n
     box(m,a,y+s*(d*.5-.034),(t+z)*.5,w/n-.166,.102,t-z-.53,'Crown glass')
     box(m,a,y+s*(d*.5+.021),(t+z)*.5,.072,.043,t-z-.479,'Stone sash')
     box(m,a,y+s*(d*.5+.021),t-.773,w/n-.176,.043,.061,'Stone sash')
  for p in grid(x-w*.473,x+w*.473,max(2,round(w/.639))):
   box(m,p,y,h+.007,.022,d-.097,.035,'Dull lead')
 def broadroof(x,y,w,d,h,b=38.837):
  # Broad roof, low pitch to lightwell and much steeper face towards the gardens.
  front=y-d*.5;back=y+d*.5;rise=min(d*.369,(h-b)*.905)
  box(m,x,y+rise*.5,(b+h-.163)*.5,w-.139,d-rise+.16,h-b-.163,'Court • dormer')
  left=x-w*.5;right=x+w*.5
  # Close the two triangular returns as well as the underside.
  def cheek(xx):return [(xx,front,b),(xx,front+rise+.109,b),(xx,front+rise+.109,h)]
  l=cheek(left);r=cheek(right)
  m.face(r,'Court • dormer');m.face(l[::-1],'Court • dormer')
  for i in range(3):
   j=(i+1)%3
   m.face([l[i],l[j],r[j],r[i]][::-1],'Court • Welsh slate')
  leaddeck(x,y+rise*.5,w-.184,d-rise+.107,h,b+(h-b)*.785)
  for j in grid(x-w*.475,x+w*.475,max(3,round(w/1.591))):
   m.rod((j,front,h-(h-b)+.086),(j,front+rise+.109,h+.042),.036,'Roof lead',6)
 for x,y,w,d,h in [(23.823,38.662,26.779,12.621,39.573),(50.75,38.591,20.73,11.904,39.79),(89.124,38.157,19.477,13.175,43.457),(124.163,38.662,25.989,10.626,39.548)]:
  pyramid(m,x,y,38.828,h,w,d,w-2.499,3.279,'Court • dormer')
  box(m,x,y,h-.05,w-2.074,3.537,.19,'Roof lead')
  for j in grid(x-w*.397,x+w*.397,max(3,round(w/5.431))):
   for s in [-1,1]:
    m.rod((j,y+1.64*s,h+.052),(j,y+d*.501*s,38.934),.044,'Roof lead',6)
 # Near-flat return decks, with the projecting lead ridge, split slopes and a raised glazed box.
 leaddeck(26.37,15.87,30.361,13.476,39.274)
 leaddeck(132.771,13.988,43.119,11.183,39.076)
 broadroof(66.279,15.501,12.731,12.816,42.95)
 broadroof(86.677,15.664,12.637,12.962,42.945)
 leaddeck(86.84,20.639,9.272,7.778,44.278,42.644,True)
 leaddeck(86.747,25.698,9.176,3.461,43.197,38.887)
 leaddeck(114.012,22.926,8.218,11.693,41.163,38.914,True)
 leaddeck(153.12,16.336,6.721,4.574,41.047,38.795,True)
 # Return structures visible in both flights, bounded by the court openings.
 for x,y,w,d,h in [(11.267,20.785,1.874,6.974,42.129),(16.219,12.196,2.118,4.13,42.1),(16.21,22.697,2.319,3.802,42.49),(26.991,17.064,2.166,13.439,42.223),(36.713,12.138,3.891,4.43,42.088),(38.085,22.843,2.371,3.671,42.141),(5.943,25.252,5.517,4.334,41.937),(10.918,26.729,4.029,3.799,41.948),(22.457,26.868,19.819,3.712,42.155),(36.475,26.499,5.316,4.599,45.263),(50.978,26.61,4.214,4.416,45.334),(62.752,26.678,18.758,3.837,42.116),(60.713,23.291,4.151,3.447,42.077),(11.689,33.439,9.097,3.971,42.172),(26.561,36.091,2.276,11.629,42.175),(36.98,32.615,6.038,4.366,42.971),(79.613,34.499,5.917,6.433,45.744),(98.834,26.392,10.041,6.297,45.377),(117.998,30.222,2.761,5.365,44.914)]:
  leaddeck(x,y,w,d,h,38.864,h>41 and d>3.5)
 # Rooflights in short groups, each raised on a curb.
 for x,y,n in [(20.92,15.341,3),(31.429,16.379,3),(109.284,31.629,2),(137.31,24.428,2),(143.281,24.09,3),(123.831,14.26,3),(134.516,13.193,4)]:
  for j in range(n):
   a=x+(j-(n-1)*.5)*1.384
   box(m,a,y,39.392,1.238,1.852,.721,'Dull lead')
   pyramid(m,a,y,39.686,40.413,1.222,1.842,.069,1.724,'Crown glass')
   for s in (-1,1):
    for v in (-.833,0.,.833):m.rod((a+s*.617,y+v,39.679),(a,y+v,40.441),.027,'Steel',5)
   box(m,a,y,40.431,.122,1.881,.071,'Steel')
 for x,y,z in [(11.078,13.188,45.812),(23.067,11.992,42.332),(31.518,12.422,42.889),(69.889,14.449,46.829),(82.841,14.068,46.718),(116.547,11.842,41.912),(122.638,13.441,41.4),(128.452,13.621,41.061),(137.527,13.241,40.989),(143.487,13.564,41.759),(149.511,13.264,41.604)]:
  chimney(m,x,y,z,1.127,2.087)
 m.finish('Mansards • zinc ridge and flue groups',high)
 # The club belfry has a broad octagonal drum and a louvred second lantern.
 cx=157.944;cy=10.522;m=frame(Mesh(),cx,cy)
 for z,z1,r,k,ma in [(4.617,17.25,4.702,4.766,'Paine'),(17.26,31.89,4.382,4.382,'Soane'),(31.89,44.439,4.083,4.118,'Paine'),(44.458,45.961,4.306,4.281,'Jones'),(46.052,53.749,4.339,1.303,'Court • dormer')]:
  m.cyl((0,0,(z+z1)*.5),r,z1-z,ma,8,k,s=False,phase=pi/8)
 for z,r,h in [(9.089,5.189,.353),(17.301,5.133,.55),(24.431,4.828,.337),(28.631,4.799,.317),(32.021,4.965,.418),(34.404,4.628,.344),(39.037,4.72,.366),(44.355,5.193,.479),(45.834,5.176,.291)]:
  m.cyl((0,0,z),r,h,'Jones',8,r*.976,s=False,phase=pi/8)
 for i,a in enumerate(ring(8)):
  def f(radius):frame(m,cx+radius*sin(a),cy-radius*cos(a),a)
  f(4.426)
  bay(m,0,-.029,9.194,3.7,16.983,2,club,'Paine',1.072,.972,arch=True,order0=1)
  for k,(z,t) in enumerate([(17.47,20.835),(20.813,24.499),(24.472,28.693),(28.668,32.339),(32.311,34.354)]):
   f(4.349)
   bay(m,0,0,z,3.509,t,2,club,'Soane',.548,.411,arch=k==4)
  f(4.24)
  for xx in [-.769,.769]:
   bay(m,xx,-.027,34.484,1.547,39.02,1,club,'Paine',.427,.327,order0=1)
   bay(m,xx,-.113,39.053,1.547,44.363,1,club,'Paine',.233,.456,arch=True,order0=1)
  order(m,1.642,-.071,34.39,9.876,.233,'Jones',2,0)
  decorated_rail(m,0,-.126,44.668,3.498,1.037,'Paine',0)
  for x in [-1.733,1.733]:
   m.rod((x,.021,45.934),(x*.238,3.197,53.868),.059,'Steel',7)
  skyurn(m,1.626,-.01,45.901,.721)
 frame(m,cx,cy);belvedere(m,0,0,53.947,59.11,1.218,'Dull lead',8)
 chimney(m,-4.311,.067,48.857,1.193,2.14,38.6)
 m.finish('Waterhouse • bayed octagonal belfry and cupola',club)
 log('Whitehall Court | 2018/20 two-flight height profile • garden loggias • club terrace')
rivercourt13()

