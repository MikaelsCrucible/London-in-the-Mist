import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Keep the two guided paths seated on the new north-bank flights.
The survey is copied first, then only the vertical position of knots
on the reconstructed stair centreline is replaced. No runtime changes.
"""
from northstep import H,STAIR,flight,RUN,Z
from film_stage import checksum
def fit(data):
    steps=list(flight(*STAIR))
    counts={}
    for number,route in enumerate(data['routes'],1):
        rows=route['waypoints']
        v=H.local(np.asarray(rows)[:,[2,1,3]]*.01)
        hit=(abs(v[:,1])<.115)&(v[:,0]>.0)&(v[:,0]<RUN)&(v[:,2]>-6.88)&(v[:,2]<.044)
        if not hit.any():continue
        assert number in (3,14)
        assert permitted((v[hit]@rotate(H.a,'z').T+H.p)[:,:2]).all()
        for k in np.flatnonzero(hit):
            a=v[k,0]
            # Plateaus have zero slope. Match each rise to the corresponding tread.
            for i,x,b,z0,z1 in steps:
                if a>=x:
                    n=STAIR[2]
                    tread=min(n,1+int((a-x)*n/(b-x)))
                    rows[k][3]=round(100*(Z+z0+(z1-z0)*tread/n),5)
        counts[number]=int(hit.sum())
    assert set(counts)=={3,14},counts
    return counts
def apply(parts,tmp,docs,db,data,report):
    if not any(p['name']=='EmbankmentStair' for p in parts):return
    name='Survey/Survey.json'
    p=tmp/name
    assert checksum(p)==docs[name]
    d=read(p)
    count=fit(d)
    pk.write(p,d)
    report['greenGuide']={'contacts':count,'frozenSurvey':docs.pop(name),'survey':checksum(p)}
    print('North stair • guide contacts',count)
if __name__=='__main__':
    filename=ROOT/'build/green/NorthContacts.json'
    data=read(FROZEN/'Survey/Survey.json');print(fit(data))
    pk.write(filename,data)
