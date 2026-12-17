"""Calibrate the civil geometry of the Wheel against two UK National LIDAR Programme flights.
Only observations above the boarding structures enter the concentric-ring fit.
"""
import os,json,sys,math
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
import numpy as np
from scipy.optimize import least_squares
from PIL import Image,ImageDraw,ImageFont
def truncated():
 points=[]
 for year in (2018,2020):
  p=np.load('build/cloud_%s.npz'%year)['points']
  p=p[(p[:,2]>0)&(p[:,0]>=55)&(p[:,0]<207)&(p[:,1]>-146)]
  points.append(np.column_stack((p,np.full(len(p),year))))
 return np.vstack(points)
def local(p,eye):
 cx,cy,cz,a=eye
 x,y,z=p[:,:3].T;c,s=np.cos(a),np.sin(a)
 u=(x-cx)*c+(y-cy)*s;v=-(x-cx)*s+(y-cy)*c
 r=np.hypot(v,z-cz);theta=np.arctan2(v,z-cz)
 return u,v,z,r,theta
def solve(p):
 # Zero-order geometry. The visual centre of the uppermost barrel is used only to initialize the solver.
 u,v,z,r,t=local(p,[102.31,-56.93,75.18,-.102])
 rr=np.hypot(v+.33,z-73.18)
 good=(z>30)&(abs(u)<5.4)
 rim=good&(abs(rr-61.48)<.37)&(abs(u)>3.55)
 cable=good&(abs(rr-55.44)<.42)&(abs(u)<.72)
 pods=good&(abs(rr-67.83)<.38)&(abs(u)<1.93)
 keep=rim|cable|pods
 def eq(a):
  v0,z0,R,Q,_=a
  distance=np.hypot(v-v0,z-z0)
  return np.concatenate((distance[rim]-R,distance[cable]-Q,distance[pods]-a[4]))
 q=least_squares(eq,[-.3,73.2,61.5,55.4,67.84],loss='cauchy',f_scale=.105)
 v0,z0,R,Q,B=q.x
 # Estimate track position from the nearest outer rail on each side. A constant width is a good approximation.
 # The west and east LiDAR swath densities differ. Weight each side by sample count.
 far=(abs(u)>3.69)&(abs(u)<4.78)&rim
 def xe(a):
  off,skew,width=a
  return u[far]-off-v[far]*skew-np.sign(u[far])*width
 a,b,w=least_squares(xe,[.1,0.,4.22],loss='soft_l1',f_scale=.16).x
 centre=[102.31+math.sin(.102)*v0+math.cos(.102)*a,-56.93+math.cos(.102)*v0-math.sin(.102)*a,z0,-.102-math.atan(b)]
 # Independent measurement on the opposite end of the system, with a robust fit of a cylinder to the hub.
 hub=(abs(u)<3.67)&(abs(v)<2.5)&(abs(z-74)<2.4)
 def hubarc(par):
  dv,dz,rhub=par
  return np.hypot(v[hub]-dv,z[hub]-dz)-rhub
 cylinder=least_squares(hubarc,[v0,z0,2.42],loss='cauchy',f_scale=.04).x
 print('wheel',np.round(centre,4),'u',round(a,3),'local v',round(v0,4),'radii',np.round(q.x[2:],3),'halfwidth',round(w,3),'n',keep.sum(),'hub',np.round(cylinder,3))
 layers=dict()
 for name,band,radius in [('outside',rim,R),('inside',cable,Q),('cars',pods,B)]:
  dev=np.hypot(v[band]-v0,z[band]-z0)-radius
  layers[name]=dict(count=int(band.sum()),radius=radius,median_abs=float(np.median(abs(dev))),p90_abs=float(np.percentile(abs(dev),90)))
 return dict(centre=centre,along=v0,across=a,skew=b,half_width=w,bands=layers,cylinder=cylinder.tolist(),hub_points=int(hub.sum()))
