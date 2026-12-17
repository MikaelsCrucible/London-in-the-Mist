"""OGL point samples for registering the two independent landmark builds in EPSG:27700."""
from pathlib import Path
import os,sys,json,math
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
def make():
 points={};stats={}
 for year in (2018,2020):
  p=np.load('build/cloud_%s.npz'%year)['points']
  x,y,z=p.astype('d').T[:3]
  d=np.hypot(x+236.75,y+505.75)
  # Use simple spatial masks, not a nearest-surface rejection based on either model.
  # Rotating vehicles and the observer cabins themselves are deliberately excluded.
  a=-.102;c=math.cos(a);s=math.sin(a)
  u=c*(x-102.31)+s*(y+56.93)
  v=-s*(x-102.31)+c*(y+56.93)
  r=np.hypot(v,z-74)
  shapes={
   'central':(d<8.5)&(z>41.6),
   'lantern':(d<7.63)&(z>57.7),
   'clock':(np.hypot(x+230.01,y+359.26)<8.45)&(z>51.),
   'victoria':(np.maximum(abs(x+277.9),abs(y+624.86))<13.5)&(z>83.),
   'county':(np.hypot(x-140.84,y+204.20)<7.5)&(z>41.),
   'rims':(abs(u)<5.6)&(r>=53)&(r<62.66)&(z>=30.),
   'shaft':(abs(v)<3.95)&(u>-9.)&(u<17.5)&(abs(z-74)<4.),
   'frame':(abs(v)<15.)&(u>7.)&(u<38.)&(z>28.)&(z<66.),
   'canopy':(u>6.1)&(u<13.01)&(abs(v)<12.92)&(z>8.8)&(z<13.1),
   'vane':(np.hypot(x+277.9,y+624.86)<3)&(z>88.)
  }
  for k,mask in shapes.items():
   name=k+str(year);pp=p[mask,:3].copy()
   points[name]=pp
   stats[name]=dict(n=len(pp),min=pp.min(axis=0).tolist(),max=pp.max(axis=0).tolist())
 # Garden elevation in Whitehall. Filter solely on position above datum.
 from courtprofiles import loc
 del x,y,z,p,d,u,v,r,shapes
 for year in (2018,2020):
  p=np.load('build/north_%s.npz'%year)['points']
  u,v=loc(p[:,0],p[:,1]);z=p[:,2]
  shapes={
   'court':(u>=0)&(u<110.0)&(v>5)&(v<23.0)&(z>36.6),
   'club':(u>=111)&(u<163.0)&(v>4.6)&(v<21)&(z>34.0),
   'lanterns':((np.hypot(u-51.95,v-15.06)<8.6)|(np.hypot(u-101.17,v-14.96)<8.6))&(z>48.0)
  }
  for k,mask in shapes.items():
   name=k+str(year);pp=p[mask,:3].copy()
   points[name]=pp
   stats[name]=dict(n=len(pp),min=pp.min(axis=0).tolist(),max=pp.max(axis=0).tolist())
 np.savez_compressed('build/landmark_returns.npz',**points)
 Path('logs/cloud-masks.json').write_text(json.dumps(stats,indent=1),encoding='utf8')
 print('Retained',sum(len(v) for v in points.values()),'rows including overlapping diagnostics')
if __name__=='__main__':make()
