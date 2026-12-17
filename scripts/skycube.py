"""Render only the actual six Blender worlds, including their rotations and the Nishita blend.
Blender east/north/up -> UE north/east/up. D3D cube face order, top scanline first.
No objects or lighting from the live scene. Raw linear half RGBA, not view transformed.
"""
import bpy, numpy as np, os, sys, time, json
from pathlib import Path
from mathutils import Matrix,Vector
R=Path(__file__).resolve().parents[1]; B=bpy.data
dst=R/'build'/'textures'; dst.mkdir(exist_ok=True)
S=B.scenes.new('Reflection • unoccluded');cam=B.objects.new('Survey spherical',B.cameras.new('Survey spherical'))
S.collection.objects.link(cam);S.camera=cam
cam.data.lens=18;cam.data.sensor_width=36;cam.data.sensor_fit='HORIZONTAL'
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=2;S.cycles.use_denoising=False
S.render.threads_mode='FIXED';S.render.threads=12;S.render.filter_size=0.75;S.render.resolution_percentage=100
N=1024
S.render.resolution_x=S.render.resolution_y=N
S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';S.render.image_settings.color_mode='RGBA'
S.render.filepath=str(R/'tmp'/'sky.exr')
# Each tuple is UE-space forward, screen right, screen up.
basis=[((1,0,0),(0,0,-1),(0,1,0)),((-1,0,0),(0,0,1),(0,1,0)),((0,1,0),(1,0,0),(0,0,-1)),((0,-1,0),(1,0,0),(0,0,1)),((0,0,1),(1,0,0),(0,1,0)),((0,0,-1),(-1,0,0),(0,1,0))]
bl=lambda a:Vector((a[1],a[0],a[2]))
for j in range(1,7):
 S.world=next(w for w in B.worlds if w.name.startswith(str(j)+'  •'))
 key=f'T_Clouds{j}';filename=dst/(key+'.bin')
 if filename.exists() and filename.stat().st_size==N*N*48 and '--force' not in sys.argv:continue
 with filename.with_suffix('.tmp').open('wb') as f:
    for face,(fd,r,u) in enumerate(basis):
        transform=Matrix((bl(r),bl(u),-bl(fd))).transposed()
        assert transform.determinant()>.999
        cam.matrix_world=transform.to_4x4()
        bpy.ops.render.render(scene=S.name,write_still=True)
        im=B.images.load(S.render.filepath,check_existing=False)
        data=np.empty((N,N,4),np.float32);im.pixels.foreach_get(data.ravel())
        B.images.remove(im)
        assert np.isfinite(data).all() and data[:,:,:3].max()>0
        data[::-1].astype('<f2').tofile(f)
        print('CLOUDS',key,face,data[:,:,:3].mean((0,1)),data[:,:,:3].max(),flush=True)
 filename.with_suffix('.tmp').replace(filename)
