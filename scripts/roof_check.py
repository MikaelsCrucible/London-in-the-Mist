"""Independent elevation check. DSM and DTM 1 m cells in EPSG 27700.
Crown copyright / Environment Agency, Composite 2022, OGL 3.0. Occupied cell
means are measures of returns, not a present-day photographic roof survey.
"""
from pathlib import Path
import sys,collections,math,numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from address_book import *
import rasterio as rio
from scipy.ndimage import median_filter,uniform_filter,maximum_filter,minimum_filter
def sample():
    meta=load(A/'subjects.json')
    a=np.load(B/'frontages.npz');p=a['p'];road=a['road'];w=a['w']
    # Four Env Agency quadrants intersect this 4.5km x 3.92km area.
    grid=rio.transform.from_origin(528250.,181700.,1.,1.)
    tiles=[(k,n)for k in ('25','30')for n in ('75','80')]
    for layer in ('dtm','dsm'):
        cache=A/(layer+'-1m.npy')
        if cache.exists():area=np.load(cache)
        else:
            area=np.full((3980,4500),np.nan,'f')
            for col,row in tiles:
                path=SRC/('source/geo/'+layer+'TQ'+col+row+'.tif')
                with rio.open(path)as tile:
                    assert tile.res==(1.,1.)and tile.crs.to_epsg()==27700
                    ox,oy=map(int, (~grid)*(tile.bounds.left,tile.bounds.top))
                    left=max(0,ox);top=max(0,oy)
                    right=min(area.shape[1],ox+tile.width);bottom=min(area.shape[0],oy+tile.height)
                    area[top:bottom,left:right]=tile.read(1,window=rio.windows.Window(left-ox,top-oy,right-left,bottom-top),masked=True).astype('f').filled(np.nan)
            np.save(cache,area)
        if layer=='dtm':ground=area
        else:roof=area
        print(layer,float(np.isfinite(area).mean()),np.nanpercentile(area,[1,99]),flush=True)
    fit=roof-ground
    robust=median_filter(fit,size=3,mode='nearest')
    # Use the DSM contour in the plane of the master. No change to the
    # surveyed footprints. Exclude the outer return at party walls.
    def window(geom):
        x0,y0,x1,y1=geom.bounds
        left=max(0,math.floor(x0+2250));right=min(4500,math.ceil(x1+2250))
        top=max(0,math.floor(1700-y1));bottom=min(3980,math.ceil(1700-y0))
        u=np.arange(left,right);v=np.arange(top,bottom)
        return u,v
    summaries=[];counts=collections.Counter()
    for item in meta:
        j=item['first'];end=item['end'];g=item['wing'];k=j+int(np.argmax(a['L'][j:end]))
        h=float(w[k,4]-np.median(road[k]))
        info=dict(wing=g,osm=item['osm'],height=round(h,2),count=0)
        summaries.append(info)
        if item['area']<12.5 or not item['closed']or item['method']in ('review','unknown','source_edge'):continue
        outline=sh.Polygon(p[j:end])
        if not outline.is_valid:outline=outline.buffer(0.)
        inside=outline.buffer(-.931)
        if inside.is_empty or inside.area<6.:continue
        u,v=window(inside)
        if not len(u)or not len(v):continue
        mask=sh.contains_xy(inside,u[None,:]-2249.5,1699.5-v[:,None])
        iv,iu=np.nonzero(mask)
        x1=u[iu];y1=v[iv]
        if len(iv)<12:continue
        z=fit[y1,x1]
        approx=robust[y1,x1]
        real=(z>2.78)&(np.abs(z-approx)<2.851)&(z<196.)
        if np.count_nonzero(real)<max(12.,len(z)*.613):continue
        valid=z[real]
        floor=ground[y1[real],x1[real]]
        alt=np.percentile(valid,[5,10,25,50,75,90,95,99])
        q05,q10,q25,q50,q75,q90,q95,q99=alt
        dz=round(q75-h,3)
        trusted=abs(dz)<max(3.814,h*.19)and q90-q10<max(11.41,h*.427)and q50>4.
        vals=np.array(alt).round(3).tolist()
        info.update(count=len(valid),p=vals,ground=round(float(np.median(floor)),2),agree=bool(trusted),spread=round(q90-q10,2),delta75=dz,rarea=round(len(valid)/inside.area,3),sourceAOD=round(float(w[k,4]),3))
        counts['clean']+=int(trusted)
        counts['assessed']+=1
        counts['review']+=int(not trusted)
        if trusted and q90-h>=.81:counts['relief']+=1
        if not g%3000:print(g,counts,flush=True)
    save(A/'roof_ledger.json',dict(credit='© Environment Agency copyright and/or database right 2022. Contains public sector information licensed under the Open Government Licence v3.0.',reference='Local EPSG:27700 m = grid - (530500,180000)',quantile=[5,10,25,50,75,90,95,99],count=counts,entries=summaries))
    print(counts)
    with (REF/'屋顶高程复核.csv').open('w',encoding='utf-8-sig',newline='') as file:
        out=csv.writer(file)
        out.writerow(['Wing','OSM ID','Blender height relative to game street','kept cells','ground AOD','median relative to local DTM','p75','p90','p95','difference p75','eligible for detail'])
        for e in summaries:
            col=e.get('p', ['']*8)
            out.writerow([e['wing'],e['osm'],e['height'],e['count'],e.get('ground'),col[3],col[4],col[5],col[6],e.get('delta75'),e.get('agree')])
    for k in [543,450,756,545,544,542,751]:print(k,summaries[k])
if __name__=='__main__':sample()
