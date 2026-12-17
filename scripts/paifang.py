"""Wardour Street paifang, London.
Survey anchor OSM n4189248446. Height 15m from FM Conway. Four-sided
pitched and swept roof sections, glazed roll tiles, stepped bracket sets,
enamel beams, double-faced lettering. Decoration is an interpretation of
the dated photographs. No photography is assigned to a surface.
"""
from pathlib import Path
import sys,math,collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wardour import type0,disc,lantern,basis,Module,relief,sphere,pi,cos,sin,rotate,np
import streets,pack as pk,levels as lv,terraces as x
from address_book import A,load
from craft import profile_poly
BLUE='Paifang blue';SEA='Paifang ultramarine';GREEN='Paifang jade';MINT='Paifang glaze'
RED='Paifang cinnabar';GOLD='Paifang gilt';OCHRE='Paifang tile';EDGE='Paifang lip'
WHITE='Paifang enamel';INK='Paifang black'
PHOTOS=[192812709,192948505,201913757,147159517,82878303,148896699,126765595]
I=40818
REF='https://www.fmconway.co.uk/news-and-media/case-studies/gateway-to-chinatown'
PILLAR=3.971
BASE=1.978
UNDER=7.124
def shape(m,xx,y0,xz,z0,dy,colour):
    profile_poly(m,[(xx+x,z0+z)for x,z in xz],y0,dy,colour)
def medal(m,x,y,z,r,colour=GOLD,fancy=False):
    disc(m,x,y,z,r,BLUE,.021,21)
    m.arc(x,y-.014,z,r,r,0,2*pi,.014,colour,22,6)
    for j in range(5):
        a=j*2*pi/5.
        u=x+cos(a)*r*.413;v=z+sin(a)*r*.413
        m.arc(u,y-.022,v,r*.316,r*.316,a-2.15,a+2.15,.012,colour,10,5)
        if fancy:
            a+=.605
            disc(m,x+cos(a)*r*.788,y-.023,z+sin(a)*r*.788,.023,'Civic cream',.018,8)
    disc(m,x,y-.035,z,.157*r,GOLD,.031,11)
def zigzag(m,x,y,z,l,radius,colour,bar=.026):
    s=radius*.523;h=radius
    points=[(0,h),(-s,h*.56),(0.,0.),(-s,-h*.56),(0.,-h)]
    for k in range(l):
        relief(m,[(x+dx+.062*k,y,z+dz) for dx,dz in points],bar,colour if k%2==0 else WHITE,6)
def foliate(m,x,y,z,w,h):
    # Symmetrical openwork: eight curled enamel leaves around a central bud.
    for j in range(8):
        a=pi*.25*j
        colour=MINT if j%2 else GREEN
        rx=w*.304;rz=h*.303
        pts=[(x+rx*(.64+.41*cos(t))*cos(a)-.167*w*sin(t)*sin(a),
              y-.012+.017*math.cos(t),
              z+rz*(.683+.483*cos(t))*sin(a)+.145*h*sin(t)*cos(a))for t in np.linspace(-pi,pi,15)]
        relief(m,pts,.034,colour,7)
        if j%2==0:relief(m,[(u,y0-.032,v)for u,y0,v in pts],.009,GOLD,5)
    disc(m,x,y-.054,z,.083,GOLD,.141,12)
    disc(m,x,y-.066,z,.055,RED,.032,11)
def meander(m,x,y,z,w,h):
    # A fine inlaid pair of sinuous figures with forked tails, whiskers,
    # gilded spines and pearl. Gold and jade never share coplanar triangles.
    disc(m,x,y-.023,z,h*.206,'Cafe gold',.021,18)
    for side in (-1.,1.):
        points=[]
        for j,t in enumerate(np.linspace(0.,1.,36)):
            u=x+side*w*(.072+.384*t)
            v=z+h*(.061+.208*math.cos(t*3.35*pi+.585))
            points.append((u,y-.018,v))
            if 6<j<33 and not j%3:
                m.tube((u,y-.018,v),(u-.047*side,y-.013,v+h*.156),.014,GOLD,6,.003)
        relief(m,points,.027,GOLD,7)
        relief(m,[(a,b-.013,c-.039)for a,b,c in points],.011,WHITE,5)
        u,b,v=points[0]
        disc(m,u,b-.028,v,.059,GOLD,.038,10)
        disc(m,u-.014*side,b-.042,v+.017,.012,INK,.025,9)
        for s in(-1,1):
            relief(m,[(u,b,v+.016),(u+side*.081,b-.022,v+s*.086),(u+side*.157,b-.017,v+s*.109)],.012,GOLD,6)
