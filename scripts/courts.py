"""Map access to open sky from the original static survey. No radiance stored.
Use the same Embree library and east/north convention as channel.py.
"""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
os.environ['OPENBLAS_NUM_THREADS']='1'
from channel import R,reach_geometry,read,write,gaussian_filter,np,time,hashlib
grid=R/'build'/'textures'/'T_Court.bin'
def bake():
    wide='--wide' in sys.argv
    w=h=4096 if wide else 1024
    x0,y0,span=(-2240.,-2520.,4480.) if wide else (-896.,-960.,1536.)
    cell=span/w
    tic=time.monotonic()
    c,tri,n,names=reach_geometry(True,wide)
    c.lib.th_courts_ext.argtypes=[c.ti,c.ti,c.ptr,c.C.c_float,c.C.c_float,c.C.c_float]
    c.lib.th_courts_ext.restype=c.ti
    values=np.zeros((h,w,4),dtype='<f4')
    c.check(c.lib.th_courts_ext(w,h,c.fp(values),x0,y0,span))
    c.lib.th_end()
    for i,s in enumerate([.592,.611,.772,.938]):
        values[:,:,i]=gaussian_filter(values[:,:,i],s*1.5/cell)
    np.rint(np.clip(values[:,:,[2,1,0,3]],0,1)*255).astype('u1').tofile(grid)
    meta=dict(dimensions=[w,h],extents=[x0,y0,x0+span,y0+span],heights=[5.51,7.38,11.05,19.80],
              samples=48,geometry=n,triangles=tri,sha256=hashlib.sha256(grid.read_bytes()).hexdigest(),
              geometry_hash=hashlib.sha256(str(names).encode()).hexdigest())
    write(R/'reports'/'courts.json',meta,True)
    print('Shelter percentiles',np.percentile(values,[25,50,90,100],axis=(0,1)).round(3),'seconds',round(time.monotonic()-tic,1))
    desc=read('build/textures.json')
    desc['T_Court']=dict(file=str(grid),width=w,height=h,mode='Masks',slices=1,sha=meta['sha256'])
    write(R/'build'/'textures.json',desc,True)
    sv=read('build/basin/Survey/Survey.json')
    for j in (1,3,4,53,75,131,212,215,216,230,244,248,250,255,262):
        y,x,z=np.array(sv['cameras'][j-1]['p'])/100
        print(j,sv['cameras'][j-1]['name'],values[int((y-y0)/cell),int((x-x0)/cell)].round(2))
if __name__=='__main__':bake()
