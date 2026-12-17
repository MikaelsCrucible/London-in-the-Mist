"""Sample the surveyed roof along each public approach.
Independent of the height selected for a Blender massing block. Exterior
threshold and fronts are located in OSGB m. Distinct parapets, main ridges
and low rear returns are kept apart, not weighted by total parcel area.
"""
import sys,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from address_book import SRC,R,load
import numpy as np,shapely as sh,rasterio,collections,warnings,hashlib
T=R/'build/tenements'
DZ=np.array([-.91,-.18,.33,.816,1.33,1.82,2.33,2.851,3.33,3.8,4.4,4.98,5.53,6.07,6.58,7.16,7.88,8.66,9.63,10.73,11.88,13.81])
def main():
    data=np.load(T/'frontages.npz')
    p,t,n,L,g=data['p'],data['t'],data['norm'],data['L'],data['wing']
    H=load(T/'subjects.json')
    # All usable sides, including unlabelled returns and possible storefronts.
    usable=(L>=1.92)&(np.max(data['clearance'],axis=1)>1.035)
    ids=np.flatnonzero(usable)
    count=len(ids)
    print('Street-facing candidates',count,flush=True)
    ground=np.full(len(g),np.nan,'f')
    roof=np.full((len(g),len(DZ)),np.nan,'f')
    sigma=roof.copy()
    cache={}
    for key in ('2575','2580','3075','3080'):
        base=SRC/'source/geo'
        with rasterio.open(base/('dtmTQ'+key+'.tif'))as f:
            cache[key]=(*tuple(f.bounds)[:2],f.read(1))
    def query(points):
        z=np.full(points.shape[:-1],np.nan,'f')
        xy=np.floor(points).astype('i')+[530500,180000]
        for key,(a,b,m) in cache.items():
            ix=xy[...,0]-int(a);iy=4999-(xy[...,1]-int(b))
            ok=(ix>=0)&(iy>=0)&(ix<5000)&(iy<5000)
            z[ok]=m[iy[ok],ix[ok]]
        z[z<-.14]=np.nan
        return z
    sq=np.linspace(.12,.88,9)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',RuntimeWarning)
        for group in np.array_split(ids,20):
            centre=p[group,None,:]+(t[group]*L[group,None])[:,None,:]*sq[None,:,None]
            road=centre[:,None,:,:]+n[group,None,None,:]*np.array([.7,1.45,2.21])[None,:,None,None]
            ground[group]=np.nanmedian(query(road),axis=(1,2))
        for key in list(cache):
            a,b,_=cache[key]
            with rasterio.open(base/('dsmTQ'+key+'.tif'))as f:cache[key]=(a,b,f.read(1))
        lots=[]
        for r in H:
            pol=p[r['first']:r['end']]
            lots.append(sh.Polygon(pol) if r['closed'] and len(pol)>=3 else None)
        sh.prepare(lots)
        for group in np.array_split(ids,37):
            centre=p[group,None,:]+(t[group]*L[group,None])[:,None,:]*sq[None,:,None]
            points=centre[:,None,:,:]-n[group,None,None,:]*DZ[None,:,None,None]
            a=query(points)-ground[group,None,None]
            for j,i in enumerate(group):
                pol=lots[g[i]]
                if pol is None:continue
                xx=points[j,2:,:,:]
                a[j,2:,:][~sh.contains_xy(pol,xx[...,0],xx[...,1])]=np.nan
            few=np.isfinite(a).sum(-1)<4
            a[few]=np.nan
            roof[group]=np.nanmedian(a,axis=-1)
            sigma[group]=np.nanmedian(abs(a-roof[group,:,None]),axis=-1)
    outfile=T/'terrace_sections.npz'
    np.savez_compressed(outfile,offset=DZ,roof=roof,street=ground,spread=sigma)
    print('Sampled facades',np.isfinite(roof[:,6:14]).any(1).sum(),'bytes',outfile.stat().st_size)
    for i in (67934,67916,88375,87233,87249,40430):print(i,np.round(roof[i],1))
if __name__=='__main__':main()