def beam_face(m,at,z,flip=False):
    w=8.943
    m.box((0,at,z),(w,.095,.741),BLUE,.017)
    for sign in (-1,1):
        for delta,shade,h in ((.361,GOLD,.017),(.31,GREEN,.065),(.267,WHITE,.015)):
            m.box((0,at-.062,z+sign*delta),(w-.038,.046,h),shade,.004)
        x=sign*1.826
        with basis(m,x,at-.092,z,0. if sign>0 else pi,'y'):
            zigzag(m,-.218,0.,0.,4,.314,MINT,.013)
        for center in (2.475,3.721):
            x=sign*center
            m.box((x,at-.066,z),(.794,.064,.667),GREEN if flip else SEA,.012)
            m.frame(x,at-.118,z,.784,.673,.029,.039,MINT,.005)
            medal(m,x,at-.136,z,.264,GOLD,True)
    m.box((0,at-.084,z),(3.164,.048,.516),GREEN if not flip else BLUE,.014)
    m.frame(0,at-.122,z,3.129,.491,.022,.027,GOLD,.005)
    meander(m,0.,at-.145,z,2.966,.429)
def main_face(m,rear):
    at=-.337
    for side in (-1,1):
        u=PILLAR*side
        # Read independently from the north and south photographs.
        inscription=(('氣通華埠生財惟奮鬥神州富樂現清明','福蔭英倫騰達可安居政教興和隨聖道') if rear else
                     ('盛世中華日月同輝千載續文脈','四海太平天人共享萬代振金聲'))[int(side>0)]
        ink,back=(INK,GOLD) if rear else (GOLD,INK)
        m.box((u,at,4.573),(.447,.088,4.37),back,.012)
        for j,c in enumerate(inscription):
            type0(m,c,u,at-.073,6.558-j*3.986/(len(inscription)-1),.311,min(.257,3.48/len(inscription)),ink,8,14,.024)
        m.box((u,at,8.257),(.607,.163,2.265),GREEN,.028)
        for d,tone in [(.0,BLUE),(.055,GOLD),(.099,MINT)]:
            m.frame(u,at-.092-d*.2,8.264,.577-d*2.,2.181-d*2.5,.023,.038,tone,.004)
        for z in [7.62,8.249,8.874]:medal(m,u,at-.121,z,.187,GOLD)
        # Gilded cloud brackets spring from the two posts.
        s=-side
        origin=u+s*.294
        outline=[(0.,0.),(1.466*s,0.),(1.314*s,-.188),(1.143*s,-.131),(.717*s,-.308),(.536*s,-.522),(.254*s,-.456),(.197*s,-.721),(0.,-.761)]
        shape(m,origin,-.242,outline,7.25,.419,BLUE)
        relief(m,[(origin+xx,-.276,7.261+zz)for xx,zz in outline],.027,GOLD,7)
        m.arc(origin+s*.646,-.264,7.043,.166,.178,0.,1.82*pi,.029,GREEN,16,6)
        m.box((origin+s*.304,-.251,6.754),(.543,.254,.413),RED,.012)
        m.frame(origin+s*.304,-.416,6.754,.5,.37,.036,.051,GOLD,.006)
        # Outer bridle ring and tie rods seen hanging below the eaves.
        for j in (-1,1):
            x=u+j*.149
            m.tube((x,-.941,10.527),(x,-.641,7.984),.016,'Bronze',9)
            m.arc(x,-.648,7.946,.053,.063,-.33,2*pi,.016,'Bronze',18,6)
    beam_face(m,at,7.496)
    beam_face(m,at,8.917,True)
    for j in range(7):
        x=(j-3.)*.93
        m.frame(x,at+.01,8.202,.879,.718,.045,.256,'Burgundy',.009)
        m.frame(x,at-.133,8.202,.79,.633,.021,.024,GOLD,.004)
        foliate(m,x,at-.137,8.204,.744,.571)
    for edge in (-1.,1.):
        for j in range(4):m.box((edge*(j+.5)*.93,at-.132,8.195),(.061,.141,.719),RED,.007)
    # Double-sided central framed tablet with two distinct inscriptions.
    m.box((.0,at,10.242),(3.911,.132,2.221),BLUE,.047)
    for j,(t,d,c) in enumerate([(.094,.082,MINT),(.054,.171,RED),(.031,.261,GOLD),(.106,.353,SEA),(.019,.465,GOLD)]):
        m.frame(0.,at-.116-.011*j,10.233,4.001-d,2.322-d,t,.066,c,.009)
    m.box((0.,at-.067,10.231),(3.561,.145,1.843),WHITE,.027)
    for k,c in enumerate('英倫呈祥'if rear else '中國太平'):
        type0(m,c,(k-1.5)*.789,at-.208,10.226,.632,.727,GOLD,8,25,.054)
    for s in(-1,1):
        x=1.873*s
        m.box((x,-.386,10.456),(.227,.198,2.77),BLUE,.018)
        for j in range(7):
            z=9.51+j*.301
            m.arc(x,-.497,z,.078,.115,.25,5.713,.012,GOLD,9,6)
            disc(m,x,-.52,z,.031,MINT,.021,9)
        for j in range(15):
            u=(j-7)*.216
            m.arc(u,-.52,10.242+s*1.028,.119,.072,.05,pi*1.125,.012,GOLD,9,5)
    m.box((0.,at,11.692),(3.827,.161,.656),GREEN,.011)
    for j in(-1.,1.):
        m.box((0.,-.454,11.692+.306*j),(3.933,.085,.05),SEA,.008)
        zigzag(m,j*1.019-.086,-.443,11.692,4,.297,GOLD,.014)
    meander(m,0.,-.43,11.691,1.508,.601)
