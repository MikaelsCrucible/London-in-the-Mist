"""Split triangles with city-scale extent along cell boundaries and interpolate all corner data."""
import numpy as np
def continuous_visibility(b,occlusion):
    """Weld shared shadow samples at common vertices, retaining discontinuities at sharp corners."""
    f=b['f'];norm=b['n'].astype('i')
    axis=np.abs(norm).argmax(axis=2)
    negative=np.take_along_axis(norm,axis[:,:,None],axis=2)[:,:,0]<0
    key=(f.astype('i')*6+axis.astype('i')*2+negative).ravel()
    weight=np.bincount(key,weights=occlusion.ravel())
    count=np.bincount(key)
    weight/=np.maximum(count,1)
    smooth=weight[key].reshape((-1,3)).astype('f')
    # Restrict strong contact occlusion to smaller features. Long street polygons
    # are shaded mainly by runtime sky occlusion and real-time indirect light.
    pts=b['p'][f]
    longest=np.ptp(pts,axis=1).max(axis=1)
    diminish=.94-.37*np.clip((longest-2)/9,0,1)
    avg=(smooth.mean(1)*.264)[:,None]
    damp=avg+smooth*.736
    weight=np.bincount(key,weights=damp.ravel())
    weight/=np.maximum(count,1)
    scale=np.bincount(key,weights=np.repeat(diminish,3))/np.maximum(count,1)
    return np.clip(np.rint((weight*scale)[key]).reshape((-1,3)),0,242).astype('u1')
def cut(b,size,mask=None):
    f=b['f'];p=b['p']
    if len(f)==0 or np.max(np.ptp(p[:,:2],axis=0))<size*.86:return b,mask
    extent=np.ptp(p[f,:2],axis=1).max(axis=1)
    idx=np.flatnonzero(extent>size*.86)
    if not len(idx):return b,mask
    # Work in barycentric space to keep the original front/back, UVs, AO and material seams.
    base=p[f[idx]].astype('d')
    source=np.arange(len(idx));weights=np.broadcast_to(np.eye(3),(len(idx),3,3)).copy()
    parts=[];indexes=[]
    for iteration in range(32):
        points=weights@base[source]
        dims=np.ptp(points[:,:,:2],axis=1)
        ax=dims.argmax(1)
        values=points[np.arange(len(ax))[:,None],np.arange(3),ax[:,None]]
        lo=values.min(1);hi=values.max(1)
        split=np.rint((hi+lo)*(.5/size))*size
        keep=(hi-lo<=size*.86)|(split<=lo+.00013)|(split>=hi-.00013)
        parts.append(weights[keep]);indexes.append(source[keep])
        if keep.all():break
        d=values[~keep]-split[~keep,None];s=source[~keep];w=weights[~keep]
        side=d>=0;total=side.sum(1)
        assert np.all((total==1)|(total==2))
        i=np.argmax(side==(total==1)[:,None],axis=1)
        r=np.arange(len(i));j=(i+1)%3;k=(i+2)%3
        t1=(d[r,i]/(d[r,i]-d[r,j]))[:,None]
        t2=(d[r,i]/(d[r,i]-d[r,k]))[:,None]
        e=w[r,i]+(w[r,j]-w[r,i])*t1
        h=w[r,i]+(w[r,k]-w[r,i])*t2
        a=np.stack((w[r,i],e,h),1)
        q=np.stack((e,w[r,j],w[r,k]),1)
        c=np.stack((e,w[r,k],h),1)
        weights=np.concatenate((a,q,c))
        source=np.tile(s,3)
        valid=np.abs(np.linalg.det(weights))>1.e-10
        weights=weights[valid];source=source[valid]
    else:raise RuntimeError('Triangle subdivision did not converge')
    weights=np.concatenate(parts);source=np.concatenate(indexes)
    factors=np.linalg.det(weights)
    assert np.min(factors)>0 and np.max(np.abs(np.bincount(source,weights=factors)-1))<1.e-6
    others=np.ones(len(f),bool);others[idx]=False
    newp=(weights@base[source]).reshape(-1,3)
    index=idx[source]
    q=dict(p=np.concatenate((p,newp.astype(p.dtype))),
        f=np.concatenate((f[others],np.arange(len(p),len(p)+len(newp),dtype='i').reshape(-1,3))),nav=b['nav'])
    if mask is not None:mask=np.concatenate((mask[others],mask[index]))
    if b['nav']:return q,mask
    for k in ('id','m'):q[k]=np.concatenate((b[k][others],b[k][index]))
    q['uv']=np.concatenate((b['uv'][others],(weights@b['uv'][index]).astype('f')))
    n=weights@b['n'][index]
    n*=32767/np.maximum(.001,np.linalg.norm(n,axis=-1,keepdims=True))
    q['n']=np.concatenate((b['n'][others],np.rint(n).astype('i2')))
    if 'ao' in b:
        ao=weights@b['ao'][index,:,None]
        q['ao']=np.concatenate((b['ao'][others],np.rint(ao[:,:,0]).astype('u1')))
    assert not ('motion' in b or 'fabric' in b)
    return q,mask
