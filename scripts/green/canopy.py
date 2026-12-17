import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Seasonal plane foliage, based on the actual tree pool and its wind vectors.
Leaves do not replace the source tree or any placements outside the green zone.
The three alder points marked 'Accurate as of 2010' have no matching outdoor
trunks, and fall behind the current County Hall threshold. Do not force plant."""
from streets import *
from street_trees import crown
from functools import lru_cache
ROOTS=ROOT/'build/green/arbor.json'
def unit(v):
    return v/np.maximum(1.e-7,np.linalg.norm(v,axis=-1,keepdims=True))
def rings(index):
    a=pk.fields[f'Platanus {index} • LOD 0']
    b=pk.prep(a,False)
    leaf=b['f'][np.isin(np.int32(b['m']*512),[3,156,229,235,381])]
    pivot,index0,count=np.unique(leaf[:,0],return_index=True,return_counts=True)
    assert set(count.tolist())<={12,15}
    stem=b['p'][leaf[index0,1]]
    direction=unit(b['p'][pivot]-stem)
    return stem,direction,b['motion'][leaf[index0,1]]
def cluster(index,mode=0,shape=None):
    rng=np.random.default_rng(9135+int(index))
    stem,direction,motion=rings(index)
    # Sockets are individual petioles on the full procedural skeleton, rather
    # than a sphere intersection. Grow new, drooping fans around the local run.
    count=round(25350/len(stem))
    u=np.arange(len(stem)*count)//count
    a=np.arange(len(u))*(pi*(3.-sqrt(5)))+rng.uniform(-.31,.31,len(u))
    r=rng.uniform(.15,.82,len(u))
    spread=rng.uniform(.041,.237,len(u))
    size=rng.uniform(.124,.216,len(u))
    up=np.zeros((len(u),3));up[:,2]=1.
    lateral=np.stack([np.cos(a),np.sin(a),rng.uniform(-.61,.52,len(u))],axis=1)
    guide=unit(lateral+.39*direction[u])
    O=stem[u]
    Q=O+guide*spread[:,None]
    # Thin petioles with midleaf crease and distinct lateral lobes. Keep veins
    # in UV space, so they follow the leaf and not world position in a gust.
    edge=unit(np.cross(guide,up)+up*rng.uniform(-.59,.59,(len(u),1)))
    run=unit(guide-(.06+r*.53)[:,None]*up)
    k=unit(np.cross(edge,run))
    template=np.array([[0,.026,0],[-.315,.166,-.05],[-.239,.344,-.04],[-.489,.534,-.081],[-.212,.542,-.046],[-.25,.762,-.039],[.0,1.,0.],[.196,.641,-.03],[.477,.509,-.09],[.227,.362,-.03],[.363,.155,-.071],[0,.425,.083]],'f')
    if shape is not None:
        template=shape.copy()
        assert template.shape==(12,3)
    x,y,z=template.T
    n=len(template)
    P=Q[:,None,:]+size[:,None,None]*(edge[:,None,:]*x[None,:,None]+run[:,None,:]*y[None,:,None]+k[:,None,:]*z[None,:,None])
    P[:,:,2]-=size[:,None]*y[None,:]**2*.241
    # Separate narrow stem from the real socket into the crease of each blade.
    P=np.concatenate([P,O[:,None,:],(P[:,0,:]-.0046*edge+.038*run)[:,None,:],(P[:,0,:]+.0046*edge+.038*run)[:,None,:]],1)
    n+=3
    F0=np.stack((np.repeat(11,11),np.roll(np.arange(11),-1),np.arange(11)),axis=-1)
    F0=np.vstack([F0,[12,13,14]])
    F=(np.arange(len(u))[:,None,None]*n+F0[None,:,:]).reshape((-1,3)).astype('i')
    p=P.reshape((-1,3)).astype('f')
    d=unit(np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]))
    # Curved normals retain a little of the crown's convexity, but not the
    # uniform lighting of a billboard. The blade is two sided in the material.
    e=unit(k+np.stack((Q[:,0]*.062,Q[:,1]*.062,np.full(len(u),.319)),axis=1))
    normals=unit(.48*d+.52*np.repeat(e,len(F0),axis=0))
    tint=np.clip(.49+.09*(Q[:,2]-9.)+.051*(np.linalg.norm(Q[:,:2],axis=1)-3)+rng.normal(0,.189,len(u)),.015,.981)
    wet=motion[u,None,:]*(1.+(size[:,None,None]*y[None,:,None])*.237)
    wet=np.concatenate([wet,motion[u,None,:],wet[:,0:1,:],wet[:,0:1,:]],axis=1)
    coords=np.vstack([template[:,:2],[[0,-.48],[-.019,.063],[.019,.063]]])
    coord=np.repeat(coords[None,:,:],len(u),axis=0).reshape((-1,2)).astype('f')
    mat=np.full(len(F),(pk.palette['Olive']['id']+.5)/512,'f')
    b=dict(p=p,f=F,n=np.repeat(np.rint(normals*32767).astype('i2')[:,None,:],3,axis=1),m=mat,
        uv=coord[F],nav=False,motion=wet.reshape(-1,2).astype('f'),fabric=np.repeat((101.+tint).astype('f'),n),
        id=np.full(len(F),pk.groups['Leaf'],'u1'))
    return crown(b,mode)
def compose():
    trees=read(ROOTS)
    p=Collection('Canopy',['https://www.kew.org/plants/london-plane','https://www.rhs.org.uk/plants/53405/platanus-%C3%97-acerifolia/details','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5048116%2C-0.1188685&heading=108','Existing Blender live wind field. June 2026 Queen’s Walk reference.'])
    cache=Counter();unmatched=[]
    for t in trees:
        if t['species'] not in ('','Platanus'):continue
        v=int(t['name'].split()[1]);k=int(t['profile'])
        name='Plane leaf flush %d / %d'%(v,k)
        if name not in p.shapes:
            p.add(name,cluster(v,k),'Foliage')
        if p.fit_all([name],t['t']):cache[t['species']or 'existing tree']+=1
        else:unmatched.append(t['id'])
    p.notes=['A leaf flush on %d established trees (%d genus records matched). The remaining %d perimeter crowns have their original leaves. No surveyed trunk has been replaced.'%(sum(cache.values()),cache['Platanus'],len(unmatched)), 'Each instance uses the transform of its parent, including the corrected shelter tree. Leaf pivots use the original mesh wind weights. The green perimeter checks the whole crown hull.']
    print(cache,len(unmatched),'edge holds')
    p.write()
if __name__=='__main__':compose()
