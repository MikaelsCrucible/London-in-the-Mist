"""Two clothed ceremonial riders, and cast-bronze studies to the west. Dimensions in metres. Facing +X."""
for key,h,r,met in [('Bay','291f1b',.372,.015),('Hind','20191b',.285,.014),('Mane','161313',.452,.011),('Saddle','291e1c',.289,.17),('Patent','1b191a',.165,.211),('Parade','b82b2d',.561,.013),('Ceremonial','dbc275',.229,.831),('Clip','f5efe1',.657,.112)]:
 material(key,h,r,met)
 bs=mats[key].node_tree.nodes.get('Principled BSDF')
 if key in ('Bay','Hind','Mane'):bs.inputs['Sheen Weight'].default_value=.246
def mare():
 m=Mesh();ma='Bay'
 def joint(x,y,z,l,d,h):m.ell((x,y,z),(l,d,h),ma,15,9)
 def bone(q,w):
  for (a,b),(r,t) in zip(chain(q),chain(w)):
   m.rod(a,b,r,ma,11,t)
  for (x,y,z),r in zip(q,w):joint(x,y,z,r*1.019,r*1.015,r*.999)
 # Shoulder, barrel, coupling and rump.
 joint(-.079,0,1.255,.865,.349,.369)
 joint(.445,0,1.302,.384,.334,.411)
 joint(-.578,0,1.312,.394,.348,.369)
 joint(.074,0,1.173,.529,.332,.331)
 joint(.483,0,1.558,.307,.258,.206)
 bone([(.414,0,1.493),(.669,0,1.679),(.779,0,1.917),(.932,0,2.075)],[.253,.231,.183,.134])
 joint(.612,0,1.654,.241,.201,.322)
 joint(.868,0,1.973,.216,.15,.173)
 bone([(1.018,0,2.037),(1.135,0,1.977),(1.269,0,1.757),(1.319,0,1.663)],[.157,.129,.092,.102])
 joint(1.257,0,1.627,.114,.118,.09)
 for s in [-1,1]:
  y=.203*s;xf=.596+.138*s;xb=-.751+.069*s
  joint(.493,y*.917,1.289,.287,.17,.396)
  bone([(.509,y,1.252),(.618,y,.908),(xf+.019,y,.596),(xf-.01,y,.234),(xf+.071,y,.106)],[.164,.114,.071,.055,.046])
  joint(xf-.025,y,.211,.072,.06,.078)
  joint(xf+.016,y,.586,.073,.073,.091)
  joint(-.616,y*.813,1.212,.323,.207,.397)
  bone([(-.626,y,1.33),(-.498,y,.921),(xb,y,.616),(xb-.003,y,.228),(xb+.057,y,.102)],[.176,.139,.077,.052,.049])
  joint(xb-.031,y,.607,.081,.079,.108);joint(xb-.018,y,.221,.077,.067,.061)
  joint(.968,.069*s,1.989,.143,.097,.183)
  joint(1.103,.096*s,2.038,.098,.059,.091)
  bone([(.967,.071*s,2.157),(.933,.089*s,2.269),(.957,.117*s,2.375)],[.058,.043,.009])
  joint(1.313,.071*s,1.694,.089,.059,.075)
 o=m.finish('The bay • anatomical base',WH+'/59i   Parade')
 bpy.context.view_layer.objects.active=o;o.select_set(True)
 o.data.remesh_voxel_size=.0149;o.data.use_remesh_preserve_volume=True
 bpy.ops.object.voxel_remesh()
 md=o.modifiers.new('Coat','SMOOTH');md.factor=.718;md.iterations=4
 bpy.ops.object.modifier_apply(modifier=md.name)
 md=o.modifiers.new('Flank','DECIMATE');md.ratio=.419
 bpy.ops.object.modifier_apply(modifier=md.name)
 o.data.materials.clear();o.data.materials.append(mats[ma]);o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
 o.asset_mark();o.select_set(False)
 return o
