import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Short wheelbase catering van, reunited panels and formed metal, metres.
Based on the Queen's Walk survey. The vehicle is parked; keep it independent of road traffic."""
from fairwork import *
from tyres import wheel,sleeve,arch
from contextlib import contextmanager
from scipy.interpolate import PchipInterpolator
from shapely import affinity
from math import acos
BODY='Bridge blue'
BLUE='4d7e9d'
DEEP='25465c'
LIGHT='6890a4'
CREAM='e3dcc6'
TYRE='Black label'
@contextmanager
def side(m,s):
    with basis(m,0.,0.,0.,pi if s==1 else 0.):
        yield -s
def roundpath(points,r,n=6):
    p=sh.Polygon(points).buffer(-r,quad_segs=n).buffer(r,quad_segs=n)
    assert p.is_valid and p.area>.00001
    return list(p.exterior.coords)[:-1]
def window(m,pts,yp,r=.052,bar=0.):
    outer=roundpath(pts,r)
    poly=sh.Polygon(outer)
    gap=poly.buffer(-.024)
    prism_xz(m,poly.difference(gap),yp,.037,JET)
    edging(m,outer,yp-.006,.0067,STEEL)
    # The rubber bead sits proud of the glass. Single pane with no coincident rear face.
    q=list(gap.exterior.coords)[:-1]
    edging(m,q,yp-.003,.0087,INK)
    if not sh.is_ccw(gap.exterior):q=q[::-1]
    p=[(x,yp+.007,z)for x,z in q]
    t=np.array([[0,i,i+1]for i in range(1,len(q)-1)],'i')
    m.poly(p,t,'Canopy panes')
    if bar:
        x=bar
        m.box((x,yp-.003,1.703),(.024,.032,.761),INK,.005)
        m.box((x,yp-.022,1.703),(.018,.007,.753),STEEL,.002)
        m.box((x+.051,yp-.015,1.582),(.075,.022,.056),INK,.006)
def stitch(m,a,b,r=.0056,n=5,mat=STEEL):
    for v in np.linspace(.0,1.,n):
        x,y,z=np.array(a)*(1-v)+np.array(b)*v
        m.tube((x,y+.004,z),(x,y-.004,z),r,mat,7,r*.872)
def fascia_rib(m,x1,x2,y,z,h=.019,span=.011,col=BODY):
    # Pressed swage. Closed, round terminal beads instead of a stack of solid bars.
    xx=np.array([x1,x1+.005,x1+.012,x2-.012,x2-.005,x2])
    depth=np.array([.12,.57,1.,1.,.57,.12])
    weave(m,[[(x,y-span*f*cos(a),z-h*.5*sin(a))for a in np.linspace(-1.728,1.728,7)]for x,f in zip(xx,depth)],col,False)