def dou(m,x,y,z,r,depth):
    # A bracket set assembled from bearing blocks, crosspieces,
    # stepped arms, bird's-mouth ends and gilt slip mouldings.
    for k in range(4):
        u=(k+1)*.221
        dh=z+k*.198
        span=r*(.76+u*.44)
        reach=depth*(.302+.175*k)
        m.box((x,y,dh),(span,.185,.124),GREEN if k%2 else BLUE,.021)
        m.box((x,y,dh+.023),(.126,2*reach,.111),BLUE if k%2 else GREEN,.014)
        for sg in (-1.,1.):
            m.box((x+span*.441*sg,y,dh+.077),(.146,.174,.109),RED,.017)
            v=y+sg*(reach-.024)
            m.box((x,v,dh+.109),(.203,.199,.132),MINT,.025)
            m.box((x,v,dh+.077),(.228,.203,.021),GOLD,.003)
            m.box((x,v,dh+.038),(.206,.217,.03),BLUE,.004)
            if k>0:
                m.box((x,v,dh+.118),(span*.872,.176,.123),GREEN if k%2 else BLUE,.014)
                for side in (-1.,1.):
                    m.box((x+side*span*.366,v,dh+.181),(.129,.154,.092),MINT,.015)
                m.box((x,v+sg*.084,dh+.102),(span*.848,.022,.014),GOLD,.002)
def finial(m,x,y,z,sg,scale=1.):
    # Abstracted terra-cotta silhouettes and a swept tail at each gable.
    with basis(m,x,y,z,pi if sg<0 else 0.,scale=(scale,scale,scale)):
        sphere(m,-.054,.0,.174,.173,.115,.163,OCHRE,13,7)
        path=[(-.179,0.,.072),(-.287,.0,.144),(-.428,.0,.289),(-.361,.0,.42),(-.289,.0,.419),(-.264,.0,.318)]
        relief(m,path,.06,OCHRE,8)
        sphere(m,.066,.0,.342,.111,.127,.126,OCHRE,11,7)
        sphere(m,.153,.0,.325,.127,.091,.081,EDGE,9,5)
        for s in (-1,1):
            m.tube((.054,.051*s,.387),(.009,.067*s,.52),.042,OCHRE,8,.006)
            sphere(m,.134,.103*s,.376,.021,.019,.022,GOLD,8,5)
            m.arc(-.112,.081*s,.152,.162,.158,-.2,1.3*pi,.019,GOLD,14,6)
        for k in range(3):m.tube((-.047-.066*k,0.,.266),(-.062-.091*k,0.,.348),.039,OCHRE,7,.006)
