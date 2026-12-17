import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""One extra channel in the pinned mask, one CPU camera weight. Never recompute the legacy field."""
from core import *
from scipy.ndimage import distance_transform_edt,maximum_filter
from hashlib import sha256
import film_light
def feather(inside,scale,falloff):
    edt=distance_transform_edt(inside)
    f=np.clip((edt-scale)/falloff,0,1)
    a=np.rint(255*f*f*(3-2*f)).astype('u1')
    assert not (maximum_filter(a,3)[~inside]>0).any()
    return a
def build():
    v=np.arange(-2370,2371,3.)
    valid=sh.contains_xy(domain(),v[:,None],v[None,:])
    w=feather(valid,1.92,8.34)
    film_light.write((v,w),'ThamesGreenArea',(15600,16900))
    n=2048
    q=(np.arange(n)+.5)*4480/n
    ok=sh.contains_xy(domain(),q[None,:]-2240.,q[:,None]-2520.)
    a=feather(ok,2.18,3.443)
    src=ROOT/'stages/32-original-light/build/textures/T_Frontage.bin'
    rgba=np.fromfile(src,'u1').reshape(n,n,4)
    # BGRA. Keep R grade, G distance and A first-edition coverage bit-identical.
    # Former B skyline estimate was unused by every material.
    rgba[:,:,0]=a
    dest=ROOT/'build/textures/T_Frontage.bin'
    rgba.tofile(dest)
    assert np.array_equal(np.fromfile(src,'u1').reshape(n,n,4)[:,:,1:],rgba[:,:,1:])
    d=read(ROOT/'build/textures.json')
    d['T_Frontage']['sha']=sha256(dest.read_bytes()).hexdigest()
    pk.write(ROOT/'build/textures.json',d,True)
    print('T_Frontage green mask',np.count_nonzero(a),'nonzero texels. Outside maximum',int(a[~ok].max()))
if __name__=='__main__':build()
