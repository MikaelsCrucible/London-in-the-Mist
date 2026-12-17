import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Jubilee Gardens west, only within the active Union. Derive continuous setting-out
lines from the tops which are actually visible. Contact with the patrol path, fixed
seats, bins and existing trees limits where a wall may rise."""
from ornament import *
from groundplan import sample,centreline,woods,terrain,STORE
from scipy.spatial import cKDTree
from scipy.ndimage import label,gaussian_filter,gaussian_filter1d,minimum_filter,maximum_filter,distance_transform_edt
import shapely as sh
from functools import lru_cache
import math
REFS=['https://jubileegardens.org.uk/visiting-jubilee-gardens/',
 'https://www.west8.com/projects/jubilee-gardens/',
 'https://jubileegardens.org.uk/gallery/',
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5035017%2C-0.1184586&heading=123',
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5039475%2C-0.1192024&heading=88',
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5052266%2C-0.1185767&heading=163',
 'Outlines of curbs, mature trees and main walks checked against April 2015 and September 2017 public views. June 2026 street survey for the approach to the bridge. Heights estimated, no source photography embedded.']
PLINTH='Quay • silver'
FOOT='Limestone grey'
EDGE='Dressed'
BASIN='Black bronze'
H=Facing('Jubilee Gardens',[170.,20.,5.116],.0)

@lru_cache(None)
def keepers():
    from seatfit import anchors
    v=woods()[:,:2]
    t=read(STORE/'benches.json')['result']
    zz=[]
    for k,h in anchors().items():
        f=h.child('protected',*t.get(k[0]+'_'+str(k[1]),[0,0,0]))
        for u in ([-.817,-.47,0.,.47,.817]if k[0]=='14'else [0.]):
            zz.append(f.world(u,0)[:2])
    return cKDTree(v),cKDTree(zz)
def smooth(a):
    p=np.clip(a,.0,1.)
    return p*p*(3.-2.*p)
def mask(x,y):
    return (x>=120)&(x<248)&(y>-67)&(y<97)
sl=np.s_[2280:2952,3040:3552]
xs=120.+.125+np.arange(512)*.25
ys=-70.+.125+np.arange(672)*.25
@lru_cache(None)
def beds():
    a=terrain()['ground'][sl]==7
    b,k=label(a)
    assert k==4 and min(np.bincount(b.ravel())[1:])>12500
    return b
def profile(i):
    # Run-length polygons preserve the real irregular fork between all four plots.
    a=beds()==i
    b=np.diff(np.pad(a.astype('i'),[(0,0),(1,1)]),axis=1)
    r,x=np.where(b==1);s,y=np.where(b==-1)
    assert (r==s).all()
    g=sh.union_all(sh.box(120+x*.25,ys[r]-.125,120+y*.25,ys[r]+.125))
    g=sh.orient_polygons(g)
    f=g.exterior
    k=round(f.length/.112)
    pts=sh.get_coordinates(sh.line_interpolate_point(f,np.arange(k)*f.length/k))
    smooth=gaussian_filter1d(pts,7.25,axis=0,mode='wrap')
    q=sh.LinearRing(smooth)
    assert q.is_simple and q.is_ccw
    return q
def frames(i):
    q=profile(i);n=round(q.length/1.146)
    ds=q.length/n
    sample=lambda d:sh.get_coordinates(sh.line_interpolate_point(q,d%q.length))
    s=np.arange(n+1)*ds;p=sample(s)
    u=sample(s+.137)-sample(s-.137)
    u/=np.linalg.norm(u,axis=1,keepdims=True)
    normal=np.stack([-u[:,1],u[:,0]],axis=1)
    p+=normal*.138
    limit=sh.distance(sh.points(p),domain().boundary)
    route=sh.distance(sh.points(p),centreline())
    t,b=keepers()
    trunk=t.query(p)[0];seat=b.query(p)[0]
    clear=(limit>1.33)&(route>1.137)&(trunk>.961)&(seat>.858)
    x,y=p.T
    onriver=(normal[:,0]>.6)&(x<167.5+.17*(y-73.))
    # Some lengths disappear flush with the paving, others rise into a continuous seat.
    raw=.494+.441*np.sin(s*.119+1.373*i)+.159*np.cos(s*.329-.252*i)
    raw=gaussian_filter1d(raw,1.367,mode='wrap')
    raw=np.maximum(raw,.946*onriver)
    wall=.103+.353*smooth((raw-.217)/.526)
    wall=np.minimum(wall,.089+.216*np.clip((trunk-.79)/1.671,.0,2.))
    wall=np.minimum(wall,.097+.452*np.clip((route-1.103)/.861,.0,1.))
    wall=np.minimum(wall,.074+distance_transform_edt(clear)*.153)
    for _ in range(4):wall=np.minimum(wall,minimum_filter(wall,3,mode='wrap')+.129)
    wall[-1]=wall[0]
    use=clear[1:]&clear[:-1]
    return p,normal,wall,use
def edgepart(m,a,b,l,r,za,zb,where,mat=PLINTH):
    # Chamfers wrap over the vertical face. Top edges are continuous on the tightest turns.
    gap=.004
    v=b-a
    q=v/np.linalg.norm(v)
    def arc(pt,side,h):
        w=.267;z0=-.189
        line=[(-w,z0),(-w,h-.036),(-w+.009,h-.014),(-w+.026,h-.004),(-w+.038,h),(w-.022,h),(w-.006,h-.009),(w,h-.021),(w,z0)]
        return np.array([(*((pt+side*y)-where[:2]),z)for y,z in line])
    p=arc(a+q*gap,l,za)
    t=arc(b-q*gap,r,zb)
    weave(m,[p,t],mat,True,flip=True,shade=.018+.012*(sin(76*a[0])+.91),smooth=False)
    j=np.arange(1,len(p)-1)
    tris=np.c_[np.zeros(len(j),dtype=int),j,j+1]
    m.poly(p,tris,mat,.137);m.poly(t,tris[:,::-1],mat,.146)
def edge(w,i):
    p,n,wall,use=frames(i)
    drawing=float(np.sum(np.linalg.norm(np.diff(p,axis=0),axis=1)[use]))
    print(i,round(drawing,1),int(use.sum()),len(use),'panels')
    for start in range(0,len(use),28):
        ix=np.nonzero(use[start:start+28])[0]+start
        if not len(ix):continue
        mid=p[ix].mean(axis=0)
        h=Facing('Garden lip %d-%03d'%(i,start),[*mid,H.p[2]],.0)
        m=Surface();nav=Module()
        for k in ix:
            a,b=p[k],p[k+1];l,r=n[k],n[k+1]
            ha=wall[k];hb=wall[k+1]
            edgepart(m,a,b,l,r,ha,hb,h.p)
            # Contact face has an unbroken sloping crown and no narrow seam traps.
            def at(u,v,z):return [(*(u+v*y-mid),t)for t in [-.12,z-.008]for y in [-.259,.259]]
            pa=at(a,l,ha);pb=at(b,r,hb)
            nav.poly(pa+pb,np.array([(2,6,7),(2,7,3),(0,4,6),(0,6,2),(1,3,7),(1,7,5),(0,2,3),(0,3,1),(4,5,7),(4,7,6),(0,1,5),(0,5,4)],'i'),FOOT)
            if min(ha,hb)>.315:
                d=b-a
                mid2=(a+b)*.5-(l+r)*.1335-mid
                with basis(m,*mid2,.023,atan2(d[1],d[0])):
                    m.box((0,-.001,.012),(np.linalg.norm(d)-.009,.009,.044),FOOT,.003,shade=.24)
                    if (k+3*i)%11==6:
                        for j in [-.057,.057]:
                            m.box((j,-.002,.061),(.084,.009,.028),BASIN,.003)
        w.add(h,m,nav)
def build(w):
    w.p.credit.extend(REFS)
    for i in range(1,5):edge(w,i)
    w.p.notes.append('Four lawns in the local Jubilee Gardens sector. Each run is broken before entering a pedestrian opening or a mature root. The park continues beyond the green boundary.')
if __name__=='__main__':
    for k in range(1,5):
        p,n,t,v=frames(k);print(k,p.shape,np.sum(v),p.min(0),p.max(0),np.percentile(t,[0,25,50,85,100]).round(3))
