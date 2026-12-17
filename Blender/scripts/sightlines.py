"""Fit physical pinhole cameras to open-source survey views. No change to city geometry or to photographs.
Image coordinates have origin at top left, true north is approximated by grid north.
Rim constraints use the projected envelope of capsule centres. Labels with 'check' are not used by the optimizer.
"""
from pathlib import Path
import os,sys,math,json,html,re,hashlib,csv
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import least_squares,brentq
from math import sin,cos,radians,pi
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
def local(o,a,x,y,z):
 return np.array([o[0]+x*cos(a)-y*sin(a),o[1]+x*sin(a)+y*cos(a),o[2]+z])
def wp(x,y,k):return local((-37,-338.32,10.57),-.0184,x,y,k-1.82*(x/124.5)**2)
def jp(x,y,k):return local((-107.8,305.52,11.82),-.43465,x,y,k)
def ep(x,y,z):return local((102.332,-57.310,73.600),-.1023,x,y,z)
def cp(x,y,z):return local((105.,-313.5,5.10),-.1042,x,y,z)
def bp(x,y,z):return local((-230.01,-359.26,5.02),-.093,x,y,z)
def vp(x,y,z):return local((-277.9,-624.86,5.12),-.075,x,y,z)
PIERS=[-124.45,-93.08,-57.68,-19.66,20.04,58.33,93.19,124.54]
def wh(x,y,z):return local((-203.263,109.691,0),math.pi/2-.2221,x,y,z)
def markers():
 marked={}
 def add(k,p):marked[k]=np.array(p)
 add('hub',ep(-7.04,0,0));add('shaft',ep(17.96,0,0))
 add('axis',ep(0,0,0));add('eyeTop',ep(0,0,60));add('eyeFoot',ep(0,0,-60))
 add('west',ep(0,-60,0));add('north',ep(0,60,0))
 add('lantern',cp(24.876,112.367,56.2915));add('crown',cp(24.876,112.367,50.083))
 for i,y in enumerate([5.89,78.11,148.03,219.58],1):
  x=-5.179 if i in [2,3] else -1.32
  add('hall'+str(i),cp(x,y,25.58));add('base'+str(i),cp(x,y,0.))
 add('elizabeth',bp(0,0,96.3));add('east',bp(6.117,0,55.63));add('northFace',bp(0,6.117,55.63))
 add('victoria',vp(0.,0.,98.5));add('mast',vp(0.,0.,120.5))
 for k,x,y in [('pSouth',-.027,-28.7),('pNorth',.57,238.45),('pCourt',.4,208.36),('pWest',.01,-.31)]:
  add(k,local((-188.6,-614.9,5.12),-.0946,x,y,.0))
 add('central',(-236.75,-505.75,83.55));add('printed',(-236.75,-505.75,96.52))
 for k,x,y in [('shellW',5.72,0),('shellS',45.77,0),('shellE',45.77,25)]:
  add(k,local((293.96,25.74,0),-1.87422,x,y,106.9))
 for k,x,y,z in [('court1',51.95,15.06,66.16),('court2',101.17,14.96,66.16),('club',157.944,10.522,59.11),('court0',5.853,11.617,52.54),('rear',71.76,37.59,57.45),('bal1',51.95,5.871,39.72),('bal2',101.17,5.716,39.72),('clubBand',157.944,10.522,44.355),('plinth1',51.95,5.871,17.29),('plinth2',101.17,5.716,17.29),('flue1',43.594,12.69,51.447),('flue2',60.40,12.6,51.42),('flue3',93.4,12.6,51.31),('flue4',109.5,12.7,51.4)]:
  add(k,wh(x,y,z))
 for i,x in enumerate(PIERS):
  add('parapet'+str(i),wp(x,12.72,1.32));add('pier'+str(i),wp(x,12.72,-.09));add('rimLamp'+str(i),wp(x,12.72,6.97))
  add('water'+str(i),wp(x,15.1,0)*[1,1,0]+[0,0,1.22])
 return marked
STATIONS=markers()
T=np.linspace(-pi,pi,2048,endpoint=False)
RIM=np.array([ep(0.,65.405*np.sin(a),65.405*np.cos(a)) for a in T])
def eye(kind,var):
 u,v,k=var[:3]
 if kind=='Golden':return jp(u,v,k)
 if kind=='Westminster':return wp(u,v,k+.135)
 if kind=='Walk':return np.array([107.42+.1078*(u+154.92)+v,u,5.14+k])
 if kind=='Bank':return np.array([u,v,k])
 raise KeyError(kind)
