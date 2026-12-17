"""Replace the auxiliary walking grid with an elevation-matched one.
Native bridge and tour collision in the original UE navigation tile set are
unchanged. New collision built from the same terrain/alignment as rendering.
"""
from pathlib import Path
import sys,os
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fabric_survey import *
import levels as lv
extended='--extended' in sys.argv
infill='--infill' in sys.argv
if infill:
    from infill import mount
    mount()
from city_grade import TERRAIN,PRISMS
def shell(p,f):
    # Structural walls, as opposed to rooftop grilles. Even a 20m slope
    # may expose both ends of a very long wing. Keep full-height collision
    # at every ground contact and enough overlap on top to satisfy sweeps.
    xyz=p[f];lo=xyz.min(1);hi=xyz.max(1)
    mask=(lo[:,2]<2.55)&(hi[:,2]>6.42)
    mask&=(lo[:,0]<2320)&(lo[:,1]<1780)&(hi[:,0]>-2320)&(hi[:,1]>-2320)
    if not mask.any():return
    use,r=np.unique(f[mask].ravel(),return_inverse=True)
    g=p[use].copy()
    g[g[:,2]>3.,2]=np.maximum(g[g[:,2]>3.,2],12.18)
    return g,r.reshape(-1,3).astype('i')
def drape(j):
    a=pk.prep(pk.objs[j],True)
    m=lv.transform(dict(p=a['p'],f=a['f'],nav=True,id=np.zeros(len(a['f']),'u1')),far=j==2839,inside_cut=j==0,outer_streets=extended)
    p,f=m['p'],m['f']
    pts=p[f]
    lo,hi=pts.min(1),pts.max(1)
    # Leave the fully authored central navigation mesh exactly in charge
    # of its lower walkways, stairs, underpasses and the river.
    keep=(lo[:,0]<-644.)|(hi[:,0]>405.)|(lo[:,1]<-780.)|(hi[:,1]>452.)
    keep&=(lo[:,0]<2336)&(lo[:,1]<1816)&(hi[:,0]>-2336)&(hi[:,1]>-2336)
    if j==0:
        mid=pts.mean(1)
        keep&=(mid[:,0]<-644.)|(mid[:,0]>405.)|(mid[:,1]<-780.)|(mid[:,1]>452.)
    keep&=hi[:,2]>2.45
    v=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
    keep&=np.sum(v*v,axis=1)>2.e-11
    # Protect against long source triangles reaching into the inner
    # authored area. Clip first on the 24m lattice in that case.
    if j==0:
        dist=np.ptp(pts[:,:,:2],axis=1).max(1)
        print('Land slab maximum edge component',round(float(dist[keep].max()),2),flush=True)
    use,r=np.unique(f[keep].ravel(),return_inverse=True)
    return p[use],r.reshape(-1,3).astype('i')
def runstreet():
    import hosted,quay_patch
    quays='--quays' in sys.argv
    if quays:assert infill and '--hosts' in sys.argv
    urban='--urban' in sys.argv
    if urban:assert quays
    if extended:assert urban
    from city_grade import roof_groups
    updated='--hosts'in sys.argv
    drop=hosted.hide() if updated else {}
    if quays:
        w=np.load(R/'build/tenements/frontages.npz')['w']
        for j,rows in quay_patch.ignored(w).items():drop.setdefault(j,set()).update(rows)
    extra=[];info={}
    base=pk.read('build/fabric/coverage.json')['inputs']
    for j in TERRAIN:
        q=drape(j)
        name=objs[j]['name']
        info[str(j)]=[name,objs[j]['geometry'],len(q[1])]
        extra.append(q)
        print('Drape',j,len(q[1]),flush=True)
    for key in sorted(set(int(k) for k in base if k.isdigit())|set(PRISMS)|{2840}):
        if key in TERRAIN:continue
        a=objs[key]
        v,f,_=positions(a)
        if key in drop:
            u,g,_,_=roof_groups(dict(p=v,f=f))
            f=f[~hosted.omit(g,f,drop[key])]
        if quays and key in (4,8):f=f[~quay_patch.remove(key,v,f)]
        if key in PRISMS:q=shell(v,f)
        else:q=boundary(v,f,a['layer'])
        if not q:continue
        if key in PRISMS or key==2840:q[0][:,2]+=lv.grade(q[0])
        extra.append(q);info[str(key)]=[a['name'],a['geometry'],len(q[1])]
    for a in anchors:
        item='field_'+a['file']
        if item not in base:continue
        arr=np.load(R/'raw'/a['file'])
        keep=(arr[:,0]<-651)|(arr[:,0]>411)|(arr[:,1]<-788)|(arr[:,1]>461)
        tree=a['layer'].startswith('Trees')
        if tree:
            if urban:continue
            raw=arr[keep];raw[:,2]+=lv.grade(raw)
            q=trunk_geometry(a,raw)
            p0=q[0];f0=q[1]
            keep0=(np.abs(p0[f0[:,0],0])<2320)&(np.abs(p0[f0[:,0],1]+270)<2050)
            xyz0=(p0,f0[keep0])
        else:
            x,f,_=positions(a)
            xyz0=boundary(*repeated(arr[keep],x,f),'street')
        if xyz0:extra.append(xyz0);info[item]=[a['name'],a['geometry'],len(xyz0[1])]
    cells=save_collision(extra,'extendedFootings.json'if extended else 'urbanFootings.json'if urban else 'quayFootings.json'if quays else 'infillFootings.json'if infill else 'hostFootings.json'if updated else 'highFootings.json')
    write(D/('extendedCoverage.json'if extended else 'urbanCoverage.json'if urban else 'quayCoverage.json'if quays else 'infillCoverage.json'if infill else 'hostCoverage.json'if updated else 'highCoverage.json'),dict(cells=cells,limits=[-2320,-2320,2320,1780],inputs=info),True)
if __name__=='__main__':runstreet()
