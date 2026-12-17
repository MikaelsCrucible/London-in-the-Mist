import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Continuous wound corners, light bezel clearance, and preservation of authored lettering."""
from coachline import *
def bumper(m,c,cab,tail=False):
    # Work in the tangent frame at each end. Positive Y returns along the side of the car.
    # Soft corner arcs go around the lamp bowls without square rubber extensions.
    half=.909 if cab else .893
    crown=(1.089 if cab else .869) if tail else (.853 if cab else .771)
    corners=np.array([(-1.,.307),(-.986,.249),(-.966,.194),(-.94,.151),(-.912,.109),(-.862,.064),(-.792,.026),(-.69,.004),(-.534,-.011),(-.307,-.019),(0.,-.021)])
    contour=curve(np.concatenate((corners,corners[-2::-1]*[-1,1])),2)
    def pt(u,y,z,scale,offset):
        k=abs(u);lift=.013*(1.-k*k)+.029*k**8
        # Smooth bonnet return into the existing shoulder.
        h=z+lift*min(1.,max(0.,(z-.5)/.18))
        return (u*half*scale,y+offset*(1.-k**7),h)
    def band(rows,col):
        weave(m,[[pt(a,b,z,u,d)for a,b in contour]for z,u,d in rows],col,False)
    band([(.179,.856,.068),(.193,.898,.031),(.212,.923,.011),(.233,.94,-.005),(.259,.968,-.01),(.282,.973,.002),(.322,.998,.003),(.395,1.,.01),
        (.471,1.,.013),(.522,.997,.018),(.561,.993,.022),(.625,.978,.036),(crown-.048,.97,.051),(crown-.023,.932,.049),(crown-.012,.902,.023),(crown,.861,.008),(crown+.018,.789,.004),(crown+.033,.734,.121)],c)
    band([(.176,.885,.049),(.18,.916,.012),(.199,.944,-.001),(.218,.959,.0),(.229,.961,.009)],RUB)
    for z,col,r in [(.31 if tail else .287,NI,.007),(.535 if tail else .554,c,.004)]:
        thread(m,[pt(a,b,z,.998,-.003 if z<.52 else .013)for a,b in contour],r,col,5)
    # Interior closes any oblique sight line through the transition to the original sidewall.
    m.box((0.,.169,.5*(.234+crown)),(1.487,.286,crown-.233),c,.073)
    for s in (-1,1):
        if not tail:
            # Painted surrounds and bumper vent, inside the soft shoulder.
            with basis(m,s*.697,.051,.364,.26*s):
                m.box((0,0,0),(.239,.073,.147),TY,.028)
                for j in range(3):m.box((0,-.039,.032*(j-1)),(.186,.019,.009),GR,.004)
def signs(b,k,original):
    from core import pk
    from locality import buf,mat
    old=buf(original)
    v=old['p'][old['f']].mean(1)
    tags=mat(old);x,y,z=v.T
    bus=k=='bus'
    keep=(tags=='Black')&(abs(y)<.276)&(abs(x)>(5.571 if bus else 2.293))&(z>.29)&(z<.759)
    if bus:keep|=(tags=='Destination')&(abs(x)>5.58)&(z>2.3)&(z<2.83)
    if k=='hackney':keep|=(tags=='Black')&(x>.25)&(z>1.817)
    assert min((keep&(z<.75)&(x>0)).sum(),(keep&(z<.75)&(x<0)).sum())>48,(k,int(keep.sum()))
    faces=old['f'][keep]
    used,new=np.unique(faces,return_inverse=True)
    p=old['p'][used].copy()
    low=p[:,2]<1.
    plus=low&(p[:,0]>0.);minus=low&(p[:,0]<0.)
    # Live tags remain on their original tracks. Static tags retain the source type and colour.
    p[plus,0]={'bus':5.601,'hackney':2.461,'car':2.361}[k]
    p[minus,0]={'bus':-5.688,'hackney':-2.358,'car':-2.31}[k]
    if k=='hackney':p[~low,0]=.261
    if bus:
        p[(~low)&(p[:,0]>0.),0]=5.633
        p[(~low)&(p[:,0]<0.),0]=-5.727
    # Archive type is extruded in some releases. Keep planar contours only.
    f=new.reshape(-1,3);v=p[f]
    valid=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)>3.e-9
    q=dict(p=p.astype('f'),f=f[valid].astype('i'),id=np.full(valid.sum(),pk.groups['Solid'],'u1'),m=old['m'][keep][valid],
        n=old['n'][keep][valid],uv=old['uv'][keep][valid],nav=False,fabric=np.full(len(p),-42.,'f'))
    # Neither road lettering nor destination numbers are motion vertices.
    base=len(b['p'])
    for field in ('p','id','m','n','uv','fabric'):b[field]=np.concatenate((b[field],q[field]),axis=0)
    b['f']=np.vstack([b['f'],q['f']+base])
    return b
