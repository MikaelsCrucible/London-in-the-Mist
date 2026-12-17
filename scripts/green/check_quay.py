import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Checks actual staged quay geometry independently of the local facade basis.
The towpath 32–38 m projects along the bridge returns, with steps above."""
from ironbridge import J
from parcelcheck import *
def check(stage):
    q=StreetBook(stage);block=[];gate=[];lamps=[]
    for rec,d,v,ii in field(J,q,[27.,7.61,5.886],[48.,39.942,8.999],{'Walk','Street'}):
        if not any(s in rec[0]for s in ('GraniteQuay','DressedPier')):continue
        if rec[1]=='Walk':block.extend(v.reshape(-1,3))
        else:
            cols=mat(d)[ii]
            for name,a in [('Canopy light',lamps),('Ivory',gate)]:a.extend(v[cols==name].reshape(-1,3))
    a=np.array(block)
    b=np.array(lamps);c=np.array(gate)
    print(stage,'solid x',a[:,0].min().round(3),a[:,0].max().round(3),'lamp centres',b.mean(0).round(3),'notice',c.mean(0).round(3))
    assert a[:,0].min()>38.42,'the river pier blocks the pedestrian underpass'
    assert 44.<a[:,0].max()<47.3
    assert b[:,0].max()<38.8 and b[:,0].min()>37.64,'lights point into river'
    assert abs(c[:,1].mean()-12.419)<.88 and c[:,0].max()<38.78,'maintenance gate not on the street corner'
if __name__=='__main__':check(sys.argv[1])
