import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Former Ocean Leisure. Thames-side display cases below the station throat.
The 2025 street view retains the sign and boarded product advertising even though
the shop closed in 2023. Do not mark the unit as a business open to visitors."""
from tideprint import *
from fascia import *
from edgestock import band
PITCH=(27.88-2*2.684)/6.
def mullions(m,x,t,r,b,ornate=False,cols=3,paint=GREEN):
    with m.coat(paint):
        for i in range(cols+1):
            a=x-r+2*r*i/cols
            m.box((a,t,b*.5),(.047 if i in (0,cols)else .031,.081,b+.013),T,.003)
            if i in(0,cols):m.box((a,t-.042,b*.5),(.067,.032,b-.008),T,.003)
        m.box((x,t,.032),(2*r,.122,.072),T,.007)
    with m.coat('48504b'):
        for i in range(cols+1):
            a=x-r+2*r*i/cols
            m.box((a,t-.047,b*.5),(.009,.011,b-.026),T,.002)
            for j in [.203,b-.248]:m.tube((a,t-.051,j),(a,t-.057,j),.007,'Steel',6)
def display(m,r,b,idx,n):
    # Recessed glazing, old graphics on compound boards, shadow box and kick rail.
    m.box((.0,.386,b*.5),(r*2+.04,.199,b+.041),F)
    for j in range(n):
        a=-r+(2*j+1)*r/n
        q=r/n-.014
        if (idx,j) in [(1,2),(5,1),(7,0),(3,1)]:
            vertical(m,a,.257,b*.5,2*q,.035,b-.06,'192129')
            for k in range(16):
                z=.113+k*.131
                m.box((a,.232,z),(q*1.921,.027,.031),'Quay • blackened steel',.003)
            if idx==1:
                vertical(m,a,.181,1.435,.164,.005,.221,'e4dcc1',.0)
                sign(m,'CLOSED',a,.175,1.492,.146,.017,'2d3130',1)
                for k in range(4):vertical(m,a,.173,1.451-k*.019,.097,.002,.007,'44515c',.0)
        elif (idx,j) in [(1,1),(4,2),(7,1),(2,0)]:
            vertical(m,a,.131,b*.5,2*q,.04,b-.028,'a4adb4')
            vertical(m,a,.102,1.632,2*q,.016,.056,'384451')
            for k in range(9):
                vertical(m,a,.091,1.58-k*.157,2*q-.031,.008,.006,'8d9895',0.)
        else:
            k=([1,3],[0,3,5],[4,2,3],[5,0,3],[7,6,1],[2,1,6],[4,3,5],[6,0,7])[idx][j]
            transfer(m,a,.17,q-.004,b-.068,k,238+31*idx+j)
        pane(m,a,.065,b*.5,q*2+.009,b-.02,V)
    mullions(m,0.,.054,r,b,cols=n)
def casement(w,m,x,k,length):
    b=2.381;h=.519 if k in (0,7) else .496;r=.688 if k in (0,7) else 1.133
    with basis(m,x,.0,0.):
        for s in [-1.,1.]:
            width=(length*.5-r-.021)
            ballast(m,s*(r+.021+width*.5),.0,3.029,width,P,k*9+int(s))
        spandrel(m,r+.021,b,h+.02,3.419,-.004,P,.203)
        with m.coat('c5bfae'):sweep(m,r+.031,b,h+.05,-.012,.255,.022,T)
        hoop(m,r,b,h,.053,'9b9989',2 if k in (0,7) else 3,GREEN if k<6 else '25355b')
        # Stepped voussoirs carry mouldings rising to a square joint between bays.
        for s in [-1,1]:
            width=length*.5-r-.021
            band(m,min(s*(r+.021),s*length*.5),max(s*(r+.021),s*length*.5),.076,3.169,.14,.31,P,.005,.168)
            vertical(m,s*(length*.5-.188),-.04,3.542,.376,.211,.672,'b4ad9f',.008)
        m.box((0.,.089,3.598),(length-.006,.147,.405),L,.005,shade=.107)
        m.box((.0,-.058,3.36),(length-.191,.069,.036),'Granite',.006)
        if k in (1,3,5):
            bow(m,'OCEAN LEISURE',1.486,2.526,.393,-.091,.309,2.21,.143)
        if k in (2,4):
            m.box((.0,-.081,2.837),(.491,.049,.284),'Marine',.021)
            with m.coat('b6c9c9'):
                pierce(m,[(-.157,2.848),(.003,2.814),(.154,2.847),(.107,2.781),(-.092,2.78)],-.109,.004,T)
                pierce(m,[(.007,2.928),(.007,2.852),(.135,2.877)],-.109,.003,T)
            sign(m,'MARINE',.0,-.116,2.743,.278,.035,'d4d3c4')
        if k in (6,7):
            # 2025 view of the north corner has two blue-trimmed shutters.
            for i in range(51):
                with basis(m,.0,.076,.011+.0465*i,.212,'x'):
                    m.box((0.,.0,.0),(r*2,.052,.045),'Steel band',.004)
            for s in [-1,1]:
                vertical(m,s*r,.022,b*.5,.077,.142,b+.038,'223256',.006)
            vertical(m,0.,.0,.035,2*r,.091,.086,'29394e',.005)
        else:display(m,r,b,k,3 if k else 2)
        stop(m,.0,-.062,3.68,1.423 if k else 1.113)
        bracket(m,length*.5,-.102,3.543,True,.883 if k==0 else 1.147)
    if k in(0,2,4,6,7):warm(w.p,RIVER,x+.19,-.92,3.319,(x,.22,1.131),365,87,(1.,.84,.614))
def power(m):
    # Corner utilities at 6A. Rain tracking at the foot of the smaller cabinet.
    for x,w,h in [(-.135,.605,.682),(.307,.196,.551)]:
        with m.coat('2c403a'):
            m.box((x,-.232,.5*h),(w,.306,h),T,.015)
            m.box((x,-.242,h),(w+.026,.334,.042),T,.011)
            m.box((x,-.38,.5*h),(w-.037,.053,h-.096),T,.009)
        for k in range(6):
            vertical(m,x,-.409,h-.081-k*.017,.686*w,.009,.008,'172526',.002)
        for k in (.19,.72):
            vertical(m,x-.445*w,-.413,h*k,.021,.021,.056,'243236',.004)
        m.tube((x+.33*w,-.402,.48*h),(x+.33*w,-.429,.48*h),.012,'Nickel',9)
    with m.coat('142e38'):disk(m,.047,-.022,1.066,.161,.091,T)
    with m.coat('d4d6c9'):disk(m,.047,-.024,1.066,.148,.08,T)
    sign(m,'6A',.047,-.027,1.065,.165,.079,'192a32',3)
    vertical(m,-.01,-.033,1.464,.34,.043,.157,'74413c',.005)
    vertical(m,-.01,-.058,1.466,.306,.013,.132,'abb4a9',.001)
    sign(m,'NORTHUMBERLAND',-.01,-.066,1.487,.266,.028,'293e42')
    sign(m,'AVENUE WC2',-.01,-.066,1.441,.219,.033,'293e42')
def frontage(w):
    m=Surface();n=Module()
    # Slender oval drum at the corner instead of a railway pier on the cycle lane.
    # The rounded return ties the two façades together without a square butt joint.
    for j,u in enumerate([-.07,28.412]):
        y=1.237
        with m.coat('cfcab8'):
            lathe(m,u,y,[(1.156,.116),(1.154,.604),(1.123,.626),(1.117,3.126),(1.148,3.18),(1.246,3.233),(1.283,3.421)],T,44,smooth=True)
        lathe(m,u,y,[(1.165,-.16),(1.163,.44),(1.178,.469),(1.158,.512)],L,44,smooth=True)
        for rad,z,hei in [(1.273,3.29,.089),(1.263,3.397,.038),(1.383,3.834,.152)]:
            m.band(u,y,z,rad,hei,P,36,rad+.021)
        for a in np.linspace(0,tau,17)[:-1]:
            with basis(m,u,y,0.,a):
                pierce(m,[(-.097,3.377),(.097,3.377),(.132,3.796),(-.132,3.796)],-1.362,.304,P)
        n.band(u,y,1.82,1.116,3.973,T,20)
        m.band(u,y,3.631,1.137,.473,L,32)
        m.band(u,y,4.24,1.419,.714,P,32)
        m.band(u,y,4.633,1.494,.113,'Stone',32)
        m.band(u,y,4.805,1.451,.294,P,32)
        # Thin damp streaks : uneven in both length and value.
        g=Random(22812+j)
        for i in range(74):
            z=g.uniform(.094,.417)
            with basis(m,u,y,.0,g.random()*tau):
                with m.coat(g.choice(['7a7259','9f9477','846f55','756c51'])):
                    pierce(m,[(-.028,.036),(.014,.058),(.011,z),(-.005,z+.062)],-1.169,.006,T)
    for i in range(8):
        wide=2.684 if i in (0,7) else PITCH
        x=(i-.5)*PITCH+2.684 if i else 1.342
        if i==7:x=27.88-1.342
        casement(w,m,x,i,wide)
    power(m)
    m.box((13.967,.853,2.378),(28.194,.69,4.971),'Stone')
    m.box((13.967,.237,4.169),(27.987,.461,.797),'Granite',.014)
    n.box((13.967,.932,2.139),(28.078,1.848,4.623),P)
    n.box((0.,-.118,.294),(.682,.56,.748),P)
    w.add(RIVER,m,n)
def build(w):
    frontage(w)
    w.p.notes+=['Ocean Leisure is a closed frontage, with arched signboards and original hand-built marine graphics. Signs refer to the July 2025 appearance and are not an assertion of current trading.']
    for i,(p,t,a)in enumerate([((14.29,10.68,6.861),(4.62,13.075,7.517),90),((9.912,8.156,6.752),(4.637,13.791,7.4),76),((8.731,11.739,6.68),(4.563,14.745,7.334),74),((9.635,17.615,6.742),(4.622,29.338,7.311),82),((11.544,28.899,6.759),(4.638,27.951,7.334),76),((9.99,37.182,6.78),(4.604,19.772,7.14),72),((7.113,12.116,6.764),(4.622,13.766,6.517),73)]):
        for sky in [1,3]if i in (2,5)else [1]:w.cameras.append(J.view(8230+i,p,t,a,sky))
