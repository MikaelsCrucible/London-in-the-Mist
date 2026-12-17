GRV='10   RIVER /10b   Channel';GPI='10   RIVER /10c   Landings';GBO='70   MOTION/71   River traffic'
material('Foam','b8b9a5',.29,.03)
material('Tangerine','ed5b2f',.39,.08)
material('Ferry blue','24547a',.343,.28)
material('Wake','78857d',.175,.17)
def drive(socket,expression,index=None):
 f=socket.driver_add('default_value',index) if index is not None else socket.driver_add('default_value')
 f.driver.expression=expression
def rivergraph():
 m=mats['Water'];m.diffuse_color=(*rgb('504e3f'),1)
 t=m.node_tree;bs=t.nodes['Principled BSDF'];bs.location=(654,47);t.nodes['Material Output'].location=(973,66)
 bs.inputs['IOR'].default_value=1.333
 bs.inputs['Specular IOR Level'].default_value=.57;bs.inputs['Roughness'].default_value=.107
 bs.inputs['Metallic'].default_value=.021
 w=node(t,'ShaderNodeNewGeometry',-1654,49)
 n=noise(t,w,-1317,661,.066,2)
 col0=ramp(t,n,-972,675,[(.142,'444035'),(.48,'544e3e'),(.799,'645c46')] if stage>=11 else [(.142,'393a30'),(.48,'494738'),(.799,'57513c')],'Silt load • ebb tide')
 wire(t,col0,bs,0,'Base Color')
 rough=ramp(t,n,-948,391,[(.179,.065),(.491,.092),(.797,.134)] if stage>=11 else [(.179,.067),(.491,.109),(.797,.179)],'Wind patches')
 wire(t,rough,bs,0,'Roughness')
 prev=None
 for j,(freq,sc,rate,depth,st) in enumerate([(.413,(.83,1.841,1),.517,.115,.641),(1.935,(.722,1.7,1),.28,.042,.427),(7.124,(1.212,1.72,1),.231,.0095,.432),(23,(1,1.46,1),.118,.0024,.237)]):
  if stage>=11 and j<=1:depth,st=[(.181,.78),(.058,.58)][j]
  y=181-j*298
  drift=node(t,'ShaderNodeVectorMath',-1420,y,'Tidal drift '+str(j+1));drift.operation='ADD';wire(t,w,drift)
  drive(drift.inputs[1],f'-frame*{rate/24}',1);drive(drift.inputs[1],f'-frame*{.1603/24/(j+1)}',0)
  coord=multiply(t,drift,sc,-1181,y)
  winds=noise(t,coord,-899,y,freq,2,.52)
  winds.noise_dimensions='4D';drive(winds.inputs['W'],f'frame*{(.092+.021*j)/24}')
  prev=bump(t,winds,-511+239*j,y,depth,st,prev)
 wire(t,prev,bs,0,'Normal')
 # pale breaking foam in transparent sheets at active disturbances
 for key,factor in [('Foam',.563),('Wake',.289)]:
  t=mats[key].node_tree;bs=t.nodes['Principled BSDF']
  pos=node(t,'ShaderNodeNewGeometry',-1188,-89)
  detail=noise(t,pos,-942,-73,5.683,3)
  grain=ramp(t,detail,-689,-168,[(.289,0),(.458,.023),(.581,factor),(.73,.876)],'Caps')
  wire(t,grain,bs,0,'Alpha');b=bump(t,detail,-372,-88,.064,.489);wire(t,b,bs,0,'Normal')
