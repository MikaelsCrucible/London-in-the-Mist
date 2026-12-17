"""Survey discrete street walls and restore continuous collision to the 4.30 x
3.75 km ground from the Blender source. Work in original east/north metres.
No object, vertex, transform or material in the original files is changed.
"""
from pathlib import Path
import os,sys,json,collections
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import pack as pk
from pack import R,objs,anchors,assets,cut,grid,choose,write,binary,xyz,identity
from scipy.spatial.transform import Rotation
D=R/'build'/'fabric'
D.mkdir(parents=True,exist_ok=True)

def positions(a):
    g=assets[a['geometry']]
    m=np.array(a['world']).reshape(3,4)
    with np.load(R/'raw'/g['file']) as f:
        return (f['p']@m[:,:3].T+m[:,3]).astype('f'),f['f'],f['m']

def walls_of(a,idx,x,f,ids):
    layer=a['layer'][:3]
    if layer not in ('30a','30b','30c','30f','30h'):return None
    if layer=='30h' and not a['name'].startswith('Roof clusters'):return None
    # Structural vertical triangles in the prism mesh. The lower horizontal
    # edge is oriented with the exterior on the right, including courtyards.
    b=x[f]
    good=(np.maximum(b[:,0,2],b[:,1,2])<4.23)&(b[:,2,2]>6.45)
    good&=(np.max(np.abs(b[:,1,:2]-b[:,2,:2]),axis=1)<.003)
    good&=np.linalg.norm(b[:,1,:2]-b[:,0,:2],axis=1)>.13
    c=(b[:,0,:2]+b[:,1,:2])*.5
    good&=(np.abs(c[:,0])<2220)&(np.abs(c[:,1]+275)<1945)
    mat=np.array([pk.palette[t]['id'] for t in a['materials']])
    if not good.any():return None
    t=b[good]
    fine=layer in ('30a','30b','30c')
    return np.column_stack((t[:,0,:2],t[:,1,:2],t[:,2,2],mat[ids[good]],np.full(len(t),idx),np.full(len(t),int(fine)),np.flatnonzero(good)))

# Keep triangles at the kerb and continuous walls instead of their bounding boxes.
def boundary(x,f,cat):
    a=x[f]
    lo=a.min(axis=1);hi=a.max(axis=1)
    within=(lo[:,0]<2151)&(lo[:,1]<1601)&(hi[:,0]>-2151)&(hi[:,1]>-2151)
    covered=(lo[:,0]<411)&(hi[:,0]>-651)&(lo[:,1]<461)&(hi[:,1]>-788)
    take=within&~covered&(lo[:,2]<14.52)&(hi[:,2]>2.49)
    if not take.any():return
    a=a[take]
    e1=a[:,1]-a[:,0];e2=a[:,2]-a[:,0]
    n=np.cross(e1,e2);area=np.sum(n*n,axis=1)
    # Fine ironwork, low kerbs and all wall faces are significant.
    solid=(area>.0015)|((area>.000013)&(np.ptp(a[:,:,2],axis=1)>.22))
    if not solid.any():return
    use,remap=np.unique(f[take][solid].ravel(),return_inverse=True)
    return x[use],remap.reshape((-1,3)).astype('i')

def trunk_geometry(a,pts):
    n=12
    r=np.arange(n)*np.pi*2/n
    points=np.column_stack((np.cos(r)*.348,np.sin(r)*.348,r*0-.115))
    shape=np.vstack((points,points+[0.,0.,3.425]))
    faces=np.array([k for i in range(n)for k in [(i,(i+1)%n,i+n),((i+1)%n,(i+1)%n+n,i+n)]],dtype='i')
    return repeated(pts,shape,faces)

def repeated(rows,x,f):
    tr=Rotation.from_euler('xyz',rows[:,3:6]).as_matrix()
    p=(x[None,:,:]*rows[:,None,6:])@tr.transpose(0,2,1)+rows[:,None,:3]
    q=f[None,:,:]+np.arange(len(rows),dtype='i')[:,None,None]*len(x)
    return p.reshape(-1,3).astype('f'),q.reshape(-1,3).astype('i')

