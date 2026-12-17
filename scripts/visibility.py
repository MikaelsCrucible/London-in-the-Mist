"""Build a geometry-only ambient occlusion mask. Does not alter albedo or bake any lights."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pack import *
import ctypes as C
N=int(sys.argv[1]);threads=int(sys.argv[2]);smoke='--probe' in sys.argv
cache=R/'build'/'ao';cache.mkdir(exist_ok=True)
engine_dll=os.add_dll_directory(r'D:\Unreal\UE_5.8\Engine\Binaries\Win64')
_rt1=C.CDLL(r'D:\Unreal\UE_5.8\Engine\Binaries\Win64\tbb12.dll')
_rt2=C.CDLL(r'D:\Unreal\UE_5.8\Engine\Binaries\Win64\embree4.dll')
lib=C.CDLL(str(R/'build'/'ThamesAO.dll'))
ti,ptr=C.c_int,C.c_void_p
lib.th_start.argtypes=[ti,ti];lib.th_add.argtypes=[ptr,ti,ptr,ti];lib.th_commit.argtypes=[]
lib.th_sample.argtypes=[ptr,ptr,ti,ptr,ptr];lib.th_end.argtypes=[]
lib.th_end.restype=None
def check(n):
    if n:raise RuntimeError('Embree returned '+str(n))
def arr(a,dtype):return np.ascontiguousarray(a,dtype=dtype)
def fp(a):return a.ctypes.data_as(ptr)
def main():
    accepted=[]
    for i,a in enumerate(objs):
        if a['track']>=0 or 'eye' in a:continue
        tier=tier_for(a)
        if tier not in ('Base','Detail','Monument','Blocks','Street','Vista'):continue
        g=a['geometry'];span=assets[g]
        if span['shapes'] or span['kind']=='FONT' or span['triangles']<12:continue
        if not (uses[(g,tuple(a['materials']))]<2 or max(np.subtract(span['max'],span['min']))>sector_size(tier)*.81 or tier in ('Base','Vista') or np.max(np.abs(np.asarray(span['max'])[:2]))>200):continue
        if not any(palette[x]['shader'] in ('Solid','Fabric') for x in a['materials']):continue
        if smoke and not (g in ('00189','01717') or a['layer'].startswith('59j')):continue
        accepted.append(a)
    # A fingerprint includes the occluders so moving a building invalidates neighbouring masks as well.
    arch=[(a['name'],assets[a['geometry']]['hash'],a['world'],[palette[x]['shader'] for x in a['materials']])for a in accepted]
    abi=hashlib.sha256((R/'scripts'/'visibility.cpp').read_bytes()+json.dumps([arch,N,'ao1']).encode()).hexdigest()
    folder=cache/abi[:16];folder.mkdir(exist_ok=True)
    check(lib.th_start(threads,N))
    opaque=np.array([k in ('Solid','Fabric')for k in shaders],bool)
    tri=0
    log('Visibility',len(accepted),'sets at',N,'rays per corner',folder)
    index={}
    for a in accepted:
        q=prep(a,True)
        points=arr(q['p'],'<f4');faces=arr(q['f'][opaque[q['id']]],'<i4')
        assert np.isfinite(points).all()
        if len(faces):
            check(lib.th_add(fp(points),len(points),fp(faces),len(faces)));tri+=len(faces)
    log('Acceleration',tri,'opaque triangles');check(lib.th_commit());log('Committed')
    work=0
    for i,a in enumerate(accepted):
        ident=hashlib.sha256(a['name'].encode()).hexdigest()[:18]+'.npy'
        out=folder/ident;g=a['geometry']
        if not out.is_file():
            q=prep(a,True);valid=opaque[q['id']]
            points=arr(q['p'],'<f4');faces=arr(q['f'][valid],'<i4');ns=arr(q['n'][valid],'<i2')
            m=np.zeros((len(faces),3),np.uint8)
            assert ns.shape==(len(faces),3,3)
            if len(faces):check(lib.th_sample(fp(points),fp(faces),len(faces),fp(ns),fp(m)))
            v=np.zeros((len(q['f']),3),np.uint8);v[valid]=m
            with out.with_suffix('.tmp').open('wb') as fd:np.save(fd,v)
            out.with_suffix('.tmp').replace(out)
            work+=len(faces)
            if len(faces)>199000 or g in ('00189','01717'):
                log(g,a['name'],'faces',len(faces),'covered',round(np.mean(m)/255,4),'quartiles',np.percentile(m,[5,50,95]))
        index[a['name']]=[g,ident,assets[g]['hash']]
        if i%50==0:log(i,'of',len(accepted),'traced',work)
    lib.th_end()
    write(cache/('probe.json' if smoke else 'index.json'),dict(fingerprint=abi,samples=N,opaque=tri,index=index))
    log('Finished',len(index),'objects',tri,'faces',tri*N*3,'potential rays')
if __name__=='__main__':main()
