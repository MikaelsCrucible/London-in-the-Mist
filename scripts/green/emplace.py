import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The two sides of the Embankment Place underpass share an arch pitch but
have independent tenants. A clear public passage through the original kerbs
is retained. No correction beyond the project green edge."""
from grocers import *
REF=["https://www.google.com/maps/@51.5070519,-0.122931,7a,90y,302h,92t/data=!3m7!1e1!3m5!1soVxQL9ACZoX7aRHp8XKanQ!2e0","https://www.google.com/maps/@51.5070519,-0.122931,7a,90y,233.2h,92.68t/data=!3m7!1e1!3m5!1soVxQL9ACZoX7aRHp8XKanQ!2e0","https://www.google.com/maps/@51.5070519,-0.122931,7a,90y,151.45h,94.14t/data=!3m7!1e1!3m5!1soVxQL9ACZoX7aRHp8XKanQ!2e0","https://www.google.com/maps/@51.506925,-0.1221513,6a,90y,310h,94t/data=!3m7!1e1!3m5!1sezTz7zGgy5yWlrbJ4mZLXA!2e0","https://ratings.food.gov.uk/business/414754","https://restaurants.subway.com/united-kingdom/en/london/19-20-embankment-place","https://www.allinlondon.co.uk/directory/gift-shops/237681-gift-box-britain"]
FRONTAGE=J.child('Gifts • A P Food Express • Subway',-46.687,7.927,G,angle=pi*.5)
PITCH=3.827
def spine(m,x):
    for s in [-1,1]:
        a=x+s*.185
        ballast(m,a,-.021,3.064,.368,P,21)
        m.box((a,.067,3.451),(.354,.18,.806),L,.009,shade=.135)
        m.box((a,-.065,2.971),(.375,.098,.063),'Stone',.007)
    m.box((x,.107,1.925),(.848,.134,3.979),'Stone',.006,shade=.229)
    bracket(m,x,-.088,3.38,True,.812)
def case(m,n,i,shop):
    R=1.461
    B=2.141;H=.575
    x=(i+.5)*PITCH
    spandrel(m,R+.017,B,H+.018,3.796,.0,P,.124)
    hoop(m,R,B,H,.07,'afa993',4,'292e2e',False)
    with m.coat('b0ab9f'):sweep(m,R+.056,B,H+.044,-.012,.098,.011,T)
    for s in [-1,1]:
        m.box((s*(R+.027),.031,B*.5),(.081,.226,B+.036),FORGE,.004)
        m.box((s*(PITCH/2-.077),.086,3.269),(.132,.217,1.03),P,.011,shade=.146)
    stop(m,0.,-.116,3.712,2.819)
    m.box((0.,-.013,3.403),(PITCH-.519,.037,.032),'Granite',.002)
    m.box((.0,.911,3.977),(PITCH-.007,2.13,.482),'Rail',.003)
    if shop:
        m.box((0.,1.573,1.563),(PITCH-.09,.083,3.37),'Old oak',.011)
        for u in [-1,1]:m.box((u*1.783,.868,1.127),(.153,1.396,2.592),'Bone china',.005)
        m.box((0.,1.001,.032),(PITCH-.081,1.86,.133),'Bar tiles',.009)
        m.box((.0,.916,2.307),(2.969,1.657,.042),'Canopy light',.006)
        if i<4:giftname(m,i);gifts(m,i)
        elif i<6:groceries(m,n,i)
        else:sandwich(m,i)
        mullions(m,0.,.041,R,B,cols=4,paint='262b2c')
        for j in range(4):
            x=(j-1.5)*R*.5
            pane(m,x,.036,.5*B,R*.5-.026,B-.051,V)
            if i in (2,4,7) and j in (1,2):
                handle=(1.5-j)*2
                a=x+handle*.258
                for z in [.884,1.231]:
                    m.tube((a,-.021,z),(a,-.122,z),.017,'Steel tubes',9)
                m.tube((a,-.12,.884),(a,-.12,1.231),.018,'Nickel',10)
                m.box((x,.021,.077),(R*.5-.057,.068,.117),'Steel band',.007)
                for k in range(5):disk(m,x+.124*(k-2),-.021,1.473,.026,.026,'Vellum',9)
        if i in(0,5,7):
            sign(m,['26','25','24','23','22','21','20','19'][i],R+.181,-.056,1.799,.091,.062,'292924',3)
    else:
        if i in (1,3,6):
            bow(m,'OCEAN LEISURE',1.755,2.299,.458,-.088,.287,2.543,.167)
        if i in(0,5,8):shutter(m,0.,.053,R*2,B,'5a6261')
        elif i in (1,2,4):
            vertical(m,.0,.11,B/2,2*R,.077,B,'264b90')
            with m.coat('c9cfca'):
                for zone in [-1,1]:
                    for k in range(17):
                        z=.167+.1094*k
                        thread(m,[(zone*1.093+t,.032,z+.033*sin(t*18))for t in np.linspace(-.32,.32,15)],.023,T,5)
                for j in [-1,1]:
                    a=j*.369
                    for k in range(4):
                        z=.369+.419*k
                        if (k+j)%2:
                            for s in [-1,1]:
                                pierce(m,[(a-.156,z+.136*s),(a,z),(a+.156,z+.136*s)],.031,.006,T)
                        else:
                            disk(m,a,.031,z,.121,.127,T,21)
                            with m.coat('254580'):disk(m,a,.026,z,.082,.088,T,17)
            mullions(m,.0,-.027,R,B,cols=4,paint='25405a')
            pane(m,.0,-.024,.5*B,R*2,B-.056,V)
        elif i in (3,7):display(m,R,B,1 if i==3 else 2,3)
        else:
            leaf(m,.0,.035,1.178,B,True)
            for s in [-1,1]:shutter(m,s*1.043,.067,.812,B,'304558')
        m.box((0.,.598,1.436),(PITCH,.197,2.97),'Black bronze')
def shops(w):
    for h,k,total in [(FRONTAGE,True,8),(WEST,False,9)]:
        for i in range(total):
            m=Surface();n=Module();x=(i+.5)*PITCH
            title=(['Gift Box Britain']*4+['A P Food Express']*2+['Subway']*2)[i] if k else 'Ocean Leisure • service arcade'
            hh=h.child(title+' '+str(i+1),x)
            case(m,n,i,k)
            spine(m,-PITCH*.5)
            if i==total-1:spine(m,PITCH*.5)
            n.box((0.,.449,1.88),(PITCH+.011,.898,4.04),P)
            if k:
                # Fixtures at the forward edge of the soffit wash the merchandise and the rear of the case.
                for side in (-1,1):
                    spot(w.p,hh,side*.732,.162,2.189,side*.702,1.068,.823,312 if i<4 else 329,101,(1.,.951,.85) if i>3 else (1.,.804,.664),name='Embankment display')
                warm(w.p,hh,.0,-1.343,3.451,(.0,.056,2.207),516,91,(1.,.886,.719))
            if not k and (i%2==0):
                warm(w.p,hh,.105,-1.163,3.179,(.223,-.02,.86),335,82,(1.,.814,.543))
            w.add(hh,m,n)
def roof(w):
    m=Surface();n=Module()
    # Independent longitudinal members under the old railway. A pressed central
    # screen breaks up the broad black plane in the street view.
    m.box((AXIS,23.738,9.497),(12.426,32.663,.811),'Rail')
    for i in range(22):
        x=AXIS+(i-10.5)*.551
        m.box((x,24.038,9.014),(.041,31.823,.192),'Steel band')
        m.box((x,24.038,8.922),(.126,31.823,.026),'Steel band',.003)
    for j in range(66):
        y=8.977+j*.469
        h=.122 if j%4==0 else .026
        m.box((AXIS,y,8.875),(12.323,.044,h),'Dull lead')
        if j%4==0:
            m.box((AXIS,y,8.812),(12.29,.101,.019),'Steel band')
            for x in [-44.31,-36.72]:
                m.band(x,y,8.783,.152,.076,'Steel band',12)
                m.band(x,y,8.743,.111,.029,'Lamp globe',12)
    m.box((-34.013,42.216,7.206),(1.004,.584,4.357),P,.01)
    m.box((-45.704,38.744,7.073),(2.213,.367,4.306),'Granite',.007)
    n.box((-45.647,38.772,7.109),(2.123,.399,4.113),P)
    # End and outer return shield the back of the display cabinets.
    for i in range(9):
        y=7.976+(i+.5)*3.393
        m.box((-49.112,y,7.421),(.274,3.397,4.893),'Stock',.004,shade=.13)
        m.box((-49.283,y-1.69,7.332),(.341,.36,4.722),'Brick red',.009)
    m.box((-47.954,7.99,7.369),(2.537,.272,4.838),'Limestone grey',.008)
    m.box((-47.854,38.481,7.307),(2.877,.269,4.934),'Limestone grey',.008)
    m.box((-47.949,23.275,9.382),(2.376,30.677,1.154),'Rail',.004)
    n.box((-47.879,23.287,7.33),(2.567,30.715,4.912),'Stock')
    w.add(J,m,n)
def build(w):
    w.p.credit+=REF
    shops(w);roof(w)
    w.p.notes+=['21–22 A P Food Express, 19–20 Subway, 23–26 Gift Box Britain. Arched grille shape, sign colours and specific shop fittings reference the available July 2022 street view, listings independently checked. Internal displays only. There is no attempt to reproduce current stock or opening times.']
    for i,(p,t,a)in enumerate([((-41.04,30.03,6.861),(-46.691,27.261,7.34),89),((-41.364,24.721,6.761),(-46.75,18.649,7.274),82),((-44.487,21.617,6.724),(-46.81,21.433,6.545),77),((-43.219,27.621,6.781),(-46.671,26.879,7.22),84),((-41.493,32.796,6.832),(-46.763,35.443,7.381),79),((-44.062,31.231,6.732),(-46.613,35.467,6.617),73),((-44.043,14.681,6.694),(-46.881,13.415,6.166),69),((-41.021,31.657,6.769),(-34.553,20.021,7.224),84),((-39.08,15.417,6.79),(-45.161,29.367,7.228),77),((-39.994,39.12,6.8),(-40.41,8.199,7.),72),((-40.624,7.996,6.793),(-40.692,37.381,7.623),75),((-45.748,9.221,6.78),(-45.637,31.369,7.222),77)]):
        for sky in [1,5]if i in (0,8)else [1]:w.cameras.append(J.view(8260+i,p,t,a,sky))
