# Crowd library: metres, +X gaze. Bespoke gait deformation on licensed clothed meshes.
run('cast')
GCAST='70   MOTION/74   Promenade';GWALK='70   MOTION/75   Walking';GCYCLE='70   MOTION/76   Cycling'
for k,h in [('Umbra','222830'),('Wine','742331'),('Corn','b48238'),('Oxford','2d3a59'),('Spruce','38524c')]:
 material(k,h,.345,.07);mats[k].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.248
def umbrella(ma):
 m=Mesh();p=V((0,0,.786));w=.548
 m.rod((0,0,-.064),p+Z*.046,.0071,'Steel',8)
 m.rod(p,p+Z*.072,.014,'Black',9)
 m.path([(0,0,.072),(0,0,-.064),(.008,0,-.084),(.034,0,-.098),(.059,0,-.08),(.064,0,-.039)],.014,'Walnut wood' if 'Walnut wood' in mats else 'Walnut',7)
 def pos(a,u,t=0):
  return p+unit(a)*(w*(1-.051*t)*u)-Z*(u*.051+u**2*.145+.054*u**5-.032*t*u**3)
 for a in ring(8):
  m.path([pos(a,u)-Z*.003 for u in seq(9)],.0037,'Rail',5)
  m.rod(p-Z*.335,pos(a,.62),.0039,'Steel',5)
  m.ell(pos(a,1),(.008,.008,.011),'Nickel',6,4)
  v=[pos(a+b*pi/4,.003+.997*u,sin(pi*b)) for u in seq(7) for b in seq(8)]
  m.add(v,[(i,i+9,i+10,i+1) for j in range(7) for i in range(j*9,j*9+8)],ma,True)
  m.path([pos(a+b*pi/4,1,sin(pi*b)) for b in seq(8)],.0036,'Ink' if 'Ink' in mats else 'Rail',4)
 o=m.finish('Umbrella • '+ma,parts);o.asset_mark();return o
umb=[umbrella(x) for x in ('Umbra','Wine','Corn','Oxford','Spruce')]
def sat(v):return np.clip(v,0,1)
def smooth(v):
 v=sat(v);return v*v*(3-2*v)
