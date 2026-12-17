"""Crop OGL National LIDAR Programme point clouds to the parliamentary and river precinct.
Sampled surface points may fall below very thin architectural details. Never infer grade from a single maximum.
"""
import os,sys,time,hashlib,json,zipfile
from pathlib import Path
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, laspy
from laspy import LazBackend
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
src=Path('source/geo')
def sha(f):
 with open(f,'rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def extract(year,tile='TQ3075'):
 north=tile=='TQ3080';label=('north_' if north else 'cloud_')+year
 dest=Path('build/'+label+'.npz')
 if dest.exists():return dest
 lazs=[p for p in src.glob(tile+'_'+year+'_*.laz')]
 assert lazs
 origin=np.array([530500.,180000.,0.])
 rect=[-501.,425.,0.,600.] if north else [-501.,425.,-960.,.01]
 crops=[];stats=[]
 for laz in sorted(lazs):
  tic=time.time()
  with laspy.open(laz,laz_backend=LazBackend.Lazrs) as reader:
   h=reader.header
   print(laz,h.point_count,h.mins,h.maxs,h.scales,h.offsets,flush=True)
   read=kept=0
   for c in reader.chunk_iterator(500000):
    x=c.X*h.scales[0]+(h.offsets[0]-origin[0])
    y=c.Y*h.scales[1]+(h.offsets[1]-origin[1])
    keep=(x>=rect[0])&(x<=rect[1])&(y>=rect[2])&(y<=rect[3])
    read+=len(c)
    if not keep.any():continue
    z=c.Z[keep]*h.scales[2]+(h.offsets[2]-origin[2])
    codes=np.array(c.classification)[keep]
    returns=np.array(c.return_number)[keep]
    nreturns=np.array(c.number_of_returns)[keep]
    crops.append(np.column_stack((x[keep],y[keep],z,codes,returns,nreturns)).astype('f'))
    kept+=len(z)
   assert read==h.point_count and kept>0,(read,h.point_count,kept)
   stats.append(dict(laz=str(laz),sha256=sha(laz),total=read,cropped=kept,scales=h.scales.tolist(),offsets=h.offsets.tolist(),bounds=[h.mins.tolist(),h.maxs.tolist()]))
   print('Read',read,'retained',kept,'in',round(time.time()-tic,2),flush=True)
 joined=np.vstack(crops)
 np.savez_compressed(dest,points=joined,origin=origin,bounds=rect,fields=['x','y','z','classification','return','returns'])
 stats=dict(year=year,url='https://environment.data.gov.uk/tiles/collections/survey/national_lidar_programme_point_cloud/'+year+'/1/'+tile,files=stats,kept=len(joined),dataset='https://environment.data.gov.uk/dataset/2e8d0733-4f43-48b4-9e51-631c25d1b0a9')
 (Path('logs')/(label+'.json')).write_text(json.dumps(stats,indent=1),encoding='utf8')
 return dest
def groundtruth(year):
 p=np.load(extract(year))['points']
 x,y,z=p.T[:3]
 d={}
 for key,X,Y,R in [('Central',-236.75,-505.75,15.),('Elizabeth',-230.01,-359.26,8.84),('Victoria',-277.9,-624.86,16.65),('Mast',-277.9,-624.86,1.15),('County',139.34,-204.11,10.),('Eye',102.31,-56.93,17.5)]:
  cut=p[np.hypot(x-X,y-Y)<R]
  cut=cut[np.argsort(-cut[:,2])]
  print(key,len(cut),np.round(cut[:4,:3],2).tolist(),flush=True)
  d[key]=dict(centre=[X,Y],radius=R,n=len(cut),top=cut[:32].tolist())
 (Path('logs')/('peaks_'+year+'.json')).write_text(json.dumps(d,indent=1),encoding='utf8')
if __name__=='__main__':
 if '--north' in sys.argv:
  for year in [arg for arg in sys.argv[1:] if arg.isdigit()] or ['2020','2018']:extract(year,'TQ3080')
 else:
  for year in (sys.argv[1:] or ['2020','2018']):groundtruth(year)