def roof(m,x,z,width,reach,rise,main=False):
    # Each half-surface sweeps up toward two distinct hip finials.
    # Tile procession follows the curve. It is rounded in cross-section
    # with actual exposed circular caps at the lower edge.
    half=width*.5
    hip=1.27 if main else .889
    edgeSpan=half-hip
    def coord(s,t):
        a=half-hip*(1.-t)
        return np.asarray([x+s*a,t*reach,z+rise*(1.-t)**1.73+abs(s)**5*(.151+.361*t*t)],'d')
    def surface_strip(a,b,wid,material):
        m.tube(a,b,wid,material,9)
    def quad(A,B,C,D,paint):
        q=np.array([A,B,C,D])
        tri=np.array([(0,1,2),(2,3,0)],dtype='i')
        mask=np.linalg.norm(np.cross(q[tri[:,1]]-q[tri[:,0]],q[tri[:,2]]-q[tri[:,0]]),axis=1)>1.e-8
        if mask.any():m.poly(q,tri[mask],paint)
    def cap(q,r):
        # circular flower stamped on the end of every outer tile
        m.tube(q,q+[0,.054,-.011],r,OCHRE,12)
        m.tube(q+[0,.052,-.011],q+[0,.064,-.013],r*.648,EDGE,11)
        m.tube(q+[0,.063,-.013],q+[0,.074,-.014],r*.343,GOLD,9)
    count=max(9,round(width/.198))
    for rev in (False,True):
        with basis(m,x,0.,0.,pi if rev else 0.):
            # Return local coordinates to the original roof centre.
            with basis(m,-x):
                for j in range(count):
                    s0=2*j/count-1.;s1=s0+2./count
                    u=(s0+s1)*.5
                    for k in range(7):
                        t0=k/7.;t1=t0+1/7.
                        A=coord(s0,t0);B=coord(s1,t0);C=coord(s1,t1);D=coord(s0,t1)
                        quad(A,B,C,D,OCHRE if j%4 else EDGE)
                        quad(D-[0,0,.085],C-[0,0,.085],B-[0,0,.085],A-[0,0,.085],GREEN if j%2 else BLUE)
                        q0=coord(u,t0);q1=coord(u,t1)
                        m.tube(q0,q1,.055+.027*(t0+t1)/2,OCHRE,10,.052+.027*t1)
                        if k%2:
                            m.tube(q1-.079*(q1-q0),q1,.06+.026*t1,EDGE,9)
                        if k>3:
                            m.tube(q0-[0,0,.097],q1-[0,0,.097],.047,RED,8)
                    q=coord(u,1.)
                    cap(q,.089)
                    m.tube(q-[0,.044,.112],q+[0,.021,-.107],.049,GOLD,8)
                    m.tube(coord(s0,1.)-[0,.061,.073],coord(s1,1.)-[0,.061,.073],.073,RED,8)
                for s in (-1.,1.):
                    # Return hip is filled between the crest and long eaves.
                    start=coord(s,0.)
                    for k in range(7):
                        end=coord(s,(k+1)/7.)
                        a=coord(s,k/7.)
                        b=end.copy();b[1]=0.;b[2]-=.096*(k+1)/7.
                        p=a.copy();p[1]=0.;p[2]-=.096*k/7.
                        if s>0:quad(p,b,end,a,EDGE)
                        else:quad(p,a,end,b,EDGE)
                        m.tube(a+[0,0,.078],end+[0,0,.078],.082,OCHRE,11)
                        m.tube(b,end,.072,OCHRE,8)
                    end=coord(s,1.)
                    m.tube(start-[0,0,.16],end-[0,0,.227],.127,'Burgundy',10)
                    finial(m,end[0]-.102*s,end[1]-.039,end[2]+.071,s,.538)
                    for k in range(4):
                        p=coord(s,.478+.121*k)
                        finial(m,p[0],p[1],p[2]+.159,s,.319)
    m.box((x,.0,z+.051),(width-.45,reach*1.427,.223),BLUE,.032)
    m.box((x,.0,z-.051),(width-.515,reach*1.432,.163),GREEN,.032)
    n=8 if main else 5
    for k in range(n):
        u=x+(k+.5-n*.5)*(width-.448)/n
        dou(m,u,.0,z-.937,(width-.572)/n,reach*.887)
    m.box((x,0.,z+rise),(2*edgeSpan+.024,.231,.221),EDGE,.032)
    m.box((x,0.,z+rise+.084),(2*edgeSpan-.028,.273,.049),OCHRE,.015)
    m.tube((x-edgeSpan,0.,z+rise+.132),(x+edgeSpan,0.,z+rise+.132),.068,OCHRE,13)
    for sg in (-1,1):
        finial(m,x+sg*edgeSpan,0.,z+rise+.167,sg,1.14 if main else .943)
