material('Cable','717275',.38,.74);material('Enamel','eff0eb',.32,.28)
material('Nickel','b4b4ac',.29,.78);material('Chassis','626968',.38,.4)
material('Oak','b1875e',.42);material('Pod LED','f5dbc4',.32,.12,1.2)
material('Opal','f9e9c5',.37,.08,.55);material('Blue steel','16354c',.27,.57)
material('Gilt','e8ad49',.28,.74);material('Walnut','633b2b',.49)
material('Red tiles','644439',.59);material('Roof lead','505257',.48,.35)
material('Ashlar','c7ad83',.58);material('Carving','d7bd94',.55);material('Recess','816b50',.74)
material('Traceries','a68c65',.59);material('Patina','71a196',.5,.32)
def glass(key,h,f):
 m=material(key,h,.105,.32)
 ns=m.node_tree.nodes;links=m.node_tree.links
 bs=ns.get('Principled BSDF');out=ns.get('Material Output')
 bs.inputs['Coat Weight'].default_value=.48
 clear=ns.new('ShaderNodeBsdfTransparent');clear.inputs[0].default_value=(.82,.91,.95,1)
 mix=ns.new('ShaderNodeMixShader');mix.inputs[0].default_value=f;mix.location=(100,80)
 clear.location=(-220,-250);bs.location=(-220,220);out.location=(375,80)
 links.new(clear.outputs[0],mix.inputs[1]);links.new(bs.outputs[0],mix.inputs[2]);links.new(mix.outputs[0],out.inputs[0])
glass('Laminated','566c71',.44)
run('eye')
run('gothic')
run('county')
run('westminster')