def shell(m):
    # Wheel wells stay open. Chassis, kick panel and inset underbody have different depths.
    m.box((0,0,.388),(4.039,1.476,.234),INK,.049)
    for s in [-1,1]:
        m.box((-.06,s*.613,.267),(3.958,.121,.116),JET,.015)
        for x in [-1.402,1.402]:
            m.tube((x,.689*s,.351),(x,.807*s,.351),.367,JET,44)
        m.box((.354,s*.892,.322),(1.063,.132,.073),INK,.014)
        m.box((.604,s*.953,.319),(.708,.14,.038),STEEL,.007)
        for j in range(3):m.box((.604,(.944+.026*j)*s,.341),(.693,.009,.008),INK)
    # Cut sheet body including the wheel-well arcs.
    shape=sh.Polygon([(-2.234,.356),(2.069,.356),(2.091,.939),(1.954,1.307),(.845,1.318),(.712,1.089),(-2.234,1.089)])
    for x in [-1.402,1.402]:shape=shape.difference(sh.Point(x,.346).buffer(.393,quad_segs=14))
    with m.coat(BLUE):
        prism_xz(m,shape,-.943,1.886,BODY)
        # Pillars, back wall, cab bulkhead and a separate ribbed roof shoulder.
        m.box((-2.158,0,1.64),(.171,1.902,1.263),BODY,.039)
        m.box((.705,0,1.686),(.189,1.895,1.183),BODY,.026)
        m.box((-.727,.925,1.667),(2.934,.072,1.291),BODY,.019)
        m.box((-.706,0,2.219),(3.136,1.928,.141),BODY,.027)
        for s in [-1,1]:
            with side(m,s) as u:
                for x,w in [(-2.175,.144),(.681,.199),(.818,.073)]:
                    m.box((x*u,-.933,1.654),(w,.067,1.218),BODY,.013)
                for x in [-2.207,.772]:m.box((x*u,-.962,1.344),(.024,.028,1.971),BODY,.007)
                for z in [1.121,1.17,1.211,2.18,2.217]:
                    xw=1.169 if z<1.29 else 3.012
                    xc=1.31 if z<1.29 else -.693
                    fascia_rib(m,xc*u-xw/2.,xc*u+xw/2.,-.951,z,.025,.013)
                for j in range(16):
                    z=.399+j*.042
                    chord=np.sqrt(max(0.,.421**2-(z-.346)**2))
                    for l,t in [(-2.177,-1.416-chord),(-1.383+chord,1.37-chord),(1.424+chord,2.043)]:
                        x1,x2=sorted([l*u,t*u]);fascia_rib(m,x1,x2,-.941,z,.021,.016)
                if s==1:
                    for j in range(24):fascia_rib(m,-.571,2.053,-.958,1.136+.042*j,.024,.014)
                    m.box((.715,-.967,1.651),(.023,.013,1.134),BODY,.003)
                    m.box((.698,-.98,1.343),(.202,.016,.02),STEEL,.006)
                    for x in [.69,.74]:stitch(m,(x,-.984,1.161),(x,-.984,2.071),.0048,11)
                for x in [-2.202,.773]:stitch(m,(x*u,-.976,.434),(x*u,-.976,2.14),.0048,16,INK)
                for z in [1.228,1.267]:m.box((1.362*u,-.952,z),(1.047,.017,.019),BODY,.005)
        m.box((.809,.0,1.689),(.065,1.753,1.153),BODY,.013)
    for s in [-1,1]:
        with side(m,s) as u:
            for z in [1.093,2.139]:
                m.box((-.739*u,-.961,z),(2.938,.031,.017),STEEL,.004)
            for x in [-1.402,1.402]:
                with m.coat(CREAM):arch(m,x*u,-1.015,.345,.367,.079,BODY,.114,.141)
                a=np.linspace(-.11,pi+.11,38)
                thread(m,[(x*u+.374*cos(v),-1.039,.345+.374*sin(v))for v in a],.0067,STEEL,6)
                thread(m,[(x*u+.442*cos(v),-1.015,.345+.442*sin(v))for v in a],.0064,INK,6)
                m.box((x*u-u*.382,-.879,.241),(.023,.218,.248),JET,.011)
                m.box((x*u-u*.394,-.88,.331),(.014,.201,.016),STEEL,.004)
    for x in [-1.402,1.402]:
        m.tube((x,-.886,.344),(x,.886,.344),.072,INK,10)
        for s in (-1,1):
            with basis(m,x,.888*s,.343,pi if s==1 else 0):
                wheel(m,0,0,0,.342,True,False,10)
                sleeve(m,0,0,0,[(-.16,.068),(-.176,.058),(-.184,.041),(-.187,.003)],STEEL,24)
                for a in np.arange(46)*tau/46:
                    with basis(m,0,0,0,a,'y'):
                        for s1 in [-1,1]:
                            m.box((.342,.039*s1,0),(.004,.057,.009),JET,.001,rot=rotate(.196*s1,'x'))
    # Louvred rear doors, rubber corner guards, recessed light buckets and catches.
    with basis(m,-2.24,0,0,-pi*.5):
        with m.coat(BLUE):
            for s in [-1,1]:
                x=s*.461
                m.box((x,-.009,1.297),(.894,.033,1.874),BODY,.014)
                for j in range(37):
                    z=.437+.046*j
                    if 1.382<z<1.98:continue
                    fascia_rib(m,x-.396,x+.396,-.023,z,.026,.012)
                for j in range(4):
                    z=.614+j*.469
                    m.box((.873*s,-.036,z),(.127,.041,.068),STEEL,.009)
                    m.band(.91*s,-.047,z,.019,.098,STEEL,10)
                m.box((x,-.033,1.716),(.77,.042,.514),INK,.014)
                m.box((x,-.055,1.716),(.71,.006,.452),'Dark glass',.003)
                window(m,[(x-.363,1.482),(x+.363,1.482),(x+.363,1.958),(x-.363,1.958)],-.074,.064)
                m.box((s*.371,-.026,1.103),(.409,.03,.021),BODY,.006)
            m.box((.0,-.041,1.343),(.041,.031,1.788),BODY,.005)
        for x in [-.792,.792]:
            m.box((x,-.064,.643),(.113,.091,.31),JET,.026)
            for k in range(3):
                with m.coat(['bd4b29','85221c','d0b57c'][k]):
                    m.tube((x,-.11,.56+k*.086),(x,-.122,.56+k*.086),.039,BODY,16,.033)
        m.box((0,-.074,.358),(1.964,.119,.112),INK,.019)
        m.box((0,-.111,.562),(.477,.031,.109),'Corn',.005)
        m.box((.086,-.051,1.222),(.186,.043,.031),STEEL,.008)
        m.band(.079,-.062,1.183,.023,.062,INK,10)