def paifang():
    m=Module()
    for sg in (-1,1):
        x0=sg*PILLAR
        m.box((x0,0,BASE*.5-.149),(1.023,1.069,BASE+.298),'Aberdeen granite',.059)
        for z,width,h in [(.067,1.15,.206),(.609,1.137,.134),(.718,1.191,.074),(.844,1.136,.216),(1.822,1.143,.347)]:
            m.box((x0,0,z),(width,width+.063,h),'Scott granite' if z<.744 else 'Granite',.029)
        for j in range(12):
            for s in (-1.,1.):
                u=x0+.082*(j-5.5)
                m.box((u,s*.582,1.283),(.048,.086,.606),'Granite',.019)
        m.box((x0,0.,5.716),(.594,.609,7.834),RED,.039)
        for z,h,tone in [(1.993,.114,RED),(6.98,.092,WHITE),(7.033,.069,GREEN),(7.163,.161,MINT),(9.253,.133,GREEN),(9.42,.173,BLUE)]:
            m.box((x0,0.,z),(.677,.699,h),tone,.014)
    for z,w,h,material in [(7.497,8.775,.722,BLUE),(8.908,8.735,.726,GREEN),(11.65,4.167,.657,BLUE)]:
        m.box((0.,0.,z),(w,.67,h),material,.036)
    m.box((.0,.0,10.278),(3.899,.679,2.333),RED,.043)
    for j in range(8):
        m.box(((j-3.5)*.93,0.,8.191),(.08,.733,.788),RED,.013)
    for j in range(2):
        with basis(m,ang=j*pi):main_face(m,j==1)
    for sg in (-1,1):
        roof(m,sg*3.764,10.316,4.399,1.231,.972)
    roof(m,.0,12.978,7.391,1.616,1.262,True)
    return m
def line(m,a,b,shade):
    sag=1.086
    def mark(t):
        p=a*(1.-t)+b*t
        p[2]-=sag*t*(1.-t)*4.
        return p
    pts=[mark(u)for u in np.linspace(0.,1.,27)]
    relief(m,pts,.012,shade,6)
    return mark
def positioning():
    row=load(A/'soho_monuments.json')['n4189248446']
    p=np.array(row[1][0],'d')
    delta=p-x.p[I];along=float(delta@x.t[I]);side=float(delta@x.norm[I])
    assert abs(side-7.675)<.01
    z=float(lv.grade(p)+5.167)
    return p,float(np.arctan2(x.norm[I,1],x.norm[I,0])),z,along,side
def world(xy,z,angle):
    return np.array([xy[0],xy[1],z,0.,0.,angle,1.,1.,1.])
def key(xy,tier):return tuple(map(int,np.floor(xy/pk.sector_size(tier))))
def component(title,q,pose,tier,origin,proxy=True):
    xy=pose[0,:2]
    tf=pk.placements(pose).tolist()
    models=streets.simple_mesh(q,'Proto',tier=='Blocks')
    if proxy:
        raw=pk.choose(q,np.flatnonzero(pk.simplifier(q,'Monument')),np.zeros(3),True)
        mid=pk.binary(pk.cluster(raw,.097),'Proxy',False,False,True)
    else:mid=''
    for j,(mesh,kind) in enumerate(models):
        pk.add(tier,key(xy,tier),title,mesh,tf,'Photographic street survey',proxy=mid if j==0 else '',rawid=origin)
    return [p[0]for p in models]
def obstacles(q,pose,name,key0):
    nav=dict(p=q['p'],f=q['f'],nav=True,id=np.full(len(q['f']),pk.groups['Walk'],'u1'))
    mesh=pk.binary(nav,'Tile',False,False)
    pk.add('Walk',key(pose[0,:2],'Walk'),name,mesh,pk.placements(pose).tolist(),'Photographic street survey',rawid=key0)