def channel():
 # Multiple sinusoidal swell components in quadrature. Shape keys keep playback portable.
 nx=325;ny=691
 x,y=np.meshgrid(np.linspace(-287,360,nx,dtype='f'),np.linspace(-910,468,ny,dtype='f'))
 x=x.ravel();y=y.ravel()
 z=np.full(len(x),TIDE,dtype='f')
 points=np.column_stack((x,y,z))
 ii=np.arange(nx*ny,dtype='i').reshape(ny,nx)[:-1,:-1].ravel()
 fs=np.column_stack((ii,ii+1,ii+nx+1,ii+nx))
 mesh=B.meshes.new('Ebb • two metre macro grid')
 mesh.vertices.add(len(x));mesh.vertices.foreach_set('co',points.ravel())
 mesh.loops.add(fs.size);mesh.loops.foreach_set('vertex_index',fs.ravel())
 mesh.polygons.add(len(fs));mesh.polygons.foreach_set('loop_start',np.arange(0,fs.size,4,dtype='i'))
 mesh.polygons.foreach_set('use_smooth',np.ones(len(fs),bool))
 mesh.materials.append(mats['Water']);mesh.update(calc_edges=True)
 o=ob('Thames  •  ebb toward Waterloo',mesh,GRV)
 o.shape_key_add(name='Still tide')
 o['tide_AOD']=TIDE;o['current_ms']=.52
 for j,(angle0,wl,amp,speed) in enumerate([(1.183,16.78,.047,1.334),(-.638,8.327,.027,.66),(2.053,6.713,.021,.873)]):
  a=(cos(angle0)*x+sin(angle0)*y)*tau/wl+.42*np.sin(x*.24+y*.135)
  for trig,disp in [('sin',np.sin(a)),('cos',np.cos(a))]:
   key=o.shape_key_add(name=f'{wl}m / {trig}',from_mix=False)
   key.slider_min=-1.
   if stage>=11:disp=disp*np.clip(np.minimum.reduce([x+287,360-x,y+910,468-y])*.043,0,1)
   pts=points.copy();pts[:,2]+=disp*amp;key.data.foreach_set('co',pts.ravel())
   key.driver_add('value').driver.expression=f'{"cos" if trig=="sin" else "-sin"}(frame*{speed*tau/wl/24})'
 m=Mesh()
 for x,y,w,h in ([(0,-5805,21400,9790),(0,5584,21400,10232),(-5493.5,-221,10413,1378),(5530,-221,10340,1378)] if stage>=11 else [(0,-1630,5000,1440),(0,1234,5000,1532),(-1368,-221,2162,1378),(1430,-221,2140,1378)]):
  m.box((x,y,TIDE-(.139 if stage>=11 else .156)),(w,h,.276),'Water')
 m.finish('Tidal reach • horizon',GRV)
 m=Mesh()
 for pier in PIERS[1:-1]:
  p=wp(pier,0);m.reset((p.x,p.y,TIDE+.04),WA)
  for s in [-1,1]:
   for j in range(9):
    rad=2.774+.579*j
    q=[(cos(b)*rad,s*(12.71+sin(b)*rad*(1.361 if s==1 else .9)),.036*sin(j*.24+7*b)) for b in grid(.085,pi-.085,29)]
    m.path(q,.056 if j<3 else .028,'Foam' if j<2 else 'Wake',5)
   for k in range(41):
    m.ell((U(-3.7,3.7),s*(16+R()**2*11),U(.001,.078)),(U(.066,.198),U(.05,.389),.032),'Wake',6,3)
 turbulence=m.finish('Shear curls • bridge piers',GRV)
 turbulence.driver_add('location',2).driver.expression='.037*sin(frame*.061)'
