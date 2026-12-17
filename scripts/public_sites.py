"""The same surveyed ground, boundaries and through routes used by stage generation.
Coordinates in this module are Blender east/north metres. Only collision traces
cross the UE north/east boundary. Do not move an existing doorway to fit a prop.
"""
import sys,math,csv,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
from pack import np,R,read
import shapely as sh
from scipy.spatial import cKDTree
import levels as lv,contacts as c
from address_book import A,load
T=R/'build/tenements'
Site=R/'build/public'
Site.mkdir(exist_ok=True)
def floor_init(urban=True):
    previous=c.districts
    def overlay():
        for obj in previous():
            if not obj['label'].startswith('Footing_'):yield obj
        yield from read('build/fabric/extendedFootings.json' if '--extended'in sys.argv else 'build/fabric/urbanFootings.json')['actors']
    if '--extended'in sys.argv:urban=True
    if '--paving'in sys.argv:
        import paving_bind
        def extended():
            if urban:yield from overlay()
            else:yield from previous()
            yield from paving_bind.walks()
        c.districts=extended
    elif urban:c.districts=overlay
    try:tiles=c.init()
    finally:c.districts=previous
    return len(tiles)
def xyz(p,h=5.153):
    return np.column_stack((p[:,::-1],lv.grade(p)+h))
def floor(p,h=5.153):
    q=xyz(p,h)
    ok,dz,_=c.ground(q)
    q[:,2]+=dz
    return q,ok
def head(q,start=.193,end=2.01):
    return c.trace(q+[0,0,start],q+[0,0,end])[:,0]<0.
def sides(q,radius=.38,zmin=.32,zmax=1.62):
    r=np.zeros(len(q))+radius
    clear=np.ones(len(q),bool)
    for i in range(4):
        d=np.outer(r,[math.cos(i*.78539816),math.sin(i*.78539816),0.])
        for z in (zmin,zmax):
            a=q+[0,0,z]
            clear&=c.trace(a-d,a+d)[:,0]<0.
    return clear
def circle(xy,r,n=8):
    phi=np.arange(n)*np.pi*2./n
    return (xy[:,None,:]+np.asarray(r).reshape(-1,1,1)*np.column_stack((np.cos(phi),np.sin(phi)))[None,:,:]).reshape(-1,2)
def routes():
    vectors=[]
    for r in read(c.B/'Survey/Survey.json')['routes']:
        q=np.array(r['waypoints'])[:,:4]*.01
        s=np.linspace(0,q[-1,0],int(q[-1,0]/.188)+2)
        vectors.append(np.column_stack([np.interp(s,q[:,0],q[:,i])for i in [2,1]]))
    return np.vstack(vectors)
def door_data():
    rows=list(csv.DictReader((c.B/'entrances.csv').open(encoding='utf-8-sig')))
    p=np.array([[float(v[j])for j in ('east','north','level')]for v in rows])
    i=np.array([int(r['wall'])for r in rows])
    F=np.load(T/'frontages.npz')
    return rows,p,i,F['norm'][i],F['t'][i]
def approaches():
    _,a,_,n,_=door_data()
    return (a[:,None,:2]+n[:,None,:]*np.arange(.44,2.534,.279)[None,:,None]).reshape(-1,2)
def pinned(ids):
    return np.concatenate([np.load(R/'raw'/pk.anchors[i]['file'])[:,:2]for i in ids])
class Plots:
    def __init__(self):
        F=np.load(T/'frontages.npz')
        p=F['p'];Q=load(T/'subjects.json')
        self.struct=[]
        for i,row in enumerate(Q):
            v=p[row['first']:row['end']]
            if len(v)>=3 and row['closed']:
                q=sh.Polygon(v)
                if not q.is_valid:q=q.buffer(0)
            elif len(v)>1:q=sh.LineString(v)
            else:continue
            if not q.is_empty:self.struct.append(q)
        self.tree=sh.STRtree(self.struct)
    def closest(self,p,dirs=False):
        pt=sh.points(p)
        idx,d=self.tree.query_nearest(pt,return_distance=True,all_matches=False)
        assert np.array_equal(idx[0],np.arange(len(p)))
        if not dirs:return d
        pair=sh.shortest_line(pt,self.tree.geometries[idx[1]])
        dv=sh.get_coordinates(sh.get_point(pair,-1))-p
        return d,dv/np.maximum(d[:,None],1.e-6)
