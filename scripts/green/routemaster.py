import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Local London hybrid double decker. Two stairwells, three entrances, real
glazing, round-shouldered roof & toe. Centre relative to survey track, not bbox.
The existing route blinds, adverts and number plates remain separate tracks."""
from coachline import *
from lettering import prism_xz
RED='Bus red'
def fillet(a,b,c,d,r=.052):
    return sh.box(a+r,b+r,c-r,d-r).buffer(r,quad_segs=5)
def pane(m,p,y,s,col=GL):
    # Single-thickness bonded window. Face outside without a second layer of refraction.
    from mapbox_earcut import triangulate_float64
    p=sh.orient_polygons(p)
    v=np.array(p.exterior.coords[:-1],dtype='d')
    f=triangulate_float64(v,np.array([len(v)],'u4')).reshape(-1,3).astype('i')
    t=v[f];a=t[:,1]-t[:,0];b=t[:,2]-t[:,0];rev=(a[:,0]*b[:,1]-a[:,1]*b[:,0])*s>0
    f[rev]=f[rev,::-1]
    m.poly(np.c_[v[:,0],np.full(len(v),y),v[:,1]],f,col)
def deckside(m,s):
    # Outside surface of sheet metal at y=+/-1.255.
    def solid(p,a,b,c):
        for u in sh.get_parts(p):
            if u.area>.000008:prism_xz(m,u,min(a*s,b*s),abs(b-a),c)
    def rect(x1,z1,x2,z2,y,d,col,r=.003):
        m.box(((x1+x2)*.5,s*y,(z1+z2)*.5),(x2-x1,d,z2-z1),col,r)
    def gasket(p,a,r=.009,c=RUB):
        thread(m,[(x,s*a,z)for x,z in p.exterior.coords[:-1]],r,c,6,True)
    shell=sh.box(-5.324,.262,5.272,4.259)
    for ax in sizes['bus'][:2]:
        arch=sh.union(sh.Point(ax,.488).buffer(.594,quad_segs=19),sh.box(ax-.594,0,ax+.594,.49))
        shell=sh.difference(shell,arch)
        path=[(ax+.603*cos(t),s*1.253,.488+.603*sin(t))for t in np.linspace(0,pi,41)]
        thread(m,[(ax+.603,s*1.253,.269),*path,(ax-.603,s*1.253,.269)],.022,RUB,7)
        ribbon(m,path,[(x,y*.679,z)for x,y,z in path],TY,s==1)
        rect(ax-.617,.118,ax-.582,.444,1.099,.283,RUB)
    # Upper fascia slopes into the returning staircase on the rear offside.
    band=sh.box(-5.38,2.873,5.33,4.19)
    belt=sh.box(-5.38,.994,5.33,2.289)
    if s<0:
        band=band.union(sh.Polygon([(-5.37,1.71),(-4.36,1.894),(-2.384,3.075),(-2.93,3.651),(-5.37,3.48)]))
    else:
        band=band.union(sh.Polygon([(5.326,2.005),(4.71,2.11),(2.553,3.207),(3.004,3.823),(5.326,3.823)]))
    doors=([(-5.274,-4.025),(-.343,.938),(3.737,5.131)] if s>0 else [(4.847,5.219)])
    black=sh.union(band,belt)
    for u,v in doors:
        black=black.union(sh.box(u-.058,.38,v+.058,1.281))
    black=sh.intersection(black,shell)
    openings=[]
    def light(u,v,base,high,r=.044,slide=False):
        p=fillet(u+.032,base,v-.032,high,r)
        openings.append(p)
        pane(m,p,s*1.24,s)
        gasket(p,1.249,.013,TY)
        if slide:
            rect(u+.04,high-.267,v-.04,high-.246,1.239,.033,RUB)
            x=(u+v)*.5
            rect(x-.012,high-.249,x+.012,high-.009,1.241,.037,RUB)
            rect(x-.082,high-.276,x+.083,high-.251,1.269,.032,GR)
    stations=[-5.309,-4.231,-2.816,-1.343,.083,1.527,3.028,4.308,5.249]
    for i,(u,v)in enumerate(zip(stations,stations[1:])):
        light(u,v,2.969,4.115,.056,i in [2,4,6])
    # Asymmetric sweep follows the stairs through the otherwise opaque waist.
    for i,(u,v)in enumerate(zip(stations,stations[1:])):
        if (s<0 and i<2) or (s>0 and i>5):
            def sill(x):return 2.216+.439*(5.31-abs(x))
            p=sh.Polygon(roundpath([(u+.044,sill(u+.044)),(v-.044,sill(v-.044)),(v-.044,2.981),(u+.044,2.981)],.03))
            p=p.intersection(black.buffer(-.053)).intersection(sh.box(-5.25,1.91,5.211,2.915))
            if p.geom_type=='Polygon' and p.area>.058:
                openings.append(p);pane(m,p,s*1.239,s);gasket(p,1.249)
    row=[-5.302,-4.04,-2.72,-1.414,-.36,.958,2.328,3.694,4.816,5.23] if s<0 else [-4.019,-2.741,-1.555,-.353,.952,2.193,3.722]
    for i,(u,v)in enumerate(zip(row,row[1:])):
        if any(a-.083<(u+v)*.5<b+.083 for a,b in doors):continue
        light(u,v,1.148 if any(u<j<v for j in sizes['bus'][:2])else 1.06,2.204,.052,i in [2,5])
    for u,v in doors:
        port=sh.box(u,.23,v,2.232)
        openings.append(port);gasket(port,1.25,.02)
        rect(u,.273,v,.361,1.183,.161,GR)
        rect(u,.34,v,.371,1.241,.057,'Yellow poles')
        leaves=2 if v-u>.65 else 1
        for a in range(leaves):
            w=(v-u)/leaves;x=u+(a+.5)*w
            panel=fillet(x-.499*w,.361,x+.499*w,2.227,.033)
            glass=fillet(x-.5*w+.066,.448,x+.5*w-.066,2.142,.036)
            solid(panel.difference(glass),1.182,1.237,RUB)
            pane(m,glass,s*1.215,s);gasket(glass,1.228,.009,TY)
            if leaves==2:
                rect(x-.45*w,1.028,x+.45*w,1.061,1.191,.032,GOLD)
                m.band(x+(-1 if a else 1)*w*.276,s*1.132,1.286,.016,1.034,GOLD,8)
        if leaves==2:
            rect(u,.373,v,.423,1.245,.014,RED)
    gaps=sh.union_all(openings)
    solid(shell.difference(black).difference(gaps),1.202,1.254,RED)
    solid(black.difference(gaps),1.201,1.252,TY)
    for u,v in [(-5.304,-3.986),(-2.724,-.376),(.977,2.042),(3.288,3.703)]:
        if (s>0 and u<-5.):continue
        rect(u,.267,v,.321,1.251,.029,RUB)
        rect(u,.325,v,.337,1.253,.015,NI)
        for f in (0.,.744):
            x=u+.043+f*(v-u)
            rect(x,.55,x+.105,.589,1.262,.028,TURN,.009)
    for x in [-2.587,-.6,1.824,3.492]:
        rect(x,.354,x+.009,.985,1.255,.006,GR,.001)
    if s<0:
        for i in range(9):rect(-5.256,.411+i*.059,-4.078,.44+i*.059,1.263,.015,TY,.004)
    # Low-profile illuminated offside advertising case, keep the original text visible.
    rect(-3.966,2.337,-.511,2.847,1.264,.031,RUB,.012)
    rect(-3.933,2.354,-.541,2.829,1.286,.024,'Ivory',.011)
    for x in np.arange(-3.811,-.571,.749):
        for z in (2.347,2.831):m.tube((x,s*1.277,z),(x,s*1.298,z),.007,NI,6)
    # Fleet roundel on the waist.
    x=1.594;z=.734
    with basis(m,x,s*1.265,z,pi if s>0 else 0.):
        loop(m,0,0,0,.163,.163,.026,'Ivory',24,6)
        m.box((0,-.043,0),(.484,.018,.082),'Ivory',.006)
        for sign in [-1,1]:
            m.box((sign*.118,-.055,0),(.155,.008,.016),RED,.003)

def ends(m,sg):
    front=sg>0
    length=5.273 if front else 5.325
    bulge=.331 if front else .353
    with endface(m,length*sg,sg):
        # Station sweep across face. The upper deck leans back, toe protrudes.
        def offset(z):
            return float(np.interp(z,[.264,.39,.714,1.096,2.29,2.65,3.616,4.272,4.373],[-.042,-.01,0.,-.003,-.021,-.029,-.07,-.141,-.197]))
        def norm(x):
            return np.sqrt(max(0.,1.-pow(abs(x)/1.255,6)))
        def shell(x,z,y=0.):
            return (x,-y-(bulge+offset(z))*norm(x),z)
        def panel(l,r,b,t,col,d=0.,n=18):
            xx=list(np.linspace(l,r,n+1))
            zz=sorted(set([b,t]+[a for a in [.39,.714,1.096,2.29,2.65,3.616,4.272]if b<a<t]))
            weave(m,[[shell(x,z,d)for x in xx] for z in zz],col,False)
        def band(b,t,c,d=0.):
            panel(-1.255,1.255,b,t,c,d,36)
        band(.26,.414,RUB);band(.406,.465,RED,.016);band(.46,.544,RED)
        band(.535,.914,RED);band(.914,.975,RED,.009)
        band(.975,2.34,GL if front else TY);band(2.34,2.841,TY)
        band(2.841,4.129,GL);band(4.129,4.218,TY)
        band(4.218,4.305,RED)
        for s in (-1,1):
            for b,t in [(.945,2.345),(2.836,4.132)]:
                panel(*sorted([s*1.16,s*1.255]),b,t,TY,.012)
                wire(m,[shell(s*1.152,z,.016)for z in np.linspace(b,t,7)],.022,RUB,7,1)
            strip=[(s*.634,.511),(s*.736,.51),(s*1.053,.549),(s*1.162,.712),(s*1.132,.948),(s*1.053,.979),(s*.824,.891),(s*.688,.793)]
            pts=roundpath(strip,.055,n=6)
            under=np.array([shell(x,z,.017)for x,z in pts])
            centre=np.mean(under,axis=0);centre[1]-=.042
            n=len(pts)
            m.poly(np.vstack([under,centre]),np.array([[n,i,(i+1)%n]for i in range(n)],'i'),TY)
            thread(m,under,.019,RUB,7,True)
            for j,(x,z,r) in enumerate([(.782,.658,.073),(.952,.726,.092),(1.05,.861,.048)]):
                x,y,z=shell(x*s,z,.048)
                m.tube((x,y+.016,z),(x,y-.026,z),r+.012,NI,16,r+.004)
                sphere(m,x,y-.029,z,r,.022,r,(TURN if j==2 else LED if front else TAIL),18,7)
            x,y,z=shell(s*.993,4.231,.018)
            m.box((x,y,z),(.131,.032,.039),LED if front else TAIL,.012)
        for z in (.957,2.328,2.83,4.135,4.252):
            thread(m,[shell(a,z,.008)for a in np.linspace(-1.255,1.255,44)],.017,TY if z<4.2 else RED,7)
        # Recessed amber blinds and the pre-existing live route lettering.
        panel(-1.143,1.143,2.341,2.733,TY,.009)
        bx=-.332 if front else -.386
        m.box((0,bx+.055,2.514),(2.064,.096,.405),RUB,.035)
        m.box((0,bx+.005,2.514),(2.015,.013,.337),TY,.006)
        if front:
            for x in (-.381,.713):
                def w(a,b,d):return shell(x+a,1.024+b,d)
                wire(m,[w(0.,0.,.021),w(.05,.048,.04),w(-.128,.21,.042),w(-.142,.242,.044)],.012,TY,7,2)
                wire(m,[w(-.593,.263,.047),w(-.142,.242,.047),w(.295,.238,.047)],.013,RUB,7,4)
            for s in (-1,1):
                wire(m,[(s*.986,-.233,2.79),(s*1.355,-.365,2.781),(s*1.52,-.399,2.695),(s*1.556,-.393,2.449)],.028,TY,9,3)
                m.box((s*1.549,-.387,2.242),(.204,.124,.44),RUB,.047)
                m.box((s*1.549,-.313,2.24),(.181,.029,.401),NI,.012)
            m.box((0.,-.337,.737),(.57,.016,.134),TY,.008)
            for z in (.688,.715,.742,.769):
                m.box((0.,-.351,z),(.526,.012,.009),GR,.004)
        else:
            for i in range(14):
                m.box((0.,-.342,1.123+i*.077),(1.977,.026,.033),GR,.011)
            m.box((0.,-.373,.804),(1.416,.018,.082),TY,.006)
            m.box((0.,-.387,.81),(1.31,.017,.047),TAIL,.004)
        plate(m,0,-.291 if front else -.326,.52,not front)
def upper(m):
    # A continuous translucent roof edge above both curved screens.
    def roof(x):
        return [(x,1.255*cos(a),4.258+.206*sin(a))for a in np.linspace(0,pi,33)]
    weave(m,[roof(x)for x in [-5.324,-5.2,4.9,5.272]],RED,False,True)
    for x,s in [(-5.324,-1),(5.272,1)]:
        ends=[(x+s*.231*(1.-abs(y/1.255)**6)**.5,y,4.268)for a,y,b in roof(x)]
        ribbon(m,roof(x),ends,RED,s>0)
    for a in (-2.993,.718):
        m.box((a,0.,4.453),(.698,.876,.103),GR,.042)
        m.box((a,0.,4.504),(.625,.825,.022),'Car white',.01)
    for s in (-1,1):m.box((-.02,1.25*s,4.253),(10.605,.041,.051),RED,.015)
def inside(m):
    m.box((-.022,0,.316),(10.567,1.597,.157),RUB,.031)
    m.box((-.024,0,2.591),(10.821,2.35,.16),TY,.031)
    m.box((-.024,0,4.245),(10.466,2.34,.073),GR,.013)
    for s in (-1,1):
        m.box((-.021,s*.763,4.184),(10.022,.068,.023),'Ivory',.007)
        m.box((-.021,s*.763,2.398),(10.022,.068,.023),'Ivory',.007)
        for ax in sizes['bus'][:2]:
            m.box((ax,s*.991,1.099),(1.157,.411,.092),TY,.036)
        for x in [-4.926,-2.566,-.518,1.104,3.541]:
            for z in (.399,2.672):
                m.band(x,s*.463,z+(.7715 if z>1 else .9945),.018,1.543 if z>1 else 1.989,GOLD,7)
        m.tube((-5.,s*.461,2.242),(4.817,s*.461,2.242),.021,GOLD,7)
        for upperdeck in (False,True):
            if upperdeck:columns=np.arange(-4.765,4.613,.741)
            elif s<0:columns=[-2.346,-1.608,-.87,-.132,.606,1.344]
            else:columns=[-2.431,-1.673,-.915,1.461]
            for j,x in enumerate(columns):
                if upperdeck and ((s<0 and x<-3.2) or (s>0 and x>2.74)):continue
                z=3.047 if upperdeck else .84
                m.box((x,s*.789,z-.058),(.418,.781,.081),FAB)
                m.box((x-.181,s*.789,z+.25),(.057,.762,.57),TY)
                for y in (s*.597,s*.985):
                    m.box((x-.135,y,z+.239),(.071,.324,.501),FAB)
                    m.box((x-.178,y,z+.538),(.08,.329,.045),GOLD,.013)
    m.box((4.54,-.741,.673),(1.273,.975,.636),TY,.038)
    seat(m,4.178,-.719,1.074,.48,FAB,.57)
    cockpit(m,4.75,-.713,1.34,.209)
    m.box((4.994,-.604,.991),(.491,1.061,.322),TY,.045)
    for s in (-1,1):
        for j in range(10):
            x=s*(4.97-j*.198)
            m.box((x,s*.831,.505+j*.215),(.211,.568,.135),GR)
        m.tube((s*4.871,s*.481,1.265),(s*3.08,s*.481,3.227),.021,GOLD,8)
def deck(wheels=False):
    m=Surface()
    for s in (-1,1):
        deckside(m,s);ends(m,s)
    upper(m);inside(m)
    if wheels:
        for x in sizes['bus'][:2]:
            with basis(m,x,0.,.504):wheelset(m,'bus')
    return m
if __name__=='__main__':
    b=deck(True).block();print(len(b['p']),len(b['f']),np.unique(b['id']))
    print(np.round(b['p'].min(0),3),np.round(b['p'].max(0),3))
