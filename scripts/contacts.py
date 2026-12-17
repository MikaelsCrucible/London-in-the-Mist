"""Test ground continuity, shoulder clearance and headroom of each surveyed footpath at regular intervals.
The packaged runtime is tested separately. Numbers here describe the converted static model, in metres."""
from pathlib import Path
import numpy as np, json, struct, sys, os, ctypes as C, csv
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
R=Path(__file__).resolve().parents[1]
B=R/'build'/next((a[6:] for a in sys.argv[1:] if a.startswith('--set=')),'city')
rd=lambda path:json.loads(path.read_text(encoding='utf-8-sig'))
_engine=Path('D:/Unreal/UE_5.8/Engine/Binaries/Win64')
_tbb=C.CDLL(str(_engine/'tbb12.dll'))
_emb=C.CDLL(str(_engine/'embree4.dll'))
lib=C.CDLL(str(R/'build'/'ThamesTrace.dll'))
ti,ptr=C.c_int,C.c_void_p
lib.th_start.argtypes=[ti,ti];lib.th_add.argtypes=[ptr,ti,ptr,ti];lib.th_commit.argtypes=[]
lib.th_trace.argtypes=[ptr,ptr,ti,ptr];lib.th_end.restype=None
def check(n):
    if n:raise RuntimeError('Embree code '+str(n))
def fp(a):return a.ctypes.data_as(ptr)
def districts():
    index=B/'pages.json'
    for file in (rd(index)['pages'] if index.is_file() else ['map.json']):
        for obj in rd(B/file)['actors']:yield obj
def init():
    check(lib.th_start(5,8))
    tiles=[]
    for a in districts():
        if a['tier']!='Walk':continue
        for c in a['components']:
            id=c['mesh']
            with (R/'build'/'mesh'/(id+'.bin')).open('rb')as fd:
                magic,n,k,nu=struct.unpack('<4sIII',fd.read(16))
                assert magic==b'TMS4' and not nu
                p=np.fromfile(fd,'<f4',n*3).reshape(-1,3)
                f=np.fromfile(fd,'<i4',k*3).reshape(-1,3)
            for t in c['items']:
                q=np.ascontiguousarray((Rotation.from_quat(t[3:7]).apply(p*t[7:])+t[:3])*.01,dtype='<f4')
                check(lib.th_add(fp(q),n,fp(f),k))
                tiles.append(id)
    check(lib.th_commit())
    return tiles
def trace(a,b):
    a,b=np.ascontiguousarray(a,'<f4'),np.ascontiguousarray(b,'<f4')
    assert a.shape==b.shape and a.shape[1]==3
    r=np.zeros((len(a),5),'f')
    check(lib.th_trace(fp(a),fp(b),len(a),fp(r)))
    return r
def ground(p):
    success=np.zeros(len(p),bool);offset=np.zeros(len(p))
    owner=np.zeros(len(p),'i')
    for x,y in [(0,0),(.089,0),(-.089,0),(0,.089),(0,-.089)]:
        if success.all():break
        i=np.where(~success)[0];a=p[i]+[x,y,.284]
        r=trace(a,a-[0,0,.631])
        j=(r[:,0]>=0)&(np.abs(r[:,3])>.591)
        ix=i[j]
        success[ix]=True;offset[ix]=.284-r[j,0]*.631;owner[ix]=r[j,4]
    return success,offset,owner
def check_route(route,step=.085):
    wp=np.array(route['waypoints'])[:,:4]*.01
    s=np.linspace(0,wp[-1,0],int(np.ceil(wp[-1,0]/step))+1)
    p=np.stack([np.interp(s,wp[:,0],wp[:,i])for i in [1,2,3]],1)
    found,dz,owner=ground(p)
    base=p.copy();base[:,2]+=dz
    head=trace(base+[0,0,.319],base+[0,0,1.879])
    stand=head[:,0]<0
    d=base[1:]-base[:-1];d[:,2]=0
    direction=d/np.maximum(1.e-5,np.linalg.norm(d,axis=1,keepdims=True))
    right=np.column_stack((-direction[:,1],direction[:,0],np.zeros(len(d))))
    blocked=np.zeros(len(d),bool)
    for z in [.307,.709,1.077,1.682]:
        for k in [-.145,.145]:
            a=base[:-1]+right*k+[0,0,z]
            r=trace(a,a+d+direction*(.017 if z<.42 else .17))
            blocked|=r[:,0]>=0
    step_diff=np.abs(np.diff(base[:,2]))
    failure=(~found)|(~stand)|(np.abs(dz)>.2805)
    def ranges(v):
        src=np.flatnonzero(v)
        if not len(src):return []
        runs=np.split(src,np.flatnonzero(np.diff(src)>1)+1)
        return [[round(float(s[q[0]]),3),round(float(s[q[-1]]),3)]for q in runs]
    return {'name':route['title'],'length':round(s[-1],3),'spacing':step,'samples':len(p),
        'floor_absent':int((~found).sum()),'headroom':int((~stand).sum()),'blocked':int(blocked.sum()),
        'max_deviation':round(float(np.max(np.abs(dz))),4),'max_step':round(float(np.max(step_diff)),4),
        'stepped':int(np.sum(step_diff>.091)),'tiles':len(np.unique(owner)),'fail':ranges(failure),
        'obstacle_ranges':ranges(blocked),'step_ranges':ranges(step_diff>.2803)}
if __name__=='__main__':
    tiles=init()
    print('Collision tiles',len(tiles))
    rows=[]
    for route in rd(B/'Survey'/'Survey.json')['routes']:
        row=check_route(route)
        print(row['name'][:32],row['samples'],row['floor_absent'],row['headroom'],row['max_step'],row['blocked'],row['fail'][:3],row['obstacle_ranges'][:2],row['step_ranges'][:2])
        rows.append(row)
    lib.th_end()
    (R/'reports'/('contacts.json' if B.name=='city' else 'contacts_'+B.name+'.json')).write_text(json.dumps(dict(tiles=len(tiles),routes=rows),ensure_ascii=False,indent=2),encoding='utf8')
