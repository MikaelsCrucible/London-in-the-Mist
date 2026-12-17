"""Metric PBR + cloth atlases. Original material images are read without altering them.
4 x 4 entries with 32px wrapped borders and full gradients in the receiving shader.
Stored as BGRA8 source images consumed by UTextureSource. Alpha always linear.
"""
import numpy as np,json,sys,math,os,time,hashlib
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter
R=Path(__file__).resolve().parents[1]; SRC=Path(r'D:\伦敦复刻')
read=lambda s:json.loads((R/s).read_text(encoding='utf-8-sig'))
images=read("analysis/images.json")
dest=R/'build'/'textures';dest.mkdir(exist_ok=True)
tiles=sorted(n[:-12] for n in images if n.endswith('_Diffuse.jpg'))
actors=sorted(n[:-10] for n in images if n.endswith('_color.jpg'))
assert len(tiles)==11 and len(actors)==16,(tiles,actors)
def jdump(path,st):path.write_text(json.dumps(st,indent=1,ensure_ascii=False),encoding='utf8')
def readimage(source,w,mode='RGB'):
    path=SRC/images[source][0][2:]
    im=Image.open(path).convert(mode).resize((w,w),Image.Resampling.LANCZOS)
    return np.asarray(im)
u8=lambda x:np.uint8(np.clip(x*255+.5,0,255))
def atlas(label,keys,cast=False):
    files=[dest/(f'T_{label}_{suffix}.bin') for suffix in ['AR','N']]
    size=2048 if not cast or '--cast2k' in sys.argv else 1024
    sz=size*4;p=size//64;w=size-2*p
    if all(f.exists() and f.stat().st_size==sz**2*4 for f in files) and '--force' not in sys.argv:return sz
    for f in files:
        if f.with_suffix('.part').exists():print('replacing partial',f)
    work=[np.memmap(f.with_suffix('.part'),dtype='u1',mode='w+',shape=(sz,sz,4)) for f in files]
    for j,key in enumerate(keys):
        print(key,j,flush=True)
        y=j//4*size;x=j%4*size
        raw=readimage(key+('_color.jpg' if cast else '_Diffuse.jpg'),w)
        ner=key+('_normal.jpg' if cast else '_nor_gl.jpg')
        if cast:
            orm=readimage(key+'_orm.jpg',w);rough=orm[:,:,1];occlusion=orm[:,:,0];height=orm[:,:,2]
            normal=readimage(ner,w)
            n=normal[:,:,:2].astype('f')*(2/255)-1
            n[:,:,1]*=-1
        else:
            height=readimage(key+'_Displacement.jpg',w,'L')
            rough=readimage(key+'_Rough.jpg',w,'L')
            mask=height.astype('f')*(1/255)
            occlusion=u8(1-np.clip((gaussian_filter(mask,6,mode='wrap')-mask)*1.1,0,.32))
            h=gaussian_filter(mask,.92,mode='wrap')
            gx=(np.roll(h,1,axis=1)-np.roll(h,-1,axis=1));gy=np.roll(h,1,axis=0)-np.roll(h,-1,axis=0)
            n=np.stack((gx,gy),-1)*1.95
            n=n/np.sqrt(1+np.sum(n*n,axis=2,keepdims=True))
            if ner in images:
                base=readimage(ner,w)[:,:,:2].astype('f')*(2/255)-1
                base[:,:,1]*=-1
                n=np.clip(n*.49+base*.59,-.98,.98)
        da=np.dstack((raw[:,:,::-1],rough))
        nh=np.dstack((occlusion,u8(.5+n[:,:,1]*.5),u8(.5+n[:,:,0]*.5),height))
        for canvas,arr in zip(work,[da,nh]):
            canvas[y:y+size,x:x+size]=np.pad(arr,((p,p),(p,p),(0,0)),mode='edge' if cast else 'wrap')
    for canvas in work:canvas.flush();canvas._mmap.close()
    for f in files:f.with_suffix('.part').replace(f)
    return sz
def noise():
    # Three weathering scales. B/A contain the surface gradient of wind-ruffled water.
    n=1024; rng=np.random.default_rng(85179)
    def fractal(scales):
        z=np.zeros((n,n),'f')
        for weight,scale in scales:
            q=gaussian_filter(rng.standard_normal((n,n)).astype('f'),scale,mode='wrap')
            z+=weight*q/(.00001+q.std())
        return z/z.std()
    grime=fractal([(1,37),(.74,12),(.4,4),(.28,1.15)])
    pores=fractal([(1,5),(.75,2),(.62,.6)])
    ripples=fractal([(1,(7,21)),(.51,(4.5,8)),(.24,(1.42,5.5)),(.063,(.88,1.5))])
    dx=np.roll(ripples,1,axis=1)-np.roll(ripples,-1,axis=1)
    dy=np.roll(ripples,1,axis=0)-np.roll(ripples,-1,axis=0)
    u8(.5+np.stack((dx*.95,pores*.16,grime*.16,dy*.5),-1)).tofile(dest/'T_Tide.bin')
if __name__=='__main__':
    ground=atlas('Fabric',tiles); clothes=atlas('Crowd',actors,True);noise()
    jdump(R/'build'/'atlas.json',dict(tiles=tiles,actors=actors,surfaces=ground,cloth=clothes))
    print('ATLAS',ground,clothes)
