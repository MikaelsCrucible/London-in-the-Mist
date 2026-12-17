import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""A close model of the south side of the Sanctuary gate and stone-vault details.
All parts are anchored to the existing through-arch. No false door or substitute tunnel."""
from cloister import *
from ornament import pierce,orb
from groundplan import lots,woods,sample,centreline
from whitegardens import bollard
from scipy.interpolate import PchipInterpolator
import shapely as sh
ANCHOR=Facing('The Sanctuary',[-500,-503,4.],-.0664).child('Dean’s Yard inner gate',-44.559,-39.578)
MILK='Portland'
TAUPE='Repoint'
DARK='Hood mould'
SAND='Bath'
WIND='Dull lead'
RS='Relief'
BASALT='Granite'
TILE='Slate'
REFS=['https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.49906%2C-0.1292089&heading=20',
      'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.4997106%2C-0.1286188&heading=212',
      'https://historicengland.org.uk/listing/the-list/list-entry/1219508',
      'The Sanctuary and Dean’s Yard. Public exterior as seen from the street, June 2014, May 2026. Carved details, leaf growth and upper masonry interpreted by hand. Pillar survey node 385560833.']

def stonework(m):
    r=Random(2774)
    spring=3.062
    def line(a,r):return ((2.52+r)*cos(a),spring+(1.985+r)*sin(a))
    # Individually jointed voussoirs on the elliptical masonry throat.
    for k in range(25):
        a=(k+.006)*pi/25.;b=(k+.994)*pi/25.
        inner=[line(t,.012)for t in np.linspace(a,b,4)]
        outer=[line(t,.453+(.111 if k==12 else .0))for t in np.linspace(b,a,4)]
        pierce(m,inner+outer,r.uniform(-.312,-.288)-(.061 if k==12 else 0),.741,r.choice([RS,RS,SAND,TAUPE]))
    for y,b,s,mat in [(-.331,.047,.071,MILK),(-.326,.158,.042,DARK),(-.351,.296,.089,RS),(-.306,.422,.063,TAUPE),(-.278,.535,.096,SAND)]:
        thread(m,[(x,y,z)for x,z in [line(t,b)for t in np.linspace(0,pi,47)]],s,mat,9)
    for k in range(15):
        x,z=line((.5+k)*pi/15,.227)
        orb(m,x,-.349,z,.058,.041,.06,SAND,9,6)
    # The supporting stones and pads turn into the original quarter-circle shaft.
    for sign in [-1.,1.]:
        x=sign*2.879
        for j in range(9):
            m.box((x,.101,.105+j*.34),(.474+r.uniform(-.007,.007),.742,.335),r.choice([SAND,RS,TAUPE]),.011,shade=r.uniform(0.,.061))
        for v in [.0,.133,.361]:
            x=sign*(2.546+v)
            lathe(m,x,-.261,[(.131,-.15),(.127,.197),(.113,.287),(.147,.324),(.136,.368),(.108,.389),(.119,.417),(.109,.459),(.097,.532),(.078,.582),(.078,2.712),(.105,2.749),(.116,2.793),(.101,2.834),(.144,2.907),(.164,3.031),(.163,3.101)],RS,12)
            for h in [.423,.543,2.771,2.914]:
                m.band(x,-.261,h,.133,.036,MILK,12)
        m.box((sign*2.81,-.016,.17),(.832,.941,.516),BASALT,.022)
        m.box((sign*2.81,-.047,3.074),(.845,.894,.162),TAUPE,.016)
    # A square hood and recessed tracery in each spandrel.
    m.box((0,-.042,5.769),(6.69,.638,.209),RS,.013)
    m.box((0,-.119,5.938),(6.83,.714,.12),MILK,.014)
    for s in [-1,1]:
        m.box((3.186*s,-.018,4.411),(.146,.671,2.739),RS,.009)
        for x,z,r0 in [(2.687,5.112,.384),(2.942,4.481,.143),(2.04,5.426,.132)]:
            orb(m,s*x,-.021,z,r0*.9,.239,r0*.92,DARK,17,8)
            quatre(m,s*x,-.309,z,r0,SAND,.078*r0)
        for x in (3.216,5.371):
            m.box((x*s,.134,10.849),(.382,.605,11.593),SAND,.022)
        for b in (6.072,9.764,13.196,16.647):
            m.box((s*4.3,.022,b),(2.605,.552,.169),RS,.01)
            m.box((s*4.3,-.048,b+.092),(2.639,.527,.051),TAUPE,.007)
        for i,b in enumerate([6.812,10.448,13.823]):
            window(m,s*4.235,b,1.39,2.036,i+(1 if s<0 else 10),2,RS,i<2,-.041)
    window(m,4.61,1.624,1.558,2.163,6,2,MILK,False,-.246)
    pipe(m,5.626,-.428,.092,15.981)
    stationlamp(m,3.413,-.501,2.721)
    for t in [0.,1.82,5.031,8.284,11.91,14.49]:
        for s in [-1,1]:
            for z in [1.123,2.614]:
                m.box((s*2.547,1.185+t,z),(.064,1.847,.088),DARK,.009)

def bay(m):
    # Carved pendant and square-to-polygon fan under the oriel.
    w=4.119;b=6.647
    for i in range(7):
        v=(i+1.)/7.
        ew=1.183+v**.73*2.976
        d=.548+v*.973
        m.box((0,.355-d*.5,5.991+i*.11),(ew,d,.146),TAUPE if i%2==0 else RS,.021)
    for x in (-1.433,-.742,.742,1.433):
        with basis(m,x,-.406,6.04):
            lathe(m,0,0,[(.044,-.244),(.111,-.16),(.144,-.114),(.102,-.036),(.131,.014),(.224,.269),(.233,.345)],RS,9)
            orb(m,0,-.041,-.192,.099,.115,.111,SAND,9,6)
    crest(m,0,-1.113,6.293,.635,RS)
    # Leads wrap from three tall centre lights onto the splayed returns.
    h=3.871
    for x,y,a,width,lights in [(0,-1.157,0.,2.663,3),(-1.702,-.557,-1.017,1.445,1),(1.702,-.557,1.017,1.445,1)]:
        with basis(m,x,y,b,a):
            m.box((0,.121,h*.5),(width+.059,.309,h),SAND,.007)
            glow(m,0,-.063,.414,width-.284,h-1.12,49+lights,lights,3,RS,2,.124,True,.487)
            for v in np.linspace(-width*.478,width*.478,lights+1):
                pier(m,v,-.236,.203,h-.383,.095,MILK,False)
                for z in (.223,h-.23):m.band(v,-.233,z,.111,.099,RS,8)
            for k,(z0,wd,hh) in enumerate([(.012,.352,.168),(.187,.295,.165),(h-.067,.346,.151),(h+.053,.376,.091),(h+.142,.397,.087)]):
                m.box((0,-.013,z0),(width+.124,wd,hh),MILK if k in [0,3] else RS,.009)
            for s in split(0,lights*2,width-.092):
                quatre(m,s,-.209,.186,.092,TAUPE,.016)
            for s in np.linspace(-width*.404,width*.404,lights+1):
                m.box((s,-.048,h+.333),(.286,.307,.372),RS,.012)
    m.box((0,-.381,b+h+.019),(3.483,1.646,.173),WIND,.009)
    for x in (-1.426,0,1.426):
        glow(m,x,.046,11.282,1.13,2.579,51+int(x),2,3,RS,1,.182,True,.37)
        hood(m,x,-.211,13.759,1.429,.821,.146,MILK,26)
        for sign in [-1.,1.]:orb(m,x+.717*sign,-.208,13.767,.084,.097,.126,TAUPE,9,5)
    for s in [-1,1]:
        pipe(m,2.814*s,-.184,5.979,10.376)
    m.box((0,-.043,14.902),(5.776,.514,.149),TAUPE,.011)
    for x in (-1.518,1.518):quatre(m,x,-.199,15.615,.481,RS,.047)
    crest(m,0,-.256,15.572,.943,MILK)

def skyline(m):
    for b,w in [(16.59,11.488),(19.434,11.871),(19.868,11.867)]:
        for z,d,h in [(b,.618,.128),(b+.135,.684,.099)]:
            m.box((0,.047,z),(w,d,h),RS,.01)
    for j,x in enumerate(np.linspace(-4.19,4.19,5)):
        window(m,x,17.287,1.315,1.52,45+j,2,RS,True,-.124)
    for x in np.linspace(-5.217,5.217,11):
        m.box((x,.147,20.393),(.624,.751,.844),SAND,.013)
        m.box((x,.12,20.836),(.703,.828,.129),RS,.016)
    for s in (-1,1):
        chimney(m,4.347*s,.952,19.88,1.359,2.512 if s<0 else 2.192,'Stock',3)
        for z in np.arange(6.2,19.745,.864):
            m.box((s*5.526,-.107,z),(.533,.498,.396),RS,.014,shade=.096)
        pier(m,s*5.506,-.091,16.712,4.394,.318,MILK,True)

def build(w):
    h=ANCHOR
    m=Surface()
    stonework(m);bay(m);skyline(m)
    w.add(h,m,tier='Blocks')
    w.p.credit.extend(REFS)
    for i,(eye,to,angle)in enumerate([((1.84,-24.525,1.687),(0.,.023,9.86),73),
                   ((-1.038,-12.332,1.591),(.639,0,5.94),79),
                   ((4.263,-6.11,1.638),(.765,0.,3.84),81),
                   ((-.372,-3.331,1.53),(-.792,0.,5.815),79),
                   ((-1.165,3.106,1.621),(.271,-11.147,1.81),81),
                   ((-3.074,36.31,1.968),(-1.,14.,8.),81),
                   ((13.72,30.911,1.939),(0.,16.,4.319),78),
                   ((18.381,53.4,2.185),(9.583,10.,5.604),80)]):
        w.cameras.append(h.view(6950+i,eye,to,angle))
