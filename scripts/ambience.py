"""Prepare crossfaded looping stereo beds and one-shots for the UE Thames stereo generator."""
from pathlib import Path
import numpy as np, math, json, sys, hashlib, struct, warnings
from scipy.io import wavfile
from scipy import signal
from scipy.spatial import cKDTree
from functools import lru_cache
R=Path(__file__).resolve().parents[1]
D=Path(r'D:\伦敦复刻')
B=R/'build'/'city'/'Survey';B.mkdir(exist_ok=True,parents=True)
rate=24000
clips=[];cue=[];hashes={}
@lru_cache(maxsize=1)
def source(key):
    f=D/'source'/'sound'/(key+'.wav') if key!='Waterline' else D/'film'/'audio'/'Waterline.wav'
    hashes[key]=hashlib.sha256(f.read_bytes()).hexdigest()
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        fs,w=wavfile.read(f)
    x=w.astype('f')/float(2**(8*w.dtype.itemsize-1))
    if x.ndim==1:x=np.repeat(x[:,None],2,axis=1)
    return fs,x
def add(key,at,dur,level,low,high,fade,once=False,speed=1.0):
    fs,w=source(key);start=round(at*fs)
    x=w[start:start+round(dur*fs)]
    assert len(x)>=round((dur-.01)*fs),(key,len(x))
    ratio=math.gcd(fs,rate)
    x=signal.resample_poly(x,rate//ratio,fs//ratio,axis=0)
    if speed!=1:x=signal.resample_poly(x,100,round(speed*100),axis=0)
    x=signal.sosfilt(signal.butter(3,[low,high],fs=rate,btype='bandpass',output='sos'),x,axis=0).astype('f')
    cross=round(fade*rate)
    if once:
        a=round(.016*rate)
        x[:a]*=np.linspace(0,1,a)[:,None];x[-cross:]*=np.linspace(1,0,cross)[:,None]
    else:
        # Last portion overlaps the beginning using equal power. Playback continues at x[cross].
        t=np.linspace(0,np.pi*.5,cross)[:,None]
        x[-cross:]=x[-cross:]*np.cos(t)+x[:cross]*np.sin(t)
        x=x[cross:]
    e=np.sqrt(np.mean(x*x))
    x*=min(.77/np.max(np.abs(x)),10**(level/20)/max(e,1e-9))
    assert np.isfinite(x).all() and len(x)>128
    pcm=np.ascontiguousarray(np.rint(x*32767),dtype='<i2')
    clips.append(pcm)
    cue.append(dict(slot=len(cue),source=key,at=at,span=dur,seconds=round(len(pcm)/rate,4),one_shot=once,rate=speed,band=[low,high],rms_dB=round(20*math.log10(float(np.sqrt(np.mean(x*x)))),2),peak=float(abs(x).max()),join=float(np.max(abs(x[-1]-x[0])))))
# Foreground and distant city use non-overlapping sections of the source.
add('city',7.7,32.47,-29.8,75,3430,2.34)
add('city',86.56,39.76,-34.5,119,1701,3.22,speed=.94)
add('river',8.4,38.84,-29.6,76,6111,2.063)
add('river',87.1,29.53,-34.2,112,4731,1.53,speed=.877)
add('drops',4.6,26.37,-29.7,585,9488,1.814)
add('cafe',38.9,23.33,-32.05,167,1023,1.965)
# The bus extracts are limited to the cabin and low engine segments used in Waterline.
add('bus',22.68,4.49,-29.08,49,357,.62)
add('bus',163.06,3.9,-30.20,52,308,.8,speed=.68)
add('rail',1.45,8.4,-29.6,68,4651,.982)
add('spray',1.16,13.42,-32.75,189,6831,1.6)
add('Waterline',0,72,-24.7,31,11100,.94)
add('gull',12.23,2.41,-35.07,330,3473,.483,True)
add('gull',63.71,2.935,-35.67,370,3618,.55,True,speed=.94)
for t in [.734,1.523,2.217,2.86,3.21,3.903,4.631,5.043,6.05,6.466,7.201,8.218]:
    add('steps',t-.067,.281,-32.45,77,4810,.102,True,speed=.92)
# Nearest point on the surveyed water mesh (north, east) for position- and yaw-sensitive water.
doc=json.loads((R/'raw'/'scene.json').read_text(encoding='utf8'))
asset=next(t for t in doc['scene'] if t['name'].startswith('Thames  •  ebb'))
points=np.load(R/'raw'/doc['assets'][asset['geometry']]['file'])['p'][:,[1,0]]
grid=(np.mgrid[-128:128,-128:128].transpose(1,2,0).reshape(-1,2)*8)
dist,idx=cKDTree(points).query(grid)
coast=np.ascontiguousarray(points[idx],dtype='<f4')
with (B/'Riverside.part').open('wb') as fd:
    fd.write(struct.pack('<4sIII',b'TWA1',len(clips),rate,len(coast)));fd.write(coast)
    for c in clips:fd.write(struct.pack('<I',len(c)));fd.write(c)
(B/'Riverside.part').replace(B/'Riverside.bin')
(R/'reports'/'ambience.json').write_text(json.dumps(dict(fingerprints=hashes,clips=cue,stereo=True,rate=rate,source='Waterline and the nine source recordings listed in the Blender project’s docs/声音.md'),ensure_ascii=False,indent=1),encoding='utf8')
print(len(clips),'samples',round((B/'Riverside.bin').stat().st_size/2**20,2),'MiB','peak join delta',round(max(k['join'] for k in cue),4))
