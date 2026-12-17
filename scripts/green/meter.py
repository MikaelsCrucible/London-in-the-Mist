import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Read the presentation and render telemetry independently. Never infer
generated frames on an offscreen pass or assume the desktop pixel count."""
import csv,json,sys,math
import numpy as np
from collections import Counter
root=Path(__file__).resolve().parents[2]
def measure(run):
    folder=root/'captures'/run
    launch=json.loads((folder/'launch.json').read_text(encoding='utf-8-sig'))
    finish=json.loads((folder/'finish.json').read_text(encoding='utf-8-sig'))
    with (folder/'frames.csv').open(encoding='utf-8-sig') as f:
        frames=[r for r in csv.DictReader(f)if r['phase']=='1']
    def m(name):return np.array([float(q[name]) for q in frames])
    assert frames and finish['ok']
    ms=m('ms');n=len(ms)
    one=math.ceil(n*.01)
    res=Counter((int(q['internal_x']),int(q['internal_y']),int(q['out_x']),int(q['out_y']))for q in frames)
    key,num=res.most_common(1)[0]
    presented=m('actually_presented')
    real=n*1000./ms.sum();low=1000./np.sort(ms)[-one:].mean()
    stableFG=np.mean(m('fg_active'))>.99 and np.mean(presented>1)>.85
    have=launch['mode']=='presentation' and stableFG
    def avg(x):return round(float(x),2)
    q=dict(name=run,stage=launch['stage'],mode=launch['mode'],pixels=key,uniform=avg(num/n),quality=int(m('quality')[0]),upscale=int(m('aa')[0]),requested=int(m('fg_request')[0]),reflex=avg(np.median(m('reflex_ms'))),real=avg(real),low=avg(low),ms1_50_95_99_100=[avg(v)for v in np.percentile(ms,[1,50,95,99,100])],display=avg(presented.sum()*1000./ms.sum())if have else None,nvAPI=avg(np.median(m('fg_api_fps')))if have else None,presentations=dict(Counter(map(int,presented))),focused=avg(np.mean(m('focused'))),time=avg(ms.sum()/1000.),gpu95=avg(np.percentile(m('gpu_ms'),95)),VRAM=avg(max(m('local_mib'))),budget=avg(min(m('budget_mib'))),shared=avg(max(m('nonlocal_mib'))),poolOverflow=avg(max(m('over_mib'))),ram=avg(max(m('ram_mib'))),peakCommit=avg(max(m('commit_mib'))),minAvailable=avg(min(m('free_commit_mib'))),frames=n,slow33=int((ms>33.33).sum()),slow50=int((ms>50).sum()),path=finish['route'],walk=finish['walk_m'],blocked=finish['blocked'],misses=finish['missing_floor'])
    (folder/'measured.json').write_text(json.dumps(q,indent=2),encoding='utf8')
    print(run,key,'real',q['real'],'1%',q['low'],'FG',q['display'],q['nvAPI'],'VRAM',int(q['VRAM']),'slow',q['slow33'],q['slow50'],'ms99',q['ms1_50_95_99_100'][3],'focus',q['focused'])
    return q
if __name__=='__main__':
    for run in sys.argv[1:]:measure(run)