def crown(m):
    # Roll the roof skin down into the sloped split screen. A small projecting rain gutter runs around the shell.
    sections=[(-2.264,2.219,.91,.063),(-2.233,2.247,.958,.086),(-2.147,2.264,.974,.128),(-1.981,2.266,.98,.162),(-.771,2.263,.984,.169),(.541,2.262,.982,.163),(.909,2.25,.973,.157),(1.249,2.228,.972,.146),(1.509,2.191,.967,.141),(1.675,2.151,.959,.121),(1.778,2.125,.932,.078),(1.801,2.112,.889,.029)]
    data=PchipInterpolator(np.arange(len(sections)),sections)(np.linspace(0,len(sections)-1,29))
    rows=[]
    for x,z,w,h in data:
        rows.append([(x,w*cos(t),z+h*sin(t)**.57)for t in np.linspace(0,pi,25)])
    with m.coat(BLUE):
        weave(m,rows,BODY,False)
        for j in range(4,23,2):
            thread(m,[row[j]for row in rows[2:-2]],.009,BODY,6)
        for s in [-1,1]:
            thread(m,[(x,s*w,z+.003)for x,z,w,h in data],.018,BODY,7)
            thread(m,[(x,s*w,z-.008)for x,z,w,h in data],.0047,INK,5)
        weave(m,[[(x,y,2.104)for x,y,z in rows[-1]],rows[-1]],BODY,False,True)
        m.box((1.219,0,2.134),(1.13,1.833,.065),BODY,.026)
        with basis(m,-2.259,0,0,-pi*.5):
            half(m,0,0,2.222,1.852,.086,BODY)
    for x in [-1.727,-.403]:
        m.box((x,0,2.437),(.493,.573,.142),STEEL,.035)
        m.box((x,0,2.526),(.534,.612,.062),INK,.009)
        for k in range(8):
            m.box((x-.195+k*.055,0,2.566),(.036,.536,.033),STEEL,.006)
