"""Compact subsets under study. No geographic registration shifts.
BNG / OSGB (530500,180000), z is ODN. Masks are set before distance evaluation.
"""
from pathlib import Path
import os,sys,json,math
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
def local(x,y,ox,oy,t):
 c=math.cos(t);s=math.sin(t)
 return ((x-ox)*c+(y-oy)*s,-(x-ox)*s+(y-oy)*c)
def palace(x,y):return local(x,y,-188.6,-614.9,-.0946)
def port(x,y):return local(x,y,-289.21,-317.37,math.atan2(-1.368,74.428))
def vict(x,y):return local(x,y,-277.9,-624.86,-.075)
def data():
 cache=Path('build/westcloud.npz')
 if not cache.is_file():
  db={}
  for year in ('2018','2020'):
   pts=np.load('build/cloud_'+year+'.npz')['points']
   x,y,z=pts.T[:3]
   db[year]=pts[(x<-100)&(x>-340)&(y>-700)&(y<-210)&(z>2.1),:3].copy()
   del pts,x,y,z
  np.savez_compressed(cache,**db)
 return np.load(cache)
def masks():
 result={};db=data()
 for year in db:
  p=db[year]
  x,y,z=p.T
  u,v=port(x,y);w,t=palace(x,y);dx,dy=vict(x,y)
  uses={
   'hopkins': (u>-1)&(u<76)&(v>-1)&(v<55)&(z>24),
   'stacks':(u>3)&(u<71)&(v>3)&(v<52)&(z>37.45),
   'river':(w> -31)&(w<2)&(t>-29)&(t<238.31)&(z>23),
   'pavilions':(w>-21)&(w<2)&(t>-29)&(t<238.31)&(z>36.31),
   'crown':(abs(dx)<12.5)&(abs(dy)<12.5)&(z>88.6)
  }
  for k,mask in uses.items():result[k+year]=p[mask].copy()
 np.savez_compressed('build/westreturns.npz',**result)
 print('Subsets',[(k,len(v)) for k,v in result.items()])
if __name__=='__main__':masks()
