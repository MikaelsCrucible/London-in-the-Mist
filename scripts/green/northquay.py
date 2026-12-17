import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Corner returns and the protected north edge of the surveyed block.
The London Underground hall is further north than the green limit, so it
is not relocated into this gap. No recreated station entrance or tube ride."""
from marble import *
def eave(m,x,y,side):
    # Retained bridge meets a high stone drum over the marine shop. A shadow
    # line and pilaster cover the two remaining narrow interfaces.
    with basis(m,x,y,0.,0. if side==-1 else pi*.5):
        for i in range(9):
            z=.266+i*.506
            m.box((-.587,-.357,z),(1.846,1.113,.506),P,.003,shade=.096 if i<5 else .184)
        m.box((-.538,-.322,.111),(1.861,1.137,.42),L,.007)
        m.box((-.538,-.322,3.128),(1.931,1.205,.113),L,.003)
        m.box((-.538,-.322,4.512),(2.161,1.507,.227),'Granite',.012)
def wrap(w):
    m=Surface();n=Module()
    for side,Y in [(-1,10.643),(1,39.125)]:
        # Slotted neo-classical frieze masks the bridge truss only at the dry abutment.
        x=3.404
        m.band(x,Y,6.966,1.451,4.054,'Portland',43)
        m.band(x,Y,5.072,1.53,.111,'Stone',41)
        m.band(x,Y,5.013,1.64,.082,'Dull lead',41)
        m.band(x,Y,9.019,1.549,.097,'Limestone grey',41)
        for a in np.linspace(-pi/2-.164,pi/2+.146,13):
            with basis(m,x,Y,0.,a):
                vertical(m,1.443,.0,9.304,.097,.373,.426,'363635',.013)
                m.box((1.467,-.173,9.321),(.172,.094,.482),P,.012)
        m.band(x,Y,9.594,1.535,.226,P,42)
        m.band(x,Y,9.726,1.634,.096,'Dull lead',42)
        if side==-1:
            eave(m,3.476,9.482,side)
            m.box((3.121,9.38,7.36),(.823,1.873,4.949),'Portland',.007,shade=.131)
            m.box((3.191,9.398,9.881),(.833,2.102,.496),'Stone',.009)
            n.box((2.786,9.323,4.435),(1.408,2.294,9.302),P)
        else:
            m.box((3.012,39.603,2.327),(1.366,1.03,4.86),L)
    m.box((-33.854,8.417,4.819),(1.118,1.193,9.874),L)
    # Full volume, including the middle, prevents entry from below the tracks.
    # The imported roof, track ballast and overhead trains remain operational.
    n.box((-15.672,24.621,2.26),(36.79,31.46,4.96),P)
    n.box((-28.557,40.702,2.26),(11.523,2.355,4.8),P)
    m.box((-15.634,9.431,6.481),(36.847,1.049,6.882),'Stone',.006)
    hh=J.child('Embankment • returns',z=G)
    w.add(hh,m,n)
def service(w):
    # The narrow street corner terminus. Return on the actual northmost
    # modelled volume, not a sign advertising an invented new tenant.
    N=J.child('Villiers • undercroft return',3.185,40.176,G,pi-.0587)
    m=Surface();n=Module()
    R=37.672/10.
    for j in range(10):
        with basis(m,(j+.5)*R,.0,.0):
            m.box((.0,.431,2.387),(R+.024,.581,5.032),P,.006,shade=.207)
            m.box((.0,.103,3.731),(R,.182,.109),'Steel band',.005)
            m.box((.0,.176,4.146),(R,.343,.783),'Rail',.005)
            ballast(m,-R*.5,-.027,3.819,.511,L,11+j)
            m.box((.0,.081,.285),(R-.542,.191,.57),'Granite',.005)
            for s in [-1,1]:
                m.box((s*1.437,.054,1.854),(.305,.181,3.694),P,.008,shade=.147)
            if j in(0,2,3,6,9):
                shutter(m,.0,.018,2.51,2.591,'58636a')
                vertical(m,.0,.04,2.744,2.582,.174,.286,'293033')
                m.box((.0,-.037,3.174),(2.54,.066,.528),'Rail',.003)
                for i in range(5):
                    m.box((.0,-.081,2.981+.083*i),(2.456,.066,.028),'Steel band')
            else:
                m.box((.0,.1,1.86),(2.701,.073,3.713),'Black bronze')
                for s in [-1.,1.]:leaf(m,s*.556,.0,1.103,2.511,True,-s)
                for y in np.arange(2.579,3.486,.071):
                    m.box((.0,.013,y),(2.421,.093,.037),'Steel band')
            for dx in [-1.612,1.612]:m.box((dx,.201,4.89),(.29,.561,1.033),'Stone',.007)
            if j in(0,4,7,9):
                stop(m,.0,-.134,3.528,1.418)
                warm(w.p,N,(j+.5)*R,-.796,3.163,((j+.5)*R,-.124,1.013),686,88,(.82,.914,1.))
    n.box((18.8,.447,2.254),(37.804,1.023,4.863),L)
    # Follow the oblique edge at the join of track slab and station.
    m.box((18.759,1.107,4.673),(37.684,2.207,.402),'Steel band',.006)
    w.add(N,m,n)
def soffit(w):
    # The shadows here previously came from a flat slab. Use crossing beams,
    # shallow cap strips, cables and restrained pin lights over the tow path.
    h=J.child('Thames road • underside')
    m=Surface()
    for j in range(18):
        x=8.341+j*.966
        z=9.451
        m.box((x,24.252,9.659),(.086,30.106,.447),'Rail')
        m.box((x,24.252,z),(.273,30.144,.047),'Steel band',.003)
        if j%3==1:
            for y in [.0,7.135,13.976,21.197]:
                for s in [-1,1]:
                    m.box((x+s*.214,y+13.33,9.627),(.369,.053,.368),'Quay • blackened steel')
                    m.box((x+s*.328,y+13.33,9.465),(.269,.133,.048),'Rail')
                m.box((x,y+13.33,9.414),(.307,.276,.032),'Rail',.003)
                for dx in [-.114,.114]:
                    for dy in [-.088,.088]:m.band(x+dx,y+13.33+dy,9.391,.021,.021,'Steel band',6)
    for x in [9.681,9.847,10.126,21.482,21.719,21.951]:
        m.tube((x,9.479,9.407),(x,39.321,9.407),.039,'Rail',8)
    for y in [9.923,15.397,21.359,27.521,32.731,38.759]:
        for x in [10.263,22.391]:
            m.box((x,y,9.307),(.379,.483,.118),'Rail',.009)
            m.box((x,y,9.247),(.29,.365,.038),'Lamp globe',.016)
            if x>20 or y in [15.397,32.731]:
                warm(w.p,h,x,y,9.152,(x-.32,y,5.374),406,91,(.861,.911,.931))
    for y in [10.628,39.114]:
        m.box((5.986,y,8.846),(3.811,.716,.295),'Steel band',.007)
        for i in range(4):
            m.box((4.81+i*.574,y,8.802),(.054,1.09,.184),'Rail',.006)
    w.add(h,m)
def build(w):
    wrap(w);service(w);soffit(w)
    w.p.notes+=['Truss underside connections, small soffit fixtures, a north service return and screened volumes. The actual public station hall is beyond the green edge. The north service elevation is an approximation.']
    for i,(p,t,a)in enumerate([((9.939,44.737,6.743),(1.626,38.381,7.22),81),((11.233,36.032,6.71),(6.137,28.761,7.103),77),((18.145,42.434,6.713),(12.832,21.213,7.261),78),((13.713,9.856,6.781),(4.371,9.788,9.924),82),((15.134,16.274,6.736),(4.12,11.3,8.26),78),((20.471,9.759,6.778),(19.841,35.616,7.65),75),((1.27,44.47,6.767),(-11.617,42.315,7.43),78)]):
        w.cameras.append(J.view(8280+i,p,t,a))
