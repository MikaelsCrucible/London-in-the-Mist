import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from core import *
from doorframe import profiles
from subprocess import check_output
import imageio_ffmpeg
import json
# Camera plates for the guide book. All source photographs must be frames from this build.
def survey():
    shots=[]
    for e in profiles():
        depth=[4.45,4.17,3.84,4.6,3.99,4.24,7.3,6.6,6.2,7.48,7.8,7.3,5.42,5.7,4.57,6.0,6.01,6.84,6.32,5.4][e.i]
        x=[1.09,-.82,-1.24,.66,1.33,-1.78,2.66,-3.7,2.9,3.1,3.2,-3.25,2.42,-2.23,1.9,-2.61,2.12,-1.68,1.56,1.3][e.i]
        shots.append(e.h.view(6200+e.i,(x,-depth,e.outside+1.643),(-e.s.x*.62,.1,e.level+(1.71 if e.i<=5 else 1.94)),78))
    csv_view(shots,'ShopCards')
def resolve(i):
    return 'Paces44'+str((i-5100)//55+1),i
def plates(shop_run, overrides=None):
    ix=[5207,5197,5222,5111,5107,5114,5166,5121,5140,5150,5183,5185]
    tab=[resolve(i) for i in ix]+[(shop_run,6200+j) for j in range(20)]
    slots=max(32,1+max((int(j) for j in (overrides or {})),default=-1))
    assert 32<=slots<=96 and slots%4==0
    tab+=[None]*(slots-len(tab))
    for j,plate in (overrides or {}).items():tab[int(j)]=plate
    assert all(tab)
    root=ROOT/'build/green'
    out=np.empty((288*(len(tab)//4),2048,4),'u1')
    lines=[]
    for j,(run,i,*sky) in enumerate(tab):
        p=ROOT/'captures'/run/f'W{sky[0] if sky else 1}_C{i:03}.png'
        assert p.exists(),p
        raw=check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',str(p),'-vf','scale=512:288:force_original_aspect_ratio=increase:flags=lanczos,crop=512:288','-an','-f','rawvideo','-pix_fmt','bgra','-frames:v','1','pipe:1'])
        row,col=divmod(j,4)
        out[row*288:(row+1)*288,col*512:(col+1)*512]=np.frombuffer(raw,dtype='u1').reshape((288,512,4))
        lines.append(dict(slot=j,source=p.relative_to(ROOT).as_posix()))
    out.tofile(root/'Gallery.bgra')
    (root/'Gallery.json').write_text(json.dumps(lines,ensure_ascii=False,indent=2),encoding='utf8')
    print('Game plates',len(lines),out.shape)
if __name__=='__main__':
    if len(sys.argv)>1:plates(sys.argv[1],json.loads(Path(sys.argv[2]).read_text('utf8'))if len(sys.argv)>2 else None)
    else:survey()
