"""Sample geometrical shelter and water-edge masks in the original metric scene."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import contacts
from pack import R,src,objs,assets,shaders,palette,read,write
from scipy.ndimage import gaussian_filter
import numpy as np, hashlib, ctypes, time
grid=R/'build'/'textures'/'T_Reach.bin'
def reach_geometry(courts=False,wide=False):
    c=contacts
    c.lib.th_channel.argtypes=[c.ti,c.ti,c.ptr];c.lib.th_channel.restype=c.ti
    c.check(c.lib.th_start(9,48 if courts else 63))
    tri=0;n=0;names=[]
    for a in objs:
        if a['track']>=0 or 'eye'in a or a['hidden']:continue
        g=a['geometry'];geo=assets[g]
        if geo['shapes'] or geo['kind']=='FONT' or geo['triangles']<12:continue
        if not set(a['materials']):continue
        op=np.array([palette[x]['shader'] in ['Solid','Fabric','Horizon'] for x in a['materials']])
        if not op.any():continue
        b=np.array(a['world']).reshape(3,4)
        mid=b[:,:3]@np.mean([geo['max'],geo['min']],axis=0)+b[:,3]
        radius=np.linalg.norm(np.subtract(geo['max'],geo['min']))*.5*np.linalg.norm(b[:,:3],axis=0).max()
        if radius<.55 or abs(mid[1]+192)>(2520 if wide else 799)+radius or mid[2]+radius<1.3:continue
        if courts:
            if abs(mid[0]+128)>(2480 if wide else 806)+radius:continue
        elif abs(mid[0])>440+radius:continue
        with np.load(R/'raw'/geo['file']) as f:
            x=np.ascontiguousarray(f['p']@b[:,:3].T+b[:,3],dtype='<f4')
            faces=np.ascontiguousarray(f['f'][op[f['m']]],dtype='<i4')
        if not len(faces):continue
        c.check(c.lib.th_add(c.fp(x),len(x),c.fp(faces),len(faces)))
        tri+=len(faces);n+=1
        names.append([geo['hash'],a['world']])
    print('Channel geometry',n,tri,flush=True)
    c.check(c.lib.th_commit())
    return c,tri,n,names

def bake():
    w,h=1024,2048;st=time.monotonic()
    c,tri,n,names=reach_geometry()
    values=np.zeros((h,w,4),dtype='<f4')
    c.check(c.lib.th_channel(w,h,c.fp(values)));c.lib.th_end()
    for i,s in enumerate([.77,1.35,1.9,.81]):
        values[:,:,i]=gaussian_filter(values[:,:,i],s)
    # UE import is BGRA.
    np.rint(np.clip(values[:,:,[2,1,0,3]],0,1)*255).astype('u1').tofile(grid)
    meta=dict(dimensions=[w,h],extents=[-352,-960,416,576],datum=1.322,samples=63,geometry=n,triangles=tri,sha256=hashlib.sha256(grid.read_bytes()).hexdigest(),geometry_hash=hashlib.sha256(str(names).encode()).hexdigest())
    write(R/'reports'/'water_mask.json',meta,True)
    print('Channel shelter',np.percentile(values,[25,50,90,100],axis=(0,1)).round(3),'seconds',round(time.monotonic()-st,1))
    t=read('build/textures.json')
    t['T_Reach']=dict(file=str(grid),width=w,height=h,mode='Masks',slices=1,sha=meta['sha256'])
    write(R/'build'/'textures.json',t,True)
if __name__=='__main__':bake()
