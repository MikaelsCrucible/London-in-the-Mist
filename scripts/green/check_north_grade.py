import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Regression for early stops when a stepped route retains its old heights.
Measure the rendered package's actual collision triangles, independently of
the flight formula.  Use the current build's geometry index, including
multiple levels. Checks the previous stall points as well as the whole stair.
Usage: ... check_north_grade.py mall [path-to-test-Survey.json]
"""
from northstep import H,RUN
from parcelcheck import StreetBook,field
def surface(stage):
    q=StreetBook(stage)
    pts=np.concatenate([v for r,d,v,k in field(H,q,[-.3,-.09,-6.938],[RUN+.3,.09,.031],{'Walk'})])
    keep=(np.ptp(pts[:,:,2],axis=1)<.001)&(pts[:,:,2].max(1)<.04)
    return pts[keep]
def probe(ground,points):
    # Barycentrics of vertical rays at points in local bridge coordinates.
    o=ground[:,0,:2];b=ground[:,1,:2]-o;c=ground[:,2,:2]-o
    det=b[:,0]*c[:,1]-c[:,0]*b[:,1]
    ok=np.abs(det)>1e-8
    d=points[:,:2,None]-o[ok].T
    u=(d[:,0]*c[ok,1]-d[:,1]*c[ok,0])/det[ok]
    v=(d[:,1]*b[ok,0]-d[:,0]*b[ok,1])/det[ok]
    heights=np.where((u>=-.0001)&(v>=-.0001)&(u+v<=1.0001),ground[ok,0,2],-99.).max(axis=1)
    return abs(heights-points[:,2])
def check(stage,filename=None):
    nav=surface(stage)
    title=Path('Survey/Survey.json')
    survey=read(Path(filename)if filename else ROOT/'build'/stage/title)
    old=read(FROZEN/title)
    errors=0
    for i,route in enumerate(survey['routes']):
        rows=route['waypoints']
        if i+1 not in (3,14):
            assert route==old['routes'][i],'Other route changed'
            continue
        a=np.array(rows)
        orig=np.array(old['routes'][i]['waypoints'])
        assert np.array_equal(a[:,[0,1,2,4,5]],orig[:,[0,1,2,4,5]])
        p=H.local(a[:,[2,1,3]]*.01)
        here=(abs(p[:,1])<.122)&(p[:,0]>-.42)&(p[:,0]<RUN+.42)
        assert np.array_equal(a[~here,3],orig[~here,3])
        at=a[here,0]*.01
        s=np.arange(at[0],at[-1],.015)
        if i==2:s=np.r_[368.878,383.877,s]
        g=np.stack([np.interp(s,at,t) for t in p[here].T],1)
        diff=probe(nav,g)
        if i==2:print('Two reported stops, height error in cm',np.round(diff[:2]*100,2))
        count=(diff>=.2805).sum()
        print('Route',i+1,'range',at[[0,-1]].round(3),'checks',len(s),'outside travel tolerance',count,'peak cm',round(diff.max()*100,2),'at',round(s[np.argmax(diff)],3))
        errors+=count
    assert errors==0,('Guide misses ground tolerance',errors)
if __name__=='__main__':check(*sys.argv[1:])
