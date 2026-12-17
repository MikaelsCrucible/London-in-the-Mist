import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Local horizontal and vertical region index built once per staged scene.
Queries read only mesh buffers whose transformed bounding boxes touch a target.
No actor or mesh in the source package is modified."""
from exterior import *
from surgery import LUT
from collections import Counter
from scipy.spatial.transform import Rotation
import json
def buf(g):
    with (pk.dm/(g+'.bin')).open('rb')as f:
        tag,n,k,ch=struct.unpack('<4sIII',f.read(16));assert tag==b'TMS4'
        get=lambda dtype,d:np.fromfile(f,dtype,int(np.prod(d))).reshape(d)
        p=get('<f4',(n,3))[:,[1,0,2]].astype('d')*.01
        faces=get('<i4',(k,3))
        d=dict(p=p,f=faces,nav=ch==0)
        if ch:
            d['n']=get('<i2',(k,3,3))[:,:,[1,0,2]]
            for key in ['uv','tint','motion'][:ch]:d[key]=get('<f4',(k,3,2))
            d['m']=d['tint'][:,0,0].copy()
        assert not f.read(1)
        return d
def mat(d):
    return np.array([LUT.get(j,'?') for j in range(512)],'O')[(512*d['m']).astype('i')] if not d['nav'] else np.full(len(d['f']),'Walk','O')
def box(p):
    lo=p.min(0);hi=p.max(0)
    return np.array([[x,y,z]for x in [lo[0],hi[0]]for y in[lo[1],hi[1]]for z in[lo[2],hi[2]]])
def indices(stage):
    path=ROOT/('build/green/index_'+stage+'.json')
    src=ROOT/'build'/stage
    if path.exists() and path.stat().st_mtime>(src/'map.json').stat().st_mtime:return read(path)
    actors=read(src/'map.json')['actors']
    raw=[];bounds=domain().bounds
    cells=Counter();cold={}
    for a in actors:
        if a['tier']in ('Base','Water','Horizon','River','Drops','Sky'):continue
        # Coarse discard based on sector centre for blocks, instances use their real bounds.
        x,y=np.asarray(a['at'][:2])[::-1]*.01
        if not bounds[0]-460<x<bounds[2]+460 or not bounds[1]-460<y<bounds[3]+460:continue
        for j,c in enumerate(a['components']):
            g=c['mesh']
            if not c['items']:continue
            if g not in cold:cold[g]=box(pool(g));pool.cache_clear()
            l=c['items']
            if len(l)>2:
                m=np.asarray(l)
                d=np.max(np.linalg.norm(cold[g],axis=1))*np.max(m[:,7:])
                keep=(m[:,1]*.01>bounds[0]-20.-d)&(m[:,1]*.01<bounds[2]+20.+d)&(m[:,0]*.01>bounds[1]-20.-d)&(m[:,0]*.01<bounds[3]+20.+d)
                k=np.nonzero(keep)[0]
                if not len(k):continue
                m=m[k]
                M=Rotation.from_quat(m[:,3:7]).as_matrix()
                v=(cold[g][:,[1,0,2]]*m[:,None,7:])@M.transpose(0,2,1)+m[:,None,:3]*.01
                v=v[:,:,[1,0,2]]
            else:
                k=range(len(l))
                v=np.array([position(t,cold[g])for t in l])
            lo=v.min(1);hi=v.max(1)
            use=np.flatnonzero((hi[:,0]>bounds[0]-7.)&(hi[:,1]>bounds[1]-7.)&(lo[:,0]<bounds[2]+7.)&(lo[:,1]<bounds[3]+7.))
            if not len(use):continue
            for i in use:
                raw.append([*(lo[i]-.00001).round(5).tolist(),*(hi[i]+.00001).round(5).tolist(),a['label'],a['tier'],j,int(k[i]),g,c.get('proxy',''),len(l),l[k[i]]])
            cells[a['tier']]+=len(use)
    print(stage,len(cold),'models',len(raw),'local instances',cells,flush=True)
    pk.write(path,raw)
    return raw
class StreetBook:
    def __init__(self,stage='marlowe'):
        self.src=ROOT/'build'/stage; self.raw=indices(stage)
        self.bounds=np.array([l[:6]for l in self.raw])
        self.db={m['id']:m for m in read(self.src/'geometry.json')['meshes']}
    def touching(self,h,lo,hi,margin=.01):
        r=position([*pk.xyz(h.p),*Rotation.from_rotvec([0,0,-h.a]).as_quat(),1,1,1],box(np.array([lo,hi])))
        l=r.min(0)-margin;u=r.max(0)+margin
        for ii in np.flatnonzero(((self.bounds[:,:3]<u)&(self.bounds[:,3:]>l)).all(1)):
            yield self.raw[ii][6:]
    def scan(self,h,lo,hi,triangles=False):
        bins=Counter()
        for actor,tier,j,k,g,proxy,n,t in self.touching(h,lo,hi):
            d=buf(g);p=h.local(position(t,d['p']));q=p[d['f']]
            keep=((q.min(1)<=hi)&(q.max(1)>=lo)).all(1)
            if not keep.any():continue
            pts=q[keep].reshape(-1,3);tags=Counter(mat(d)[keep])
            if n>1 or g.startswith('M_'):
                bins[(g[:8],tier,str(tags.most_common(1)[0][0]))]+=1
                continue
            print(actor[:16],tier,g[:9],int(keep.sum()),'proxy' if proxy else '',pts.min(0).round(2),pts.max(0).round(2),tags.most_common(4))
        print('Instanced',bins.most_common(13))
if __name__=='__main__':
    q=StreetBook()
    q.scan(frame(6114),[-3.81,-.413,.145],[3.81,10.844,10.551])