armw=np.load('build/arm.npz')
def posed(i,offset=0,walking=False,brolly=False,camera0=False,stance=0):
 source=cast[i];mesh=source.data.copy()
 o=ob(('Pace • ' if walking else 'Shelter • ' if brolly else 'Observer • ')+source.name,mesh,parts)
 xyz=np.empty(len(mesh.vertices)*3,'f');mesh.vertices.foreach_get('co',xyz);xyz=xyz.reshape(-1,3)
 H=xyz[:,2].max();q=xyz/H;x,y,z=q.T.copy()
 # Knee, ankle and heel rolls on near-neutral standing actors.
 if i in [0,1,5,7,9,10,14]:
  q[:,1]-=(.045 if i!=1 else .022)*np.tanh(29*y)*smooth((.376-z)/.26)
 shoulder=.789;elbow=.608
 arm=smooth((abs(y)-(.103 if i in (1,14) else .119))/.028)*smooth((z-.353)/.049)*(1-smooth((z-.748)/.111))
 if i in [0,5]:
  armd=armw['arm'+str(i)]
  sh0=.586 if i==0 else .551
  arm=np.where(z<sh0,armd,arm)
 hand=None
 if brolly or camera0:
  right=arm*(y<0) if brolly else arm
  u=smooth((.669-z)/.084)*right
  if brolly:
   a=-1.577
   q[:,0]=x+u*((x+.01)*cos(a)+(z-elbow)*sin(a)-.01-x)
   q[:,2]=z+u*(-(x+.01)*sin(a)+(z-elbow)*cos(a)+elbow-z)
   q[:,1]+=u*.028
  else:
   # shoulder, elbow and wrist rotations for a viewfinder grip
   a=-.996;f=-2.679
   yy=smooth((.682-z)/.097)
   px=(x+.011)*cos(a)+(z-shoulder)*sin(a)-.011
   pz0=-(x+.011)*sin(a)+(z-shoulder)*cos(a)+shoulder
   wristx=(x+.011)*cos(f)+(z-elbow)*sin(f)-.011+(elbow-shoulder)*sin(a)
   wristz=-(x+.011)*sin(f)+(z-elbow)*cos(f)+shoulder+(elbow-shoulder)*cos(a)
   q[:,0]=x+right*(px*(1-yy)+yy*wristx-x)
   q[:,1]=y-right*np.sign(y)*smooth((.66-z)/.222)*.125
   q[:,2]=z+right*(pz0*(1-yy)+yy*wristz-z)
  hand0=q[(z>.435)&(z<.474)&(y<0)&(right>.968)].mean(axis=0)*H
  hand=(float(hand0[0]),float(hand0[1])+.005,float(hand0[2])) if brolly else (float(hand0[0])-.053,0,float(hand0[2])+.009)
 if walking:
  offsetangle=offset*tau/28
  q[:,0]+=.03*smooth((z-.432)/.42)
  q[:,1]-=.007*np.tanh(37*y)*smooth((.373-z)/.241)
 else:
  if stance:
   q[:,0]+=stance*.052*np.tanh(42*y)*smooth((.558-z)/.381)*(1-arm)
   q[:,1]+=stance*-.027*smooth(z/.542)
   q[:,0]+=.019*smooth((z-.558)/.317)
 mesh.vertices.foreach_set('co',(q*H).ravel());mesh.update()
 if hand:o['grip']=hand
 if not walking:return o,hand
 o['stride_m']=float(H*.727);o['period']=28
 o.shape_key_add(name='Neutral')
 for k in range(14):
  a=k*tau/14+offsetangle
  posed0=q.copy()
  s=1 if brolly else 0
  bob=.015*(sin(a)**2)
  sway=.019*sin(a+.381)
  posed0[:,2]+=bob*smooth((z-.049)/.466)
  posed0[:,1]+=sway*smooth(z/.633)
  upper=smooth((z-.457)/.171)
  posed0[:,0]+=.04*np.sin(a+.549)*q[:,1]*upper
  for side0 in [-1,1]:
   t=(a/tau+(.5 if side0<0 else 0))%1
   if t<.5:rx=.18175-.727*t;lift=0;roll=(.038*max(0,1-18*t)-.161*max(0,(t-.395)*9.53))
   else:
    u=(t-.5)*2;rx=.18175*(6*u*u-4*u**3-1);lift=.078*sin(pi*u)**1.29;roll=-.367*sin(1.44*pi*u)
   knee=smooth((z-.137)/.132)*(1-smooth((z-.286)/.197))
   foot=1-smooth((z-.054)/.103)
   side=smooth((.5+side0*y/.037))
   wt=side*(1-smooth((z-.433)/.118))*(1-arm)
   normal=sat((.519-z)/.414)
   posed0[:,0]+=wt*(rx*normal+lift*knee*.941)
   posed0[:,2]+=wt*(lift*normal+roll*foot*(x-.036)+.0018*foot)
   if i not in (7,9,10) and (not brolly or side0>0):
    posed0[:,0]-=arm*side*(shoulder-z)*(.332 if i in (0,5) else .169)*cos(a+.093)*side0
    posed0[:,2]+=arm*side*(.012*abs(cos(a)))
  key=o.shape_key_add(name='Footfall %02d'%k,from_mix=False);key.data.foreach_set('co',(posed0*H).ravel())
  for f in range(1,30,2):
   key.value=float(((f-1)//2)%14==k);key.keyframe_insert('value',frame=f)
 for fc in mesh.shape_keys.animation_data.action.fcurves:
  for p in fc.keyframe_points:p.interpolation='LINEAR'
  fc.modifiers.new('CYCLES')
 return o,hand
umbrella_actors={i:posed(i,0,False,True,False,.52 if i==0 else -.38) for i in (0,5)}
photographer,grip=posed(0,0,False,False,True,-.871)
def slr():
 m=Mesh();m.box((0,0,0),(.074,.159,.083),'Black')
 m.box((-.02,0,.042),(.043,.061,.025),'Rubber')
 m.rod((.032,0,0),(.128,0,0),.038,'Chassis',14,.043)
 m.rod((.128,0,0),(.13,0,0),.034,'Windscreen',14)
 m.hoop((.088,0,0),.039,.003,'Red',X,16,5)
 return m.finish('EOS • mirrorless',parts)
camera_gear=slr()
standing={i:posed(i,0,False,False,False,(-1)**i*.852)[0] for i in (0,1,5,7,9,10,14)}
walking=[posed(k,ph,True,open0) for k,ph,open0 in [(0,0,False),(5,8,True),(5,4,False),(7,7,False),(9,1,False),(10,17,False),(0,3,True),(10,19,False),(0,17,True),(5,11,True),(7,20,False),(14,12,False)]]
def lookout(i,p,a,kind=0,h=1):
 o=standing.get(i,cast[i]);hand=None
 if kind==1 and i in umbrella_actors:o,hand=umbrella_actors[i]
 if kind==2:o,hand=photographer,grip
 scatter(o,p,a,h,GCAST)
 if hand:
  q=local(p,a,*[v*h for v in hand])
  scatter(camera_gear if kind==2 else choose(umb),q,a,h,GCAST)
def walker(index,fpath,yaw,h=1):
 proto,hand=walking[index]
 o=clone(proto,GWALK,(0,0,0),yaw,h)
 v=proto['stride_m']*h/28
 tween(o,'location',[(f,fpath((f-1)*v)) for f in range(1,1610,16)])
 if hand:
  b=clone(choose(umb),GWALK,hand,parent=o)
  for k in range(3):
   ev=b.driver_add('location',k);ev.driver.expression=f'{hand[k]:.5f}+'+(['.003*sin(frame*.2244)','.024*sin(frame*.2244)','.013*(1.-cos(frame*.448799))'][k])
 return o
def promenade():
 rd=Random(6752);standlist=[0,1,5,6,7,8,9,10,11,13,14,15]
 for s in [-1,1]:
  for k,(a,b) in enumerate(chain(PIERS)):
   for _ in range(2 if s>0 else rd.choice((1,2))):
    x=rd.uniform(a+2.66,b-4.5)
    if s>0 and (abs(x+70)<9 or 59<x<76):continue
    for l in range(rd.choice([1,2,2,3])):
     if l:x+=rd.uniform(.73,1.05)
     i=rd.choice(standlist)
     if s>0 and 56<x<66:i=[6,7,11][l]
     p=wp(x,s*rd.uniform(11.642,11.948),.138)
     lookout(i,p,WA+s*pi/2+rd.uniform(-.91,.96),rd.choices([0,1,2],[.683,.222,.095])[0],rd.uniform(.941,1.047))
  for j,side0 in enumerate([1,-1]):
   y=s*(9.397 if j else 11.027)
   for k,x in enumerate([-111,-76,-33,3,42,92,119]):
    if s==1 and abs(x-68)<22:continue
    x0=x+rd.uniform(-4,4)
    i=rd.randrange(len(walking))
    if s>0 and 38<x0<59:i=5 if j==0 else 9
    if j==0 and walking[i][1]:i=rd.choice([0,2,3,4,5,7,10,11])
    def bridgepos(d):
     k=x0+side0*d;yd=y
     if stage>=10:
      if not j and s<0:yd+=1.15*clamp((8.-abs(k-161.06))/4.34)
      if j:
       yd+=s*.444*clamp((8.6-abs(k+150.997))/4.8)
       if s<0:yd-=.136*clamp((12.3-abs(k-161.1))/7.1)
     q=local(WB,WA,k,yd);q.z=zstreet(*q[:2])+.004;return q
    walker(i,bridgepos,WA+(pi if side0<0 else 0),rd.uniform(.955,1.033))
 for y in [0,48.2]:
  for j in range(12):
   x=rd.uniform(5,310)
   if y==0 and 53<x<92:continue
   for v in range(rd.choice([1,2,2])):
    lookout(rd.choice(standlist),jp(x+v*.824,y-1.891,.02),JA-1.42+rd.uniform(-.57,.39),rd.choice([0,0,0,1,2]),rd.uniform(.956,1.029))
  for v in [-1,1]:
   for j,x in enumerate([19,57,94,121,164,202]):
    if y==0 and v<0 and j==1:continue
    x0=x+(93.5 if v<0 else 0)
    walker(rd.randrange(len(walking)),lambda d:jp(x0+d*v,y+v*.796,.022),JA+(pi if v<0 else 0))
 # Pairs gathering at the stone balustrades, ferry landings and Eye queues
 for lo,hi,sign in [(-298,-168,1),(-159,-103,1),(-3,123,1),(205,263,1),(-290,-172,-1),(-132,151,-1)]:
  for yy in np.arange(lo,hi,rd.uniform(7.114,14.266)):
   yy+=rd.uniform(.02,5)
   for l in range(rd.choice([1,2,2,3])):
    y=yy+l*.964
    shore=LineString([(0,y),(sign*330,y)]).intersection(river)
    x=shore.bounds[2 if sign>0 else 0]+sign*rd.uniform(1.048,1.361)
    if sign>0 and (abs(y-153)<6 or y<-108 and y>-159 and abs(y+147)<5):continue
    if sign<0 and -289<y<-193:continue
    p=V((x,y,roadbase(x,y)+.032))
    lookout(rd.choice(standlist),p,(pi if sign>0 else 0)+rd.uniform(-1.041,.788),rd.choices([0,1,2],[74,17,9])[0],rd.uniform(.925,1.06))
 for j in range(26 if stage<10 else 0):
  x=rd.choice([22.11,23.1,24.43,25.64,26.66]);y=rd.uniform(-9.24,9.531)
  if j<10:x=7.22+rd.uniform(-2.33,2.13)
  p=ez(x,y,(-64.139 if x<10 else -70.05))
  lookout(rd.choice(standlist),p,EA+(pi if x<10 else pi*.5)+rd.uniform(-.167,.291),0,rd.uniform(.907,1.043))
 # City life kept off bridge lanes and the river
 zones=sh.union_all([g for id0,t,g,v in geo['buildings'] if extent(centre(g))<.968],grid_size=.25)
 sh.prepare(zones)
 for i,t,q in geo['roads']:
  if t.get('highway') not in ('footway','pedestrian','path') or t.get('footway')=='crossing' or 'bridge' in t or 'tunnel' in t or t.get('access')=='private':continue
  line=LineString(q)
  if extent(centre(line))>.936 or line.length<7:continue
  for u in np.arange(rd.uniform(3,52),line.length-.872,rd.uniform(29,65)):
   p=vec(line.interpolate(u).coords[0]);x,y=p[:2]
   if -369<y<-302 and -310<x<227 or 100<x<135 and -99<y<2:continue
   pt=Point(x,y)
   if stage>=10 and terrace_cut.contains(pt):continue
   if zones.contains(pt) or river.contains(pt) or roadarea.contains(pt):continue
   direction=vec(line.interpolate(u+.771).coords[0])-p
   p.z=roadbase(x,y)+.032
   lookout(rd.choice(standlist+[3,4,3,4,12]),p,angle(direction)+rd.choice([pi,0])+.155,rd.choice([0,0,0,0,1]),rd.uniform(.949,1.054))
promenade()
log('Promenade • standing and animated pedestrians')

