"""The river, staged city and camera-relative transport. All event positions are in seconds.
For microphone perspective we use a virtual pair at each animated camera, in the local horizontal plane.
"""
import sys,csv,math,json,functools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from soundlib import *
from acoustics import sources
def mix(public_house=False):
 length=10 if public_house else SEC
 field=blank(length);wash=blank(length);detail=blank(length)
 seed=1816 if not public_house else 1891
 rng=np.random.default_rng(seed)
 cues=[]
 def randomseed():return int(rng.integers(10**8))
 @functools.lru_cache(maxsize=2)
 def file(key):return unpack(ROOT/'source/sound'/(key+'.wav'))
 def clip(key,begin,duration,change=1.,low=44,high=10600):
  fs,y=file(key)
  x=speed(y[int(fs*begin):round(fs*(begin+duration*change+.03))],change,fs)[:n(duration)].copy()
  assert len(x)==n(duration),(key,begin,duration,len(x)/RATE)
  return eq(x,low,high)
 def put(bus,key,t,at,length,gain,low=44,high=12100,place=0,width=1.,attack=.22,release=.31,change=1.,curve=None):
  x=to(clip(key,at,length,change,low,high),gain)
  p=env(x,place) if isinstance(place,list) else place
  x=pan(x,p,width)
  if curve:x*=env(x,curve)[:,None]
  lay(bus,fade(x,attack,release),t)
  cues.append([round(t,3),round(length,3),key,round(at,4),gain,low,high,round(change,5),''])
 def wind(t,dur,g,cuts,low,high,width=.86):
  x=to(noise(dur,randomseed(),low,high),g)
  q=env(x,cuts)
  lay(field,fade(pan(x,0,width)*q[:,None],.216,.29),t)
 def drone(t,dur,base,g,place,curve,warm=1.):
  t0=np.arange(n(dur),dtype='f')/RATE
  speeds=base*(1+.015*np.sin(2.83*t0)+.007*np.sin(5.88*t0)+.007*np.cos(12.315*t0))
  ph=(math.tau/RATE)*np.cumsum(speeds,dtype='float64')
  y=(.84*np.sin(ph)+.41*np.sin(2*ph+.12)+.32*np.sin(ph*3+.02)+.196*np.cos(ph*4.007+.23)+.073*np.sin(ph*6.1))*(.66+.05*np.sin(43.91*t0))
  x=pan(to(stereo(y.astype('f')),g),place)
  x+=to(noise(dur,randomseed(),base*.75,base*6),g-3)*np.float32(warm)
  lay(wash,fade(x*env(x,curve)[:,None],.25,.41),t)
 # Separate heel impacts from the original running cadence. The gimbal has 0.919 gait cycles/s.
 impacts=[.734,1.523,1.801,2.217,2.496,2.86,3.21,3.612,3.903,4.319,4.631,5.043,5.433,5.695,6.05,6.466,6.801,7.201,7.88,8.218,8.591,9.416]
 def foot(t,g,p,v=.996,near=True):
  m=impacts[int(rng.integers(len(impacts)))];speed0=rng.uniform(.816,1.053)*v
  put(detail,'steps',t-.078/speed0,m-.078,.29/speed0,round(g+rng.uniform(-1.19,.89),2),82 if near else 131,4650 if near else 3051,p,.42,.025,.105,speed0)
  h=to(noise(.127,randomseed(),91,290,3),g-10.13)
  lay(detail,pan(fade(h,.009,.105),p,.29),t+.006)
  if rng.uniform()<.46:
   f=to(noise(.166,randomseed(),2890,8930,2),g-13.66)
   lay(detail,pan(fade(f,.021,.134),p,.52),t+.036)
 def steps(start,end,g,cadence=1.838,root=.04,refer=True):
  t=(math.ceil((start+.09)*cadence-.5)+.5)/cadence-.041667
  j=0
  while t<end-.126:
   foot(t+rng.uniform(-.016,.016),g,root+(-.14 if j%2 else .14),.936,refer);j+=1;t+=1/cadence
 if public_house:
  # Wind outside the pub drops away on the turn into Derby Gate.
  wind(0,10,-39.56,[(0,.81),(2.5,.93),(6,1),(8,.48),(10,.42)],61,484)
  put(field,'city',-.56,13.08,11.51,-29.41,93,1723,[(0,-.17),(4,.11),(8,-.55),(11,-.71)],.747,.26,.51,1.,[(0,.97),(4,.98),(7,.57),(9,.41),(11,.34)])
  put(field,'city',-.3,63.1,10.91,-33.27,112,1093,[(0,-.15),(5,.61),(10,.1)],.91,.627,.352,.948)
  put(wash,'cafe',.387,41.919,9.982,-33.74,172,687,[(0,.812),(5,.412),(8,-.268),(10,-.42)],.59,.75,.49,.917,[(0,.39),(2,.575),(5.82,1),(7.79,.71),(9.982,.44)])
  put(detail,'drops',.81,17.27,6.97,-44.43,1996,7462,.66,.58,.61,.57,.829)
  put(wash,'spray',-.876,19.806,7.705,-32.41,93,4230,[(0,-.846),(3,-.61),(6,.13),(8,.38)],.61,.62,.963,1.093)
  put(wash,'bus',1.026,22.74,7.727,-35.701,64,244,[(0,-.67),(6,-.42),(9,.14)],.59,.99,.731,.916)
  put(wash,'spray',5.114,19.217,5.34,-37.841,95,1303,[(0,-.636),(4,-.498),(5,.162)],.63,1.513,1.033,1.04)
  steps(.0,10,-34.31)
 else:
  wind(-1,69.06,-38.72,[(0,.72),(3,1.03),(6,.707),(8,.92),(12,.495),(15,.756),(19,.431),(23,.611),(26,.496),(30,.733),(35,.52),(39,.349),(46,1.246),(49,.89),(56,.474),(63,.713),(65,.536),(69,0)],57,293)
  wind(-1,69.04,-44.19,[(0,.52),(4,.859),(7,.682),(9,1.125),(12,.51),(17,.81),(22,.453),(25,.996),(28,.8),(35,1.059),(38,.54),(43,.29),(45,.733),(51,.62),(56,.54),(62,.941),(65,1.),(69,0)],232,1844)
  put(field,'city',-1.37,7.51,22.936,-34.86,88,843,0,.73,.34,2.63,.951,[(0,.61),(3,.429),(6,.35),(9,.404),(11.618,.958),(15,.781),(18,.549),(20.5,.82),(23,.781)])
  put(field,'city',10.64,66.5,6.823,-37.119,216,2972,.472,.689,.55,.74,.949)
  put(field,'city',17.042,103.783,6.494,-36.12,216,2572,.239,.717,.726,.774,1.071)
  put(field,'gull',.459,12.23,2.372,-39.423,337,3150,[(0,.193),(2,-.336)],.496,.296,.853,1.149)
  put(field,'gull',3.526,61.944,1.86,-45.75,233,2942,-.394,.51,.411,1.405,.913)
  put(field,'river',-1.424,18.837,10.286,-36.13,121,2942,-.068,.963,.89,1.605,.973,[(0,1),(4,.853),(7,.57),(10,.476)])
  drone(4.68,6.892,72.5,-39.4,-.125,[(0,0),(1.54,.385),(3.54,.937),(5.772,1),(6.88,0)])
  put(wash,'bus',5.725,163.06,5.75,-40.018,63,344,.117,.72,1.046,.713,.683)
  # Bearings and a quiet metallic resonance near the pod.
  for t,v in [(6.122,-47.12),(8.236,-44.93),(9.71,-46.85)]:
   f=np.arange(n(.592))/RATE
   y=np.sin(math.tau*f*328.4)+np.sin(math.tau*f*871.43)*.48+np.sin(math.tau*f*1670.3)*.31
   y=to(stereo((y*np.exp(-11.14*f)).astype('f')),v)
   lay(detail,fade(pan(y,-.308),.004,.18),t)
  put(field,'river',10.993,69.942,6.563,-40.073,137,1942,-.367,.893,.769,.56,1.079)
  steps(11.,16.97,-39.16)
  steps(17.02,22.82,-40.73,1.328,.091,False)
  put(field,'river',16.627,6.22,7.643,-34.71,126,3375,-.433,.851,.687,.715,1.07)
  put(field,'gull',19.574,63.73,2.926,-43.166,350,3451,.167,.37,.616,.813,.963)
  put(field,'river',22.747,32.514,7.933,-31.47,81,5469,.061,.852,.412,.875,1.11)
  wind(22.73,6.739,-36.029,[(0,.18),(.733,.783),(2.343,.67),(3.213,.362),(4.731,.471),(5.382,1.),(6.739,.0)],291,5356)
  drone(22.367,7.329,47.67,-34.76,.159,[(0,0),(1.12,.88),(2.539,.94),(4,.784),(5.38,1.11),(7.33,0)])
  put(field,'river',28.63,108.34,7.064,-39.68,99,1415,.295,.913,1.02,1.26,.878)
  put(field,'city',28.68,118.38,10.447,-39.37,85,671,-.138,.712,1.612,1.747,.987)
  put(field,'city',37.72,60.394,5.72,-33.117,92,2189,.316,.883,.392,.51,1.)
  put(field,'city',37.843,14.211,5.811,-34.617,92,1845,-.641,.688,.552,.663,.906)
  steps(38.,43.,-35.58)
  for t in [39.492,40.112,40.641,41.162,41.744]:foot(t,-41.293+3.42*math.exp(-4.2*(t-40.778)**2),.37,.813,False)
  put(field,'river',42.937,88.741,6.018,-41.97,75,2034,.168,.915,.815,.84,1.)
  put(wash,'rail',42.268,2.778,6.153,-30.221,79,4760,[(0,-.078),(2,.129),(6,.162)],.781,.53,.955,1.023)
  # A bridge span rings after each bogie group. Each pair is shorter than the gap between carriages.
  for j,t in enumerate([43.64,43.851,44.994,45.207,46.12,46.317,47.423,47.64]):
   y=to(noise(.237,randomseed(),132,881,3),-38.41+1.532*(j%2))
   lay(detail,pan(fade(y,.0062,.225),-.177+.131*(j//2),.386),t)
  put(field,'river',47.625,123.913,6.272,-34.642,65,4290,.075,.911,.435,.813,1.217)
  put(field,'drops',47.913,19.135,5.136,-45.367,1516,6221,.047,.894,1.971,.35,.716)
  put(field,'city',52.45,110.711,8.512,-33.071,131,1245,-.25,.813,.651,.829,.958)
  put(wash,'spray',53.302,3.537,6.993,-33.28,74,7722,[(0,-.36),(1.616,-.471),(4.49,-.926),(6.99,-.62)],.583,.412,.614,.876)
  steps(53,60,-37.669)
  for j in range(-4,5):foot(55.723+j*.518,-35.37-abs(j)*2.78,.609,.914,False)
  put(field,'river',59.134,92.95,10.895,-43.732,113,1814,.27,.969,1.325,3.95,.917)
  put(field,'drops',59.581,6.029,10.383,-41.914,556,5740,-.051,1.,1.791,3.659,1.036)
  wind(59.746,9.08,-40.231,[(0,0),(1.834,.72),(3.918,.887),(5.112,1),(7.49,.53),(9.08,0)],2032,10672)
  put(field,'city',59.48,92.971,7.963,-41.167,82,395,.045,.897,.917,2.478,.861)
 # Point source paths court the camera in three dimensions. Planar panning, time compression and attenuation.
 for item in sources():
  k=item['shot'];idx=item['idx'];kind=item['kind']
  if public_house!=(k==13) or kind in ['pedestrian','pedal','train']:continue
  sta=(item['first']-1)/24;dur=len(item['frame'])/24;start=sta
  if k==6 or (k==11 and idx==198):continue
  gap=np.asarray(item['d']);gx=gap.min()
  local=np.arange(n(dur),dtype=np.float32)/RATE
  def interp(x):return np.interp(local,np.arange(len(x))/24.,x).astype('f')
  dist=interp(gap);side=interp(item['pan']);dv=interp(np.clip(item['radius'],-38,38));front=interp(item['front'])
  a=np.clip((7./(4.+.92*dist))**1.18,0,1.3)*np.where(front<0,.896,1)
  rate=343./(343.+dv)
  level0={'motor':-35.81,'taxi':-34.624,'bus':-31.974,'vessel':-31.15}[kind]
  base={'motor':81.514,'taxi':67.72,'bus':49.34,'vessel':51.603}[kind]*rng.uniform(.955,1.052)
  if kind=='vessel':
   a=np.minimum(1,1.937*a)
   if k==10:a*=2.21
   if k==11:a*=.438
  if k==5:level0-=3.021
  ph=math.tau/RATE*np.cumsum(rate*base*(1+.006*np.sin(14.2*local)+.012*np.sin(1.13*local)),dtype='float64')+rng.uniform(.0,6.289)
  motor=(np.sin(ph)+np.sin(2*ph+.413)*.82+np.sin(3*ph+.11)*.382+.293*np.cos(4.00235*ph)+.119*np.sin(5*ph))* (.974+.033*np.sin(11.7*local)+.011*np.sin(25*local))
  block=to(stereo(motor.astype('f')),level0-2)
  wheeze=to(noise(dur,randomseed(),54,369 if k==5 else 747),level0-.968)
  rolls=to(noise(dur,randomseed(),611,7697 if k!=5 else 1634),level0-(10.115 if kind=='vessel' or k==5 else 5.202))
  sense=block+wheeze+rolls
  if kind=='bus':
   a0=clip('bus',22.611+(.94 if k%2 else .052),dur,1.,44,468)
   sense+=to(a0,level0+1.538)
  vector=pan(sense,side*.83,.336)*a[:,None]
  lay(wash,fade(vector,.573,.392),start)
  cues.append([round(start,3),dur,'3D '+kind,'',level0,44,7697,1.,str(idx)+'  /  '+item['name']+'  /  f'+str(item['near'])])
 file.cache_clear()
 if public_house:
  detail+=room(detail,rt=.795,delay=.018,brightness=5300,seed=85,late=.355)
  wash+=room(wash,rt=.682,delay=.023,brightness=3200,seed=457,late=.25)
 else:
  # Diffuse space and the underside of the middle arch.
  detail+=room(detail,rt=.745,delay=.033,brightness=4755,seed=129,late=.281)
  i=n(24.487);j=n(29.589)
  under=(field[i:j]+wash[i:j])*env(wash[i:j],[(0,0),(.947,.76),(1.427,1),(2.764,.909),(3.169,0),(5.04,0)])[:,None]
  wet=room(under,rt=1.594,delay=.0335,brightness=2980,seed=321,late=.679)
  wash[i:j]+=wet
  for delay0,vol in [(.076,.17),(.124,.112),(.281,.087)]:
   lay(wash,under[:,::-1]*vol,24.487+delay0)
  # The right stone wall near Parliament Street has a shorter reflection.
  a=n(38);b=n(43.2)
  lay(detail,eq(detail[a:b],149,3370)[:,::-1]*.21,38.038)
 prefix='corner_' if public_house else ''
 for key,y in [('air',field),('travel',wash),('steps',detail)]:
  chan(prefix+key,fade(eq(y,31,14560),.235 if public_house else .352,.391 if public_house else 1.251))
 with (MEDIA/(prefix+'cues.csv')).open('w',encoding='utf-8-sig',newline='') as h:
  wr=csv.writer(h);wr.writerow(['onset_s','duration_s','sound','offset_s','level_dB','low_Hz','high_Hz','playback','reference']);wr.writerows(sorted(cues))
 print('Cues',len(cues),flush=True)
if __name__=='__main__':
 mix();mix(True)
