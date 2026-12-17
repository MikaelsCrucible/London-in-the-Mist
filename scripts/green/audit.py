import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Precompute visible walls and viewing directions once. No actor creation."""
from core import *
from scipy.spatial import cKDTree
import contacts as c
from collections import defaultdict
from pyproj import Transformer
cv=Transformer.from_crs(27700,4326,always_xy=True)
def geo(p):
    lon,lat=cv.transform(530500+p[0],180000+p[1])
    return round(lat,7),round(lon,7)
def run():
    F=walls()
    W,P,T,L,N,U,A,B,Cl=[F[k] for k in ('w','p','t','L','norm','wing','road','roof','clearance')]
    end=P+T*L[:,None]
    # Sample all walls, not just geographically convenient midpoints.
    inside=permitted((P+end)*.5)
    ids=np.flatnonzero(sh.intersects(domain(),sh.linestrings(np.stack([P,end],1))))
    setids=set(ids)
    rows0={int(k['wall']):k for k in rows('districts') if int(k['wall']) in setids}
    paths=read(FROZEN/'Survey/Survey.json')['routes']
    route=np.vstack([np.array(k['waypoints'],float)[::6,[2,1,3]]*.01 for k in paths])
    if np.median(route[:,2])<6.05:route[:,2]+=1.63
    tree=cKDTree(route[:,:2])
    print('Eye',np.percentile(route[:,2],[10,50,90]),len(ids),'edges',inside.sum(),'centres')
    c.B=FROZEN;c.init()
    samples=[];stat=defaultdict(list)
    for i in ids:
        r=rows0[i]
        a,b=0.,L[i]
        g=sh.intersection(domain(),sh.LineString([P[i],end[i]]))
        if g.length<.18:continue
        g=max(sh.get_parts(g),key=lambda x:x.length)
        x1,x2=sorted((np.array(g.coords)-P[i])@T[i])[:1]+sorted((np.array(g.coords)-P[i])@T[i])[-1:]
        mid=(x1+x2)*.5
        q=P[i]+T[i]*mid
        ground=float(A[i,2])
        ht=W[i,4]-ground
        d,m=tree.query(q,k=144)
        dt=(route[m,:2]-q)@N[i]
        cosine=dt/(d+.001)
        dist=min(32.,max(6.3,L[i]*.65,ht*.99))
        ok=(dt>1.9)&(d<72.)&(cosine>.18)
        eye=None;seen=0
        if ok.any():
            score=cosine-.016*abs(d-dist)
            near=m[ok][np.argsort(-score[ok])[:35]]
            target=np.array([*q,ground+np.clip(ht*.334,1.171,11.)])
            target[:2]+=.83*N[i]
            visible=c.trace(route[near][:,[1,0,2]],np.tile(target[[1,0,2]],(len(near),1)))[:,0]
            valid=(visible<0)|(visible>.91)
            if valid.any():seen=1
            k=near[np.argmax(valid)]
            eye=route[k]
        item=dict(index=int(i),wing=int(U[i]),name=r['Blender name'],street=r['street'],mat=r['wall material'],osm=r['OSM footprint candidate'],
            centre=bool(inside[i]),x=round(float(mid),3),width=round(float(x2-x1),3),length=round(float(L[i]),3),height=round(float(ht),2),
            limits=np.round([x1,x2],3).tolist(),p=np.round([*P[i],ground],4).tolist(),a=round(float(atan2(T[i,1],T[i,0])),8),window=int(r['source windows']),door=int(r['entry']),xy=np.round(q,2).tolist(),
            gps=geo(q),view=np.round(eye,3).tolist()if eye is not None else [],sight=seen)
        stat[r['Blender name']].append(item)
        samples.append(item)
    pk.write(ROOT/'build/green/walls.json',samples,True)
    out=[]
    for j,(name,items)in enumerate(stat.items()):
        lead=max(items,key=lambda x:(x['sight'],bool(x['view']),x['width']))
        out.append(dict(name=name,wings=sorted(set(k['wing']for k in items)),fronts=len(items),length=round(sum(k['width']for k in items),1),sighted=sum(k['sight']for k in items),lead=lead['index'],street=lead['street'],centre=any(k['centre']for k in items),xy=lead['xy'],gps=lead['gps'],mat=lead['mat'],height=lead['height']))
    pk.write(ROOT/'build/green/sites.json',out,True)
    print(len(out),'groups',len(samples),'walls',sum(k['sight']for k in samples),'clear candidates')
if __name__=='__main__':run()