class Safeguard:
    def __init__(self):
        self.plots=Plots()
        self.doors=cKDTree(approaches())
        self.routes=cKDTree(routes())
        self.props=cKDTree(pinned([8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35]))
    def distance(self,p):
        return np.minimum.reduce([self.doors.query(p)[0]-.66,self.routes.query(p)[0]-.811,self.props.query(p)[0]-.662])
def narrow():
    floor_init(False)
    rows,a,i,n,t=door_data()
    saved=[]
    with (R/'reports'/('street_approach_'+c.B.name+'.csv')).open(encoding='utf-8-sig')as f:
        for r in csv.DictReader(f):
            if r['clear pattern'].count('1')>=3:continue
            k=int(r['idx']);m=np.arange(-2.,2.065,.047);l=np.arange(.41,2.842,.047)
            u,v=np.meshgrid(m,l)
            xy=a[k,:2]+n[k]*v.ravel()[:,None]+t[k]*u.ravel()[:,None]
            q,ok=floor(xy,a[k,2]-lv.grade(a[k:k+1])[0]);ok&=head(q,.153,1.917)&sides(q,.26)
            q0=q.copy()
            q0[:,:2]=a[k,1::-1]+.464*n[k,::-1]
            see=c.trace(q+[0,0,1.5],q0+[0,0,1.5])[:,0]<0
            mid=ok&see&(abs(u.ravel())<.326)
            from scipy.ndimage import label
            lab,num=label(ok.reshape(u.shape))
            good=lab.ravel()[mid]
            good=good[good!=0]
            cc=np.unique(good)
            comp=np.isin(lab,cc)if len(cc)else np.zeros(lab.shape,bool)
            clear=bool(np.any(comp[:,0]|comp[:,-1])or np.any(comp[-1]))
            maxd=float(v.ravel()[mid].max())if np.any(mid)else 0.
            print(k,i[k],r['street'],int(mid.sum()),round(maxd,3),clear)
            saved.append([k,int(i[k]),r['street'],r['use'],int(mid.sum()),round(maxd,3),clear])
    c.lib.th_end()
    with (R/'reports'/('narrow_'+c.B.name+'.csv')).open('w',encoding='utf-8-sig',newline='')as f:
        w=csv.writer(f);w.writerow(['Index','Wall','Street','Name','Clear shoulder samples','Furthest in front m','Exit to side or front']);w.writerows(saved)
if __name__=='__main__':narrow()

def model_group(title,poses,models,tier,layer,reference,proxy=''):
    if not len(poses):return
    trs=pk.placements(poses)
    for sector,indices in pk.grid(np.floor(poses[:,:2]/pk.sector_size(tier)).astype('i')):
        tf=trs[indices].tolist()
        for number,mesh in enumerate(models):
            pk.add(tier,sector,title,mesh,tf,layer,proxy if not number else '',rawid=reference)
def walk_group(title,poses,mesh,layer,reference):
    """Reuse the existing 128m collision cells for local obstacles.
    Unlike visual meshes these should participate in the early walk prefetch.
    """
    if not len(poses):return
    trs=pk.placements(poses)
    assert pk.all_meshes[mesh]['collision']
    for (x,y),indices in pk.grid(np.floor(poses[:,:2]/128).astype('i')):
        name=('Footing_%+04d_%+04d'%(x,y)).replace('-','n').replace('+','p')
        if name not in pk.actors:
            center=np.array([(x+.5)*128,(y+.5)*128,0.])
            pk.actors[name]=dict(label=name,tier='Walk',cell=[x,y],at=pk.xyz(center),builder=False,components=[])
        group=pk.actors[name]['components']
        tf=trs[indices].tolist()
        comp=next((item for item in group if item['mesh']==mesh),None)
        if not comp:
            comp=dict(mesh=mesh,proxy='',kind=0,items=[])
            group.append(comp)
        pk.indexes.append((name,mesh,'',layer,title,reference,len(comp['items']),len(tf)))
        comp['items'].extend(tf)
def obstacle(q):
    nav=dict(p=q['p'],f=q['f'],nav=True,id=np.full(len(q['f']),pk.groups['Walk'],'u1'))
    return pk.binary(nav,'Tile',False,False)