def entry(w):
    p,ang,z,along,offset=positioning()
    tf=world(p,z,ang)[None]
    mesh=paifang().block()
    mid=component('Wardour Street • south gate',mesh,tf,'Blocks','n4189248446')
    col=Module()
    for sign in(-1,1):
        u=sign*PILLAR
        col.box((u,0,.841),(1.144,1.196,2.371),'Granite')
        col.box((u,0,4.583),(.642,.727,5.327),RED)
    obstacles(col.block(),tf,'Wardour Street gate stone bases','n4189248446')
    for k in PHOTOS:
        src=load(streets.SOURCE/('C%d.json'%k))
        w.photos.append(dict(site='Chinatown paifang',i=I,label='C'+str(k),author=src['author'],date=src['date'],
                  url=src['link'],license=src['license'],licenseURL=src['licenseURL']))
    m=Module();wires=[];poses=[[],[]]
    # Endpoints meet the measured opposing frontage lines. The lighting
    # festoons are temporary. Recreate the May 2026 spacing and sag.
    for j,(a,b,far) in enumerate([(30.8,36.89,12.47),(35.38,39.04,12.52),(39.522,40.12,12.478),
            (43.36,45.84,12.32),(47.532,49.61,12.264),(51.015,51.87,12.221),(54.121,54.827,12.306),
            (57.391,57.554,12.279),(60.233,60.221,12.129),(63.787,64.33,12.318),(67.44,67.331,12.389),
            (70.66,71.161,12.531),(73.628,71.219,12.419),(77.124,71.094,12.459),(80.71,71.187,12.355)]):
        if getattr(w,'enable_corners',False):
            # Both actual masonry endpoints, not a fixed street width.
            if j==0:b=38.732
            if j==1:b=39.49
            found=None
            for wall in (80062,80061,42863,80066,80070,80074,79997,79996,79995,80001):
                s0=(x.p[wall]-x.p[I])@x.t[I]
                da=x.t[wall]@x.t[I]
                along0=(b-s0)/da
                if not 0.<=along0<=x.L[wall]:continue
                found=wall
                far=float((x.pos(wall,along0,-.044)-x.p[I])@x.norm[I])
                break
            assert found is not None,(a,b,far)
        v0=x.pos(I,a,.093);v1=x.pos(I,b,far)
        z0=5.156+lv.grade(v0)+6.733+.364*cos(.95*j)
        z1=5.156+lv.grade(v1)+6.735+.311*sin(.963*j)
        A=np.array([.093-offset,a-along,z0-z])
        B=np.array([far-offset,b-along,z1-z])
        if getattr(w,'enable_corners',False):
            for t0,side in ((A,1.),(B,-1.)):
                m.tube(t0-[.133*side,0,0],t0+[.181*side,0.,0.],.033,'Tarred iron',9)
                m.tube(t0+[.125*side,0.,0.],t0+[.135*side,0.,0.],.088,'Bronze',14)
        mark=line(m,A,B,'Tarred iron')
        count=int(np.linalg.norm(A-B)/(.677 if j<4 else .609))
        wires.append((a,b,far,count))
        for i in range(count):
            s=(i+.5)/count
            q=mark(s)
            drop=.093+.07*(.5+.5*math.cos(1.137*(j+3*i)))
            m.tube(q,q-[0.,0.,drop],.006,GOLD,6)
            xy=p+x.norm[I]*q[0]+x.t[I]*q[1]
            zz=z+q[2]-.261-drop
            pose=world(xy,zz,ang+.22*math.sin(j+i*.377))
            poses[(i+j)%2].append(pose)
    wire=component('Catenaries • Wardour',m.block(),tf,'Street','C192948515',False)
    for k,rows in enumerate(poses):
        m=Module()
        lantern(m,0,0,0,.211,'Lantern silk','福' if not k else '')
        for s in (-1,1):
            disc(m,.006*s,.176,.0,.061,'Lantern gold',.027,11)
        component('Silk lanterns • Wardour',m.block(),np.array(rows),'Street','C192948515',False)
    w.stats['paifangTriangles']=len(mesh['f'])
    w.stats['lanterns']=sum(len(t)for t in poses)
    pk.write(pk.root/'wardour_gate.json',dict(heightEvidence=REF,height_m=float(mesh['p'][:,2].max()),
         east_north=p.tolist(),z=z,normal_angle=ang,models=mid,fixtures=wires,photoIDs=PHOTOS,
         note='Position and height documented. Eaves, brackets and decorations interpreted from dated public photographs. Temporary May 2026 lanterns.'),True)
def lights():
    p,ang,z,u,d=positioning()
    for sy in (-1.,1.):
        for sd in (-1.,1.):
            x.fixture(I,u+sy*1.41,z+9.82,d+sd*2.742,'Paifang • sign wash',634,7.21,True,True)
    for u0 in np.arange(34.,78.,5.88):
        x.fixture(I,u0,x.grade(I,u0)+4.787,6.381,'Wardour • silk lanterns',261,6.144,True,True)