def basis(var):
 yaw,pitch,roll=np.deg2rad(var[3:6])
 d=np.array([sin(yaw)*cos(pitch),cos(yaw)*cos(pitch),sin(pitch)])
 u0=np.array([cos(yaw),-sin(yaw),0.])
 v0=np.cross(u0,d)
 u=u0*cos(roll)+v0*sin(roll)
 v=v0*cos(roll)-u0*sin(roll)
 return np.stack((u,v,d))
def project(points,kind,var,size):
 w,h=size;proj=(np.array(points)-eye(kind,var))@basis(var).T
 f=var[6]*w/36.
 return proj[...,:2]/proj[...,2:3]*[f,-f]+[w*.5,h*.5]
def sky(kind,var,size):
 arc=project(RIM,kind,var,size)
 return dict(zip(('xMin','xMax','yMin','yMax'),[arc[:,0].min(),arc[:,0].max(),arc[:,1].min(),arc[:,1].max()]))
def inspect(kind,var,size):
 print(kind,eye(kind,var))
 print('rim', {k:round(v,1) for k,v in sky(kind,var,size).items()})
 pos=project(list(STATIONS.values()),kind,var,size)
 for k,(x,y) in zip(STATIONS,pos):
  if -45<x<size[0]+45 and -35<y<size[1]+35:
   if (k.startswith(('pier','water','rimLamp')) and kind!='Westminster'):continue
   print(k,round(x,2),round(y,2))


# Centroids and silhouette extrema read on native copies from refs. Pixel convention covers full frame edges [0,width] × [0,height].
# A third number gives relative uncertainty in image pixels. Bridge markers use tops of the pier stone parapet cores.
VIEWS={
 'Lon9':dict(kind='Golden',prior=[98.4,-1.78,1.67,179.,.65,-1.4,29.12],sig=[25.,.84,.19,11.,6.,3.,3.4],
  use={'hub':(276.,310.,1.7),'shaft':(204,315,3.0),'elizabeth':(1016.5,340,2.2),'mast':(966.5,351,3.8),'lantern':(299.8,394.2,3.),'parapet5':(591,495,4.1),'parapet1':(861.7,493.,4.1),'yMin':(85.,2.2)},
  check={'northFace':(1022.3,403.),'xMin':133.2,'xMax':345.2,'yMax':521.5,'parapet3':(725.,491.)}),
 'Sight05':dict(kind='Westminster',prior=[-94.7,11.92,1.64,59.,1.4,-.3,29.],sig=[27.,.84,.18,12.,6.,3.,6.],
  use={'hub':(205.2,239.3,1.52),'shaft':(248.,248.4,2.22),'lantern':(555.,251.5,2.4),'hall2':(604.1,322.5,3.2),'hall3':(438.7,328.,3.2),'yMin':(92.4,2.2),'rimLamp1':(887.1,205.8,3.65)},
  check={'xMin':129.,'xMax':321.,'crown':(555.,272.),'base3':(443.,394.),'base2':(604.5,394.),'shellW':(338.,245.1),'shellS':(373.1,238.2),'shellE':(403.15,243.2)}),
 'Sight10':dict(kind='Walk',prior=[-177.,-.17,1.66,228.,4.7,.45,44.],sig=[68.,2.33,.19,12.,6.,3.,9.],
  use={'elizabeth':(708.1,135.,2.4),'mast':(257.,183.,3.3),'east':(695.4,258.,1.92),'parapet1':(635.,409.,2.63),'parapet3':(398.,400.7,2.37),'parapet4':(211.1,395.6,2.8)},
  check={'central':(377.8,236.),'northFace':(725.7,259.),'parapet2':(535.,405.),'parapet0':(709.,414.)})}

