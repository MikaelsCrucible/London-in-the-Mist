"""Continuous ground, rise, and shoulder checks BEFORE testing the controller."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import contacts as c
import numpy as np
def check(trial,step=.048):
    points=np.asarray(trial['points'],float)
    dist=np.r_[0.,np.linalg.norm(np.diff(points[:,:2],axis=0),axis=1).cumsum()]
    s=np.linspace(0.,dist[-1],max(2,int(np.ceil(dist[-1]/step))+1))
    p=np.stack([np.interp(s,dist,points[:,i])for i in range(3)],axis=-1)
    g=c.trace(p+[0.,0.,1.068],p-[0.,0.,1.231])
    base=p.copy();base[:,2]+=1.068-(1.068+1.231)*g[:,0]
    no=(g[:,0]<0)|(np.abs(g[:,3])<.59)
    top=c.trace(base+[0.,0.,.251],base+[0.,0.,1.769])[:,0]>.0
    dp=np.diff(base,axis=0);dp[:,2]=.0
    l=np.maximum(np.linalg.norm(dp,axis=1),1.e-6)
    side=np.stack((-dp[:,1]/l,dp[:,0]/l,l*0.),axis=-1)
    sides=np.zeros(len(dp),bool)
    for h in (.297,.947,1.634):
        for v in (-.189,.0,.189):
            q=side*v+[0.,0.,h]
            sides|=c.trace(base[:-1]+q,base[1:]+q)[:,0]>=.0
    hi=np.abs(np.diff(base[:,2]))>.278
    note=dict(points=len(no),missing=int(no.sum()),height=int(top.sum()),step=int(hi.sum()),sides=int(sides.sum()),min=round(float(base[:,2].min()),3),max=round(float(base[:,2].max()),3))
    bad=np.flatnonzero(no|top|np.r_[hi|sides,False])
    if len(bad):
        sample=bad[np.r_[True,np.diff(bad)>1]][:8]
        note.update(first=[(round(float(s[k]),2),base[k].round(3).tolist())for k in sample])
    return note
if __name__=='__main__':
    name=next((s.split('=')[1]for s in sys.argv[1:]if s.startswith('--plan=')),'river_checks')
    plan=json.loads((c.R/f'analysis/{name}.json').read_text('utf8'))
    c.init()
    report={k:check(test) for k,test in plan['tests'].items()}
    c.lib.th_end()
    (c.R/f'analysis/{name}_{c.B.name}_surface.json').write_text(json.dumps(report,indent=2),'utf8')
    for k,u in report.items():print(k,u)
