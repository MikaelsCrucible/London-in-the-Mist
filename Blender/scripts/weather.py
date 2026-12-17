import bpy,math
def weather(n=1):
 S=bpy.context.scene;B=bpy.data
 S.world=next(w for w in B.worlds if w.name.startswith(str(n)+'  •'))
 S['Weather']=n
 # sunlight, altitude, azimuth, angular radius, density, practical lights, exposure, window ratio
 power,alt,az,disc,density,lights,ev,windows=[
 (.237,16,-123,23.,.000508,.183,.094,.321),
 (.381,10,91,11.,.00216,.108,.11,.21),
 (2.01,9,-107,2.15,.000667,.34,-.109,.551),
 (.078,6,-92,29.,.000721,.689,.071,.81),
 (0,7,0,27.,.000788,.847,1.122,1.106),
 (.108,39,171,1.39,.000279,.04,-.19,.081)][n-1]
 S.view_settings.exposure=ev
 sol=B.objects['Sol • sun'];sol.data.energy=power;sol.data.angle=math.radians(disc)
 sol.data.color=[(1,.936,.847),(1,.887,.766),(1,.582,.277),(.594,.702,1),(.32,.44,1),(1,.98,.932)][n-1]
 sol.rotation_euler=(math.radians(90-alt),0,math.radians(az))
 B.materials['Air • tidal haze'].node_tree.nodes['Aerosols'].inputs['Density'].default_value=density
 for light0 in B.lights:
  if 'watts' in light0:light0.energy=light0['watts']*((.052,.034,.146,.684,.942,.002)[n-1] if light0.get('evening') else lights)
 for key,val in [('Interior light',4.39),('Lit',1.137),('Desk',.66),('Curtain',.21),('Lamp bay',.384),('Bay shade',.134),('Tenancy',.645),('Opal',1.618),('Pod LED',1.65),('Streetlamp',12.93),('Lamp globe',9.31),('Headlight',17),('Tail light',4),('Cafe gold',2.14),('Platform LED',4.633),('Pontoon lamp',5.171),('Deck light',3.254)]:
  if key not in B.materials:continue
  bs=B.materials[key].node_tree.nodes.get('Principled BSDF')
  if bs:bs.inputs['Emission Strength'].default_value=val*windows
 for key,val in [('Enamel',.14),('Ivory',.032),('Gilt',.048)]:
  bs=B.materials[key].node_tree.nodes.get('Principled BSDF')
  bs.inputs['Emission Color'].default_value=(.41,.642,1,1) if key!='Gilt' else (1,.71,.196,1)
  bs.inputs['Emission Strength'].default_value=val*(1 if n in (4,5) else 0)
 for ma in B.materials:
  if ma.use_nodes and 'Dry fraction' in ma.node_tree.nodes:
   ma.node_tree.nodes['Dry fraction'].outputs[0].default_value=(.061,.277,.329,.132,0.,.965)[n-1]
  if ma.name.startswith('Beyond •') and ma.use_nodes:
   ma.node_tree.nodes['Night bays'].inputs[1].default_value=windows*.786
 for label0 in ['Low points • transparent rain pools','Gutter water • intermittent ponds']:
  puddles=B.objects.get(label0)
  if puddles:puddles.hide_render=puddles.hide_viewport=(n==6)
 led=B.materials.get('Rim LEDs')
 if led:led.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(.133,.041,.214,2.932,5.34,0.)[n-1]
 showers=next((c for c in B.collections if c.name.startswith('79 ')),None)
 if showers:showers.hide_render=showers.hide_viewport=(n!=5)
 S['Preset name']=S.world.name