VIEWS.update({
 'Sight08':dict(kind='Walk',prior=[-204.,.27,1.66,235.,6.4,1.,54.],sig=[68.,2.33,.19,12.,6.,3.,12.],
  use={'elizabeth':(754.7,102.,2.4),'mast':(185.,168.,3.1),'east':(735.8,271.8,1.8),'parapet1':(616.,486.,2.9),'parapet3':(288.,471.9,2.99),'parapet4':(41.,464.,3.2)},
  check={'central':(335.35,237.),'northFace':(776.2,271.4),'parapet2':(476.,479.),'parapet0':(726.,492.)}),
 'Sight07':dict(kind='Walk',prior=[-192.,.27,1.66,230.,8.9,2.,46.],sig=[68.,2.33,.19,12.,6.,3.,12.],
  use={'elizabeth':(820.25,210.,2.6),'mast':(320.,264.,3.3),'east':(807.6,354.6,1.92),'parapet1':(738.,532.,2.63),'parapet3':(470.,512.,2.95),'parapet4':(265.,503.6,2.86)},
  check={'central':(451.15,321.),'northFace':(842.1,354.5),'parapet2':(628.,522.),'parapet0':(819.,540.)}),
 'Sight09':dict(kind='Bank',prior=[55.,-52.,5.2,210.,4.1,.3,52.],sig=[58.,65.,2.,16.,6.,3.,14.],
  use={'elizabeth':(757.3,95.,2.4),'mast':(456.7,164.,2.8),'east':(736.,238.4,1.9),'parapet1':(516.,419.,2.63),'parapet3':(210.,414.,2.87),'parapet4':(5.,413.,2.9)},
  check={'central':(514.3,223.),'northFace':(770.85,236.5),'parapet2':(379.,415.),'parapet0':(632.,423.)}),
 'Pal3':dict(kind='Bank',prior=[45.,-475.,8.2,266.,10.7,.4,29.],sig=[65.,86.,3.2,20.,10.,3.,13.],
  use={'elizabeth':(1212.9,8.3,2.4),'mast':(291.,23.,3.5),'east':(1213.3,168.,1.9),'pNorth':(1137.,408.,5.5),'pSouth':(61.7,385.3,5.7)},
  check={'central':(604.3,97.2),'pCourt':(1001.,407.),'pWest':(167.,386.)}),
 'Pal4':dict(kind='Bank',prior=[87.,-480.,6.6,270.,8.,-.2,31.],sig=[65.,86.,3.2,20.,10.,3.,13.],
  use={'elizabeth':(999.9,53.5,2.4),'mast':(294.2,78.3,3.5),'east':(998.9,184.1,1.9),'pNorth':(1024.2,371.,5.5),'pSouth':(88.,376.,5.7)},
  check={'central':(538.25,142.),'pCourt':(928.,370.),'pWest':(192.,375.)})})
VIEWS['Court06']=dict(kind='Bank',prior=[146.53,145.74,6.81,278.,4.,.1,66.],sig=[14.,19.,1.22,12.,7.,2.,5.],
 use={'court1':(325.,88.5,1.8),'court2':(571.6,82.,1.8),'court0':(94.9,156.3,2.45),'club':(863.,112.1,2.61),
      'bal1':(319.8,219.1,2.7),'bal2':(571.15,216.5,2.7),'plinth1':(320.,333.,4.9),'plinth2':(571.,329.,5.1)},
 check={'rear':(434.2,144.),'clubBand':(863.1,187.5),'flue1':(281.6,163.5),'flue2':(365.4,160.7),'flue3':(532.3,157.6),'flue4':(613.9,157.2)})
def style11():
 def orig(x,y,z):return local((102.31,-56.93,75.18),-.102,x,y,z)
 old=dict(STATIONS)
 old.update(central=old['printed'],hub=orig(-8.7,0,0),shaft=orig(16.3,0,0),
  lantern=cp(22.719,112.45,52.321),mast=vp(0.,0.,114.345))
 old.update(court1=wh(52.959,15.74,5.12+34.209+15.026+5.337),
            court2=wh(101.211,14.186,5.12+34.209+15.809+5.337),club=wh(156.442,10.097,5.12+51.543),
            court0=wh(6.381,11.732,5.12+34.209+9.983+2.47),rear=wh(73.423,37.614,5.12+34.209+13.327+5.337))
 ring=np.array([orig(0,62.77*np.sin(a),62.77*np.cos(a)) for a in T])
 return old,ring
