# Standing Coade stone lion. Anatomical volumes, voxel fused, smoothed and finished with separate cut locks.
GSTAT='11   PUBLIC REALM/11i   Monuments'
def lion():
 ma='Cladding';p=V((100.73,-325.264,8.644));a=-1.698
 m=Mesh();m.reset(p,-.091)
 for z,w,d,h,k in [(-1.76,4.51,5.67,3.842,'Granite'),(.231,4.19,5.489,.396,'Stone'),(.493,3.626,5.149,.214,'Granite'),(1.42,3.263,4.77,1.68,'Stone'),(2.261,3.404,4.943,.249,'Granite'),(2.447,3.531,5.014,.153,'Pavement'),(2.61,2.793,4.541,.19,'Granite'),(2.814,2.424,4.309,.24,'Stone')]:
  m.box((0,0,z),(w,d,h),k)
 m.box((-.371,-2.399,1.41),(1.84,.084,.86),'Bronze')
 label('SOUTH  BANK  LION',m.at((-.37,-2.451,1.531)),.14,'Gold',GSTAT,rot=(pi/2,0,-.091))
 label('1837',m.at((-.37,-2.451,1.252)),.129,'Gold',GSTAT,rot=(pi/2,0,-.091))
 m.finish('Lion • granite pedestal',GSTAT)
 m=Mesh()
 bodyparts=[((.049,0,1.295),(1.453,.542,.561)),((.31,0,1.305),(.913,.568,.649)),((.791,0,1.486),(.671,.612,.812)),((.941,0,1.872),(.614,.59,.833)),((1.139,0,1.953),(.543,.6,.685)),((1.289,0,2.285),(.49,.498,.496)),((1.486,0,2.322),(.382,.406,.427)),((1.651,0,2.073),(.342,.272,.177)),((1.541,0,1.958),(.331,.267,.165)),((1.713,0,2.243),(.258,.213,.171)),((-.957,0,1.361),(.704,.512,.51))]
 for pt,shape in bodyparts:m.ell(pt,shape,ma,24,14)
 def bone(pt,rad):
  for j,(v,w) in enumerate(chain(pt)):
   m.rod(v,w,rad[j],ma,18,rad[j+1])
   m.ell(v,(rad[j]*1.1,rad[j],rad[j]*1.023),ma,16,9)
 for s in [-1,1]:
  x0=1.019+.184*s
  m.ell((.829,.372*s,1.328),(.347,.268,.537),ma,20,11)
  qs=[(.91,.354*s,1.353),(.847+.154*s,.432*s,.956),(.947+.176*s,.457*s,.593),(x0-.051,.478*s,.253),(x0,.49*s,.117)]
  bone(qs,[.252,.232,.19,.181,.139])
  for k in [-1,1]:m.ell((1.681,.171*k,2.141),(.251,.152,.145),ma,14,10)
  # hind leg: hip, stifle, hock, heel
  h=-1.377+.298*s
  m.ell((-1.029,.321*s,1.267),(.516,.312,.528),ma,23,14)
  qs=[(-1.189,.297*s,1.341),(-.91+.221*s,.403*s,1.129),(h,.432*s,.569),(h-.081,.466*s,.276),(h-.014,.483*s,.128)]
  bone(qs,[.299,.314,.16,.129,.123])
  for x in [h,x0]:
   m.ell((x+.084,.478*s,.123),(.224,.182,.131),ma,14,9)
   for j in [-1.5,-.5,.5,1.5]:
    m.ell((x+.247-.021*abs(j),.478*s+.078*j,.09),(.099,.051,.083),ma,12,8)
  # cheeks, brow and ears
  m.ell((1.523,.317*s,2.224),(.264,.174,.204),ma,14,10)
  m.ell((1.692,.218*s,2.423),(.153,.194,.089),ma,14,10)
  m.ell((1.288,.393*s,2.595),(.115,.134,.169),ma,14,9)
  m.ell((1.024,.403*s,2.124),(.416,.267,.409),ma,16,10)
 tail=[(-1.497,.051,1.569),(-1.683,.094,1.48),(-1.809,.12,1.269),(-1.89,.142,.979),(-1.91,.186,.698),(-1.873,.249,.541),(-1.766,.365,.459),(-1.694,.428,.466)]
 bone(tail,[.089,.083,.072,.065,.06,.069,.097,.101])
 m.ell(tail[-1],(.18,.101,.136),ma,13,8)
 o=m.finish('South Bank Lion • body',GSTAT)
 bpy.context.view_layer.objects.active=o;o.select_set(True)
 o.data.remesh_voxel_size=.021;o.data.use_remesh_preserve_volume=True
 bpy.ops.object.voxel_remesh()
 sm=o.modifiers.new('Stone finish','SMOOTH');sm.factor=.71;sm.iterations=5
 bpy.ops.object.modifier_apply(modifier=sm.name)
 o.data.materials.clear();o.data.materials.append(mats[ma]);o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool))
 o.location=p+Z*2.928;o.rotation_euler.z=a;o.scale=(1.041,1.061,1.063);o.asset_mark();o.select_set(False)
 m=Mesh();rd=Random(216)
 for s in [-1,1]:
  m.ell((1.788,.238*s,2.348),(.047,.073,.048),'Stone',13,8)
  m.ell((1.827,.243*s,2.346),(.022,.03,.019),'Recess',10,6)
  m.ell((1.336,.469*s,2.59),(.064,.056,.111),'Stone',12,7)
  m.path([(1.961,.017*s,2.039),(1.912,.197*s,2.051),(1.783,.287*s,2.024),(1.613,.301*s,2.057)],.016,'Damp',7)
  m.path([(1.982,.027*s,2.242),(1.944,.103*s,2.27),(1.909,.147*s,2.251)],.02,'Recess',7)
  for j in range(6):
   t=j/6;f=V((1.192-.597*t,s*(.33+t*.091),2.665-.663*t*t))
   for k in range(3):
    start=f-V((.039*k,0,.238*k))
    q=[start+V((-.074*sin(pi*u)-.133*u+.041*cos(tau*u+j),s*(.144*sin(pi*u)+.131*u+.062*k),-.527*u)) for u in seq(9)]
    branch(m,q,[.031,.117,.129,.128,.122,.11,.088,.063,.033,.007],ma,10)
    m.path([pt+Y*(s*r) for pt,r in zip(q,[0,.115,.126,.127,.123,.112,.086,.063,.032,0])],.012,'Dressed',6)
  for j in range(7):
   v=(j+1)/8
   q=[V((1.493-.115*u+.083*sin(u*tau),s*(.421*v+.159*sin(pi*u)),2.043-.675*u+.068*j)) for u in seq(8)]
   branch(m,q,[.053,.138,.127,.129,.116,.108,.071,.037,.006],ma,9)
 m.ell((1.943,0,2.271),(.066,.122,.073),'Stone',14,9)
 for y in grid(-.284,.284,6):
  q=[V((1.499-.376*u+.093*sin(pi*u),y+.049*sin(pi*u),2.566+.197*sin(pi*u)+.081*u)) for u in seq(7)]
  branch(m,q,[.018,.063,.069,.074,.072,.061,.04,.012],ma,8)
 m.finish('Coade stone • curled mane, muzzle and eyes',GSTAT,parent=o)
lion()

