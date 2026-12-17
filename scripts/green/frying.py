import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Upper fascia, fish device, studded lettering, menus and servery furniture for the Jubilee Gardens pitch."""
from coachwork import *
from mixed_type import layout
from shapely.ops import unary_union
def outside(m,r,x,y,z,scale,col=PAPER):
    # Stylised line drawing of a fish made from tapered curves.
    with basis(m,x,y,z,scale=(scale,scale,scale)):
        head=paths(ogee((-.158,.009),(-.081,.087),(.081,.09),(.165,.0),12),
                   ogee((.165,.0),(.082,-.081),(-.065,-.08),(-.158,-.009),12),
                   [(-.232,-.054),(-.219,.0),(-.232,.064)])
        edging(m,head,0,.0047,col)
        for a in [.026,.103]:
            thread(m,[(x,0,z)for x,z in ogee((a-.012,.042),(a-.041,.014),(a-.038,-.026),(a+.006,-.043))],.0027,col,5)
        for i in range(5):
            x=-.133+i*.025
            for z in [-.016,.011]:
                th=.011 if i else .005
                thread(m,[(x-.006,-.003,z+th),(x+.006,-.003,z),(x-.006,-.003,z-th)],.002,col,4)
        sphere(m,.111,-.005,.016,.009,.004,.01,col,7,4)
        thread(m,[(-.089,-.004,.052),(-.063,-.004,.079),(-.044,-.004,.074),(-.028,-.004,.058)],.003,col,5)
def marquee(m,label,x,y,z,w,h):
    p,f,size=layout(label,0,57,1)
    dx=w/size[0];dz=h/size[2]
    q=p*[dx,1.,dz]
    # Fuse only the front triangles. Test sign face clearance in real metres so lamps sit on the gold strokes.
    t=f[(p[f,1]<0).all(1)]
    letter=unary_union([sh.Polygon(v)for v in q[t][:,:,[0,2]]]).buffer(0)
    with m.coat('273742'):m.poly(q*[1.,.012,1.]+[x+.007,y+.018,z-.013],f,BODY)
    with m.coat(CREAM):m.poly(q*[1.,.016,1.]+[x,y+.008,z],f,BODY)
    # Medial line of each broad stroke, found from an interior grid of the extruded type.
    from scipy.ndimage import distance_transform_edt,maximum_filter
    step=.0026
    a,b=np.meshgrid(np.arange(-w*.51,w*.51,step),np.arange(-h*.6,h*.6,step))
    inside=sh.contains_xy(letter,a,b)
    dist=distance_transform_edt(inside)
    keep=(dist==maximum_filter(dist,7))&(dist*step>.0091)
    zset=np.column_stack([a[keep],b[keep],dist[keep]])
    done=[]
    for xx,zz,d in zset[np.argsort(-zset[:,2],kind='stable')]:
        if any((xx-u)**2+(zz-v)**2<.037**2 for u,v in done):continue
        done.append((xx,zz))
        bulb(m,x+xx,y-.006,z+zz,.0073,True,len(done)%69==3)
def pitch(m):
    # Scalloped sign with a central crest rising above the panel roof.
    with basis(m,-.713,-1.014,2.191):
        side=paths(ogee((0,1.309),(.201,1.307),(.241,1.166),(.316,1.107)),
                   ogee((.316,1.107),(.417,1.023),(.729,1.047),(.945,1.039)),
                   ogee((.945,1.039),(1.221,1.041),(1.254,.979),(1.33,.916)),
                   ogee((1.33,.916),(1.38,.883),(1.491,.901),(1.531,.852),6),
                   [(1.555,.769),(1.555,.055),(1.514,.02),(0,.02)])
        q=reflect(side)
        profile(m,q,.0,.085,BODY,DEEP)
        edging(m,q,-.004,.009,STEEL,6)
        rim=inset(m,q,-.01,.011,.021,BODY,BLUE)
        edging(m,rim,-.012,.004,PAPER)
        face=inset(m,q,-.016,.008,.066,BODY,'456a86')
        edging(m,face,-.021,.004,PAPER)
        line=sh.LineString(np.vstack([rim,rim[:1]]))
        for i,u in enumerate(np.arange(0,line.length-.029,.066)):
            a=line.interpolate(u)
            if a.y>.091:bulb(m,a.x,-.033,a.y,.0105,True,i==24)
        for s in [-1,1]:
            for z in [.833,.286]:
                thread(m,[(x,-.028,v)for x,v in ogee((.414*s,z),(.725*s,z-.042),(s*1.196,z+.02),(s*1.291,z-.037),15)],.003,PAPER,5)
            for z,x in [(.883,.772),(.216,1.213)]:
                curl(m,x*s,-.026,z,.042,-s,1,PAPER)
        loop(m,0,-.032,1.047,.254,.157,.005,PAPER,36,5)
        loop(m,0,-.033,1.047,.228,.133,.0035,PAPER,36,5)
        outside(m,None,.025,-.037,1.041,.897)
        for s in [-1,1]:
            outside(m,None,1.117*s,-.039,.179,.67)
            stitch(m,(s*1.468,-.036,.135),(s*1.468,-.036,.683),.004,7)
        marquee(m,'FISH & CHIPS',0,-.052,.563,2.648,.348)
        words(m,'Freshly Hand Battered',.0,-.041,.207,1.704,.157,PAPER,7)
        for x in [-1.191,-.661,.689,1.195]:
            m.tube((x,.033,.577),(x,.789,.199),.023,STEEL,9)
            m.box((x,.758,.181),(.119,.142,.027),INK,.004)
        # Articulated light hood, rain drip bead, hinge knuckles and hinged elbow braces.
        with basis(m,0,-.058,.031,.066,'x'):
            with m.coat(CREAM):m.box((0,-.227,0),(3.097,.561,.053),BODY,.018)
            m.box((0,-.231,-.027),(2.967,.423,.026),STEEL,.007)
            with m.coat(DEEP):m.box((0,-.497,-.043),(3.119,.052,.089),BODY,.01)
            for x in [-1.002,0,1.002]:m.box((x,-.31,-.045),(.856,.028,.011),'Interior light')
            for s in [-1,1]:
                m.box((s*1.486,-.224,-.033),(.025,.543,.031),INK,.007)
                m.tube((s*1.433,-.422,-.036),(s*1.433,.01,-.461),.014,STEEL,8)
                m.tube((s*1.433,-.226,-.216),(s*1.433,.01,-.461),.021,INK,9)
def menu(m,x,y,z,w,h,r,right=False):
    with basis(m,x,y,z):
        m.box((0,0,0),(w,.021,h),INK,.006)
        with m.coat(DEEP):m.box((0,-.012,0),(w-.016,.009,h-.014),BODY,.004)
        rim(m,0,-.019,0,w-.024,h-.025,.006,.004,PAPER)
        with m.coat('a43132'):
            m.box((0,-.021,h*.353),(w*.916,.006,h*.187),BODY,.002)
        words(m,'FISH & CHIPS',0,-.025,h*.359,w*.826,.053,PAPER,0)
        dishes=(['SIDES','CHIPS','MUSHY PEAS','CURRY SAUCE','TARTARE','DRINKS','LEMONADE','WATER'] if right else
              ['MENU','COD & CHIPS','FISH','CHIPS','SCAMPI','SIDES','SAUCES','DRINKS'])
        for i,a in enumerate(dishes):
            v=h*(.215-.078*i)
            if i in [0,5]:
                words(m,a,.0,-.026,v,w*.62,.031,PAPER,0)
                m.box((.0,-.022,v-.024),(w*.76,.005,.0025),PAPER)
            else:
                words(m,a,-w*.045,-.026,v,w*.683,.025,PAPER,1)
                m.box((.377*w,-.023,v),(.019,.005,.005),PAPER)
                for j in range(2):
                    m.box((r.uniform(-.021,.005),-.022,v-.021-j*.0067),(r.uniform(.12,.201),.004,.002),PAPER)
        for s in [-1,1]:stitch(m,(s*(w/2-.009),-.024,-h*.41),(s*(w/2-.009),-.024,h*.41),.0039,3)
def a_frame(m,r,x,y,turn,first):
    with basis(m,x,y,0.,turn):
        for s in [-1,1]:
            with basis(m,0,0,1.182,.157*s,'x'):
                for h in [-1,1]:
                    m.box((h*.295,0,-.578),(.028,.037,1.228),STEEL,.007)
                    m.box((h*.295,0,-1.18),(.037,.043,.046),INK,.008)
                m.box((0,0,-.463),(.592,.034,.886),JET,.005)
                if s==-1:menu(m,0.,-.028,-.462,.546,.849,r,not first)
                else:
                    with basis(m,0.,0.,0.,pi):menu(m,.0,-.028,-.462,.546,.849,r,first)
                m.box((0,-.021,-.94),(.63,.036,.043),STEEL,.007)
        m.tube((-.319,0,1.18),(.319,0,1.18),.021,INK,12)
        for s in [-1,1]:m.tube((.303*s,-.124,.469),(.303*s,.128,.469),.01,STEEL,7)
def kitchen(p,h,m,r):
    m.box((-.719,0,1.066),(2.792,1.781,.068),STEEL,.017)
    m.box((-.718,.869,1.623),(2.706,.027,1.046),STEEL,.005)
    for u in [-1.196,-.196]:
        m.box((u,.852,1.696),(.011,.019,.86),INK)
    # Panel and grille of the extraction hood.
    m.box((-.733,.586,2.016),(2.637,.579,.256),STEEL,.018)
    m.box((-.731,.288,1.982),(2.523,.038,.123),INK,.007)
    for j in range(7):m.box((-.729,.261,1.931+.017*j),(2.504,.021,.005),STEEL)
    m.box((-.71,.383,1.873),(2.432,.056,.018),'Interior light')
    for x in [-1.458,-.067]:
        warm(p,h,x,-.946,2.092,(x,-.123,1.236),95,67,(1.,.806,.593))
    for x in [-1.783,-1.141,-.496,.143]:
        m.box((x,.389,1.177),(.604,.719,.172),STEEL,.013)
        m.box((x,.359,1.265),(.553,.557,.026),INK,.007)
        m.box((x,.35,1.278),(.516,.513,.012),TEAK)
        m.tube((x,-.025,1.193),(x,-.31,1.339),.009,STEEL,8)
        m.tube((x,-.176,1.262),(x,-.346,1.359),.017,INK,8)
        for i in range(3):
            m.tube((x-.183+i*.164,.028,1.168),(x-.183+i*.164,.002,1.168),.027,JET,12,.024)
        if x<-.69:
            for k in range(42):
                with m.coat(r.choice(['ca8c48','bf8443','d1a35c','d6963c'])):
                    m.box((x+r.uniform(-.18,.18),.357+r.uniform(-.182,.17),1.295+r.uniform(-.011,.026)),(.111,.019,.017),BODY,.005,rot=rotate(r.uniform(-.93,.93),'z'))
        else:
            for k in range(4):
                with m.coat('bc8841' if k%2 else 'ae742e'):
                    sphere(m,x+r.uniform(-.091,.034),.169+k*.117,1.308,.174,.048,.029,BODY,15,8)
    # Rolled stainless counter, warm shelves and upright glazing clips.
    m.box((-.744,-1.046,1.118),(2.926,.509,.072),STEEL,.016)
    m.box((-.744,-1.302,1.131),(2.949,.026,.044),INK,.006)
    m.box((-.744,-1.321,1.132),(2.933,.014,.026),STEEL,.004)
    m.box((-1.157,-.671,1.206),(1.145,.396,.123),STEEL,.012)
    for j in range(2):
        z=1.267+.149*j
        m.box((-1.156,-.676,z),(1.132,.402,.014),STEEL,.003)
        for k in range(4):
            with basis(m,-1.568+.265*k,-.694,z+.017,.049*k):
                m.box((0,0,0),(.243,.314,.022),PAPER,.006)
                for v in [-1,1]:
                    m.box((v*.116,0,.014),(.013,.299,.032),'Rattan',.003)
                for i in range(9):
                    m.box((r.uniform(-.05,.08),r.uniform(-.076,.094),.033+r.uniform(.0,.021)),(.086,.016,.015),r.choice(['Corn','Rattan']),.004,rot=rotate(r.uniform(-.973,.91),'z'))
                with m.coat('c68534'):
                    sphere(m,-.04,.012,.055,.045,.127,.041,BODY,11,7)
    for x in [-1.721,-1.161,-.597]:
        thread(m,[(x,-.886,1.196),(x,-.886,1.491),(x,-.813,1.578),(x,-.491,1.578)],.01,STEEL,8)
    for y,z in [(-.885,1.238),(-.883,1.479),(-.817,1.579),(-.519,1.579)]:
        m.box((-1.154,y,z),(1.142,.025,.02),STEEL,.003)
    pane(m,-1.159,-.883,1.351,1.121,.244,'Balcony glass')
    with basis(m,-1.159,-.851,1.53,-.61,'x'):pane(m,0,0,0,1.114,.113,'Balcony glass')
    for x in [-1.953,.468]:
        menu(m,x,-1.066,1.646,.406,.913,r,x>.0)
        m.box((x,-1.021,1.648),(.057,.046,1.051),INK)
    # POS and condiments. No automatic illumination in the parked headlights.
    m.box((-.267,-1.008,1.19),(.236,.173,.049),INK,.014)
    m.box((-.264,-.982,1.304),(.224,.048,.207),INK,.014,rot=rotate(-.262,'x'))
    m.box((-.262,-1.011,1.317),(.19,.012,.151),'Dark glass',.004,rot=rotate(-.262,'x'))
    for i in range(4):
        x=-1.464+i*.083
        with m.coat(['80231f','bf9939','ddbd86','611715'][i]):
            lathe(m,x,-1.169,[(.022,1.157),(.034,1.163),(.034,1.282),(.027,1.303),(.016,1.323)],BODY,12,smooth=True)
        m.band(x,-1.169,1.232,.0345,.055,PAPER,13)
        m.band(x,-1.169,1.332,.017,.024,IV,12)
        m.band(x,-1.169,1.36,.011,.038,WINE,8,.003)
    for i in range(15):m.box((.088,-.959,1.158+i*.008),(.246,.209,.0087),PAPER,.0022,rot=rotate(r.uniform(-.035,.039),'z'))
