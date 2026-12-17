import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Check actual staged assets, not the authoring transforms. Verify the source
register, visual layers, blocking hulls, river wall and the two vacated sockets."""
from groundplan import *
from parcelcheck import StreetBook,field,position,mat,buf
import csv
IDS=[60,61,81,82,90,113,117,124,146,149,259,260,261,302,303,304]
def treeblock(q,pt):
    h=Facing('probe',pt,0)
    sides=0
    for rec,d,v,ii in field(h,q,[-.55,-.55,.17],[.55,.55,2.66],{'Walk'}):
        # The granite parapet and footings never extend to a mature trunk height.
        long=np.ptp(v[:,:,2],axis=1)>1.82
        slim=np.abs(v[:,:,:2]).max((1,2))<.556
        sides+=int(np.sum(slim&long))
    return sides
def check(stage):
    q=StreetBook(stage);trees=read(STORE/'arbor.json')
    with (q.src/'trees.csv').open(encoding='utf-8-sig')as f:
        rows={r[0]:r[1:4]for r in list(csv.reader(f))[1:]}
    walls=sh.union_all([sh.LineString(position(r[13],np.array([[0.,0.,0.],[2.004,0.,0.]]))[:,:2])for r in q.raw if r[7]=='Blocks'and r[10].startswith('M_71c7cc')])
    layers=[r for r in q.raw if r[7]=='Foliage']
    bad=[];restored=0
    for i in IDS:
        t=trees[i];src=woods()[i];dst=np.array(rows[t['id']],dtype=float)
        hits=[r for r in layers if np.linalg.norm(dst-np.array(r[13])[[1,0,2]]*.01)<.003 and r[13][3:]==t['t'][3:]]
        if len(hits)!=3 or not any(r[11]for r in hits):
            bad.append((i,'visuals',len(hits)))
        land=int(sample(dst));pt=sh.Point(dst[:2])
        if land not in (4,5,7):bad.append((i,'surface',land))
        if walls.distance(pt)<1.14:bad.append((i,'parapet',round(walls.distance(pt),3)))
        if centreline().distance(pt)<1.18:bad.append((i,'paths'))
        if abs(dst[2]-sample(dst,'height'))>.06:bad.append((i,'grade'))
        if not treeblock(q,dst):bad.append((i,'trunk nonblocking'))
        if treeblock(q,src):bad.append((i,'old collision'))
        if i in (260,261):
            h=Facing('bank',src,0.)
            for rec,d,v,ii in field(h,q,[-.86,-.86,-.01],[.86,.86,.104],{'Detail'}):
                if 'Root mat'in mat(d)[ii]:bad.append((i,'bedding across stonework'))
        if not any(e[0]==i for e in bad):restored+=1
    print(stage,'matched trees',restored,'of',len(IDS),'problems',len(bad),bad[:8])
    assert not bad,'Street trees conflict with the footway, wall or rendered location'
if __name__=='__main__':check(sys.argv[1])
