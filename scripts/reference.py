"""Identical full-resolution Cycles plates for the UE capture harness. No Blender file is saved."""
import bpy,sys,os,time,json,hashlib,math
from pathlib import Path
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
ref=R/'reference';src=Path(B.filepath)
assert src.name=='Thames_Survey.blend'
sys.path.insert(0,str(src.parent/'scripts'))
from performance import engine,opt
from weather import weather
sys.argv+=['--hostoidn']
width=int(opt('--width','1920'));samples=int(opt('--samples','48'))
shots=opt('--shots','212,01,215,03,53,04,131,250,216,02,129,240').split(',')
W=opt('--skies','1,4').split(',')
if '--native' in sys.argv:
 ref=R/'reference'/'Native';ref.mkdir(exist_ok=True)
rt=engine(width,samples,0,.022,0,7)
if '--native' in sys.argv:
 S.render.resolution_x=width;S.render.resolution_y=int(round(width/1.6));S.render.resolution_percentage=100
if '--cpu' in sys.argv:S.cycles.device='CPU';S.render.threads_mode='FIXED';S.render.threads=18;rt=['CPU']
if not rt:raise RuntimeError("OptiX unavailable")
S.render.image_settings.color_depth='16'
S.render.image_settings.file_format='PNG'
S.render.use_simplify=False
S.frame_set(1)
print('BEGIN',rt,width,samples,shots,W,flush=True)
for sky in W:
 weather(int(sky))
 S.frame_set(1)
 for shot in shots:
    no=int(shot);c=next(o for o in S.objects if o.type=='CAMERA' and ' | ' in o.name and o.name.startswith(f'{no:02d} '))
    S.camera=c; bpy.context.view_layer.update()
    n=f'W{sky}_C{no:03d}'
    dest=ref/(n+'.png')
    meta=ref/(n+'.json')
    if dest.is_file() and meta.is_file() and json.loads(meta.read_text(encoding="utf8"))['width']==width:continue
    t=time.perf_counter();print('MAKE',n,c.name,flush=True)
    S.render.filepath=str(ref/(n+'.part.png'))
    bpy.ops.render.render(write_still=True)
    Path(S.render.filepath).replace(dest)
    d=dict(name=c.name,camera=no,frame=1,world=S.world.name,matrix=[list(v) for v in c.matrix_world],lens=c.data.lens,sensor=c.data.sensor_width,fov=math.degrees(c.data.angle_x),shift=[c.data.shift_x,c.data.shift_y],width=width,height=S.render.resolution_y,samples=samples,bounces=S.cycles.max_bounces,view=S.view_settings.view_transform,look=S.view_settings.look,exposure=S.view_settings.exposure,seconds=round(time.perf_counter()-t,3),device=rt,source=src.name,hash=hashlib.sha256(dest.read_bytes()).hexdigest())
    meta.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
    print("DONE",n,d['seconds'],flush=True)
