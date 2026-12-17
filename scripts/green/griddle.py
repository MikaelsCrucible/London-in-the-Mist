import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""South Bank summer hatch with a split red brick wall, short palm crank,
a folding red-and-ivory awning and the hot plate modelled at street height."""
from undercroft import *
WHITE='efe7d3'; RED='c63324'; VINT='a42524'
def frontage(m,h):
    w=h.w
    fairbox(m,0.,-1.21,.543,w,.093,1.022,'6f392b')
    for s in [-1.,1.]:
        fairbox(m,s*2.445,-1.223,1.784,1.132,.105,1.644,WHITE)
    fairbox(m,0.,-1.221,2.446,w,.131,.424,WHITE)
    for k in range(9):
        fairbox(m,0.,-1.293,2.266+.059*k,w-.041,.021,.056,WHITE)
    # Running bond with corner returns. Irregular softened arrises catch the strip lights.
    rnd=Random(21871)
    for i in range(19):
        z=.052+.0821*i
        spans=[(-w/2,w/2)] if z<1.04 else [(-w/2,-1.889),(1.889,w/2)]
        for a,b in spans:
            x=a-(.146 if i%2 else .0)
            while x<b-.011:
                v=x+.286;lo=max(a,x);hi=min(v-.007,b)
                if hi-lo>.015:
                    fairbox(m,(lo+hi)*.5,-1.27+rnd.uniform(-.005,.003),z,hi-lo,.111,rnd.uniform(.073,.079),rnd.choice(['b93126','c5302b','b93127','c93526','a92b25','c53129']),.005)
                x=v
    for s in [-1.,1.]:
        for i in range(7):
            fairbox(m,s*2.444,-1.291,1.644+i*.093,1.112,.062,.092,WHITE)
        for k in range(12):
            u=-1.083+.197*k
            fairbox(m,s*(w*.5+.015),u,1.436,.044,.191,2.321,WHITE)
            fairbox(m,s*(w*.5+.044),u,.761,.017,.191,1.058,RED)
    fairbox(m,0.,-1.484,1.069,4.011,.087,.119,VINT)
    m.box((0.,-1.491,1.142),(4.028,.089,.026),U,.004)
    for s in (-1.,1.):
        fairbox(m,s*1.887,-1.283,1.675,.078,.161,1.193,'a53425')
    fairbox(m,0.,-1.262,.089,w+.006,.199,.142,'752a19',.007)
def awning(m,w):
    span=4.581;theta=np.linspace(0.,pi*.481,9)
    count=37
    for k in range(count):
        x0=span*(k/count-.5);x1=x0+span/count
        path=[(-1.33,2.752),(-1.717,2.749)]+[(-1.776-.482*sin(t),2.324+.424*cos(t))for t in theta]
        with m.coat('db4323'if k%2==0 else 'f5ead2'):
            weave(m,[[(x,y,z)for x in (x0,x1)]for y,z in path],G,closed=False)
    for i in np.linspace(-span*.5,span*.5,6):
        thread(m,[(i,y+.012,z-.012)for y,z in path],.012,ALU,7)
    for s in [-1,1]:
        m.tube((s*2.258,-1.314,1.861),(s*2.258,-2.256,2.334),.018,ALU,8)
        m.tube((s*2.258,-1.348,2.267),(s*2.258,-2.262,2.33),.023,U,10)
    m.tube((-2.323,-2.239,2.345),(2.323,-2.239,2.345),.026,U,10)
    for i in range(14):
        x=span*(i/14.-.5)
        with m.coat('be301d'):
            a=[(x+t*span/14.,2.334-.124-.039*sin(pi*t))for t in np.linspace(0,1,8)]
            pierce(m,[(x,2.364),(x+span/14,2.364),*a[::-1]],-2.263,.031,G)
    sign(m,'HOT DOGS    -    FRIES    -    COLD DRINKS',0.,-2.277,2.281,3.921,.073,'fff1da',0)
    fairbox(m,0.,-1.281,2.968,w+.072,.168,.519,'cc5229')
    for k in range(66):
        fairbox(m,((k+.5)/66.-.5)*w,-1.37,2.962,w/66.-.002,.029,.442,'ede4d1')
    for s in [-1.,1.]:
        m.box((s*1.712,-1.126,2.978),(.092,.147,.591),WO,.007)
    fairbox(m,.0,-1.431,3.083,2.196,.125,.759,'db562b',.012)
    fairbox(m,.0,-1.498,3.081,2.078,.046,.68,'fff1da',.005)
    sign(m,'HOT DOGS',.022,-1.532,3.071,1.864,.324,'ba311c',0)
    sign(m,'HOT DOGS',0.,-1.537,3.098,1.864,.324,'213143',0)
    sign(m,'BY FRANK!',2.062,-1.398,2.959,1.64,.246,RED,0)
    sign(m,'FRIES - DOGS',-2.061,-1.394,3.034,1.219,.105,RED)
    sign(m,'COLD DRINKS',-2.06,-1.393,2.876,1.226,.114,RED)
    for u in [-2.04,2.04]:fixings(m,u,-1.391,2.961,.85,.173)
def service(m):
    r=Random(859)
    for k in [-1,1]:card(m,2.489*k,-1.362,1.751,.624,.818,['HOT DOGS','CLASSIC','LOADED','FRIES','DRINKS']if k<0 else ['FRANK!','KETCHUP','MUSTARD','ONION','PICKLES'],r,OAK,L,Z)
    fairbox(m,.0,.965,1.852,4.66,.026,1.271,WHITE)
    # Original mustard line drawing above the griddle.
    with m.coat('b32a21'):
        thread(m,[(.31+1.38*u,.932,1.87+.177*sin(12.5*u)-.266*u)for u in np.linspace(-1,1,79)],.042,G,7)
    for j in range(3):
        u=-1.331+j*1.342
        m.box((u,.818,1.293),(1.257,.483,.28),Z,.034)
        m.box((u,.561,1.263),(1.21,.053,.154),U,.011)
        for k in range(5):
            m.tube((u+(k-2)*.224,.536,1.256),(u+(k-2)*.224,.487,1.256),.051,Z,10)
        for k in range(11):
            a=u+(k-5)*.101
            m.tube((a,.59,1.439),(a,.978,1.439),.008,U,7)
        m.box((u,.628,2.388),(1.336,.582,.176),STEEL,.014)
    for j in range(6):
        x=-.967+j*.378;y=-1.037+r.uniform(-.042,.047)
        m.box((x,y,1.146),(.293,.141,.011),L,.002)
        hotdog(m,x,y,1.174,.164)
        for k in [-1,1]:m.box((x,y+k*.062,1.157),(.293,.011,.024),L,.002)
    for j in range(5):
        x=-1.688+.094*j
        with m.coat('be2a26'if j%2 else 'd99731'):
            m.band(x,-1.031,1.227,.034,.17,G,10,.044)
            m.band(x,-1.031,1.342,.035,.061,G,9,.006)
    till(m,.973,-1.237,1.141,.125)
    drinks(m,1.504,-1.195,1.141,6,431)
    string(m,-2.749,2.749,-1.499,2.763,.322)
def build(w):
    h=DOGS;m=Surface();n=Module()
    body(m,n,h,E);frontage(m,h);awning(m,h.w);roller(m,-1.129,.196,2.779,1.051,.643);service(m)
    w.add(h,dress(m,'fair',rays=27,scale=3.64),n)
    warm(w.p,h,.03,-.892,2.427,(.0,.253,1.46),235,81,(1.,.823,.641))
    for j in [-1.,1.]:warm(w.p,h,j*1.411,-1.823,2.551,(j*1.091,-1.307,.897),174,69)
    for i,(eye,aim,deg) in enumerate([((1.783,-8.712,1.674),(.043,-1.659,1.751),68),((-3.18,-5.472,1.62),(.02,-1.177,1.911),72),((.279,-3.405,1.671),(.131,-.953,1.583),72),((6.953,-5.922,1.769),(-2.621,-1.288,1.7),72)]):
        for sky in [1,5] if i in (0,2)else [1]:w.cameras.append(h.view(7520+i,eye,aim,deg,sky))
