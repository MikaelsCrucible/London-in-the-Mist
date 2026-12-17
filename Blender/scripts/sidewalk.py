"""Directional pedestrians. Support and detours from strollfit.py. Daily commuter and tourist groups."""
def crossings():
 file=ROOT/'build/stroll.json'
 if not file.is_file():return
 saved=random.getstate()
 lanes=json.loads(file.read_text())
 rd=Random(664113);live=[];seen=set()
 for k0,(name,path) in enumerate(lanes.items()):
  if name in ['under0','gardens0']:continue
  reverse=name.endswith('1') or name in ['jubilee0','avenue0','brydon0','prom0','pier0']
  q=np.array(path[::-1] if reverse else path,float)
  if name.startswith('eye'):
   # At the boarding apron the walk forks around the serpentine queue.
   y=q[:,1];x=q[:,0]
   path_x=np.interp(y,[-83.4,-75.887,-71.741,-70.42,-65.79,-49.33,-38.43,-30],[119.94,125.43,127.78,129.69,131.336,130.89,127.82,127.9])
   v=np.interp(y,[-80.,-73.32,-69.812,-48.42,-37.231],[0.,.677,1.,1.,0.])
   q[:,0]=x*(1-v)+(path_x+.198+int(name[-1])*.927)*v
   foot=(q[:,0]-102.31)*.101823+(y+56.93)*.994802
   around=np.interp(np.abs(foot),[8.1,11.32,18.61,21.22],[35.48,27.419,27.419,36.2],right=1.e5)
   q[:,0]=np.minimum(q[:,0],102.31+(around+.101823*(y+56.93))/.994802)
   q[v>.139,2]=5.136
  if name=='jubilee0':q=q[24:]
  if name=='brydon0':
   y=q[:,1];x=q[:,0];v=np.interp(y,[-255.3,-245.51,-238.16,-229.563],[0.,1,1,0.])
   q[:,0]=x*(1-v)+np.interp(y,[-255.3,-243.941,-238.348,-229.56],[-355.48,-352.282,-352.353,-356.107])*v
  d=np.r_[0,np.linalg.norm(np.diff(q[:,:2],axis=0),axis=1).cumsum()]
  spacing=23.19 if name.startswith(('eye','clock')) else 33.78
  starts=np.arange(rd.uniform(1.046,5.951),d[-1]-68,spacing*rd.uniform(.861,1.249))
  likely=[0,2,3,4,5,7,10,11];rd.shuffle(likely)
  for j,start in enumerate(starts):
   for trial in range(5):
    idx=likely[(j+trial)%len(likely)]
    if trial==0 and rd.random()<.16:idx=rd.choice([1,6,8,9])
    opened=idx in [1,6,8,9]
    shake=rd.uniform(.946,1.049)
    m0=max(start+trial*rd.uniform(-2.67,2.67),.47)
    speed=walking[idx][0]['stride_m']*shake/28
    if speed*1600+m0>d[-1]:continue
    def interpolate(u):return np.array([np.interp(m0+u,d,q[:,i]) for i in range(3)]).T
    samples=interpolate(np.arange(0,1586,3)*speed)
    if any(((np.sum((q0[:,:2]-samples[:,:2])**2,axis=1))<(1.12 if opened or up else .824)**2).any() for q0,up in live):continue
    live.append((samples,opened));seen.add(name)
    o=walker(idx,lambda u:V(interpolate(u)),0,shake)
    o['Survey fixed']=True;o.name='Promenade • '+name+'.'+str(j+1)
    f=np.arange(1,1610,16,dtype=int)
    delta=interpolate((f-1)*speed+1.09)-interpolate((f-1)*speed-1.09)
    yaw=np.unwrap(np.arctan2(delta[:,1],delta[:,0]))
    tween(o,'rotation_euler',[(int(t),(0,0,float(v))) for t,v in zip(f,yaw)])
    break
 log('Daily paths •',len(live),'walking along',len(seen),'corridors')
 random.setstate(saved)
crossings()