def groom():
 m=Mesh();rd=Random(4632)
 for s in [-1,1]:
  for x in [.596+.138*s,-.751+.069*s]:
   m.cyl((x+.081,.203*s,.062),.096,.121,'Hind',13,.072)
   m.cyl((x+.081,.203*s,.012),.097,.018,'Steel',13)
  m.ell((1.121,.148*s,2.042),(.037,.023,.026),'Patent',11,6)
  m.ell((1.138,.167*s,2.046),(.007,.005,.005),'Ivory',6,3)
  m.ell((1.361,.121*s,1.678),(.039,.016,.025),'Mane',9,6)
  m.ell((.954,.09*s,2.269),(.029,.031,.062),'Mane',8,6)
  # Leather cheekpieces, headband, martingale and reins.
  m.path([(.932,.084*s,2.18),(.981,.149*s,2.119),(1.03,.179*s,2.011),(1.175,.136*s,1.803),(1.273,.123*s,1.669)],.017,'Saddle',7)
  m.path([(1.24,.009*s,1.897),(1.216,.118*s,1.877),(1.136,.132*s,1.823),(1.102,0,1.798)],.024,'Patent',6)
  m.path([(.992,0,2.192),(1.101,.101*s,2.133),(1.014,.157*s,2.067)],.019,'Ivory',7)
  m.path([(1.17,0,2.089),(1.132,.107*s,2.082),(1.004,.166*s,2.061)],.014,'Ceremonial',6)
  m.hoop((1.244,.128*s,1.681),.061,.009,'Ceremonial',Y,13,6)
  m.ell((1.021,.164*s,2.081),(.038,.021,.039),'Gilt',8,5)
  m.path([(1.244,.129*s,1.684),(1.051,.196*s,1.692),(.773,.259*s,1.724),(.491,.217*s,1.817),(.291,.079*s,1.922)],.009,'Patent',6)
  for i in range(31):
   t=i/30
   m.hoop((1.233-.612*t,s*(.137+.185*t),1.657-.395*t-.123*sin(t*pi)),.024,.004,'Ceremonial',Y if i%2 else Z,8,4)
  m.path([(.269,s*.245,1.577),(.619,s*.326,1.467),(.807,s*.19,1.287),(.853,0,1.229)],.038,'Patent',7)
  m.ell((.756,s*.267,1.33),(.061,.048,.072),'Gilt',9,5)
  m.path([(-.116,.222*s,1.583),(-.102,.357*s,1.286),(-.068,.319*s,1.062),(-.037,.218*s,.929),(-.013,0,.845)],.046,'Saddle')
  m.ell((-.217,s*.267,1.453),(.429,.097,.267),'Saddle',15,9)
  m.path([(-.501,.301*s,1.622),(-.494,.345*s,1.467),(-.373,.367*s,1.297),(-.173,.372*s,1.291),(.105,.358*s,1.354)],.016,'Gilt',6)
  m.ell((-.326,s*.361,1.413),(.134,.066,.093),'Patent')
 m.ell((-.093,0,1.638),(.455,.271,.077),'Saddle',15,7)
 m.ell((-.352,0,1.675),(.117,.26,.064),'Patent',12,6)
 m.path([(1.322,-.107,1.602),(1.366,-.064,1.624),(1.391,0,1.639),(1.368,.061,1.624),(1.316,.114,1.602)],.009,'Mane')
 m.ell((.845,0,1.193),(.062,.128,.143),'Ceremonial',10,7)
 for k in range(24):
  a=k/24
  q=[V((-.759-.356*sqrt(t)+.046*sin(2*pi*t+a)-.066*a,(a-.5)*(.126+.061*t)+sin(t*5+a*6.94)*.061,1.599-t*(1.439-.209*a))) for t in seq(9)]
  branch(m,q,[.047,.049,.049,.043,.031,.029,.022,.022,.011,.002],'Mane',6)
 for k in range(42):
  a=k/42
  fx=.171+a*.766;fz=1.674+.562*sin(a*pi*.63)
  q=[V((fx-.153*t,-.054-.151*sqrt(t)+.043*sin(a*8.9+t*pi),fz-.306*t-.068*sin(a*9))) for t in seq(6)]
  branch(m,q,[.029,.033,.038,.028,.019,.011,.002],'Mane',5)
 return m
