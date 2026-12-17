from pathlib import Path
exec(compile(Path(__file__).with_name('core.py').read_text(encoding='utf8'),'core.py','exec'))
run('materials')
run('breaklines')
run('city')
if stage>=4:run('landmarks')
if stage>=5:run('bridges')
if stage>=6:
 run('lookdev');run('scatter');run('architecture')
if stage>=7:run('thames')
if stage>=8:run('atmosphere')
if stage>=9:run('streets')
if stage>=10:run('refine')
if stage>=6:flush();uvmap()
run('cameras')
if stage>=11:run('relief')
S.render.engine='CYCLES';S.cycles.samples=96;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.cycles.transparent_max_bounces=10
S.cycles.denoising_use_gpu=False;S.cycles.sample_clamp_indirect=5;S.cycles.device='GPU';S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.018
S.render.resolution_x=3840;S.render.resolution_y=2160;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.filepath='//stills/Plate_'
S.view_settings.view_transform='AgX'
bpy.context.view_layer.objects.active=S.camera
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  v=a.spaces.active;v.overlay.show_overlays=False;v.clip_end=32000;v.clip_start=.06
  v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=10
  v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.shading.cavity_type='WORLD'
  v.region_3d.view_distance=200;v.region_3d.view_location=(0,-110,26)
S.frame_set(1);bpy.context.view_layer.update()
log('Scene:',len(B.objects),'objects',sum(len(o.polygons) for o in B.meshes),'unique polygons')
out=str(ROOT/param('--out','versions/S%02d.blend'%stage))
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True,relative_remap=True)
log('Saved',out)

