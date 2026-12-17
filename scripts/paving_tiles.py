"""Survey-aligned UE ground surfaces. Same triangles used for the visible
surface and its blocking floor. All vertex positions are computed in metres.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from carriageways import *
from time import monotonic
from partition import cut
SHEETS=Root/'sheets'
SHEETS.mkdir(exist_ok=True)

def tesselate(g):
    """Constrained triangles, including courtyard holes. Small per-cell sections
    limit polygon operations in historic blocks and avoid pulling in the city."""
    parts=sh.get_parts(g)
    parts=parts[(sh.get_type_id(parts)==3)&(sh.area(parts)>1.e-5)]
    if not len(parts):return np.zeros((0,3,2))
    bad=~sh.is_valid(parts)
    if bad.any():parts[bad]=sh.buffer(parts[bad],0.)
    polys=sh.get_parts(parts)
    polys=polys[(sh.get_type_id(polys)==3)&(sh.area(polys)>1.e-5)]
    try:tri=sh.get_parts(sh.constrained_delaunay_triangles(polys))
    except sh.errors.GEOSException:
        polys=sh.set_precision(polys,.0003)
        tri=sh.get_parts(sh.constrained_delaunay_triangles(polys))
    xyz=sh.get_coordinates(tri).reshape(-1,4,2)[:,:3]
    v=xyz[:,1]-xyz[:,0];u=xyz[:,2]-xyz[:,0]
    area=v[:,0]*u[:,1]-u[:,0]*v[:,1]
    xyz=np.where((area>0)[:,None,None],xyz,xyz[:,::-1])
    return xyz[np.abs(area)>8.e-7]
def sections(layer,part,step=256):
    full=geometry(layer)
    pk.log('Sheet',layer,sh.get_num_coordinates(full),round(full.area,3))
    expected=full.area
    chunks=[];s0=0.
    # Subdivide the largest connected street surface first; this also
    # divides the cost of repeated clips between per-cell lookups.
    units=sh.get_parts(full)
    if len(units)==0:return
    tree=sh.STRtree(units)
    for ix in range(-10,10):
        a=ix*256;b=a+256
        cut0=sh.box(a,-2308.,b,1769.)
        which=tree.query(cut0)
        if not len(which):continue
        band=sh.clip_by_rect(units[which],a,-2308.,b,1769.)
        band=sh.get_parts(band);band=band[sh.get_type_id(band)==3]
        if len(band)==0:continue
        for iy in range(-10,8):
            c=iy*256;d=c+256
            units2=sh.clip_by_rect(band,a-.01,c,b+.01,d)
            sub=sh.get_parts(units2);sub=sub[sh.get_type_id(sub)==3]
            if not len(sub):continue
            xyz=tesselate(sub)
            if len(xyz)==0:continue
            v=xyz[:,1]-xyz[:,0];u=xyz[:,2]-xyz[:,0]
            area0=.5*(v[:,0]*u[:,1]-u[:,0]*v[:,1]).sum()
            s0+=area0
            yield (ix,iy),xyz
    pk.log(layer,'m2',round(s0,2),'delta',round(s0-expected,4))
    assert abs(s0-expected)<max(.12,expected*1.e-5),(s0,expected)

def flatblock(tris,material,uv=None,dirt=None,reverse=False):
    # Position T x 3 x 3, in ENZ. Faces CCW when viewed from above.
    tris=np.asarray(tris,'d')
    if not len(tris):return None
    v=np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0])
    norm=np.linalg.norm(v,axis=1)
    good=norm>2.e-7
    if not good.any():return None
    n=v[good]/norm[good,None]
    n=np.repeat(np.rint(n*32767.)[:,None,:],3,axis=1).astype('<i2')
    h=tris[good]
    f=np.arange(len(h)*3,dtype='i').reshape(-1,3)
    if uv is None:
        uv=pk.calc_uv(h,n)
        uv[:,:,1]=1.-uv[:,:,1]
    else:uv=uv[good].astype('<f4')
    tint=pk.palette[material]
    q=dict(p=h.reshape(-1,3),f=f,n=n,uv=uv,m=np.full(len(h),(tint['id']+.5)/512.,'<f4'),id=np.full(len(h),pk.groups[tint['shader']],'u1'),nav=False)
    if dirt is not None:q['ao']=np.clip(np.array(dirt)[good],0.,255.).astype('u1')
    return q
def grade(b):
    if b is None:return
    return lv.transform(b)
def make_surface(xy,z,mat):
    h=np.broadcast_to(z,xy.shape[:2])
    return grade(flatblock(np.concatenate((xy,h[:,:,None]),axis=2),mat))
def floor_block(b):
    return dict(p=b['p'],f=b['f'],nav=True,id=np.full(len(b['f']),pk.groups['Walk'],'u1'))

class Batch:
    def __init__(self,key):
        self.name=key
        self.actors=[]
        self.catalog={}
        self.triangles=Counter()
    def mesh(self,k,tier,b,size):
        if b is None or not len(b['f']):return
        idx,idy=k;name=self.name+'_'+tier
        origin=np.array([(idx+.5)*size,(idy+.5)*size,0.])
        short=pk.choose(b,np.arange(len(b['f'])),origin)
        # Do not calculate SDFs for thin horizontal overlays.
        tag=pk.binary(short,'Tile',not b['nav'],False)
        if not tag:return
        self.catalog[tag]=pk.all_meshes[tag]
        self.actors.append(dict(component=tag,tier=tier,cell=[int(idx),int(idy)],at=pk.xyz(origin),
                label=(name+'_%+04d_%+04d'%(idx,idy)).replace('-','n').replace('+','p'),pose=pk.identity(origin)))
        self.triangles[tier]+=pk.all_meshes[tag]['triangles']
    def publish(self,sources=None,extra=None):
        item=dict(actors=self.actors,meshes=list(self.catalog.values()),triangles=dict(self.triangles),
           source=sources or ['OpenStreetMap contributors via Geofabrik',*STANDARDS],evidence=extra or {})
        pk.write(SHEETS/(self.name+'.json'),item)
        pk.log('Surface',self.name,len(self.catalog),self.triangles)

def floors():
    batch=Batch('Streets')
    layers=[('blacktop','Road',5.1584),('stone_lanes','Setts',5.1611),('service','Reinstated',5.1544),
             ('pedestrian_residual','Concrete flags',5.164),('greens','Grass',5.1439)]
    stack=defaultdict(list)
    for layer,name,height in layers:
        for key,xy in sections(layer,name):
            q=make_surface(xy,height,name)
            if q is not None:stack[key].append(q)
    for key in sorted(stack):
        data=pk.union(stack.pop(key))
        batch.mesh(key,'Vista',data,256)
        # One surface mesh may intersect up to four smaller navigation cells.
        q=floor_block(data)
        q,_=cut(q,128)
        where=np.floor(q['p'][q['f'],:2].mean(1)/128).astype('i')
        for sub,ids in pk.grid(where):
            batch.mesh(sub,'Walk',pk.choose(q,ids,np.zeros(3)),128)
    batch.publish(extra=dict(layers=layers))
if __name__=='__main__':floors()