def habit(m,hero=True):
 rd=Random(1742)
 # Torso of a seated, upright spectator. Separate satin bands, saddle, stirrups and boot rims.
 profiles=[(1.652,.137,.177),(1.709,.163,.186),(1.847,.111,.146),(1.954,.128,.179),(2.116,.131,.223),(2.191,.114,.208),(2.244,.079,.116),(2.275,.063,.076)]
 def loop(z,d,w,x=0):return [V((-.088+x+d*cos(a),w*sin(a),z)) for a in ring(18)]
 for qa,qb in chain(profiles):
  m.add(loop(*qa)+loop(*qb),side(18),'Parade',True)
 for z,r,w,d in [(2.239,.081,.094,.04),(1.861,.126,.155,.074),(1.822,.125,.169,.01)]:
  m.add(loop(z,r,w)+loop(z+d,r,w),side(18),'Clip' if z<2 else 'Oxford',True)
 for s in [-1,1]:
  # The inner knee follows the widest part of the barrel.
  hip=V((-.043,.142*s,1.695));knee=V((.256,.346*s,1.329));ankle=V((.097,.363*s,.862))
  m.ell(hip,(.168,.117,.118),'Clip')
  m.rod(hip,knee,.119,'Clip',13,.081)
  m.ell(knee,(.091,.078,.094),'Clip')
  m.rod(knee,ankle,.086,'Patent',13,.057)
  m.rod(knee+Z*.036,knee-Z*.04,.099,'Patent',12,.094)
  m.rod(knee+Z*.039,knee+Z*.025,.101,'Patent',13)
  m.ell(ankle+X*.069,(.164,.067,.066),'Patent')
  m.box(ankle+V((.088,0,-.053)),(.239,.116,.024),'Mane')
  m.hoop(ankle+X*.107,.088,.012,'Steel',X,17)
  m.path([(-.055,s*.257,1.631),(.046,.428*s,1.389),(.194,.421*s,.942)],.016,'Saddle')
  m.path([(.195,.421*s,.94),(.227,.442*s,.815),(.214,.321*s,.815),(.181,.316*s,.916)],.013,'Steel')
  sleeve=V((-.071,s*.208,2.129));el=V((-.043,s*.259,1.905));hand=V((.254,s*.054,1.947))
  m.ell(sleeve,(.087,.08,.086),'Parade')
  m.rod(sleeve,el,.081,'Parade',12,.056);m.ell(el,(.065,.066,.071),'Parade')
  cuff=el.lerp(hand,.46)
  m.rod(el,cuff,.063,'Parade',13,.069)
  m.rod(cuff,hand,.081,'Clip',12,.041)
  m.ell(hand+X*.021,(.058,.044,.047),'Clip')
  for j in range(10):
   t=j/9
   m.rod((-.144+t*.148,s*.217,2.194),(-.123+t*.163,s*.277,2.142),.01,'Ceremonial',6)
  m.ell((-.035,s*.191,2.181),(.089,.072,.031),'Ceremonial')
  m.rod((.023,s*.118,2.191),(.068,s*.004,1.96),.011,'Gilt',6)
 for j in range(6):m.ell((.048,0,1.927+j*.042),(.011,.015,.012),'Ceremonial',7,4)
 m.ell((.045,0,1.893),(.014,.033,.024),'Ceremonial')
 m.ell((-.068,0,2.265),(.081,.084,.083),'Parade')
 m.ell((-.071,0,2.463),(.138,.115,.125),'Ceremonial',16,9)
 m.ell((.011,0,2.435),(.139,.12,.022),'Patent',19,5)
 m.ell((-.158,0,2.407),(.062,.113,.101),'Ceremonial',13,8)
 m.ell((.066,0,2.509),(.012,.044,.062),'Gilt',9,6)
 m.cyl((-.078,0,2.605),.046,.103,'Gilt',11,.027)
 for s in [-1,1]:
  m.path([(-.089,s*.102,2.44),(-.03,s*.093,2.33),(.019,s*.032,2.292),(.017,0,2.29)],.011,'Gilt',7)
  m.ell((-.073,.111*s,2.442),(.028,.022,.028),'Gilt',9,5)
 for j in range(44):
  t=rd.uniform(-1,1);h=rd.uniform(.084,.189);d=rd.uniform(.214,.342)
  q=[V((-.078-d*u,.061*t*sin(2*u),2.627+sin(pi*u)*h-.212*u*u)) for u in seq(9)]
  branch(m,q,[.013,.016,.017,.019,.017,.014,.011,.008,.006,.002],'Clip',5)
 if not hero:m.ell((-.034,0,2.366),(.099,.097,.135),'Black bronze',11,6)
