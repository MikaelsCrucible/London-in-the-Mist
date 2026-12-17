"""Reusable stereo DSP for the two edits. Channels are time-major float32 at 48 kHz.
The edit is deterministic. The sound sources stay unmodified.
"""
from pathlib import Path
import os,sys,math,json,wave,warnings,functools,hashlib,subprocess
from fractions import Fraction
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy import signal
from scipy.io import wavfile
ROOT=Path(__file__).resolve().parents[1]
MEDIA=ROOT/'film/audio';MEDIA.mkdir(parents=True,exist_ok=True)
WORK=ROOT/'build/audio';WORK.mkdir(parents=True,exist_ok=True)
RATE=48000
SEC=72
def n(t):return int(round(RATE*t))
def db(x):return 10.**(x/20)
def level(x):return 20*np.log10(np.maximum(1e-9,np.abs(x)))
def stereo(x):return np.repeat(x[:,None],2,axis=1) if x.ndim==1 else x[:,:2]
def blank(length=SEC):return np.zeros((n(length),2),dtype=np.float32)
def rms(x):return np.sqrt(np.mean(np.asarray(x,dtype=np.float32)**2,dtype=np.float64))
def measure(x,m=.08,q=92):
 a=x[:(len(x)//n(m))*n(m)]
 if len(a)==0:return max(1e-6,rms(x))
 f=np.sqrt(np.mean(a.reshape(-1,n(m)*2)**2,axis=1))
 return max(1e-7,float(np.percentile(f,q)),float(np.max(f)*.205))
def to(x,dB,window=.08,q=92):
 return x*np.float32(db(dB)/measure(x,window,q))
def log(x,title):
 dbs=level(x.max(axis=0));print('%s   RMS %.2f   peak %.2f   dBFS'%(title,level(rms(x)),level(np.max(abs(x)))),flush=True)
def save(f,y,gain=0):
 # PCM 24 for exchange. Keep the stems at their mix gain.
 y=np.asarray(y,dtype=np.float32)*np.float32(db(gain))
 if not np.isfinite(y).all() or abs(y).max()>=1.:raise ValueError(('range',f,abs(y).max()))
 with wave.open(str(f),'wb') as h:
  h.setparams((2,3,RATE,len(y),'NONE','not compressed'))
  for i in range(0,len(y),RATE*5):
   y0=y[i:i+RATE*5]
   block=np.ascontiguousarray(np.rint(y0*8388607.),dtype='<i4')
   h.writeframesraw(block.view(np.uint8).reshape(-1,4)[:,:3].copy().tobytes())
def unpack(path):
 with warnings.catch_warnings():
  warnings.simplefilter('ignore',wavfile.WavFileWarning);fs,x=wavfile.read(path)
 b=x.astype(np.float32)
 if x.dtype.kind=='i':b*=1./(float(np.iinfo(x.dtype).max)+1.)
 if x.dtype.kind=='u':b=(b/128.)-1.
 return fs,stereo(b)
def speed(x,ratio=1.0,source=RATE):
 r=Fraction(RATE/(ratio*source)).limit_denominator(700)
 if r.numerator==r.denominator:return x
 return signal.resample_poly(x,r.numerator,r.denominator,axis=0,window=('kaiser',7.8)).astype(np.float32)
def eq(x,low=None,high=None,order=2):
 for freq,band in [(low,'highpass'),(high,'lowpass')]:
  if freq is not None and 0<freq<RATE*.497:
   sos=signal.butter(order,freq,btype=band,output='sos',fs=RATE)
   x=signal.sosfilt(sos,x,axis=0).astype(np.float32)
 return x
def fade(x,attack=.012,release=.06,power=2):
 for q,t in [(x,attack),(x[::-1],release)]:
  if not t:continue
  m=min(len(q),max(1,n(t)))
  q[:m]*=(np.sin(np.linspace(0,math.pi*.5,m,dtype='f'))**power).reshape((m,)+(1,)*(x.ndim-1))
 return x
def env(x,points):
 # Smooth half-cosine interpolation of level points in seconds, independent of sample rate.
 out=np.empty(len(x),dtype='f');out.fill(points[0][1])
 for (start,a),(end,b) in zip(points,points[1:]):
  i=min(max(0,n(start)),len(out));j=min(max(i,n(end)),len(out))
  if j>i:out[i:j]=a+(b-a)*(.5-.5*np.cos(np.linspace(0,math.pi,j-i,dtype='f')))
  if j==len(out):break
 out[min(max(0,n(points[-1][0])),len(out)):]=points[-1][1]
 return out
def pan(x,place=0,width=1):
 mid=.5*(x[:,0]+x[:,1]);side=.5*width*(x[:,0]-x[:,1])
 a=np.asarray(place,dtype='f')*math.pi*.25+math.pi*.25
 return np.stack([mid*np.cos(a)*1.41421356+side,mid*np.sin(a)*1.41421356-side],axis=1).astype('f')
def lay(out,x,at):
 i=n(at)
 if i<0:x=x[-i:];i=0
 last=min(i+len(x),len(out))
 if i<last:out[i:last]+=x[:last-i]
def noise(duration,seed,low,high,order=2):
 y=np.random.default_rng(seed).standard_normal((n(duration),2),dtype='f')
 return eq(y,low,high,order)
def room(stereo,rt=2.15,delay=.028,seed=11,brightness=7200,late=.36):
 # Independent late tails and first reflections. No external IR, direct signal or normalizing compressor.
 length=len(stereo)
 rng=np.random.default_rng(seed)
 out=np.zeros_like(stereo)
 l=n(rt*1.12);t=np.arange(l,dtype='f')/RATE
 near=np.zeros((l,2),dtype='f')
 for j in range(2):
  for i,d in enumerate([.001,.0084,.013,.0241,.031,.0489,.0672,.076,.095,.1524,.163]):
   a=n(delay+d+rng.random()*.0046)
   if a<l:near[a,j]+=(-1 if rng.random()<.41 else 1)*.729**(i*.581)
 tail=noise(l/RATE,seed+3,93,brightness,3)
 body=eq(tail,low=135,high=2500)
 m=np.maximum(0,t-delay);rise=1-np.exp(-m/.023)
 tail=(tail*np.exp(-11.3*m/rt)[:,None]*.47+body*np.exp(-6.9*m/rt)[:,None])*rise[:,None]
 for j in range(2):
  direct=stereo[:,j]*.81+stereo[:,1-j]*.19
  imp=tail[:,j]/np.maximum(.001,np.linalg.norm(tail[:,j]))*late+near[:,j]*.092
  out[:,j]=signal.oaconvolve(direct,imp,mode='full')[:length]
 return eq(out,74,brightness)
def chan(name,data=None):
 path=WORK/(name+'.npy')
 if data is not None:
  log(data,name);np.save(path,np.asarray(data,dtype='f'))
 else:return np.load(path)
def report(stereo):
 r=[]
 for i in range(0,len(stereo),RATE):
  x=stereo[i:i+RATE];r.append(round(float(level(rms(x))),1))
 return r
def limit(y,knee=-2.1,look=.0055,smooth=.098):
 # Symmetric hold and a smooth release. No channel-independent gain changes.
 from scipy.ndimage import maximum_filter1d,gaussian_filter1d
 v=np.max(np.abs(y),axis=1);hop=48
 q=np.pad(v,(0,(-len(v))%hop)).reshape(-1,hop).max(1)
 g=1./np.maximum(1,maximum_filter1d(q,int(round(look*2000))+3)/db(knee))
 ball=gaussian_filter1d(g,max(.1,look*415));g=np.minimum(ball,g)
 for i in range(1,len(g)):g[i]=min(g[i],g[i-1]+.001/smooth)
 factor=np.interp(np.arange(len(v)),np.arange(len(g))*hop,g).astype('f')
 return y*factor[:,None],round(float(level(factor.min())),3)
def loudness(path):
 from imageio_ffmpeg import get_ffmpeg_exe
 import re
 p=subprocess.run([get_ffmpeg_exe(),'-nostdin','-nostats','-hide_banner','-i',str(path),'-map','0:a:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stderr=subprocess.PIPE,stdout=subprocess.DEVNULL,check=True)
 txt=p.stderr.decode('utf8','replace').rsplit('Summary:',1)[-1]
 return {k:float(re.search(pat,txt).group(1)) for k,pat in [('LUFS',r'\bI:\s+([-\d.]+) LUFS'),('LRA',r'\bLRA:\s+([-\d.]+) LU'),('dBTP',r'Peak:\s+([-\d.]+) dBFS')]}
