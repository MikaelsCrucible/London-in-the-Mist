import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The summer drinks hatch next to Frank!. Open counter, timber soffit
and two working bays backed by a chilled display and slush machines."""
from undercroft import *
def machines(m):
    # Three cold drink dispensers beside a glass-fronted chiller.
    for j,tint in enumerate(['b94138','f2a962','d7dac8']):
        x=-2.119+.346*j
        m.box((x,-.902,1.269),(.331,.49,.247),Z,.01)
        m.box((x,-1.155,1.276),(.213,.02,.063),E)
        for k in range(6):
            m.box((x+(k-2.5)*.027,-1.168,1.281),(.011,.014,.048),Z)
        with m.coat(tint):
            m.box((x,-.895,1.636),(.287,.417,.427),G,.051)
        m.box((x,-.891,1.661),(.302,.458,.533),V,.057)
        m.box((x,-.891,1.917),(.329,.498,.051),Z,.008)
        m.tube((x,-1.117,1.587),(x,-1.179,1.587),.037,Z,9)
        m.band(x,-1.193,1.552,.021,.114,E,9)
        m.band(x,-1.181,1.698,.016,.161,Z,9)
        m.box((x,-1.191,1.767),(.079,.038,.058),Z,.004)
    x=1.86
    m.box((x,.711,1.34),(1.686,.716,2.168),Z,.017)
    for k in range(5):
        z=1.102+.243*k
        m.box((x,.373,z),(1.564,.123,.031),U,.006)
        drinks(m,x,.31,z+.021,18,33+k)
    m.box((x,.229,1.678),(1.582,.017,1.218),V,.006)
    for i in [-.775,0.,.775]:
        m.box((x+i,.221,1.678),(.048,.031,1.284),E,.004)
        m.band(x+i,.174,1.633,.016,.251,U,8)
    m.box((x,.285,2.246),(1.633,.078,.029),P,.004)
    for z in [1.206,1.734,2.103]:
        m.box((-1.726,.719,z),(2.497,.442,.043),WO,.003)
        for j in range(14):
            u=-2.862+.17*j
            c=['Dark glass','Bordeaux','Bronze','Marine'][(j+int(z*9.))%4]
            m.band(u,.648,z+.132,.055,.217,c,9)
            m.band(u,.648,z+.25,.052,.035,c,9,.022)
            m.band(u,.648,z+.29,.021,.066,c,9)
            m.band(u,.648,z+.129,.057,.092,L if j%2 else 'Cayenne',9)
    for j in range(5):shaft(m,1.154+j*.161,1.143,-1.159)
    till(m,-.839,-1.103,1.143,.117)
    for j in range(4):
        x=.196+j*.173
        drink(m,x,-1.243+j%2*.183,1.14,.062,.148,['ebba7c','b23826','f3e3b1','e46137'][j])
        m.tube((x,-1.243+j%2*.183,1.273),(x-.039,-1.263+j%2*.183,1.421),.005,Z,7)
def menu(m):
    for x in [-2.848,2.899]:
        card(m,x,-1.358,1.671,.811,1.229,['COLD BEER','DRAUGHT','LAGER','PALE ALE','CIDER']if x>0 else ['FROZEN','COCKTAILS','SOFT DRINKS','JUICE','WATER'],Random(3711+x),Z,L,Z)
    fairbox(m,.0,-1.311,2.461,4.97,.179,.368,'776c80')
    sign(m,'FROZEN COCKTAILS     /     COLD BEERS',0.,-1.412,2.475,4.31,.148,'f8dca3',0)
    for x in [-1.274,1.274]:m.box((x,-.901,3.066),(.067,.076,.497),STEEL,.005)
    fairbox(m,.0,-1.373,3.124,3.186,.214,.616,'78607f',.014)
    fairbox(m,.0,-1.482,3.132,3.096,.042,.54,'edd6b3',.006)
    sign(m,'PUZZLES',0.,-1.509,3.144,1.924,.32,'6b4871',0)
    for s in [-1.,1.]:
        with m.coat('a44b37'):
            thread(m,[(1.245*s+.131*cos(a),-1.511,3.136+.076*sin(a))for a in np.linspace(.0,2*pi,21)],.008,G,6)
            thread(m,[(1.245*s+.131*cos(a),-1.511,3.136+.078*sin(a)+.064)for a in np.linspace(.0,2*pi,21)],.008,G,6)
    with basis(m,2.86,-2.085,3.158,-pi*.5):
        fairbox(m,.0,.0,.0,2.133,.131,.427,'53415d',.008)
        for a in [0.,pi]:
            with basis(m,ang=a):
                sign(m,'COCKTAILS   /   BEER',0.,-.074,.0,1.921,.174,'efdaa5',0)
        for v in [-.872,.723]:m.box((v,.0,-.227),(.063,.077,.145),DARK,.003)
def build(w):
    h=MIX;m=Surface();n=Module()
    body(m,n,h);timber(m,h,-2.339,2.399,0.);marquee(m,h.w)
    machines(m);menu(m);roller(m,-2.174,.129,2.754,1.081,.734)
    w.add(h,dress(m,'fair',rays=26,scale=3.613),n)
    warm(w.p,h,-.346,-.979,2.44,(-.394,.332,1.451),356,81,(1.,.849,.771))
    for x in [-1.981,1.981]:warm(w.p,h,x,-1.94,2.617,(x,-.969,.966),161,81)
    for i,(e,t,g) in enumerate([((.1,-7.061,1.67),(.0,-1.513,1.712),78.),((3.231,-4.732,1.667),(.164,-1.297,1.819),78),((-1.066,-3.146,1.642),(-1.093,-1.091,1.603),68),((6.124,-8.672,1.675),(-3.489,-1.641,1.822),82)]):
        for sky in ([1,3,5]if i in (0,3)else [1]):w.cameras.append(h.view(7550+i,e,t,g,sky))
