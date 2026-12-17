"""Piecewise planar changes to the West Bank datum. Shared by generation, QA and routes."""
import numpy as np
from pathlib import Path
_source=np.load(Path(__file__).resolve().parents[1]/'build/bng_tin.npz')
west,north,heights=(_source[k] for k in 'xyd')
def dz(x,y):
 x=np.asarray(x);y=np.asarray(y)
 ix=np.clip(np.searchsorted(west,x,side='right')-1,0,len(west)-2)
 iy=np.clip(np.searchsorted(north,y,side='right')-1,0,len(north)-2)
 u=np.clip((x-west[ix])/(west[ix+1]-west[ix]),0,1)
 v=np.clip((y-north[iy])/(north[iy+1]-north[iy]),0,1)
 w=np.minimum(u,v)
 return (1-np.maximum(u,v))*heights[iy,ix]+(u-w)*heights[iy,ix+1]+(v-w)*heights[iy+1,ix]+w*heights[iy+1,ix+1]
def ground(x,y):
 if x<=west[0] or x>=west[-1] or y<=north[0] or y>=north[-1]:return 0.
 ix=int(np.searchsorted(west,x))-1;iy=int(np.searchsorted(north,y))-1
 u=(x-west[ix])/(west[ix+1]-west[ix]);v=(y-north[iy])/(north[iy+1]-north[iy]);w=min(u,v)
 return float((1-max(u,v))*heights[iy,ix]+(u-w)*heights[iy,ix+1]+(v-w)*heights[iy+1,ix]+w*heights[iy+1,ix+1])

