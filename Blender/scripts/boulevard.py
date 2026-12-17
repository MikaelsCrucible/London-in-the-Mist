# Left-side bus lane. OSM carriageways are split on either side of the Whitehall central islands.
def whitehall_flow():
 sys.path.insert(0,str(ROOT/'scripts'))
 import levels
 ids=([230500144,1070252768,230503556,838933552,230500146,230503680,230500556,482974060,230500560,1065112867,23715300,230502962],
 [217573431,482974061,1065112868,43157301,230500846,1336796686,901000130,230503683,230500145,901000131,230500143,230503557])
 for s,which,starts,models in zip([1,-1],ids,[(-275,-245,-219,-178,-144,-112,-86,-63),(137,116,83,58,32,5,-22,-48)],[(4,0,3,6,1,2,0,5),(2,5,6,0,4,1,3,0)]):
  points=sorted(set((y,x) for i,_,q in geo['roads'] if i in which for x,y in q))
  yy,xx=np.asarray(points).T
  # Smooth digitisation corners over a wheelbase. Integrate wheel travel in 3D.
  def here(y):
   x=float(np.interp(y+np.arange(-4,5)*.745,yy,xx).mean())-s*1.287
   return V((x,y,5.198+levels.ground(x,y)))
  for k,(yo,typ) in enumerate(zip(starts,models)):
   o=clone(rolling_cars[typ],GM,(0,0,0));o.name+=' • Whitehall'
   o['Survey fixed']=True;o['Direction']='N' if s>0 else 'S'
   pos=[];rot=[];roll=[];dist=0.
   phi=k*.617+s*.224
   for f in range(-7,1603,8):
    t=(f-1)/1584
    y=yo+s*(201*t+3.43*(sin(4*pi*t+phi)-sin(phi)))
    p=here(y);d=here(y+s*1.648)-here(y-s*1.648)
    if pos:dist+=(p-pos[-1][1]).length
    pos.append((f,p));rot.append((f,(0.,-atan2(d.z,hypot(d.x,d.y)),atan2(d.y,d.x))))
    roll.append((f,dist))
   for xp,key in axles[typ]:
    cy=clone(wheel_library[key],GM,(xp,0,key[1]),parent=o)
    tween(cy,'rotation_euler',[(f,(0,r/key[2],0)) for f,r in roll])
   tween(o,'location',pos);tween(o,'rotation_euler',rot);tween(o,'scale',[(1,(1.,)*3),(1585,(1.,)*3)])
   if typ==6:
    label('24    Hampstead Heath' if s>0 else '24       Pimlico',(5.629,0,2.461),.173,'Destination',GM,rot=(pi/2,0,pi/2),parent=o)
    label('24',(-5.725,0,2.418),.316,'Destination',GM,rot=(pi/2,0,-pi/2),parent=o)
    for sign in [-1,1]:
     label('T H E    N A T I O N A L    G A L L E R Y',(-2.23,sign*1.326,2.61),.185,'Blue steel',GM,rot=(pi/2,0,pi if sign>0 else 0),parent=o)
   elif typ==0:label('TAXI',(.260,0,1.869),.094,'Black',GM,rot=(pi/2,0,pi/2),parent=o)
   plate(o,typ,k+21,s)
   if typ in (6,0):
    li=light('City • dipped beam','SPOT',(5.749 if typ==6 else 2.432,0,.684),62,'ffebcf',GM)
    li.data.spot_size=1.32;li.data.spot_blend=.788;li.data.shadow_soft_size=.368;li.parent=o
    li.rotation_euler=V((1,0,-.177)).to_track_quat('-Z','Y').to_euler();li.data['watts']=141
whitehall_flow()