def cabin(m):
    # Side aperture follows the rolled roof into an inclined A-post and a sliding quarterlight.
    for s in [-1,1]:
        with side(m,s) as u:
            border=[(.761,1.231),(1.924,1.212),(1.961,1.299),(1.777,2.131),(1.663,2.168),(1.238,2.226),(.795,2.246),(.762,2.209)]
            aperture=[(.858,1.328),(1.863,1.328),(1.868,1.385),(1.712,2.091),(.858,2.119)]
            q=sh.Polygon([(u*x,z)for x,z in border])
            hole=sh.Polygon(roundpath([(u*x,z)for x,z in aperture],.061))
            with m.coat(BLUE):
                prism_xz(m,q.difference(hole),-.956,.082,BODY)
                for z in [1.238,1.273]:fascia_rib(m,1.337*u-.526,1.337*u+.526,-.959,z,.016,.013)
            window(m,[(x*u,z)for x,z in aperture],-.964,.061,u*1.327)
            # Upper hinge, lock catch, applique around the lower door and hand pull.
            m.box((.823*u,-.962,1.494),(.011,.016,1.287),INK,.003)
            m.box((1.85*u,-.951,.983),(.012,.018,.481),INK,.003)
            for z in [.851,1.209]:
                m.box((1.817*u,-.966,z),(.093,.039,.056),STEEL,.006)
                m.band(1.848*u,-.979,z,.014,.067,INK,8)
            m.tube((.972*u,-.961,1.201),(.972*u,-.992,1.201),.017,STEEL,10)
            m.box((1.025*u,-1.,1.202),(.142,.023,.022),STEEL,.009)
            m.tube((.92*u,-.969,1.154),(.92*u,-.98,1.154),.013,INK,11)
            # Armoured rear-view glass and stalks.
            for z in [1.39,1.725]:
                m.tube((1.794*u,-.967,z),(1.836*u,-1.139,1.601),.0087,INK,8)
                m.tube((1.794*u,-.948,z),(1.794*u,-.973,z),.021,STEEL,8)
            with basis(m,1.824*u,-1.125,1.641,-u*.164):
                m.box((.0,0,.0),(.046,.143,.189),INK,.021)
                m.box((-.025*u,0,.0),(.011,.122,.164),STEEL,.004)
                m.box((.021*u,0,.0),(.018,.125,.165),JET,.007)
            # Hand-lettered oval on the cab door.
            with basis(m,1.317*u,-.965,1.019):
                ellipse=[(.266*cos(a),.118*sin(a))for a in np.arange(36)*tau/36]
                profile(m,ellipse,-.007,.017,BODY,DEEP)
                edging(m,ellipse,-.012,.0053,PAPER)
                for x,z in [(-.219,.011),(.219,.011)]:m.tube((x,-.011,z),(x,-.019,z),.005,STEEL,6)
                words(m,'FISH & CHIPS',0,-.018,.021,.412,.058,PAPER,0)
                words(m,'Freshly fried',0,-.018,-.051,.278,.048,PAPER,6)
    with basis(m,1.881,0,1.705,pi/2):
        with basis(m,0.,0.,0.,-.218,'x'):
            outline=[(-.958,-.439),(.958,-.439),(.949,.428),(-.947,.428)]
            gaps=[[(s*.028,-.372),(s*.873,-.372),(s*.863,.355),(s*.028,.366)]for s in [-1,1]]
            c=sh.Polygon(outline)
            for item in gaps:c=c.difference(sh.Polygon(roundpath(item,.063)))
            with m.coat(BLUE):prism_xz(m,c,-.018,.072,BODY)
            for s,q in zip([-1,1],gaps):
                window(m,q,-.023,.063)
                # Twin wipers, dry edges and two raised wiper rivets.
                m.tube((s*.556,-.029,.39),(s*.556,-.068,.39),.015,STEEL,9)
                thread(m,[(s*.556,-.062,.391),(s*.55,-.065,.341),(s*.304,-.049,-.104)],.0072,INK,7)
                m.box((s*.295,-.043,-.103),(.017,.014,.472),JET,.004,rot=rotate(.286*s,'y'))
                m.box((s*.295,-.05,-.103),(.012,.016,.295),INK,.003,rot=rotate(.286*s,'y'))
            m.box((0,-.036,0),(.021,.021,.833),STEEL,.004)
            for x in [-.441,.441]:m.box((x,.107,.262),(.514,.029,.14),INK,.007,rot=rotate(-.271,'x'))
    # Dashboard visible through the raked glass. Dark aged upholstery, separate gauges, thin steering ring.
    m.box((1.718,0,1.282),(.473,1.795,.194),INK,.051)
    for y in [-.483,.483]:
        m.box((1.168,y,1.12),(.541,.572,.151),JET,.058)
        m.box((.981,y,1.431),(.138,.538,.54),INK,.054,rot=rotate(-.127,'y'))
        m.box((.957,y,1.721),(.124,.344,.134),INK,.051)
        m.box((1.081,y,1.19),(.445,.48,.054),INK,.018)
        for j in range(6):m.box((1.072,y+j*.071-.177,1.438),(.019,.057,.361),JET,.009,rot=rotate(-.127,'y'))
    m.tube((1.684,.481,1.203),(1.433,.481,1.454),.029,INK,12)
    with basis(m,1.433,.481,1.454,pi/2):
        with basis(m,0,0,0,-.683,'x'):
            loop(m,0,0,0,.181,.181,.016,JET,26,8)
            for a in [pi/8,pi*.875,1.5*pi]:
                m.tube((0,0,0),(.179*cos(a),0,.179*sin(a)),.011,STEEL,8)
            m.tube((0,-.023,0),(0,.03,0),.049,INK,14)
