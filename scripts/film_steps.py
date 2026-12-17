"""The boundary between house and pavement. Footings remain within the
existing steps, gate returns and reserved frontage strips. Use the same
surveyor's anchors for the railings as for their infill and garden."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_mews import *
from planters import leaves,unit
from math import ceil
def runner(m,pair,pattern,r):
    w=1.834 if pair else 1.294
    # Nosings, stone keys, entry mat and foot scraper. No raised stair across
    # the public way. The top of the existing step is .1615 before scaling.
    width=w+.113
    m.box((0.,-.50,.116),(width,.113,.046),'Stone sash',.005)
    m.box((0.,-.492,.143),(width+.008,.092,.016),'Dressed',.003)
    m.box((0.,-.452,.162),(width-.052,.024,.008),'Black bronze',.001)
    m.box((0.,-.481,.13),(width-.016,.145,.01),'Reveals',.002)
    for s in (-1,1):
        dx=s*(width-.106)*.5
        m.box((dx,-.277,.162),(.091,.368,.019),'Aberdeen granite',.003)
        if pattern==3:
            m.box((dx,-.306,.199),(.071,.209,.059),I,.008)
            for dd in (-.064,.064):m.band(dx,-.307+dd,.25,.017,.113,B,8)
            m.box((dx,-.307,.306),(.026,.163,.034),I,.005)
    if pattern in (0,3):
        m.box((0.,-.215,.17),(w*.633,.344,.021),B,.006)
        m.box((0.,-.214,.184),(w*.61,.312,.015),'Waxed wood',.004)
        for x in np.arange(-.297*w,.297*w,.027):
            m.box((x,-.217,.192),(.008,.296,.005),'Black bronze',.001)
    elif pattern==1:
        m.box((.0,-.227,.166),(width-.215,.381,.014),B,.004)
        for s in (-1,1):
            m.box((.0,-.227+s*.163,.176),(width-.247,.013,.011),C,.001)
            m.box((s*(width*.5-.134),-.227,.176),(.013,.339,.011),C,.001)
        for k in range(-4,5):
            for row in range(-1,2):
                a=min(.093,(width-.297)/9.)
                m.box((a*k,-.227+row*.096,.179),(a*.973,.093,.012),C if(k+row)%2 else I,.0014)
    else:
        for j in [-1,0,1]:
            a=(width-.243)/3.
            m.box((j*a,-.219,.163),(a-.006,.405,.008),r.choice([S,P,C,J]),.001)
def entry(m,h,k,r):
    pair=k[2]=='trellisPair'
    p=r.choice([0,1,1,2,3]if h.record['rail']else [0,0,3,2])
    if k[2] in ('leafPorch','doric','ionic'):
        # The column base has a raised landing at .181, not .1615.
        with basis(m,z=.0214):runner(m,pair,p,r)
        for s in (-1,1):
            m.box((s*.626,-.944,.184),(.036,.788,.007),'Aberdeen granite',.001)
            m.box((s*.626,-1.318,.186),(.061,.067,.01),B,.001)
        m.box((.0,-1.328,.184),(1.251,.044,.007),'Aberdeen granite',.001)
    else:runner(m,pair,p,r)
    # Fitted bell or intercom, then a separate cable tail and wall conduit
    # at the opposite side from the original brass door pull.
    w=1.834 if pair else 1.294
    x=w*.5+.103
    if k[2]in ('trellis','trellisPair'):return
    side=r.random()
    if side>.33:
        y=-.361
        colour=M if h.street in ('Eaton Square','Belgrave Square','Chester Square')else 'Nickel'
        n=r.choice((1,1,2,3))
        h1=.173+n*.038
        m.box((x,y+.063,1.218),(.116,.152,h1),I,.011)
        m.box((x,y-.021,1.218),(.108,.019,h1-.011),colour,.003)
        for j in range(5):m.box((x,y-.031,1.252+.012*j+.019*(n-1)),(.078,.007,.004),I,.001)
        for j in range(n):
            z=1.188+.041*(j-(n-1)/2.)
            m.box((x-.011,y-.032,z),(.05,.006,.017),C,.001)
            pad(m,x+.031,z,.011,.021,y-.03,M)
        for s in (-1,1):
            m.tube((x,y+.002,1.218+s*(h1*.5-.016)),(x,y-.036,1.218+s*(h1*.5-.016)),.005,B,7)
    elif h.street not in ('Groom Place','Bourdon Street'):
        y=-.299
        m.band(x,y,1.168,.012,1.888,I,7)
        for z in (.574,1.064,1.91):m.box((x,y+.004,z),(.069,.052,.019),B,.002)
        m.box((x,y,1.52),(.096,.153,.122),I,.011)
        m.box((x,y-.08,1.52),(.078,.014,.102),B,.003)
def grate(m,x,z,face=-.255):
    w=.248
    m.box((x,face+.021,z),(w,.074,.099),E,.005)
    for row in (-1,0,1):
        for k in range(9):m.box((x+(k-4)*.024,face-.019,z+row*.023),(.013,.013,.014),I,.001)
    m.frame(x,face-.012,z,w+.014,.113,.009,.045,'Black bronze',.002)
def low_iron(m,w,z,depth):
    # Paired round-top white railings on the Kennington terraces.
    count=max(2,round(w/.126));pitch=w/count;paint='Civic cream'
    for up in (.085,.655,.774):m.box((0.,-depth,z+up),(w,.076,.068),paint,.004)
    for j in range(count+1):
        x=w*(j/count-.5)
        m.band(x,-depth,z+.453,.018,.83,paint,7)
        if j<count:m.arc(x+.5*pitch,-depth,z+.863,pitch*.5,.077,.0,pi,.014,paint,7,5)
        if j in (0,count):
            m.band(x,-depth,z+.49,.039,.964,paint,8)
            m.band(x,-depth,z+.973,.055,.054,paint,8,.015)
def urn(m,r,x,y,b,height=.442):
    k=r.choice([I,B,'Beyond • Clay','Granite','Dove'])
    for z,h,a,c in [(.022,.044,.161,.193),(.067,.064,.114,.087),(.197,.229,.114,.236),(.328,.06,.24,.261),(.368,.027,.256,.254)]:
        m.band(x,y,b+z*height/.386,a,h*height/.386,k,14,c)
    m.band(x,y,b+height-.031,.234,.044,'Garden shade',12)
    for j in range(11):
        u=2*j*pi/11;nx,ny=cos(u),sin(u)
        m.tube((x+nx*.106,y+ny*.106,b+.117),(x+nx*.24,y+ny*.24,b+height*.833),.009,k,7,.018)
def hedge(m,r,x,y,z,size,tight=False):
    # A low faceted core with several overlapping sprays of leaf pairs.
    w,h,d=size
    n=int(max(112.,w*189))
    ray=unit(r.normal(size=(n,3)))
    if not tight:ray/=np.maximum(np.max(abs(ray),1,keepdims=True),.01)
    start=ray*r.uniform(.614,1.,(n,1))*(w*.49,d*.5,h*.5)+(x,y,z)
    if tight:
        for hz,r0,rl in [(-.38,.077,.343),(-.138,.343,.464),(.103,.464,.41),(.343,.41,.094)]:
            m.band(x,y,z+h*hz,r0*w,h*.25,'Garden shade',12,rl*w)
    else:
        m.box((x,y,z),(w*.836,d*.769,h*.717),'Garden shade',.043)
    for j,col in enumerate(['Privet','Garden shade','Clover','Privet']):
        ids=np.arange(j,n,4)
        leaves(m,start[ids],unit(ray[ids]+r.normal(size=ray[ids].shape)*.171),r.uniform(.039,.112,(len(ids),1)),col,r)
def bed(m,r,rr,k,stats):
    _,w,b,depth,kind,_=k
    if kind=='low':low_iron(m,w,b,depth);stats['paintedRails']+=1
    # Inside the already blocked lightwell, not on the pavement.
    m.box((.0,-.762,.019),(w-.019,.92,.065),'Aberdeen granite',.009)
    m.frame(.0,-.318,.148,w-.143,.102,.021,.078,'Black bronze',.003)
    m.box((0.,-.76,.061),(w-.182,.698,.096),'Garden shade',.006)
    for s in (-1,1):
        m.box((.0,-.76+s*.402,.097),(w-.036,.097,.11),'Limestone grey',.009)
        m.box((s*(w/2-.064),-.76,.097),(.092,.739,.107),'Stone sash',.008)
    p=r.random()
    if p<(.31 if kind=='low' else .223):
        hedge(m,rr,.0,-.776,.449,(w-.299,.717,.615));stats['greenHedges']+=1
    elif p<.384:
        x=.314*r.choice([-1,1]);top=r.random()>.43
        urn(m,r,x,-.74,.087)
        if top:
            m.band(x,-.744,.676,.032,.511,'Waxed wood',7)
            hedge(m,rr,x,-.746,.94,(.506,.538,.51),True);stats['topiary']+=1
        else:
            bouquet(m,rr,(x,-.743,.59),(.287,.219,.221),71,r.randrange(3),True)
            stats['plantedUrns']+=1
    elif p<.83:
        # A fire escape lightwell hatch with cast bars, tenon plates, drains.
        for x in np.arange(-w*.5+.142,w*.5-.114,.061):
            m.box((x,-.77,.125),(.021,.723,.022),I,.002)
        for s in [-1,0,1]:m.box((.0,-.77+s*.296,.123),(w-.192,.046,.036),B,.003)
        stats['castGrating']+=1
    else:
        for x in np.arange(-.5*w+.129,w/2-.141,.141):
            m.box((x,-.772,.097),(.131,.712,.102),r.choice(['Stone','Slate','Granite']),.005)
    if kind!='low':
        for s in [-1,1]:
            x=s*(w/2-.017)
            m.box((x,-depth,.099),(.091,.133,.103),I,.006)
            m.band(x,-depth,1.027,.043,.086,B,9)
            m.band(x,-depth,1.104,.028,.093,I,9,.009)
def corbel(m,x,y,z):
    shape=Polygon([(x-.085,z+.052),(x+.083,z+.052),(x+.063,z-.153),(x+.018,z-.311),(x-.019,z-.322),(x-.076,z-.175)])
    prism_xz(m,shape,y+.063,.182,S)
    for dx in [-.072,.072]:
        with basis(m,x+dx,y+.07,z-.146,pi*.5):
            m.arc(.0,.0,.016,.083,.091,-pi*.75,pi*1.16,.016,C,19,6)
            m.tube((.0,.015,.016),(.0,-.021,.016),.031,J,12)
            m.tube((-.058,0.,-.033),(.133,0.,-.187),.022,C,7)
def trim(m,k,r,rr,planted,stats):
    _,w,z,depth,kind=k[:5]
    if kind=='stone':return
    if depth>.68:
        for s in [-1,1]:corbel(m,s*.38*w,-depth+.215,-.099)
        if planted:
            box_flowers(m,rr,w*.641,-depth+.192,z+.154,r.randrange(3))
            stats['flowerBoxes']+=1
            return
    for s in [-1,1]:
        x=s*(w*.5-.142)
        m.box((x,-depth,z+.898),(.076,.124,.074),I,.004)
        m.band(x,-depth,z+.988,.027,.196,B,8,.016)
    if depth<.656 or r.random()>.41:return
    for j in range(-2,3):
        x=j*w*.195
        m.arc(x,-depth-.021,z+.544,.169,.212,0.,2*pi,.012,I,18,6)
        for s in [-1,1]:
            m.arc(x+s*.073,-depth-.038,z+.519,.074,.104,-pi*.33,1.41*pi,.009,B,11,6)
    stats['regencyRings']+=1
def build():
    p=Package('Steps',source())
    stats=Counter()
    for h in index():
        m=Module();r=Random(h.i*70913);rr=np.random.default_rng(h.i*3497)
        for a,k in h.family('HouseDoor'):
            with h.axes(m,a):entry(m,h,k,r);stats['thresholds']+=1
        for a,k in h.family('HouseGrille'):
            with h.axes(m,a):
                if len(k)>5:bed(m,r,rr,k,stats)
                else:trim(m,k,r,rr,r.random()<.253,stats)
        for a,k in h.family('HouseSash'):
            b,ht,w=pane(k)
            if 'bay'in k[5] or 'blind'in k[5]:continue
            with h.axes(m,a):
                if k[2]=='low':
                    grate(m,w*.318,.307,-.249)
                    stats['airBricks']+=1
                    if h.street in ('Bourdon Street','Groom Place'):continue
                if not h.record['balcony'] and k[2] in ('main','low') and r.random()<.117 and h.street not in ('Bourdon Street','Groom Place'):
                    box_flowers(m,rr,w-.061,-.409,b+.047,r.randrange(3))
                    stats['sillBoxes']+=1
                if k[1] in ('channel','render') and k[2] in ('main','tall'):
                    for s in (-1,1):corbel(m,s*(w/2-.121),-.422,b-.119)
                    stats['pairedCorbels']+=1
        p.block(m,h.org,h.yaw,h.name,'Street',False)
    assert stats['thresholds']==214
    p.notes.append(dict(parts=dict(stats),interpretation='The public sidewalk stays clear. Pattern, planting and ironwork inferred by street family from the cited views. No additional addresses or businesses.'))
    print(dict(stats));p.save()
if __name__=='__main__':build()
