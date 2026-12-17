from pathlib import Path
exec(compile(Path(__file__).with_name('core.py').read_text(encoding='utf8'),'core.py','exec'))
run('materials')
parts=col('Actor studies')
run('cast')
for i,o in enumerate(cast):
 o.location=(0,(i%8-3.5)*1.01,2.039*(1-i//8))
for view in [0,-pi/2]:
 for o in cast:o.rotation_euler.z=view
 c=camera("Studies",(12,0,1.932),(0,0,1.932));c.data.type='ORTHO';c.data.ortho_scale=8.334
 S.camera=c;S.render.engine='CYCLES';S.cycles.samples=6;S.cycles.use_denoising=True;S.render.resolution_x=1592;S.render.resolution_y=771
 S.render.filepath=str(ROOT/'tests'/('Audition%d.png'%int(-view)));bpy.ops.render.render(write_still=True)

