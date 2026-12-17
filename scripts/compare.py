"""Analyse real captures. The only change made to comparison PNGs is lossless side-by-side concatenation."""
import numpy as np, sys, json, hashlib, subprocess, shutil, argparse
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter
R=Path(__file__).resolve().parents[1]
ffmpeg=r'D:\伦敦复刻\tools\py\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
def rd(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def toRGB(p):
    with Image.open(p) as bitmap:
        rgb=bitmap.convert('RGB')
        return np.asarray(rgb.resize((rgb.width//4,rgb.height//4),Image.Resampling.BOX),dtype='f'),bitmap.size
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def ssim(a,b):
    a=a/255.;b=b/255.
    blur=lambda x:gaussian_filter(x,1.5,truncate=3.33)
    l=blur(a);r=blur(b)
    va=blur(a*a)-l*l;vb=blur(b*b)-r*r
    cov=blur(a*b)-l*r
    s=((2*l*r+.0001)*(2*cov+.0009))/((l*l+r*r+.0001)*(va+vb+.0009))
    return float(np.mean(s[5:-5,5:-5]))
def analyse(name,plates,make=False,full=False):
    src=R/'captures'/name
    verify=rd(src/'finish.json')
    launch=rd(src/'launch.json')
    assert verify['ok'] and verify['shots']>0
    rows={}
    folder=R/'comparisons'/name
    if make:folder.mkdir(exist_ok=True,parents=True)
    for game in sorted(src.glob('W?_C???.png')):
        base=R/'reference'/plates/game.name
        if not base.exists():continue
        meta=rd(base.with_suffix('.json'))
        a,asize=toRGB(base);b,bsize=toRGB(game)
        assert asize==bsize,(asize,bsize)
        luma=np.array([.2126,.7152,.0722],dtype='f')
        y=a@luma;z=b@luma
        err=np.abs(b-a)
        m=y.shape[0]//3
        r=lambda v:round(float(v),3)
        row={'camera':meta['name'],'frame':meta['frame'],'fov':meta['fov'],'world':meta['world'],'resolution':asize,'ref_sha256':meta['hash'],'ue_sha256':sha(game),'ssim_luma':round(ssim(y,z),5),'mae_rgb':r(np.mean(err)),'mae_luma':r(np.abs(y-z).mean()),'median_diff':r(np.median(z-y)),'channel_shift':[r(v)for v in np.mean(b-a,axis=(0,1))],'luma_mean':[r(y.mean()),r(z.mean())],'luma_p05':[r(np.percentile(t,5)) for t in (y,z)],'luma_p95':[r(np.percentile(t,95))for t in (y,z)],'luma_thirds':[[r(np.mean(q))for q in np.array_split(t,3)] for t in [y,z]],'luma_diff_lowfreq':r(np.mean(np.abs(gaussian_filter(z-y,7))))}
        rows[game.stem]=row
        if full:print(game.stem,'Y',*row['luma_mean'],'RGB err',row['mae_rgb'],'SSIM',row['ssim_luma'],'thirds',np.round(np.diff(row['luma_thirds'],axis=0)[0],1),'RGB delta',row['channel_shift'])
        if make:
            assert sha(base)==meta['hash']
            dest=folder/(game.stem+'.png')
            # Both sources are encoded display-referred PNGs. Keep the full native image gate.
            subprocess.run([ffmpeg,'-y','-loglevel','error','-i',str(base),'-i',str(game),'-filter_complex','[0:v]format=rgb24[a];[1:v]format=rgb24[b];[a][b]hstack=inputs=2','-frames:v','1','-update','1',str(dest)],check=True)
            with Image.open(dest) as im:
                assert im.size==(asize[0]*2,asize[1])
                stitched=np.array(im.convert('RGB'))
                assert np.array_equal(np.asarray(Image.open(game).convert('RGB')),stitched[:,asize[0]:])
    if not rows:return None
    scores={k:r(np.mean([v[k] for v in rows.values()]))for k in ['ssim_luma','mae_rgb','mae_luma','luma_diff_lowfreq']}
    print(name,len(rows),scores)
    result=dict(run=name,stage=launch['stage'],command=launch['command'],resolution=list(asize),domain='sRGB display-referred, 4x4 BOX reduced luma. No registration, no matching or spatial warping. SSIM uses 11x11 Gaussian sigma 1.5. Differences on 0..255.',average=scores,plates=rows)
    (src/'comparison.json').write_text(json.dumps(result,indent=1,ensure_ascii=False),encoding='utf8')
    if make:shutil.copy2(src/'comparison.json',folder/'comparison.json')
    return result
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('runs',nargs='+');parser.add_argument('--pictures',action='store_true');parser.add_argument('--full',action='store_true');parser.add_argument('--wide',action='store_true')
    cfg=parser.parse_args()
    for name in cfg.runs:analyse(name,'' if cfg.wide else 'Native',cfg.pictures,cfg.full)
