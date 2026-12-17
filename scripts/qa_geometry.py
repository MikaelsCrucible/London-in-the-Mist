"""Verify absolute scale, coordinate conversion and lens positions against the Blender reference plates."""
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
import numpy as np,struct,json,math,sys,csv
ROOT=Path(__file__).resolve().parents[1]
stage=sys.argv[1] if len(sys.argv)>1 else 'city'
B=ROOT/'build'/stage
def rd(p):return json.loads(p.read_text(encoding='utf-8-sig'))
doc=rd(ROOT/'raw'/'scene.json')
cameras={c['number']:c for c in rd(B/'Survey'/'Survey.json')['cameras']}
act={a['label']:a for a in rd(B/'map.json')['actors']}
with (B/'crosswalk.csv').open(encoding='utf-8-sig') as fd:rows=list(csv.DictReader(fd))
def bl(name):
    a=next(c for c in doc['scene'] if c['name'].startswith(name))
    v=np.load(ROOT/'raw'/doc['assets'][a['geometry']]['file'])['p']
    m=np.asarray(a['world']).reshape(3,4)
    return v@m[:,:3].T+m[:,3]
def ue(name):
    refs=[r for r in rows if r['Blender name'].startswith(name)]
    vs=[];meshes=[]
    for r in refs:
        if r['UE static mesh'].startswith('P_'):continue
        a=act[r['UE cell']];identifier=r['UE static mesh']
        comp=next(co for co in a['components'] if co['mesh']==identifier)
        xf=np.array(comp['items'][int(r['Index within component'])])
        with (ROOT/'build'/'mesh'/(identifier+'.bin')).open('rb') as fd:
            magic,n,nt,nu=struct.unpack('<4sIII',fd.read(16));assert magic==b'TMS4'
            v=np.fromfile(fd,'<f4',3*n).reshape(-1,3)
        pts=Rotation.from_quat(xf[3:7]).apply(v*xf[7:])+xf[:3]
        vs.append(pts[:,[1,0,2]]*.01);meshes.append(identifier)
    return (np.concatenate(vs) if vs else None),meshes
def local(origin,angle,xyz):
    return np.array(origin)+Rotation.from_euler('z',angle).apply(np.array(xyz))
def measure(name,targets):
    p=bl(name);q,meshes=ue(name)
    err,near=cKDTree(p).query(targets)
    d0=p[near];dist0=float(np.linalg.norm(d0[1]-d0[0]))
    result=dict(object=name,source_m=dist0,landmarks_source=d0.tolist(),target_residual_mm=float(max(err)*1e3),meshes=meshes)
    if q is None:
        result['status']='outside detail cells'
        return result
    diff,ind=cKDTree(q).query(d0)
    d1=q[ind];dist1=float(np.linalg.norm(d1[1]-d1[0]))
    result.update(converted_m=dist1,landmarks_converted=d1.tolist(),max_endpoint_error_mm=float(max(diff)*1e3),
                  delta_mm=float((dist1-dist0)*1e3),status='pass' if max(diff)<.001 and max(err)<.002 else 'inspect')
    return result
# bridges.py, central open arch at outer Mint edge. derby.py, recessed mahogany door upright.
bridge=local([-37.,-338.32,0],-.0184,[[x,12.763+.186,4.32] for x in [-19.66+1.417,20.04-1.417]])
w1=5.682/3-.229
door=local([-320.593,-209.934,5.12],-1.598,[[5.682/3+w1*.5-.075+.163*.5,-.071+.172-.296*.5,.023+1.374+dz]for dz in [-1.205,1.205]])
# The survey's final terrain pass warped ground floors to the actual pavement.
# Locate the two vertices by plan position on the evaluated mesh, without assuming design Z.
dv=bl('Mahogany and etched glass')
upright=dv[np.linalg.norm(dv[:,:2]-door[0,:2],axis=1)<.00016]
upright=upright[(upright[:,2]>4.5)&(upright[:,2]<8.2)]
assert len(upright)>=2
door=upright[[np.argmin(upright[:,2]),np.argmax(upright[:,2])]]
def lens(n):
    meta=rd(ROOT/'reference'/'Native'/('W1_C%03d.json'%n))
    m=np.array(meta['matrix']);c=cameras[n];rot=Rotation.from_quat(c['q']).as_matrix()[[1,0,2]]
    p=np.array(c['p'])[[1,0,2]]*.01
    e=m[:3,3]-p
    fw=-m[:3,2];right=m[:3,0];up=m[:3,1]
    f1=meta['width']*.5/math.tan(math.radians(meta['fov'])*.5)
    f2=meta['width']*.5/math.tan(math.radians(c['fov'])*.5)
    # Ray test over the entire image gate, not merely the optical axis.
    distances=np.array([2.,20.,200.])[:,None]
    q=np.array([fw+.7*i*right+.38*j*up for i in [-1,0,1]for j in [-1,0,1]])
    rays=(q[:,None,:]*distances).reshape(-1,3)
    proj=rays@np.c_[fw,right,up]
    p0=proj[:,1:]/proj[:,:1]*f1-meta['width']*np.array(meta['shift'])
    proj=(rays+e)@rot
    p1=proj[:,1:]/proj[:,:1]*f2-meta['width']*np.array(c['shift'])
    return dict(no=n,name=meta['name'],pos_error_mm=float(np.linalg.norm(e)*1e3),fov_diff_deg=float(c['fov']-meta['fov']),forward_error=float(np.linalg.norm(fw-rot[:,0])),shift=meta['shift'],max_projected_error_px=float(np.max(np.linalg.norm(p0-p1,axis=1))))
report=dict(stage=stage,units='Blender m to UE cm; UE X north Y east Z up. TMS4 inputs, not GPU readbacks.',
    bridge=measure('Seven elliptical spans',bridge),door=measure('Mahogany and etched glass',door),
    lens=[lens(i) for i in (1,53,212,3,131,215,250,4,216,2)])
(ROOT/'reports'/('geometry_'+stage+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
for key in ['bridge','door']:print(key,{k:v for k,v in report[key].items() if type(v)!=list})
for cam in report['lens']:print(cam['no'],round(cam['pos_error_mm'],5),'mm',round(cam['max_projected_error_px'],6),'px')
