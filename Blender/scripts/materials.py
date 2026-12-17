def material(key,h,rough=.68,metal=0,power=0,glow=None):
 m=B.materials.new(key);m.use_nodes=True;m.diffuse_color=(*rgb(h),1)
 bs=m.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',(*rgb(h),1)),('Roughness',rough),('Metallic',metal),('Emission Color',(*rgb(glow or h),1)),('Emission Strength',power)]:bs.inputs[k].default_value=v
 mats[key]=m;return m
for k,h in dict(Clay='c3c1bb',Lime='b6a58c',Portland='c5bfb0',Slate='535865',Pavement='a39c91',Stone='978677',Brick='88584a',Stock='866a56',Road='54585c',Grass='707954',Water='3c565d',Damp='49453b',Moss='454734',Bronze='50483e',Teal='41635a',Ivory='e7e6db',Rail='373c42',Black='181c22',Inky='28323d',Red='b92725',Gold='bc9656',Verdigris='5a817c',Window='38434b',White='efece4',Steel='9c9fa2',Map='de9861').items():material(k,h)
def sky():
 w=B.worlds.new('Cloud table');S.world=w;w.use_nodes=True
 bg=w.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.66,.75,.88,1);bg.inputs[1].default_value=.68
 sun=light('Westerly • study','SUN',(0,40,120),2.4,'fff0dd')
 sun.rotation_euler=(.63,-.55,-.6);sun.data.angle=.24
sky()

