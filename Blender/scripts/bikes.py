# UK hybrid bicycle in side elevation. Independent spinning spoked wheels, crank-driven foot and analytic knee.
GBIKE='11   PUBLIC REALM/11f   Cycle parking'
material('Lycra','1e242e',.74)
material('Visibility','c8cf52',.463,.081)
material('Shell','3688a4',.383,.091)
material('Jersey','ab5742',.64)
material('Grip','272325',.69)
def spinrim():
 m=Mesh();m.hoop((0,0,0),.322,.0214,'Rubber',Y,40,8)
 for s in [-1,1]:
  m.hoop((0,s*.009,0),.298,.0089,'Nickel',Y,40,6)
  m.hoop((0,s*.008,0),.307,.009,'Rail',Y,40,5)
  for a in ring(16,(s+1)*pi/32):
   m.rod((0,s*.032,0),(.301*cos(a),0,.301*sin(a)),.0018,'Steel',4)
 m.rod((0,-.095,0),(0,.095,0),.024,'Nickel',12)
 for u in [-1,1]:m.box((u*.253,0,0),(.055,.014,.017),'Stripe')
 return m
def hybrid(ma,static=False):
 m=Mesh();front=(.568,0,.343);back=(-.538,0,.343)
 def tube(q,r,a=ma):m.path(q,r,a,9)
 tube([(-.219,0,.891),(-.059,0,.303),(.347,0,.674)],.024)
 tube([(.299,0,.793),(-.188,0,.73)],.021)
 tube([(.28,0,.839),(.353,0,.65)],.03)
 tube([(-.22,0,.885),(-.209,0,.787)],.016,'Nickel')
 m.ell((-.216,0,.872),(.134,.079,.029),'Grip')
 tube([(.293,0,.823),(.267,0,.927),(.369,0,.973)],.018,'Cable')
 tube([(.342,-.302,.974),(.366,0,.973),(.342,.302,.974)],.014,'Nickel')
 for s in [-1,1]:
  tube([(.347,s*.187,.974),(.338,s*.302,.974)],.021,'Grip')
  tube([(.341,0,.675),(.492,s*.05,.381),(.568,s*.049,.343)],.017)
  tube([(-.182,0,.739),(-.538,s*.064,.343),(-.059,s*.031,.303)],.014)
  tube([(.362,s*.223,.947),(.291,.131*s,.789),(.376,.07*s,.582)],.0032,'Rubber')
  tube([(.358,s*.157,.973),(.395,s*.24,.918)],.007,'Rail')
  m.rod((-.059,-.094,.303),(-.059,.094,.303),.024,'Cable',10)
 for a in [.081,.092]:m.hoop((-.059,-.073,.303),a,.008,'Steel',Y,24,5)
 tube([(-.057,-.08,.392),(-.538,-.08,.381),(-.579,-.08,.343),(-.558,-.08,.308),(-.06,-.08,.214)],.005,'Rubber')
 for j in range(6):m.rod((-.538,-.052+j*.005,.343),(-.538,-.05+j*.005,.343),.04+j*.004,'Steel',14)
 m.rod((-.207,0,.798),(-.309,0,.798),.024,'Rail',10)
 m.rod((.339,0,.984),(.385,0,.985),.031,'Rail',12)
 m.ell((-.306,0,.798),(.021,.024,.018),'Tail light')
 m.ell((.391,0,.989),(.036,.029,.026),'Headlight')
 if static:
  for q in (front,back):
   m.reset(q);rim=wheel_geo
   for k0 in rim.slots:
    m.add(rim.v,[f for f,mi in zip(rim.f,rim.mi) if mi==rim.slots[k0]],k0,True)
  m.reset()
  for s in [-1,1]:
   tube([(-.059,s*.085,.303),(-.059+s*.149,s*.085,.303)],.013,'Steel')
   m.box((-.059+s*.149,s*.122,.303),(.069,.108,.026),'Grip')
 return m
def jersey(mesh,index):
 m=mesh;top=['Visibility','Shell','Jersey','Oxford'][index]
 # Extend the seated pelvis to an inclined ribcage
 q=[(-.196,0,.936),(-.168,0,1.028),(-.099,0,1.155),(.009,0,1.312),(.08,0,1.389)]
 section=[]
 for i,(x,y,z) in enumerate(q):
  w,h=[(.169,.129),(.165,.139),(.172,.145),(.224,.132),(.193,.115)][i]
  section.append([(x+h*.821*sin(a),w*cos(a),z-h*.552*sin(a)) for a in ring(18)])
 loft(m,[list(reversed(p)) for p in section],top)
 m.ell((-.198,0,.948),(.14,.156,.105),'Lycra')
 m.rod((.071,0,1.349),(.136,0,1.483),.095,'Lycra',10,.084)
 m.ell((.154,0,1.515),(.098,.089,.126),'Dirt',14,9)
 m.ell((.138,0,1.592),(.151,.116,.079),['Ivory','Black','Black','Shell'][index],18,8)
 m.ell((.211,0,1.584),(.107,.096,.016),'Lycra',14)
 m.ell((.233,0,1.522),(.034,.085,.041),'Windscreen',14)
 for s in [-1,1]:
  m.path([(.166,.096*s,1.584),(.168,.079*s,1.486),(.204,.049*s,1.435)],.009,'Black')
  for k in [0,1]:m.ell((.125,(.032+.042*k)*s,1.663-k*.021),(.069,.012,.009),'Cable',8,5)
  arm=[(.042,s*.177,1.351),(.153,s*.248,1.128),(.358,s*.232,.989)]
  m.rod(arm[0],arm[1],.076,top,11,.056);m.ell(arm[0],(.081,.071,.084),top)
  m.ell(arm[1],(.06,.061,.066),top)
  m.rod(arm[1],arm[2],.059,top,11,.039)
  m.rod(V(arm[1]).lerp(V(arm[2]),.667),V(arm[1]).lerp(V(arm[2]),.742),.049,'Stripe',10)
  m.ell(arm[2],(.057,.056,.047),'Grip')
  m.rod((-.247,.121*s,1.289),(-.086,.139*s,1.371),.026,'Rail')
 m.rod((-.246,0,1.138),(-.108,0,1.402),.159,'Black',13,.126)
 m.ell((-.243,0,1.251),(.123,.147,.168),'Lycra')
 m.box((-.347,0,1.284),(.032,.137,.028),'Stripe')
