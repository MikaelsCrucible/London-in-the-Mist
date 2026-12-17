import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""South Bank June 2026. Seasonal green booth, open for service.
Stall holder and headline products checked with Between the Bridges.
The kitchen and lettering are our own construction, no source image on the model."""
from ornament import *
from kit import card,board,pots,warm
from finish import dress
from math import radians
H=Facing('La Cocinita • seasonal counter',(197.,146.2,5.101),-1.85)
MKT=["https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5052266%2C-0.1185767&heading=98","https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5052266%2C-0.1185767&heading=163","https://www.betweenthebridges.co.uk/","https://www.betweenthebridges.co.uk/eat-food"]
G='Dressed';Z='Black bronze';U='Nickel';C='Dull lead';J='Quayside blue';D='Black label'
L='Ivory';P='Deck light';W='Old oak';O='Teak';T='Tarnished copper'
V='Plate • shop';E='Steel';R='Cayenne'
def vertical(m,x,y,z,b,d,h,chip,rr=.004):
    with m.coat(chip):m.box((x,y,z),(b,d,h),G,rr)
def sign(m,text,x,y,z,w,h,chip,faces=1):
    with m.coat(chip):words(m,text,x,y,z,w,h,G,faces)
def billet(m,x,y,z,w,h,chip,edge):
    vertical(m,x,y,z,w,.059,h,chip,.017)
    rim(m,x,y-.026,z,w,h,.023,.031,edge)
def container(m):
    r=Random(917735)
    # Shutter box with an inset service window. Close the interior ceiling below
    # the drainage falls and keep a narrow shadow line along the eaves.
    m.box((0.,0.,.084),(5.581,2.643,.216),Z,.013)
    m.box((0.,0.,.207),(5.497,2.538,.123),O,.01)
    m.box((0.,1.255,1.537),(5.429,.084,2.608),W,.007)
    m.box((0.,-.03,2.683),(5.591,2.688,.118),W,.013)
    m.box((0.,0.,2.971),(5.813,2.974,.107),Z,.019)
    m.box((0.,-.975,1.005),(5.475,.758,.108),E,.013)
    m.box((0.,-.953,.558),(5.51,.712,.917),O,.008)
    for s in [-1,1]:
        m.box((s*2.678,.0,1.496),(.116,2.557,2.757),W,.004)
        m.box((s*2.303,-1.271,1.77),(.879,.093,1.691),W,.01)
        for x in [-1.303,1.271]:
            vertical(m,s*2.752,x,1.489,.154,.161,2.827,'184833',.013)
        for z in [.276,2.566,2.805]:
            vertical(m,s*2.74,.0,z,.158,2.641,.093,'184833')
        for j in range(28):
            y=-1.191+j*.0883
            chip=r.choice(['208347','15743c','1b8143','248544','228248'])
            vertical(m,s*2.763,y,1.415,.063,.085,2.218,chip)
        for j in range(11):
            x=(1.84+.086*j)*s
            vertical(m,x,-1.336,1.817,.084,.052,1.524,r.choice(['1d8643','278348','208347']))
    for j in range(64):
        x=(j-31.5)*.0844
        vertical(m,x,-1.331,.573,.081,.056,.789,r.choice(['168347','20793f','218248','148148']))
    for j in range(26):
        x=(j-12.5)*.199
        m.box((x,1.205,1.775),(.193,.051,1.728),O if j%4 else W,.005,shade=r.uniform(.012,.118))
    # Protective toe and a secondary rail with real dark fixings on each stave.
    for z in [.181,.905]:
        vertical(m,0.,-1.377,z,5.549,.057,.086,'174938')
        for x in np.linspace(-2.647,2.647,17):m.tube((x,-1.405,z),(x,-1.414,z),.009,Z,7)
    # Service shutter folds out and is carried by paired short gas struts.
    m.box((0.,-1.418,1.014),(5.641,.504,.071),O,.014)
    m.box((0.,-1.677,1.012),(5.561,.027,.038),W,.004)
    m.box((0.,-1.352,1.082),(3.655,.577,.063),E,.014)
    for s in [-1,1]:
        x=s*1.867
        vertical(m,x,-1.408,1.779,.101,.139,1.526,'164938',.007)
        m.tube((x,-1.475,1.968),(x,-1.681,2.155),.016,E,6)
        m.tube((x,-1.681,2.155),(x,-2.024,2.476),.011,U,7)
        for z in [1.171,1.928,2.336]:
            m.box((x,-1.49,z),(.06,.042,.056),Z,.006)
    m.box((0.,-1.758,2.517),(3.902,.887,.093),O,.012,rot=rotate(.139,'x'))
    vertical(m,0.,-2.193,2.443,3.906,.056,.126,'117c43',.006)
    for j in range(26):
        x=(j-12.5)*.1476
        with m.coat('17834a' if j%2 else 'ecddab'):disk(m,x,-2.214,2.392,.074,.061,G,14)
    # Fascia and concealed warm tubes, separate letters with subtle relief.
    vertical(m,0.,-1.391,2.771,5.714,.136,.484,'1b8c4b',.021)
    for z in [2.558,2.989]:
        m.box((0.,-1.469,z),(5.537,.037,.026),T,.004)
    for a in [-1,1]:
        with basis(m,2.83*a,.0,2.747,a*pi/2):
            billet(m,0.,0.,0.,2.701,.483,'247344',Z)
            words(m,'LA COCINITA',0.,-.04,0.,2.044,.221,L,0)
    words(m,'ICE CREAM',-1.882,-1.472,2.767,1.392,.196,L,0)
    words(m,'CHURROS',0.,-1.472,2.767,1.55,.221,L,0)
    words(m,'HOT DOGS',1.873,-1.472,2.767,1.373,.203,L,0)
    with m.coat('ffce64'):
        for x in [-.962,.962]:disk(m,x,-1.47,2.755,.049,.049,G,13)
    for j in range(29):
        x=(j-14)*.186
        m.box((x,-1.493,2.583),(.053,.063,.039),Z,.006)
        orb(m,x,-1.527,2.581,.021,.018,.022,'Lamp globe',8,5)
    for y in [-1.776,-.66,.683]:
        m.box((0.,y,2.471),(2.965,.066,.054),Z,.004)
        m.box((0.,y,2.439),(2.816,.056,.029),P,.003)
    # Rainwater outlet, clip saddles and two small galvanised louvres.
    m.band(2.854,1.195,1.497,.041,2.709,E,12)
    for z in [.236,1.326,2.611]:m.band(2.854,1.195,z,.049,.041,U,12)
    m.box((-1.19,.319,3.116),(1.087,.776,.286),C,.024)
    for a in [-1,1]:
        y=.319+.394*a
        for j in range(5):m.box((-1.19,y,3.041+.039*j),(.982,.023,.02),Z,.002)
def hotdog(m,x,y,z,b=1.):
    with basis(m,x,y,z,0.,scale=(b,b,b)):
        with m.coat('c4813c'):
            orb(m,.0,.0,.0,.649,.227,.151,G,23,9)
        with m.coat('8e3926'):
            orb(m,0.,-.038,.142,.781,.133,.119,G,23,8)
        with m.coat('dfa054'):
            orb(m,.0,-.163,.0,.635,.098,.156,G,22,9)
        with m.coat('ebba38'):
            thread(m,[(t,-.182,.176+.036*sin(31*t)-.119*t*t)for t in np.linspace(-.553,.553,51)],.019,G,6)
        for i in [-1,1]:
            m.tube((i*.416,0.,-.101),(i*.416,0.,-.267),.021,Z,7)
def crown(m):
    for x in [-.777,.777]:m.band(x,-1.211,3.229,.042,.422,Z,10)
    p=[(-1.199,3.083),(-1.118,3.43),(-.947,3.592),(-.586,3.673),(0.,3.713),(.586,3.673),(.947,3.592),(1.118,3.43),(1.199,3.083)]
    with m.coat('155a39'):pierce(m,p,-1.369,.182,G)
    thread(m,[(x,-1.386,z)for x,z in p],.023,T,7,True)
    sign(m,'La Cocinita',0.,-1.402,3.355,1.949,.287,'eee1a7')
    hotdog(m,.0,-1.226,3.886,.891)

def catering(m,r):
    # Small shop counter. The visible equipment is modelled on both sides of
    # clear panels, including scoops, paper pots, anti-splash screen and the till.
    m.box((-1.25,-1.209,1.235),(.947,.511,.258),U,.019)
    m.box((-1.25,-1.222,1.354),(.901,.469,.041),Z,.009)
    for j in range(8):
        x=-1.548+(j%4)*.199
        y=-1.313+.187*(j//4)
        m.box((x,y,1.381),(.189,.169,.023),U,.01)
        with m.coat(['edcf94','92553c','efd3b8','b8c78b','cf856c','e2aa62','ebe5c3','945939'][j]):
            for t in range(6):
                a,b=t%3,t//3
                orb(m,x+(a-1)*.049,y+(b-.5)*.073,1.394+r.uniform(-.01,.016),.049,.043,.047,G,7,5)
        m.tube((x+.061,y-.044,1.403),(x+.067,y-.021,1.475),.004,L,6)
    for s in [-1,1]:
        x=-1.25+s*.483
        for y in [-1.493,-.921]:
            m.box((x,y,1.476),(.025,.026,.409),U,.004)
    m.box((-1.25,-1.503,1.517),(.966,.009,.301),V)
    m.box((-1.25,-1.207,1.688),(.976,.609,.028),E,.008)
    m.box((-1.25,-1.416,1.661),(.771,.039,.031),P,.003)
    for j in range(9):
        x=-1.596+j*.085
        with m.coat(['d6a472','ba834a','edc27b'][j%3]):
            m.band(x,-1.374,1.771,.046,.147,G,9,.006)
            m.band(x,-1.374,1.698,.049,.012,G,9)
    # Roller grill behind clear tempered glass.
    m.box((1.216,-1.224,1.233),(.934,.492,.235),E,.017)
    m.box((1.211,-1.479,1.238),(.832,.022,.154),Z,.007)
    for j in range(3):
        x=1.471-.103*j
        m.tube((x,-1.49,1.235),(x,-1.514,1.235),.033,U,9)
        m.box((x,-1.518,1.247),(.006,.009,.031),D)
    for i in range(8):
        y=-1.398+i*.049
        m.tube((.783,y,1.381),(1.644,y,1.381),.023,U,9)
    with m.coat('ad4427'):
        for j in range(5):
            for x in [.913,1.198,1.483]:
                orb(m,x,-1.349+.052*j,1.421,.126,.024,.024,G,10,5)
    for x in [.768,1.643]:
        for y in [-1.478,-.936]:m.box((x,y,1.541),(.016,.017,.391),U,.002)
    m.box((1.206,-1.474,1.553),(.893,.01,.35),V)
    m.box((1.206,-1.237,1.733),(.918,.571,.061),R,.013)
    sign(m,'HOT DOGS',1.206,-1.527,1.731,.406,.044,'ffeacd',0)
    m.box((1.206,-1.371,1.686),(.756,.063,.02),P)
    # Stacked cups of ridged churros with chocolate dipping pots.
    for i in range(4):
        x=-.657+.169*i
        with m.coat('b37536'):
            m.band(x,-1.358,1.195,.056,.163,G,10,.071)
        m.band(x,-1.358,1.216,.069,.041,L,12)
        for k in range(5):
            a=2.405*k
            p=np.array([x+.031*cos(a),-1.358+.031*sin(a),1.241])
            q=p+np.array([.044*cos(a),.054*sin(a),r.uniform(.124,.237)])
            with m.coat(r.choice(['bd7837','aa5d21','d79244'])):
                m.tube(p,q,.013,G,7,.012)
                for v in [0.,2.1,4.2]:
                    b=np.array([.011*cos(v),.011*sin(v),0.])
                    m.tube(p+b,q+b,.003,G,4)
    # Register at an angle and a stack of folded paper bags.
    m.band(.384,-1.381,1.184,.083,.188,Z,9,.044)
    m.box((.374,-1.381,1.338),(.334,.067,.213),Z,.011,rot=rotate(-.197,'x'))
    m.box((.374,-1.413,1.347),(.293,.018,.181),'Dark glass',.006,rot=rotate(-.197,'x'))
    m.box((.566,-1.506,1.153),(.089,.139,.048),D,.009)
    for j in range(23):
        m.box((.061+r.uniform(-.009,.009),-1.43,1.117+.0058*j),(.201,.201,.0051),L,.002)
    for j in range(5):
        x=1.762+.093*j
        m.band(x,-1.481,1.167,.037,.221,R if j%2 else 'Corn',11,.039)
        m.band(x,-1.481,1.305,.026,.063,L,8,.005)
    # Small menu frames mounted outside the opening. Use actual product names, no prices.
    card(m,-2.309,-1.393,1.766,.608,.999,['CHURROS','CLASSIC','CHOCOLATE','CINNAMON','ICE CREAM'],r,O,'Chalkboard',L)
    card(m,2.31,-1.395,1.761,.623,1.012,['HOT DOGS','ORIGINAL','ONIONS','KETCHUP','MUSTARD'],r,O,'Chalkboard',L)
    # Rear stainless work bench, cooking hood, shelves and paper sundries.
    m.box((0.,.923,1.019),(5.06,.517,.116),U,.016)
    m.box((-.11,.984,2.356),(2.044,.562,.439),C,.032)
    for j in range(39):m.box((-.975+.046*j,.691,2.303),(.023,.047,.23),E,.003)
    for s in [1,-1]:
        for i in range(3):
            z=1.296+.437*i
            m.box((s*1.812,.978,z),(1.144,.441,.063),W,.012)
            for j in range(7):
                x=s*1.807+(j-3)*.134
                h=r.uniform(.123,.307)
                m.band(x,.887,z+.04+h*.5,.054,h,r.choice([L,W,'Corn','Bordeaux']),9,.06)
                m.band(x,.887,z+.049+h,.062,.017,L,9)
        for j in range(3):
            z=1.231+.184*j
            m.box((s*.591,.916,z),(.597,.459,.163),E,.008)
            m.box((s*.591,.672,z),(.201,.042,.033),Z,.004)
def show(w):
    r=Random(113)
    m=Surface();n=Module();container(m);crown(m);catering(m,r)
    n.box((0.,0.,1.504),(5.63,2.77,3.079),W)
    n.box((0.,-1.419,.61),(5.426,.462,1.016),W)
    for j in range(2):
        with basis(m,(-2.524 if j==0 else 2.506),-2.123,-.004,(-.327 if j else .328)):
            p=['HOT DOGS','CHURROS','COLD DRINKS'] if j else ['ICE CREAM','CONES','CHOCOLATE']
            board(m,0.,0.,'LA COCINITA',p,r,W,L,'Chalkboard',.662)
        n.box(((-2.524 if j==0 else 2.506),-2.123,.555),(.601,.348,1.11),W)
    # Only the hardscape shares this collision. Independent valve knobs never catch a shoulder.
    w.add(H,m,n)
    for x in [-1.159,1.283]:
        warm(w.p,H,x,-1.721,2.378,(x,-1.353,1.169),58,67,(1.,.756,.486))
    warm(w.p,H,0.,-.481,2.34,(.0,.72,1.08),91,79,(1.,.827,.621))
    for j,(eye,aim) in enumerate([((-.732,-9.16,1.693),(.0,-.971,1.836)),((3.737,-5.11,1.661),(-.83,-1.179,1.889)),((-.92,-2.868,1.602),(-.483,-1.2,1.621)),((1.167,-3.112,1.54),(1.021,-1.21,1.674)),((-5.738,-5.966,1.633),(-1.293,-1.3,1.85)),((1.459,-4.497,1.692),(.0,-1.385,3.228))]):
        for sky in [1,3,5] if j in [0,2,4] else [1]: w.cameras.append(H.view(7320+j,eye,aim,68. if j!=0 else 62.,sky))
def build(w):
    w.p.credit.extend(MKT)
    w.p.notes.append('La Cocinita at Between the Bridges. June 2026 street view for the bright green counter, gilded food lettering and roof ornament. Seasonal location and handmade catering equipment interpreted on site. This is an outdoor counter, not a new walk-in store.')
    show(w)