def face(m):
    with basis(m,2.041,0.,0.,pi/2):
        # Short bonnet and recessed ribbed radiator. Shape flows into the wings and split screen.
        with m.coat(BLUE):
            m.box((0,-.033,.919),(1.152,.324,.854),BODY,.084)
            m.box((0,-.032,1.293),(1.183,.342,.123),BODY,.042,rot=rotate(.102,'x'))
            m.box((0,.073,1.23),(1.811,.079,.175),BODY,.033)
        outline=roundpath([(-.453,.568),(.453,.568),(.467,1.268),(-.468,1.268)],.094,9)
        profile(m,outline,-.206,.026,INK)
        edging(m,outline,-.21,.015,STEEL,7)
        p=inset(m,outline,-.218,.012,.022,JET)
        edging(m,p,-.222,.004,STEEL,5)
        for k in range(25):
            z=.617+.02485*k
            width=.846-.058*abs((k-12)/12)**7
            m.box((0,-.224,z),(width,.013,.009),INK,.002)
            m.box((0,-.229,z+.002),(width*.987,.005,.0028),STEEL)
        for x in np.linspace(-.38,.38,17):m.box((x,-.222,.919),(.006,.004,.597),INK)
        # Narrow double chevrons formed from individual pieces of polished trim.
        for z in [.914,1.023]:
            for s in (-1,1):
                a=[(0,z+.119),(s*.339,z-.076),(s*.335,z-.114),(0,z+.065)]
                profile(m,a,-.248,.016,STEEL)
                m.tube((0,-.251,z+.117),(s*.338,-.251,z-.076),.0038,IV,6)
        for s in [-1,1]:
            with m.coat(CREAM):
                m.box((s*.761,.001,.695),(.392,.19,.495),BODY,.081)
                m.box((s*.751,.018,.903),(.371,.231,.32),BODY,.071)
            with m.coat(BLUE):
                m.box((s*.745,.044,1.004),(.356,.262,.246),BODY,.066)
                fascia_rib(m,s*.733-.136,s*.733+.136,-.075,1.041,.027,.014)
            with basis(m,.719*s,-.142,.909):
                sleeve(m,0,0,0,[(.133,.076),(.09,.115),(.029,.135),(-.003,.132),(-.023,.123)],INK,30)
                sleeve(m,0,0,0,[(.007,.129),(-.018,.135),(-.041,.13),(-.043,.112),(-.037,.109)],STEEL,32)
                m.tube((.0,.003,.0),(.0,-.035,.0),.113,'Steel',22,.11)
                for j in range(-9,10):
                    x=j*.0106
                    h=np.sqrt(.108**2-x*x)
                    m.box((x,-.038,0),(.008,.004,h*1.96),STEEL,.001)
                m.tube((0.,-.039,0),(0,-.044,0),.033,PAPER,15)
                m.box((0,-.045,0),(.026,.002,.007),'Interior light',.001)
                sphere(m,0,-.04,0,.111,.024,.111,'Balcony glass',22,11)
            with basis(m,.864*s,-.078,1.119):
                m.tube((0,.039,0),(0,-.005,0),.046,STEEL,16)
                with m.coat('c56a2e'):sphere(m,0,0,0,.041,.024,.041,BODY,15,8)
            m.box((s*.825,-.096,.559),(.143,.077,.041),INK,.009)
        # Return corners and mounting irons to the broad pressed bumper.
        with m.coat(CREAM):
            m.box((0,-.201,.414),(1.827,.142,.126),BODY,.035)
            for s in [-1,1]:
                m.box((s*.914,-.113,.415),(.119,.248,.124),BODY,.037)
                m.box((s*.483,-.273,.411),(.061,.039,.164),INK,.015)
                m.tube((s*.717,-.261,.422),(s*.717,-.285,.422),.011,STEEL,8)
        m.box((0,-.249,.489),(.503,.066,.124),JET,.009)
        m.box((0,-.284,.489),(.473,.008,.094),INK,.003)
def coach(m):
    shell(m);cabin(m);face(m);crown(m)
