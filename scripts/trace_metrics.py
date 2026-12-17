"""Summarise scoped timings exported by the Unreal Insights command line.
Reports inclusive time per full frame. Parallel GPU queues and nested scopes must not be added.
The start is derived from the end of Thames_Life and the game-measured duration,
with margins at each end to exclude startup / instrumentation shutdown.
"""
from pathlib import Path
from collections import defaultdict
import json, csv, sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from analyse import ROOT, read, stat

def rows(folder,key):
    with open(folder/(key+'.csv'),encoding='utf-8-sig',newline='') as fd:
        r=csv.reader(fd);next(r);yield from r

def metrics(run):
    folder=ROOT/'captures'/run
    timers={int(a):','.join(d[:-2]) for a,b,*d in rows(folder,'timers') if a.isdigit() and b in ('CPU','GPU')}
    threads={int(i):nm for i,nm,*z in rows(folder,'threads') if i.isdigit()}
    launch=read(folder/'launch.json')
    finish=read(folder/'finish.json')
    def events(dataset):
        for i,j,s,e,depth in rows(folder,dataset):
            name=timers.get(int(j),'?')
            t=threads.get(int(i),'?')
            if 'Frames' in t or name=='?':continue
            yield t,name,float(s),float(e)
    cpu=list(events('thames'))
    last=max(e for t,k,s,e in cpu if t=='GameThread' and k=='Thames_Life')
    a=last-finish['segment']+.5
    b=last-.35
    assert a<b
    scopes=defaultdict(lambda:defaultdict(list))
    targets={'GameThread':'Thames_Life','GPU0-Graphics0':'Frame - %d','GPU0-Compute0':'Frame - %d'}
    for rows_ in (cpu,events('gpu')):
        for t,k,s,e in rows_:
            if t in targets and a<=s<e<=b:scopes[t][k].append((s,e))
    report={'run':run,'valid_launch':launch.get('exitCode')==0,'period':[a,b],'unit':'inclusive ms per frame','threads':{}}
    for t,categories in scopes.items():
        key=targets[t]
        if key not in categories:continue
        idx=np.array(sorted(categories[key]))
        count=len(idx)
        totals={}
        for k,v in categories.items():
            x=np.array(v)
            fi=np.searchsorted(idx[:,0],x[:,0],side='right')-1
            m=(fi>=0)&(x[:,1]<=idx[-1,1])
            ticks=np.bincount(fi[m],weights=1000*(x[m,1]-x[m,0]),minlength=count)
            totals[k]=dict(n=int(m.sum()),mean=round(float(ticks.mean()),5),**stat(ticks))
        totals=dict(sorted(totals.items(),key=lambda i:-i[1]['mean']))
        report['threads'][t]=dict(count=count,ms=totals)
        print(run,t,count,', '.join(f"{k} {info['mean']:.3f}" for k,info in list(totals.items())[:(15 if 'Graphics' in t else 5)]))
    assert 'GPU0-Graphics0' in report['threads'] and 'GameThread' in report['threads']
    (folder/'scopes.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf-8')
    return report
if __name__=='__main__':
    for arg in sys.argv[1:]:metrics(arg)