def save_collision(b,name0='footings.json'):
    x=np.concatenate([v[0] for v in b])
    off=np.cumsum([0]+[len(v[0]) for v in b])
    f=np.concatenate([v[1]+int(o) for v,o in zip(b,off)])
    print('additional collision',len(x),'vertices',len(f),'triangles before cell splitting',flush=True)
    size=128
    q,_=cut(dict(p=x,f=f,nav=True),size)
    p=q['p'];faces=q['f']
    cell=np.floor(p[faces,:2].mean(1)/size).astype('i')
    actors=[]
    for (cx,cy),i in grid(cell):
        center=np.array([(cx+.5)*size,(cy+.5)*size,0.])
        data=choose(q,i,center)
        name=binary(data,'Tile',False,False)
        if not name:continue
        label=('Footing_%+04d_%+04d'%(cx,cy)).replace('-','n').replace('+','p')
        actors.append(dict(label=label,tier='Walk',cell=[cx,cy],at=xyz(center),builder=False,
            components=[dict(mesh=name,proxy='',kind=0,items=[identity(center)])]))
    out=dict(actors=actors,meshes=list(pk.all_meshes.values()))
    write(D/name0,out)
    print('footings',len(actors),'cells',sum(m['triangles']for m in pk.all_meshes.values()),'triangles',flush=True)
    return len(actors)

def run():
    walls=[];extra=[];info={}
    for idx,a in enumerate(objs):
        if a['hidden'] or a['track']>=0:continue
        layer=a['layer'].split()[0];g=assets[a['geometry']]
        # Survey the fixed ground, roadbed, quays and architecture. The central
        # navigation cache already includes the structures on the two bridges.
        if not (layer in ('10a','11a','11b','11c','11d','11f','11h','11i','11n','30a','30b','30c','30f','30h') or
                layer.startswith(('59','60','61','62','63','64','66','67','68'))):continue
        if layer=='11d' and ('collected' in a['name'] or 'leaf' in a['name']):continue
        if layer=='30h' and not a['name'].startswith('Roof clusters'):continue
        if g['kind']=='FONT':continue
        m=np.asarray(a['world']).reshape(3,4)
        lo=np.array(g['min']);hi=np.array(g['max'])
        m0=m[:,:3]@((lo+hi)*.5)+m[:,3]
        ext=np.abs(m[:,:3])@((hi-lo)*.5)
        if abs(m0[0])>2250+ext[0] or abs(m0[1]+275)>1950+ext[1]:continue
        if not layer.startswith('30') and m0[0]-ext[0]>-650 and m0[0]+ext[0]<410 and m0[1]-ext[1]>-787 and m0[1]+ext[1]<460:continue
        x,faces,ids=positions(a)
        w=walls_of(a,idx,x,faces,ids)
        if w is not None:walls.append(w)
        q=boundary(x,faces,layer)
        if q:
            extra.append(q)
            info[str(idx)]=[a['name'],a['geometry'],len(q[1])]
    for a in anchors:
        tree=a['layer'].startswith('Trees')
        if not tree and not a['layer'].startswith(('11c','11d','11f','11h')):continue
        arr=np.load(R/'raw'/a['file'])
        keep=(arr[:,0]<-651)|(arr[:,0]>411)|(arr[:,1]<-788)|(arr[:,1]>461)
        if not keep.any():continue
        if tree:q=trunk_geometry(a,arr[keep])
        else:
            if assets[a['geometry']]['triangles']*int(keep.sum())>1250000:continue
            x,f,_=positions(a);q=repeated(arr[keep],x,f)
        xyz0=boundary(*q,'tree' if tree else 'street')
        if xyz0:extra.append(xyz0);info['field_'+a['file']]=[a['name'],a['geometry'],len(xyz0[1])]
    w=np.concatenate(walls)
    np.save(D/'walls.npy',w)
    print('walls',len(w),'central',int(w[:,7].sum()),'buildings',len(np.unique(w[w[:,7]==1,6])),flush=True)
    cells=save_collision(extra)
    write(D/'coverage.json',dict(walls=len(w),cells=cells,limits=[-2150,-2150,2150,1600],inputs=info),True)

if __name__=='__main__':run()