def guardface(i):
 src=cast[i];xyz=body_arrays(src)[0];v=xyz/xyz[:,2].max()
 keep=v[:,2]>.878
 cent=v[v[:,2]>.874].mean(axis=0)
 actual=(v-cent)*1.797+np.asarray([-.057,0,2.386])
 return piece(src,actual,keep,'Life Guards • study '+str(i))[0]
def mounted():
 group=WH+'/59i   Parade'
 body=mare()
 rig=groom();habit(rig)
 tack=rig.finish('Red wool • ceremonial rider and tack',group)
 body2=clone(body,group,hg(25.323,-7.672,.069),HA-.196,.992)
 body2.data=body.data.copy();body2.data.materials[0]=mats['Hind']
 for o in [body,tack]:
  o.location=hg(25.463,8.005,.064);o.rotation_euler.z=HA+.184
  o['Survey fixed']=True;o.location.z+=levels.ground(o.location.x,o.location.y)
 body2.location.z+=levels.ground(body2.location.x,body2.location.y);body2['Survey fixed']=True
 tack2=clone(tack,group,body2.location,HA-.196,.992);tack2['Survey fixed']=True
 for i,o in [(5,body),(0,body2)]:
  f=clone(guardface(i),group,o.location,o.rotation_euler.z,o.scale)
  f['Survey fixed']=True
 # Cast equestrian sculptures in the western forecourt. Deliberately non-portrait.
 statue=groom();habit(statue,False)
 so=statue.finish('Bronze horse • regalia',group)
 for mat in so.material_slots:mat.material=mats['Black bronze']
 pl=Mesh()
 for s in [-1,1]:
  x=-25.947;y=24.867 if s>0 else -24.328;p=hg(x,y);a=HA-pi*.5*s
  pl.reset(p,a)
  for z,h,w,d,ma in [(.121,.312,4.419,2.22,'Granite'),(.34,.192,4.142,2.146,'Paine'),(.567,.27,3.883,1.883,'Basalt'),(1.573,1.853,3.661,1.622,'Paine'),(2.551,.186,3.846,1.874,'Jones'),(2.717,.217,4.117,2.044,'Basalt')]:
   pl.box((0,0,z),(w,d,h),ma)
  pl.box((0,-.834,1.612),(2.063,.089,1.141),'Black bronze')
  loc=p+Z*(2.838+levels.ground(p.x,p.y)*.561)
  st=clone(body,group,loc,a,1.311);st.data=st.data.copy();st.data.materials[0]=mats['Black bronze'];st['Survey fixed']=True
  so0=clone(so,group,loc,a,1.311) if s>0 else so
  so0.location=loc;so0.rotation_euler.z=a;so0.scale=(1.311,)*3;so0['Survey fixed']=True
 pl.finish('Equestrian plinths',group)
mounted()
