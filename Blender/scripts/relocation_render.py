"""CPU-only photo and viewport independence tests from a separated, packed local project."""
import bpy,time,sys,json
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=bpy.context.scene
assert not bpy.data.libraries
assert all(i.packed_file and not Path(bpy.path.abspath(i.filepath)).exists() for i in bpy.data.images if i.source=='FILE')
exec(compile(bpy.data.texts['London.py'].as_string(),'London.py','exec'),{'__name__':'__main__'})
S.render.threads_mode='FIXED';S.render.threads=5
S.cycles.device='CPU';S.cycles.use_auto_tile=False;S.cycles.denoising_use_gpu=False
S.cycles.samples=12;S.cycles.max_bounces=5;S.cycles.adaptive_min_samples=8
S.render.resolution_x=928;S.render.resolution_y=522;S.render.resolution_percentage=100
S.render.use_persistent_data=True;S.render.image_settings.color_depth='8'
tests=[('01','1',1,'QUICK'),('313','1',1,'QUICK'),('313','1',1,'FULL'),('129','1',1,'FULL')]
out=[]
for cam,w,f,mode in tests:
 t=time.perf_counter()
 print('VERIFY',cam,w,f,mode,flush=True)
 bpy.ops.thames.quality(mode=mode)
 S.thames.cam=next(o.name for o in S.objects if o.type=='CAMERA' and o.name.startswith(cam+' |'))
 S.thames.sky=w;S.frame_set(f);bpy.context.view_layer.update()
 S.render.filepath=str(R/'tests'/('Relocated_'+cam+'_'+mode+'.png'))
 assert S.cycles.device=='CPU'
 bpy.ops.render.render(write_still=True)
 info=[cam,w,f,mode,round(time.perf_counter()-t,3)]
 print('DONE',info,flush=True);out.append(info)
 (R/'logs/relocated.json').write_text(json.dumps(out,indent=2))

