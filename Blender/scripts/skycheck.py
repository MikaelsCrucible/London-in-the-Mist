import bpy,glob,os,numpy as np
from pathlib import Path
os.chdir(Path(__file__).resolve().parent.parent)
for f in glob.glob('assets/*puresky*.hdr'):
 im=bpy.data.images.load(os.path.abspath(f));w,h=im.size
 a=np.empty(w*h*4,'f');im.pixels.foreach_get(a);a=a.reshape(h,w,4)[::8,::8,:3]
 v=a[len(a)//2:];m=np.median(v);print(f,'median %.3f, mean %.3f, 98pct %.3f, max %.1f'%(m,v.mean(),np.percentile(v,98),v.max()))
 img=bpy.data.images.new('sheet',width=a.shape[1],height=v.shape[0],float_buffer=True)
 img.pixels.foreach_set(np.dstack((v*.7/m,np.ones(v.shape[:2],'f'))).ravel());img.update()
 img.save_render(str(Path('build')/(Path(f).stem+'.jpg')))
 bpy.data.images.remove(im)

