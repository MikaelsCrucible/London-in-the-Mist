"""Reproduce the angular diameter of HDR radiance peaks on the actual 11 lens, without city overhead."""
from pathlib import Path
import bpy,sys,os,json
root=Path(__file__).resolve().parents[1]
B=bpy.data
bpy.ops.wm.read_factory_settings(use_empty=True)
B=bpy.data;S=bpy.context.scene
with B.libraries.load(str(root/'versions/S11.blend'),link=False) as (data,load):
 load.worlds=[next(k for k in data.worlds if k.startswith('4  •'))]
 load.objects=[next(k for k in data.objects if k.startswith('11 |'))]
S.world=load.worlds[0];S.camera=load.objects[0]
S.collection.objects.link(S.camera)
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=12;S.cycles.use_denoising=False
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.071
S.render.resolution_x=3840;S.render.resolution_y=2160;S.render.resolution_percentage=100
S.render.use_crop_to_border=True;S.render.use_border=True
for d,p,q in [('x',1296/3840,1790/3840),('y',1-483/2160,1-90/2160)]:
 setattr(S.render,'border_min_'+d,p);setattr(S.render,'border_max_'+d,q)
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB'
sky=next(n for n in S.world.node_tree.nodes if n.type=='TEX_ENVIRONMENT')
for tag in ['4k','8k']:
 if tag=='8k':sky.image=B.images.load(str(root/'assets/kloppenheim_07_puresky_8k.hdr'))
 S.render.filepath=str(root/'tests'/('SkyPlate_'+tag+'.png'));bpy.ops.render.render(write_still=True)