OLD,RIM11=style11()
def solve(key,item,verbose=False,interval=None,quiet=False):
 size=Image.open('refs/'+key+'.jpg').size
 typ=item['kind'];prior=np.array(item['prior']);sig=np.array(item['sig'])
 use=item['use'];checks=item['check']
 def one(var,records,active):
  values={}
  rim=sky(typ,var,size) if any(k not in STATIONS for k in records) else {}
  for k,value in records.items():
   known=k in STATIONS
   pred=project(STATIONS[k],typ,var,size) if known else np.array([rim[k]])
   obs=np.array((value[:-1] if active else value) if known or active else [value],dtype=float)
   if np.ndim(obs)==0:obs=np.array([float(obs)])
   values[k]=dict(observed=obs.tolist(),predicted=pred.tolist(),residual=(pred-obs).tolist(),weight=1/value[-1] if active else 0.,px=float(np.linalg.norm(pred-obs)))
  return values
 def target(var):
  residual=[(var-prior)/sig]
  r=one(var,use,True)
  for j,v in r.items():residual.append(np.array(v['residual'])*v['weight'])
  return np.concatenate(residual)
 bounds=dict(Golden=([30,-2.33,1.31],[245,1.8,2.23]),Westminster=([-123.11,9.,1.3],[118.,12.63,2.2]),Walk=([-302.,-3.,1.29],[-87.,6.,2.29]),Bank=([-168.,-725.,0.],[185.,300.,25.]))[typ]
 bounds=[bounds[0]+[prior[3]-32,-10,-11,12],bounds[1]+[prior[3]+32,23,11,110]]
 seed=prior.copy()
 if interval is not None:
  bounds[0][0]=PIERS[interval-1]+1.29
  bounds[1][0]=PIERS[interval]-1.29
  seed[0]=min(max(PIERS[interval]-30.,bounds[0][0]+.25),bounds[1][0]-.25)
  seed[3]=62.5-3.91*(interval-1)
 result=least_squares(target,seed,bounds=bounds,loss='soft_l1',f_scale=2.6,max_nfev=120,xtol=1e-9,ftol=1e-9)
 assert result.success
 var=result.x;loc=eye(typ,var);r=one(var,use,True);test=one(var,checks,False)
 def error(items):return float(np.sqrt(np.mean([i['px']**2 for i in items.values()])))
 if not quiet:print(key,size,'XYZ',np.round(loc,2),'params',np.round(var,3),'fit',round(error(r),1),'hold',round(error(test),1))
 if verbose:
  for k,v in {**r,**test}.items():print(('fit' if k in r else 'check'),k,np.round(v['predicted'],2),np.round(v['residual'],1))
 arc11=project(RIM11,typ,var,size)
 rim11=dict(zip(('xMin','xMax','yMin','yMax'),[arc11[:,0].min(),arc11[:,0].max(),arc11[:,1].min(),arc11[:,1].max()]))
 for k,m in {**r,**test}.items():
  if k in ('crown','bal1','bal2','plinth1','plinth2','clubBand','flue1','flue2','flue3','flue4'):continue  # The two cupola lantern bases differ structurally.
  xyz=OLD.get(k)
  left=project(xyz,typ,var,size) if xyz is not None else np.array([rim11[k]])
  m['baseline']=left.tolist();m['px11']=float(np.linalg.norm(left-m['observed']))
  if k=='central':
   def at(height):return project([-236.75,-505.75,height],typ,var,size)[1]-m['observed'][1]
   m['implied_aod']=float(brentq(at,20.,140.))
 accepted=key not in ('Pal3','Pal4')
 return dict(key=key,kind=typ,accepted=accepted,size=size,pose=var.tolist(),origin=loc.tolist(),matrix=basis(var).tolist(),fit=r,check=test,rmse_fit=error(r),rmse_check=error(test),prior=item['prior'],sigma=item['sig'],interval=interval,cost=float(result.cost),active_bounds=result.active_mask.tolist())
def all_views():
 # Disambiguate the nearest lantern by checking the three upper corners of Shell Centre, far behind the hub.
 from copy import deepcopy
 trials=[]
 for i in [None,1,2,3]:
  setup=deepcopy(VIEWS['Sight05'])
  lamp=setup['use'].pop('rimLamp1')
  if i:setup['use']['rimLamp'+str(i)]=lamp
  res=solve('Sight05',setup,interval=i,quiet=True)
  res['shell_dX']=[res['check'][k]['residual'][0] for k in ('shellW','shellS','shellE')]
  trials.append(res)
  print('Nearest lamp',i,'Shell centre Δx',np.round(res['shell_dX'],1),'cost',round(res['cost'],2))
 Path('logs/lamp-choice.json').write_text(json.dumps(trials,indent=1),encoding='utf8')
 rows=[solve(k,v,'--verbose' in sys.argv,1 if k=='Sight05' else None) for k,v in VIEWS.items()]
 out=Path('build/fit_cameras.json');out.write_text(json.dumps(rows,indent=1,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':all_views()