def pedal(m,a):
 for s in [-1,1]:
  hip=V((-.182,s*.093,.931));ped=V((-.059+s*.167*cos(a),s*.127,.303-s*.167*sin(a)))
  toe=ped+V((-.067,0,.072))
  axis=toe-hip;dist=axis.length;u=axis.normalized()
  d=(dist*dist+.446**2-.424**2)/(2*dist)
  knee=hip+u*d+u.cross(Y).normalized()*sqrt(max(0,.446**2-d*d))
  m.rod(hip,knee,.099,'Lycra',12,.062)
  m.ell(knee,(.066,.064,.066),'Lycra')
  n=knee.lerp(toe,.283)
  m.rod(knee,n,.056,'Lycra',11,.062);m.rod(n,toe,.062,'Lycra',11,.032)
  m.rod(knee.lerp(toe,.784),knee.lerp(toe,.823),.041,'Stripe',10)
  m.ell(toe+V((.052,0,-.018)),(.137,.049,.052),'Grip')
  m.ell(toe+V((.056,0,-.045)),(.136,.052,.015),'Steel',10,6)
  m.box(ped,(.081,.117,.022),'Grip')
  m.rod((-.059,s*.087,.303),ped-Y*s*.04,.014,'Nickel')
if stage>=10:run('tailoring');pedal=crankset
def bicycles():
 r=Random(493)
 rim=wheel_geo.finish('700c • radial',parts)
 rack=Mesh();rack.path([(0,-.409,0),(0,-.409,.709),(0,-.371,.787),(0,.371,.787),(0,.409,.709),(0,.409,0)],.034,'Steel',8)
 stand=rack.finish('Sheffield stand',parts);park=[]
 for j,ma in enumerate(['Maroon','TX','Black','Ivory','Cobalt']):
  b=hybrid(ma,True).finish('Hybrid • '+ma,parts);b.asset_mark();park.append(b)
 for i,t,(x,y),v in geo['nodes']:
  if t.get('amenity')!='bicycle_parking' or extent((x,y))>.834 or -125<x<-108 and y>301:continue
  try:count=min(8,max(3,int(t.get('capacity',10))//2))
  except:count=4
  a=-.096 if x<0 else .67
  for j in range(count):
   q=local((x,y,roadbase(x,y)+.035),a,(j-count/2)*1.0)
   scatter(stand,q,a,1,GBIKE)
   if r.random()<.74:scatter(r.choice(park),q+unit(a)*.158,a+r.choice([-1,1])*1.556,1,GBIKE)
 for j in range(4):
  m=hybrid(['Black','Maroon','Cobalt','Light grey'][j])
  if stage>=10:
   coat,headloc=rider_body(j);safety(m,j,headloc)
   jeans=rider_legs(j)
  else:jersey(m,j)
  bike=m.finish('Commuter %d'%(j+1),parts)
  m=Mesh();pedal(m,0);legs=m.finish('Pedal stroke %d'%(j+1),parts);legs.shape_key_add(name='TDC')
  for k in range(10):
   a=tau*(k/10+j*.246)
   m=Mesh();pedal(m,a);key=legs.shape_key_add(name='Crank %d'%(k+1));key.data.foreach_set('co',np.asarray(m.v,'f').ravel())
   for f in range(1,22,2):
    key.value=float(((f-1)//2)%10==k);key.keyframe_insert('value',frame=f)
  for fc in legs.data.shape_keys.animation_data.action.fcurves:
   for k0 in fc.keyframe_points:k0.interpolation='LINEAR'
   fc.modifiers.new('CYCLES')
  for x0 in [[-105,39],[-202,-22],[-161,96],[-241,-52]][j]:
   s=1 if j%2==0 else -1
   v=4.816
   o=clone(bike,GCYCLE,(0,0,0),WA+(pi if s<0 else 0));clone(legs,GCYCLE,(0,0,0),parent=o)
   if stage>=10:
    for piece0 in [coat,jeans]:clone(piece0,GCYCLE,(0,0,0),parent=o)
   for x in [-.538,.568]:
    w=clone(rim,GCYCLE,(x,0,.343),parent=o)
    tween(w,'rotation_euler',[(1,(0,0,0)),(1585,(0,v*66/.343,0))])
   keys=[];vis=[]
   for f in range(1,1609,12):
    x=s*(x0+v*(f-1)/24);p=local(WB,WA,x,s*7.779)
    p.z=zstreet(*p[:2])+.009;keys.append((f,p));vis.append((f,(1,)*3 if -284<x<249 else (.0001,)*3))
   tween(o,'location',keys);tween(o,'scale',vis)
   for fc in o.animation_data.action.fcurves:
    if fc.data_path=='scale':
     for k0 in fc.keyframe_points:k0.interpolation='CONSTANT'
wheel_geo=spinrim()
bicycles()

