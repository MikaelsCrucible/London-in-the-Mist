from pathlib import Path
exec(compile(Path(__file__).with_name('core.py').read_text(encoding='utf8'),'core.py','exec'))
run('materials')
parts=col('Car studies')
exec((ROOT/'scripts/cast.py').read_text(encoding='utf-8-sig').split('cast=[loadactor')[0])
for i,(key,h,d) in enumerate([('red-double-decker-bus',4.38,-3.51),('black-city-taxi',1.83,3.307)]):
 o=loadactor(50+i,key,h);o.location=(0,d,0);bpy.context.view_layer.update();print('ACTOR',o.name,tuple(o.dimensions))
 if o.dimensions.y>o.dimensions.x:o.rotation_euler.z=pi/2
for j in [1,-1]:
 c=camera("Studies",(11*j,13,6.8),(0,.09,1.47));c.data.type='ORTHO';c.data.ortho_scale=13.1
 S.camera=c;S.render.engine='CYCLES';S.cycles.samples=6;S.cycles.use_denoising=True;S.render.resolution_x=1040;S.render.resolution_y=716
 S.render.filepath=str(ROOT/'tests'/('Coach%d.png'%j));bpy.ops.render.render(write_still=True)