def gatherings():
 rd=Random(26178);saved=random.getstate()
 stand=[0,1,5,6,7,8,9,10,11,13,14,15];roam=[3,4,6,8,13,15];n=0
 def group(x,y,ang,n0=2,space=.882,pose='observe',h=None):
  nonlocal n
  kinds=rd.sample(stand if pose!='move' else roam,n0)
  for i,person in enumerate(kinds):
   a=ang+rd.uniform(-.194,.24);direction=unit(ang);right=unit(ang+pi/2)
   loc=V((x,y,0))+right*(space*(i-(n0-1)/2))+direction*rd.uniform(-.319,.328)
   if pose=='chat':
    if n0==2:a=ang+(-1 if i else 1)*1.372+rd.uniform(-.239,.319)
    if n0>=3:a=ang+(-1 if i else 1)*1.244 if i!=1 else ang+pi
   p=Point(*loc.xy)
   if roadarea.contains(p) or river.contains(p) or terrace_cut.contains(p):continue
   loc.z=roadbase(*loc.xy)+.034 if h is None else h
   kind=0
   if pose in ['observe','photo'] and i==0 and rd.random()<(1 if pose=='photo' else .141):kind=2
   elif pose!='move' and rd.random()<.068:kind=1;person=rd.choice([0,5])
   lookout(person,loc,a,kind,rd.uniform(.916,1.054));n+=1
 def line(arr,step,sight=None,dd=1.041):
  g=LineString(arr);d=rd.uniform(.7,step)
  while d<g.length-1.33:
   q=vec(g.interpolate(d).coords[0]);u=(vec(g.interpolate(d+1).coords[0])-q).normalized()
   q+=Z.cross(u)*rd.uniform(-dd,dd)
   pose=rd.choices(['observe','move','chat'],[5 if sight else 1,3,2])[0]
   a=angle(vec(sight)-q) if pose=='observe' and sight else angle(u)+rd.choice([0,pi])
   group(q.x,q.y,a,rd.choice([1,1,2,2,2,3]),rd.uniform(.831,1.222),pose)
   d+=step*rd.uniform(.683,1.778)
 line([(-329.13,-304.2),(-324.4,-219),(-324.5,-141),(-326.3,-94)],7.91,(-342,-145),1.791)
 line([(-359.8,-310),(-352.9,-224),(-351.8,-149),(-356,-87),(-364,12),(-382.4,89)],9.426,(-341,-143),1.974)
 line([(-332.6,-82.5),(-336.2,-39),(-340.6,28.2),(-353,82)],9.047,(-409,95),1.912)
 line([(-352.2,-352.2),(-351.492,-400.3),(-414.3,-402.7)],5.31,(-231,-360),1.33)
 line([(-412.6,-351.3),(-355.3,-352.677)],5.17,(-231,-360),.899)
 line([(-394,-412.656),(-418.021,-441.43),(-418.158,-462.335),(-468.3,-454.266)],6.141,(-424,-493),2.618)
 line([(-502.717,-480.92),(-507,-502),(-505,-531.6)],6.26,(-491,-508),2.626)
 line([(-302,-347.64),(-272.9,-348.022),(-242,-348.62)],6.197,(-231,-359),1.554)
 line([(-209,-270),(-198,-212),(-191,-164),(-184,-113),(-184,-90)],11.359,(-203,-180),1.631)
 line([(-173,-294),(-170.89,-225),(-153,-80),(-131.3,77),(-94.37,239)],14.719,(97,-52),1.391)
 line([(100.142,-299),(105,-232.42),(110,-162.19),(116,-113)],9.931,(-231,-360),1.855)
 line([(122,-88),(132,-60),(136,-12),(144,35),(163,100),(174,154)],8.376,(102,-54),3.061)
 line([(178,-38),(163,-25),(177,33),(200,70)],9.133,(102,-54),2.944)
 for j in range(16):
  a=rd.uniform(0,tau);x=rd.uniform(-404,-361);y=rd.uniform(-399,-357)
  group(x,y,a,rd.randint(1,3),1.104,'chat' if j%2 else 'observe')
 # Two loose fan-shaped queues around Horse Guards. Keep a break around both gates.
 origin=V((-414.15,91.849,0));bearing=.2263
 for s in [-1,1]:
  centre=local(origin,bearing,25.59,s*7.831)
  for j in range(9):
   x0=rd.uniform(28.862,37.062);y0=s*rd.uniform(4.361,15.623)
   p=local(origin,bearing,x0,y0)
   group(p.x,p.y,angle(centre-p),rd.choice([1,2,2,3]),.951,'photo' if j==2 else 'observe')
  for j in range(7):
   q=local(origin,bearing,rd.uniform(2.716,21.481),s*rd.uniform(3,10.28))
   group(q.x,q.y,angle(origin-q),rd.randint(1,2),.964,'observe')
 for j in range(65):
  dx=rd.uniform(-33,72);dy=rd.choice([rd.uniform(-3.551,-.848),rd.uniform(.899,2.997)]) if dx>0 else rd.uniform(-3.911,-1.161)
  p=local(V((-289.21,-317.37,0)),WA,dx,dy)
  group(*p.xy,WA+rd.choice([0,pi]),rd.choice([1,1,2]),.887,'move' if j%3 else 'chat',bridge_causeway(p.x,p.y))
 for j in range(11):
  q=local(V((-289.21,-317.37,0)),WA,rd.uniform(27,42),rd.uniform(3.669,6.067))
  group(*q.xy,WA+rd.choice([pi/2,-pi/2]),1,.871,'move',bridge_causeway(-254.54,-313.86))
 log('Sightlines •',n,'additional group candidates')
 random.setstate(saved)
gatherings()