def supports(p,centre):
 u,v,z,r,t=local(p,centre)
 # Both tubes are tied by the reflection plane through the wheel. Avoid ties and the end knuckles.
 sel=(z>=17.1)&(z<65.3)&(u>6)&(u<37)&(abs(v)<15)
 tube=np.column_stack((u[sel],abs(v[sel]),z[sel]-6.24))
 def residual(par,xyz):
  x,y,dx,dy=par;rad=1.347;dr=.168/63.186
  line=np.array([dx,dy,1])
  qa=xyz-[x,y,0.]
  level=(qa@line)/(line@line)
  delta=qa-level[:,None]*line
  return np.linalg.norm(delta,axis=1)-rad-dr*level
 seed=[36.,11.7,-.46,-.17]
 keep=abs(residual(seed,tube))<.524
 q=least_squares(residual,seed,args=(tube[keep],),loss='cauchy',f_scale=.075)
 par=q.x;err=q.fun
 print('Tube',np.round(par,5),'count',len(err),'P50/P90',np.round(np.percentile(abs(err),[50,90]),3))
 design=[35.949,11.705,(6.744-35.949)/63.186,(.926-11.705)/63.186]
 final_err=residual(design,tube[keep])
 return dict(model=design,model_median=float(np.median(abs(final_err))),model_p90=float(np.percentile(abs(final_err),90)),foot_aod=6.24,uv_at_foot=par[:2].tolist(),du_dz_dv_dz=par[2:4].tolist(),radius_base=1.347,radial_gradient=.168/63.186,count=len(err),median=float(np.median(abs(err))),p90=float(np.percentile(abs(err),90)))
def diag(p,centre):
 u,v,z,r,t=local(p,centre)
 W=1380;H=968
 im=Image.new('RGB',(W,H),'#102127');d=ImageDraw.Draw(im)
 ft=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14);ft2=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',15)
 def plot(x0,y0,w,h,a,b,cond,bounds,step,caption):
  ax,bx,ay,by=bounds
  xx=lambda v:x0+w*(v-ax)/(bx-ax)
  yy=lambda v:y0+h*(by-v)/(by-ay)
  good=(a>=ax)&(a<=bx)&(b>=ay)&(b<=by)&cond
  d.text((x0,y0-29),caption,font=ft2,fill='#dcdccf')
  for x in np.arange(ax,bx+.001,step[0]):
   d.line((xx(x),y0,xx(x),y0+h),fill='#23383f');d.text((xx(x)-4,y0+h+6),'%g'%x,fill='#96b7bd',font=ft)
  for y in np.arange(ay,by+.001,step[1]):
   d.line((x0,yy(y),x0+w,yy(y)),fill='#23383f');d.text((x0-34,yy(y)-6),'%g'%y,fill='#96b7bd',font=ft)
  for year,col in [(2018,'#6fb7ce'),(2020,'#f0ba75')]:
   sample=good&(p[:,-1]==year);xy=np.column_stack((xx(a[sample]),yy(b[sample])))
   d.point([tuple(q) for q in xy],fill=col)
 plot(49,47,514,487,u,r,(z>29),(-7,7,54,69),(1,1),'01   |   Truss section  /  Axial offset, radius  (m)    ·    Z > 29')
 plot(618,47,696,487,v,z,abs(u)<5,(-73,7,0,145),(10,10),'02   |   Elevation  /  Along rim plane, AOD  (m)    ·    |u| < 5')
 plot(49,607,514,297,u,z,(abs(v)<.9),(-9,36,65,80),(3,2),'03   |   Spindle  /  Axial offset, AOD  (m)    ·    |v| < 0.9')
 plot(618,607,696,297,u,z,(abs(v)<15),(-16,39,0,21),(5,2),'04   |   Deck  /  Axial offset, AOD  (m)    ·    |v| < 15')
 d.text((49,H-31),'TQ3075    /   National LIDAR Programme     ·     Environment Agency, OGL v3',font=ft,fill='#88aab1')
 for i,(year,col) in enumerate([(2018,'#6fb7ce'),(2020,'#f0ba75')]):d.text((1180+i*68,H-31),str(year),font=ft2,fill=col)
 im.save('docs/atlas/wheel.png')
if __name__=='__main__':
 p=truncated();rows={}
 for year in [2018,2020,None]:rows[str(year or 'both')]=solve(p[p[:,-1]==year] if year else p)
 for year in [2018,2020,None]:
  rows[str(year or 'both')]['tapered_frame']=supports(p[p[:,-1]==year] if year else p,[102.332,-57.310,73.600,-.1023])
 diag(p,rows['both']['centre'])
 Path('logs/wheel-scan.json').write_text(json.dumps(rows,indent=1),encoding='utf8')
