import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Keep both halves of the south flight open, including its top landing.
Original self-supporting LED bracket (from the longer span) was sitting within
the final step. Transfer both its visible form and its solid support to the return."""
from bridgefoot import *
from knoll import field as grassgrade,mask,tap

def relocate(w):
    a=H
    origin=(15.375,-1.573,6.566)
    end=(16.208,-.873,8.113)
    def hardware(v,d,attrs):
        # Keep the deck, tread nosing and running seams under the bracket uncut.
        return ((v.min(1)>=np.array(origin))&(v.max(1)<=np.array(end))).all(1)&(v.max(1)[:,2]>6.854)
    count=w.isolate(a,origin,end,'South stair final step and downstream LED post',clip={'037e85','a5e037'},tiers={'Monument','Walk'},only=hardware)
    assert count==2,count
    y=-2.053;x=15.916
    m=Surface();c=Module()
    m.box((x,y,6.664),(.218,.216,.177),F,.023)
    m.tube((x,y,6.608),(15.563,y,7.961),.051,'Light grey',10)
    m.box((x,y,7.699),(.078,.271,.153),'Pod LED',.01)
    for z in [6.698,7.304,7.672]:
        u=x-(z-6.608)*.256
        m.tube((u,y,z),(x+.016,y,z),.021,F,8)
    m.box((x+.041,y,7.689),(.023,.307,.189),B,.007)
    c.box((x-.063,y,7.231),(.234,.135,1.42),'Light grey')
    w.add(a.child('Landing light outer bracket'),m,c)
    for k,(eye,aim)in enumerate([((17.851,-1.187,8.37),(8.155,-1.167,5.624)),((11.656,-1.223,6.774),(15.881,-1.253,7.732))]):
        w.cameras.append(a.view(7315+k,eye,aim,76.))
    w.p.notes.append('Walk geometry and final tread light moved together. Unchanged lower landing and road access.')
def grasses(w):
    old,z,ok,dist,stem,furn=grassgrade()
    types={'da4f17','c5b66d','eb6967','556828','0a943f','8526db','7f7734','a6a243','d911d8','cc5053','8d9a0e'}
    candidates=[r[6:]for r in w.q.raw if r[7]=='Detail' and not r[6].startswith('Fin_') and r[10][2:8] in types]
    at=np.array([r[-1][:3]for r in candidates])[:,[1,0,2]]*.01
    area=mask(*at[:,:2].T)&(at[:,2]>4.76)&(at[:,2]<5.35)
    ix=np.flatnonzero(area & (tap(dist,at)<1.062))
    print('Original sprays in granite',len(ix))
    for k in ix:
        rec=candidates[k]
        if sh.distance(sh.Point(at[k,:2]),domain().boundary)<1.74:continue
        w.remove(rec,'Historic turf inside stone edging')
    assert len(w.moves)>200
def main():
    w=Repair('Nosing')
    relocate(w);grasses(w)
    w.save('Stairhead')
    assert any(m['original'].startswith('W_a5e037') and m['removed']==12 for m in w.c.results)
    assert any(m['original'].startswith('T_037e85') and m['removed']==28 for m in w.c.results)
if __name__=='__main__':main()