def stone_edge():
 m=Mesh()
 line=Polygon(max(polys(river),key=lambda p:p.area).exterior).exterior.intersection(rect(-292,-879,314,403)).simplify(.4)
 for q in lines(line):
  for p1,p2 in chain(list(q.coords)):
   u=vec(p2)-vec(p1);a=angle(u);L=u.length
   if L<.14:continue
   z=roadbase(*p1);m.reset(pz(p1,0),a)
   if stage>=10:
    m.box((L/2,0,2.38),(L+.214,.301,5.325),'Tidal granite')
   else:
    m.box((L/2,0,1.267),(L+.262,.314,2.273),'Damp')
    m.box((L/2,0,2.473),(L+.19,.196,.915),'Moss')
    m.box((L/2,0,3.951),(L+.16,.273,2.17),'Granite')
   m.box((L/2,0,z-.208),(L+.178,.752,.46),'Stone')
   m.box((L/2,0,z-.436),(L+.24,.814,.099),'Reveals')
   for x in grid(.05,L-.05,max(1,int(L/4.85))):
    h=U(.59,1.61);m.box((x,0,1.89+h/2),(U(.177,1.24),.296,h),'Moss' if R()>.47 else 'Damp')
    if R()<.32:
     m.box((x,0,3.64),(.248,.341,2.566),'Tidal granite' if stage>=10 else 'Damp')
     m.cyl((x,0,z+.261),.116,.452,'Bronze')
 m.finish('Tide register | damp granite, algae and copings',GPI)
def docks():
 m=Mesh()
 for i,t,g in geo['piers']:
  if extent(centre(g))>1.13:continue
  m.prism(g.simplify(.125),.15,2.659,'Rail','Pavement')
  for poly in polys(g):
   for pa,pb in chain(list(poly.simplify(1.232).exterior.coords)):
    p,q=pz(pa,2.68),pz(pb,2.68);d=q-p
    if d.length<6:continue
    m.beam(p-Z*.687,q-Z*.687,.273,.629,'Rubber')
    railing(m,p,q,1.085,True,'Ivory')
    for f in grid(0,1,ceil(d.length/9)):
     pt=p.lerp(q,f)
     m.cyl(pt+Z*.225,.111,.451,'Signal')
     m.cyl(pt+Z*.425,.154,.086,'Inky')
     m.cyl(pt-Z*1.091,.314,1.434,'Rubber',10)
 for p,q in [((58.19,-18.62,2.674),(120.22,-24.647,5.172)),((51.23,-85.41,2.693),(114.125,-91.786,5.152)),((-145,-209,2.679),(-167,-207,5.18)),((-137,-279,2.66),(-169,-277,5.23)),((-14,357,2.673),(-56,368,5.198))]:
  m.beam(p,q,3.372,.217,'Slate')
  for s in [-1,1]:
   a=V(p)+unit(angle(V(q)-V(p))+pi/2)*s*1.57;b=V(q)+unit(angle(V(q)-V(p))+pi/2)*s*1.57
   railing(m,a+Z*.11,b+Z*.114,1.189,False,'Light grey')
   for j in range(18):
    u=a.lerp(b,j/18);v=a.lerp(b,(j+1)/18)
    m.beam(u+Z*1.122,v,.075,.088,'Ivory')
 for x,y,a,L in [(51.26,-58.22,-.098,57),(-143.6,-216,-.055,89),(-12,369,-.43,56)]:
  m.reset((x,y,2.68),a)
  m.box((0,0,3.38),(7.89,L,.239),'Ivory')
  m.box((0,0,3.176),(7.652,L,.175),'Ferry blue')
  for yy in grid(-L*.48,L*.48,round(L/4.661)):
   for s in [-1,1]:
    m.cyl((s*3.31,yy,1.59),.093,3.211,'Steel')
    m.rod((s*3.31,yy,2.36),(s*2.036,yy,3.371),.081,'Ivory')
  for yy in [-L*.561,L*.561]:
   for s in [-1,1]:
    m.cyl((s*3.586,yy,-.238),.546,9.18,'Chassis',16)
    m.cyl((s*3.586,yy,4.61),.574,.589,'Ivory',16,.041)
 m.finish('Waterloo, Westminster & Festival • pontoons',GPI)
 label('LONDON  EYE  •  WATERLOO  PIER',(47.328,-58.027,5.813),.652,'White',GPI,rot=(pi/2,0,-pi/2-.098))
material('Rubber','1b1c1c',.65)
if stage>=10:material('Tidal granite','a89685',.51)
rivergraph();channel();stone_edge()
if stage<11:docks()
if stage<11:run('boats')
log('Tidal reach')

