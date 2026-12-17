"""Measure step heights against the combined collision at crossings, not just CAD heights."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from public_sites import *
import collections
def kerb_checks():
    a=dict(np.load(Site/'roads/profiles.npz'))
    idx=a['active'];idx=idx[a['drop'][idx]<1.21]
    p=a['p'][idx]
    n=a['side'][idx];n/=np.maximum(.001,np.linalg.norm(n,axis=1)[:,None])
    floor_init(False)
    samples=[];fail=[];keep=np.ones(len(p),bool)
    for d in (-.369,-.136,.111,.217,.393,.646,.86,1.11,1.422,1.767):
        coords=p+n*d
        pose,ok=floor(coords)
        keep&=ok
        for j in np.flatnonzero(~ok):
            fail.append([int(idx[j]),round(float(d),4),*coords[j].round(4).tolist(),round(float(lv.grade(coords[j])),4)])
        samples.append(pose[:,2]-lv.grade(coords))
    print('Incomplete',fail[:25])
    if fail:pk.write(Site/'roads'/('misses_'+c.B.name+'.json'),fail,True)
    data=np.column_stack(samples)
    delta=np.max(abs(np.diff(data,axis=1)),axis=1)
    diff=abs(data[:,1]-data[:,2])
    order=np.argsort(-delta)
    print('crossing vertices',len(keep),'complete',sum(keep))
    print('rise across the edge',np.quantile(diff[keep],[0,.5,.9,.99,1.]))
    print('max local rise',np.quantile(delta[keep],[0,.5,.9,.99,1.]))
    print('count > 0.11m',sum(keep&(delta>.11)),'count > 0.17m',sum(keep&(delta>.17)))
    for i in order[:4]:print(p[i],a['base'][idx[i]],data[i].round(3),keep[i])
    pk.write(Site/'roads'/('edge_'+c.B.name+'.json'),dict(samples=len(p),complete=int(sum(keep)),maxEdge=float(diff[keep].max()),maxLocal=float(delta[keep].max()),over11cm=int(sum(keep&(delta>.11))),over17cm=int(sum(keep&(delta>.17))),p99Edge=float(np.quantile(diff[keep],.99)),p99Local=float(np.quantile(delta[keep],.99))),True)
    c.lib.th_end()
if __name__=='__main__':kerb_checks()
