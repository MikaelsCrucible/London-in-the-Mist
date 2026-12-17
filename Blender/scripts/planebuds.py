"""Secondary, tertiary twigs and wet buds. Separate RNG to keep surveyed stems in place."""
def leaf_mats():
 material('Hanging rain','d6dede',.058,.014)
 bs=mats['Hanging rain'].node_tree.nodes['Principled BSDF']
 bs.inputs['IOR'].default_value=1.334;bs.inputs['Transmission Weight'].default_value=.965
 for tone0 in ('Olive','Umber','Ochre','Goldleaf','Acid','Loam','Bud'):
  t0=mats[tone0].node_tree;bs=t0.nodes['Principled BSDF']
  g=node(t0,'ShaderNodeNewGeometry',-1082,215)
  tex=noise(t0,g,-824,244,15.621,2)
  mottled=ramp(t0,tex,-596,262,[(.153,'544b36'),(.477,'b99467'),(.669,'ffedc5'),(.794,'cfd89c')],'Autumn pigment')
  orig=node(t0,'ShaderNodeRGB',-693,521);orig.outputs[0].default_value=bs.inputs['Base Color'].default_value
  tint=mix(t0,-283,382,orig,mottled,.761,'MULTIPLY')
  wire(t0,tint,bs,0,'Base Color')
  wire(t0,bump(t0,tex,-214,-247,.00061,.336),bs,0,'Normal')
  bs.inputs['Sheen Weight'].default_value=.085
  bs.inputs['Coat Weight'].default_value=.244
leaf_mats()
def winter_tip(m,q,d,i,rd,choice,abundant):
 # A paired leader and two lateral spurs. Radius changes with order and distance.
 un=rd.uniform;v=unit(un(0,6.283));w=Z.cross(v)
 for s in [0,-1,1]+([2,-2] if i else []):
  stem=q[-1] if s==0 else q[-2].lerp(q[-1],un(.257,.912))
  u=v*s if abs(s)<2 else w*s*.54
  main=(d*un(.381,.848)+u*.739+w*un(-.243,.362)+Z*un(-.083,.537)).normalized()
  L=un(.276,1.011)*(.851 if not i else 1.108)
  elbow=stem+main*(L*.57);tip=elbow+(main*.383+v*un(-.098,.109)+Z*un(-.064,.179))*L
  r=un(.0064,.0149)*(1.27 if i else .947)
  branch(m,[stem,elbow,tip],[r,r*.677,.0029 if not i else .0056],'Twig',4 if i else 3)
  if rd.random()<(.787 if i else .431):
   mid=elbow.lerp(tip,.16)
   sec=mid+(Z*un(.064,.304)-w*un(-.321,.392)+v*un(-.212,.251))
   m.rod(mid,sec,.0067,'Twig',3,.0022,caps=False)
   if rd.random()<abundant*.531:
    span=un(.108,.188);a=un(0,tau);v0=unit(a)*span-Z*un(.014,.141)
    leaf(m,sec,v0,unit(a+pi*.5)*span,rd.choice(choice),False)
    if not i and rd.random()<.234:
     p=sec+v0-Z*.0034;r0=un(.0028,.0053)
     m.ell(p,(r0,r0,r0*1.22),'Hanging rain',5,3)
  if not i and rd.random()<.113:
   m.rod(tip,tip+main*.03,.009,'Bud',5,.002)
   if rd.random()<.41:m.ell(tip-Z*.006,(.004,.004,.006),'Hanging rain',5,3)
