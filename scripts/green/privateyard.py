import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Select only the painted Signal/Stripe tiles. Do not modify road or pedestrian collision."""
from handwork import *
from westgate import ANCHOR
MARKS={'4b4280','4cb246','5ea647','438918'}
def build(w):
    h=ANCHOR
    areas=[(-9.,-53.,3.17,16.19),(1.1,-19.4,39.03,-12.1),(-18.58,16.17,25.,35.),(13.5,34.891,23.6,52.8)]
    n=0
    for x,y,u,v in areas:
        lo=(x,y,-.256);hi=(u,v,.758)
        for rec,d,a,ii in w.each(h,lo,hi,{'Street'}):
            mid=rec[4][2:8]
            if mid in MARKS:assert set(mat(d))<={'Stripe','Signal'}
        n+=w.isolate(h,lo,hi,'Sanctuary precinct and private courtyard',clip=MARKS,tiers={'Street'})
    assert n>=4
    w.p.notes.append('On the private road through the gate, restore a quiet drive with a continuous surface. Keep actual transport links and full access.')
if __name__=='__main__':
    w=Repair('Courtyard');build(w)
    from greenyard import square
    square(w)
    w.save('Quadrangle')
