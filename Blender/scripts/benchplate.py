"""Render two workbench studies on CPU before rebuilding the master."""
import sys,bpy,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];B=bpy.data;S=bpy.context.scene
def arg(key,d):return sys.argv[sys.argv.index(key)+1] if key in sys.argv else d
R=S.render;C=S.cycles
R.resolution_x=int(arg('--width',1096));R.resolution_y=R.resolution_x*9//16;R.resolution_percentage=100
R.use_persistent_data=True;C.samples=int(arg('--samples',18));R.threads_mode='FIXED';R.threads=int(arg('--threads','4'))
S.frame_set(int(arg('--at','1')));C.device='CPU';R.image_settings.file_format='PNG'
dest=ROOT/'tests/survey';dest.mkdir(parents=True,exist_ok=True)
for k in arg('--ids','ABCDEFGHI'):
 cam=next((q for q in B.objects if q.type=='CAMERA' and q.name.startswith(k+' |')),None)
 if not cam:continue
 S.camera=cam
 R.filepath=str(dest/(arg('--prefix','Bench')+'_'+k+'.png'))
 tic=time.time();bpy.ops.render.render(write_still=True)
 print('PLATE',cam.name,time.time()-tic,flush=True)
