"""Summarise the raw frame intervals emitted by ThamesMeter. No removal of long frames."""
from pathlib import Path
import json, numpy as np, argparse, sys, math
ROOT=Path(__file__).resolve().parents[1]
def read(f):return json.loads(f.read_text(encoding='utf-8-sig'))
def unpack(path):
    file=path/'frames.csv'
    with file.open(encoding="ascii") as fd:
        labels=fd.readline().strip().split(',')
        raw=np.loadtxt(fd,delimiter=',',ndmin=2)
    assert raw.shape[1]==len(labels)
    return {name:raw[:,k] for k,name in enumerate(labels)}
def rnd(x):return round(float(x),3) if np.isfinite(x) else None
def stat(data):
    return {k:rnd(v) for k,v in zip(['min','p50','p95','p99','max'],np.percentile(data,[0,50,95,99,100]))}
def modal(M):
    xy,ct=np.unique(M,axis=0,return_counts=True)
    return [int(v) for v in xy[np.argmax(ct)]]
def count_hist(x):
    v,n=np.unique(x,return_counts=True)
    return {int(i):int(j) for i,j in zip(v,n)}
def stats(D,idx,shown,verbose):
    if not np.count_nonzero(idx):return {}
    d={k:v[idx] for k,v in D.items()}
    times=d['ms']; n=len(times); elapsed=sum(times)/1e3
    assert min(times)>0
    slow=math.ceil(.01*n);tail=np.partition(times,n-slow)[n-slow:]
    res=dict(count=n,seconds=rnd(elapsed),fps=rnd(n/elapsed),one_low=rnd(1000/tail.mean()),p99_ms=rnd(np.percentile(times,99)),max_ms=rnd(max(times)),over50=int((times>50).sum()),over33=int((times>1000/30).sum()),over16=int((times>1000/60).sum()))
    def size(q):
        m=np.column_stack([d[q+'_x'],d[q+'_y']])
        return 'x'.join(str(i) for i in modal(m))
    res.update(internal=size('internal'),output=size('out'),aa=modal(d['aa'][:,None])[0],fg_on=rnd(d['fg_active'].mean()),fg_n=count_hist(d['actually_presented']))
    # This includes frame generation only on a presenting swapchain with vendor-reported presentation counts.
    is_fg=(d['fg_active']>0)
    focused=d.get('focused',np.ones_like(times)).astype(bool)
    res['foreground_ratio']=rnd(np.average(focused,weights=times)) if shown and 'focused' in d else None
    res['focus_losses']=int(np.count_nonzero(focused[:-1]&~focused[1:])) if shown and 'focused' in d else None
    confirmed=shown and is_fg.any() and np.any(d['actually_presented'][is_fg&focused]>1)
    res['fg_confirmed']=bool(confirmed)
    res['display_fps']=rnd(d['actually_presented'].sum()/elapsed) if confirmed else None
    if shown and not is_fg.any() and np.array_equal(d['actually_presented'],np.ones_like(times)):
        res['display_fps']=res['fps']
        res['display_note']='Streamline reported one frame per real frame with FG disabled. Not a scanout measurement.'
    elif confirmed:
        res['display_note']='Sum of Streamline numFramesActuallyPresented divided by real wall time including all sampled intervals. Not scanout or guaranteed panel visibility.'
    else:
        res['display_note']='No verified presentation count.'
    res['fg_api_median']=rnd(np.median(d['fg_api_fps'])) if confirmed else None
    res['flag_90_percent']=None
    if confirmed:
        rel=np.cumsum(times)*.001
        bins=rel.astype(int);p=np.bincount(bins,weights=d['actually_presented'])[:-1]
        if len(p):
            res['flag_90_percent']=rnd(100*(p>=90).mean())
            res['display_p01_1s']=rnd(np.percentile(p,1))
    for name in ['gt_ms','rt_ms','rhi_ms','gpu_ms','draws','rhi_tris','local_mib','budget_mib','nonlocal_mib','ram_mib','commit_mib','stream_mib','nonstream_mib','pool_mib','over_mib','visible','cells','live','lamps','loading','reflex_ms','wanted']:
        res[name]=stat(d[name])
    for k in ('free_commit_mib','free_ram_mib'):
        if k in d:res[k]=stat(d[k])
    valid=d['budget_mib']>0
    res['dxgi_spare_min']=rnd((d['budget_mib']-d['local_mib'])[valid].min()) if valid.any() else None
    res['under_budget']=bool(res['dxgi_spare_min']>0) if valid.any() else None
    res['wp_busy_rate']=rnd(np.mean(d['wp_busy']>0))
    res['worst']=[{k:rnd(d[k][j]) for k in ('frame','t','leg','ms','gt_ms','rt_ms','gpu_ms','x','y','z','cells','wp_busy','loading','live','draws','local_mib')}for j in np.argsort(times)[::-1][:10]]
    if verbose:
        points=np.column_stack([d['x'],d['y'],d['z']])*.01
        res['camera_travel_m']=rnd(np.linalg.norm(np.diff(points,axis=0),axis=1).sum())
        res['timeslices']=[]
        for t0 in np.arange(d['t'][0],d['t'][-1],10.):
            j=(d['t']>=t0)&(d['t']<t0+10)
            if not j.any():continue
            x={k:rnd(np.median(d[k][j])) for k in ['x','y','z','gpu_ms','gt_ms','local_mib','ram_mib','nonlocal_mib','stream_mib','cells','visible','live','lamps','draws','rhi_tris']}
            x.update(start=rnd(t0),end=rnd(max(d['t'][j])),fps=rnd(1000/np.mean(times[j])),p99=rnd(np.percentile(times[j],99)),over50=int(np.sum(times[j]>50)))
            res['timeslices'].append(x)
    return res
def analyse(run,show=True):
    path=ROOT/'captures'/run
    launch=read(path/'launch.json');finish=read(path/'finish.json');d=unpack(path)
    assert len(d['frame'])==finish['frames']
    assert np.array_equal(np.diff(d['frame']),np.ones(len(d['frame'])-1))
    scope='frames' if finish['movie_frames'] else 'shots' if finish['shots'] else 'runtime'
    real=launch['mode']=='presentation'
    valid=d['phase']==1
    overview={'name':run,'launch':launch,'finish':finish,'scope':scope,'ok':bool(finish['ok'] and launch.get('exitCode')==0),'measured':stats(d,valid,real,True),'all':stats(d,d['frame']>0,real,False)}
    if valid.any():
        overview['first_measured_s']=rnd(min(d['t'][valid]))
        overview['legs']={str(int(k)):stats(d,valid&(d['leg']==k),real,False)for k in np.unique(d['leg'][valid])}
    (path/'summary.json').write_text(json.dumps(overview,ensure_ascii=False,indent=1),encoding='utf-8')
    v=overview['measured'] or overview['all']
    if show:print(run,scope,launch['mode'],v['seconds'],'s',v['internal'],'>',v['output'],v['fps'],'fps 1%',v['one_low'],'p99',v['p99_ms'],'ms spikes',v['over50'],'CPU/GPU ms',*[v[k]['p50'] for k in ('gt_ms','rt_ms','rhi_ms','gpu_ms')],'draw/tri',v['draws']['p50'],v['rhi_tris']['p50'],'local/avail',v['local_mib']['max'],v['budget_mib']['min'],'ram',v['ram_mib']['max'],'FG',v['fg_n'],v['display_fps'],'shown')
    return overview
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('runs',nargs='+')
    for run in ap.parse_args().runs:analyse(run)
