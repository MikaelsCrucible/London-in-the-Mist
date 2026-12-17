import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Queen's Walk. Real uses from OSM, custom curved kiosks and public conveniences."""
from exterior import *
from visitors import literature,reader,mapcard
from dining import drinks
from math import hypot
HARD='Black bronze';SHADE='Tarred iron';DARK='Old oak';CEDAR='Teak';MINT='Oxide';BLUE='Travel • cased blue'
def coordinate(v,a,b):
    return a*cos(v),b*sin(v),atan2(b*cos(v),-a*sin(v))
def hatch(m,u,hot,r,i):
    m.box((0,.066,1.542),(u+.057,.043,2.296),HARD)
    m.box((0,-.015,.413),(u+.075,.184,1.242),DARK,.005)
    slat(m,0,-.132,.13,u+.024,.805,CEDAR,.019,.049)
    m.box((0,-.353,.982),(u*1.259,.65,.077),'Nickel',.009)
    m.box((0,-.408,1.024),(u*1.273,.653,.036),IV,.006)
    if hot:
        for j in range(3):
            z=1.085+j*.369
            m.box((0,-.357,z),(u,.403,.022),'Nickel',.003)
            m.box((0,-.544,z+.017),(u-.012,.019,.039),'Gold',.003)
            if i in (-2,1):
                for x in [-.246,-.119,.006,.133,.257]:
                    m.band(x,-.332,z+.1,.05,.186,r.choice([BLUE,'Red cloth','Glass bottle'if 'Glass bottle'in pk.palette else MINT,IV]),12,.054)
                    m.band(x,-.331,z+.201,.058,.024,IV,11)
            else:
                for k in range(3):
                    x=(k-1)*.213
                    with basis(m,x,-.356,z+.046,.14,'x'):
                        thread(m,[(.081*cos(a),.069*sin(a),.004*sin(a*5))for a in np.arange(16)*tau/16],.031,r.choice(['Cafe gold','Teak','Gold']),7,True)
                        for j1 in range(11):
                            q=r.random()*tau;sphere(m,.081*cos(q),.069*sin(q),.028,.009,.004,.008,'Linen',5,3)
            m.box((.018,-.57,z+.057),(.147,.011,.089),JET,.002)
            m.box((.018,-.577,z+.074),(.118,.005,.009),IV)
        m.box((0,-.2,2.478),(u*.916,.031,.453),JET,.009)
        for j in range(4):m.box((0,-.222,2.581-j*.081),(u*r.uniform(.57,.84),.02,.008),IV)
    else:
        if i%2:
            literature(m,0,-.275,1.031,.681,4,r)
            mapcard(m,0,-.116,1.982,u*.89,.797,r)
        else:
            m.box((0,-.216,1.386),(.459,.088,.334),JET,.013)
            m.band(0,-.187,1.164,.046,.271,STEEL)
            reader(m,.114,-.543,1.045)
            m.tube((0,-.553,1.762),(0,-.611,1.762),.149,STEEL,24)
            for j in range(6):m.box((0,-.621,1.657+j*.039),(.172,.021,.015),JET,.004)
            m.box((.177,-.193,2.258),(.231,.037,.221),BLUE,.007)
            words(m,str(i//2+2),.177,-.221,2.258,.112,.133,PAPER)
    for s in (-1,1):m.box((s*u*.502,-.342,1.833),(.041,.483,1.659),'Nickel',.004)
    pane(m,0,-.589,1.88,u*1.087,1.451,'Laminated')
    m.box((0,-.273,2.614),(u*1.181,.662,.183),MINT if not hot else 'Red cloth',.005)
    m.box((0,-.64,2.694),(u*1.219,.127,.137),'Nickel',.004)
    m.box((0,-.524,2.516),(u*.914,.046,.02),'Deck light')
def pod(p,gone,hot=False):
    r=Random(305+int(hot))
    if hot:
        h=frame(2340).child('Simit Sarayi · oval kiosk',.857,4.141,angle=.176)
        a=6.264;b=4.523;z=3.37
        ids=range(2330,2345)
    else:
        h=frame(208).child('Fast track · oval kiosk',.791,4.005,angle=.13)
        a=6.273;b=4.41;z=3.197
        ids=range(197,213)
    strip(gone,ids,h.name)
    m=Surface();clip=Module()
    with basis(m,0,0,0,scale=(a,b,1)):
        m.band(0,0,.021,1.004,.259,'Granite',72)
        m.band(0,0,z-.224,1.002,.613,DARK,72)
        m.band(0,0,z+.014,1.156,.133,'Toughened • roofs',72)
        m.band(0,0,z-.019,1.041,.073,'Nickel',72)
        clip.band(0,0,1.198,1.002,2.943,JET,44)
    for j in range(-12,12):
        t=j*tau/24
        x,y,theta=coordinate(t,a,b)
        L=hypot(a*sin(t),b*cos(t))*tau/24
        with basis(m,x,y,0,theta):
            if abs(j)<=2:
                hatch(m,L,hot,r,j)
                with basis(clip,x,y,0,theta):clip.box((0,-.32,1.219),(1.107*L,.591,2.698),JET)
            elif j==-7 or (not hot and j==6):
                paneldoor(m,0,-.016,.125,1.162,2.477,DARK,'Teak',False,False)
                for sign in [-1,1]:
                    m.box((.658*sign,.073,1.437),(.398,.153,2.917),DARK,.01)
                m.box((0,-.074,2.719),(L+.062,.273,.179),CEDAR,.008)
                m.box((0,-.174,1.77),(.387,.057,.271),STEEL,.007)
                words(m,'STAFF',0,-.214,1.784,.298,.071,JET)
            else:
                m.box((0,.169,1.433),(L+.013,.243,2.994),DARK,.006)
                n=int(L/.098)
                for k in range(n):
                    v=t+((k+.5)/n-.5)*tau/24.
                    px,py,th=coordinate(v,a,b)
                    with basis(m,*((np.array([px-x,py-y,0])@rotate(theta,'z')).tolist()),ang=th-theta):
                        m.box((0,.016,1.481),(hypot(a*sin(v),b*cos(v))*tau/24/n-.006,.081,2.727),CEDAR if k%7!=4 else 'Old oak',.006,shade=r.uniform(.01,.17))
                        for height in [.391,2.429]:
                            if k%4==0:m.tube((0,-.022,height),(0,-.034,height),.008,'Black bronze',6)
            # white cantilever truss and stained fascia follow the ellipse
            m.box((0,-.044,2.838),(L+.061,.169,.183),'Nickel',.005)
            m.tube((0,.493,2.788),(0,-.889,z+.007),.046,'Cill white',8)
            m.tube((0,.055,z-.229),(0,-.48,z+.006),.019,'Cill white',7)
            m.tube((0,-.934,z-.035),(0,1.399,z-.035),.047,'Nickel',8)
    for d,diam,ht,k in [(1.164,.05,z+.007,STEEL),(1.138,.028,z+.082,IV),(1.023,.052,z-.256,'Nickel')]:
        thread(m,[(a*d*cos(t),b*d*sin(t),ht)for t in np.arange(72)*tau/72],diam,k,8,True)
    # bowed three-part canopy sign
    for i,v in enumerate(['SIMIT','SARAYI','BAKERY'] if hot else ['FAST','TRACK','TICKETS']):
        x,y,th=coordinate((i-1)*.482,a+.714,b+.614)
        with basis(m,x,y,2.827,th):
            m.box((0,.013,0),(2.373,.135,.479),'Red cloth'if hot else BLUE,.039)
            words(m,v,0,-.074,0,1.448,.219,PAPER)
    h.add(p,m,'Blocks')
    collision(p,clip,h.p,h.a,h.name)
    warm(p,h,6.579,.082,2.544,(6.507,.083,1.234),88,69)
    return h
def glass_return(p,gone):
    # Boundary crosses the back of the square lodge. Do not alter anything across it.
    strip(gone,[1677,1679,1680],'London Eye backstay enclosure')
    h=frame(1680);m=Surface()
    for x,y,w,a in [(0,-.093,4.533,0),(2.195,1.739,3.609,pi/2),(-2.208,1.719,3.571,-pi/2)]:
        with basis(m,x,y,0,a):
            m.box((0,.031,1.26),(w,.146,2.887),'Oxide',.018)
            m.box((0,-.081,1.263),(w,.047,2.416),'Verdigris',.005)
            for u in split(0,5,w):
                pane(m,u,-.132,1.437,w/5-.011,2.429,'Laminated')
                for sign in [-1,1]:
                    m.box((u+sign*(w/10-.004),-.138,1.446),(.014,.086,2.59),STEEL)
                    for b in [.382,2.436]:m.tube((u+sign*(w/10-.066),-.142,b),(u+sign*(w/10-.066),-.176,b),.021,STEEL,9)
            for z in [.078,2.63]:
                m.box((0,-.063,z),(w+.066,.316,.203),STEEL,.007)
            m.tube((-w/2,-.184,2.766),(w/2,-.184,2.766),.029,'Nickel',8)
    h.add(p,m,'Blocks')
    return h
def public(p,gone):
    strip(gone,range(1655,1661),'Jubilee Gardens conveniences')
    r=Random(2606)
    for j in range(1655,1661):
        h=frame(j);w=h.w;m=Surface();clip=Module()
        m.box((0,-.111,1.983),(w+.176,.474,4.197),'Black bronze',.009)
        m.box((0,-.255,.161),(w+.232,.393,.367),'Granite',.005)
        for z,dep,t,col in [(3.938,1.824,.229,'Old oak'),(4.151,2.133,.249,'Teak'),(4.293,2.148,.052,STEEL)]:
            m.box((0,-.541,z),(w+.999,dep,t),col,.007)
        for u in np.arange(-w*.5,w*.5,.254):
            m.box((u,-.914,3.791),(.126,1.191,.15),'Teak',.006)
        n=max(5,round(w/.982))
        for k,u in enumerate(split(0,n,w)):
            entrance=(j==1660 and k in [2,3,9,10,14,15])or(j==1659 and k in [2,3])
            if entrance:
                paneldoor(m,u,-.384,.099,w/n-.049,2.397,'Tarred iron','Black bronze',False,False)
                m.box((u,-.518,2.851),(w/n+.017,.186,.535),'Tarred iron',.01)
                if k%2==0:words(m,'WC',u,-.624,2.88,.514,.217,IV)
                else:
                    for s in [-1,1]:
                        with basis(m,u+s*.135,-.627,2.871,0):
                            sphere(m,0,0,.132,.037,.024,.036,IV)
                            m.box((0,0,.034),(.073,.036,.124),IV,.019)
                            if s==1:triangle(m,0,-.031,-.067,.146,.156,IV,.021,.006)
                            for sg in [-1,1]:
                                m.band(.026*sg,0,-.077,.014,.151,IV,8)
                                m.tube((.035*sg,0,.076),(.068*sg,0,-.013),.014,IV,7)
            else:
                for c in split(u,8,w/n):
                    dye=r.choice([DARK,DARK,'Black bronze','Teak'])if j in (1655,1658)else r.choice(['Tarred iron','Black bronze','Black bronze'])
                    m.box((c,-.418,1.907),(.071,.164,3.623),dye,.005,rotate(-.241,'z'),shade=r.random()*.122)
            if k%3==0:
                m.band(u,-1.17,3.684,.11,.087,STEEL)
                m.band(u,-1.17,3.628,.091,.03,'Deck light')
        if j==1660:
            for x in [-2.68,3.305]:
                m.box((x,-.515,1.667),(1.047,.19,1.361),HARD,.022)
                mapcard(m,x,-.632,1.654,.992,1.267,r)
        m.box((0,-.642,4.153),(w+1.064,1.914,.099),TEAK,.013)
        h.add(p,m,'Blocks')
        clip.box((0,-.244,1.42),(w+.12,.524,3.156),JET)
        collision(p,clip,h.p,h.a,h.name)
    return frame(1660)
def gifts(p,gone):
    # Two real gift booths with different footprints. Existing furniture remains in full view.
    r=Random(461)
    for j in [2327,278]:
        h=frame(j);w=h.w
        b=2.549 if j==2327 else 2.685;m=Surface()
        shade=MINT if j==278 else 'Nickel'
        dep=.374 if j==278 else .31
        m.box((0,-dep,b+.354),(w+.029,.081,.677),shade,.014)
        m.box((0,-dep-.037,b+.039),(w+.212,.162,.066),IV,.005)
        m.box((0,-dep-.045,b+.706),(w+.15,.187,.078),STEEL,.007)
        for pos,s in [(.441,'GIFTS  &  SOUVENIRS' if j==2327 else 'ICONIC  IMAGES'),(.188,'LONDON' if j==2327 else 'THE QUEEN’S WALK')]:
            words(m,s,0,-dep-.063,b+pos,3.917 if pos>.3 else 1.526,.196 if pos>.3 else .085,IV)
        for sign in [-1,1]:
            for u in [w*.5-.356,w*.5-.571]:
                m.box((u*sign,-dep-.048,b+.369),(.041,.041,.474),IV,.006)
            x=sign*(w*.5-.694)
            m.box((x,-dep-.07,1.321),(.641,.128,1.133),HARD,.007)
            postcard(m,x,-dep-.146,1.365,.567,.908,'Linen',HARD,BLUE,r,'LONDON')
            shrub(m,x,-dep-.344,.014,.236,Random(91+sign),HARD)
        h.add(p,m,'Street')
    strip(gone,[275,276,277,2326,2328,2329],'Kiosk service and gallery walls',('Fenestration',))
    for j in [275,276,277,2326,2328,2329]:
        h=frame(j);w=h.w;m=Surface();big=j<1000
        v=3.474 if big else 3.268
        m.box((0,-.264,v*.5),(w-.005,.562,v+.011),MINT if big else 'Nickel',.011)
        n=round(w/1.178)
        for i,u in enumerate(split(0,n,w)):
            width=w/n
            m.box((u,-.562,1.382),(width-.041,.067,2.656),'Verdigris'if big else 'Oxide',.009)
            pane(m,u,-.611,1.386,width-.035,2.636,'Laminated')
            if j==276 and i==2:paneldoor(m,u,-.649,.056,width-.026,2.563,MINT,HARD,False,False)
            elif j in (277,275) and i in (2,5,8):
                m.box((u,-.633,1.551),(width-.071,.063,1.63),'Nickel',.014)
                postcard(m,u,-.672,1.534,width-.136,1.464,IV,HARD,r.choice([MINT,'Red cloth',BLUE]),r,'LONDON')
            elif i%4==0 and j!=277:
                for z in np.arange(.265,.75,.045):m.box((u,-.627,z),(.746,.029,.022),HARD)
            for s in (-1,1):
                m.box((u+s*(width*.5-.014),-.612,1.407),(.033,.044,2.773),'Nickel',.004)
            m.box((u,-.598,v-.389),(width-.012,.081,.766),MINT if big else 'Nickel',.003,shade=r.random()*.07)
        for z in [.065,v-.747,v-.014]:
            m.box((0,-.492,z),(w+.383,.353,.093),'Nickel',.008)
        h.add(p,m,'Blocks')
        clip=Module();clip.box((0,-.286,1.275),(w,.59,3.147),JET)
        collision(p,clip,h.p,h.a,h.name)
def run():
    p=Package('Jubilee',['https://www.openstreetmap.org/way/335716199','https://www.openstreetmap.org/way/335716200','https://www.openstreetmap.org/way/335716202','https://www.openstreetmap.org/way/326803753','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5033221%2C-0.1186533&heading=339','Queen’s Walk: rosewood finish and white cantilevers observed November 2018. Uses from current local data. Jubilee Gardens confirmed in June 2026.'])
    gone=[];shots=[]
    for h,points in [(pod(p,gone),[(13.,-3.9,1.66),(9.171,1.443,1.571),(-12.3,-6.0,1.663)]),(pod(p,gone,True),[(11.756,-2.531,1.628),(8.644,.961,1.561)]),(glass_return(p,gone),[(3.547,-6.164,1.617)]),(public(p,gone),[(.422,-15.358,1.672),(5.127,-6.92,1.61)]),(frame(278),[(.375,-7.897,1.691)]),(frame(277),[(-4.317,-12.332,1.646)]),(frame(2327),[(1.439,-6.36,1.655)])]:
        for eye in points:
            shots.append(h.view(3500+len(shots),eye,(6.361 if h.name.startswith(('Simit','Fast'))and eye[0]>5 else 0.,.0,1.656),81.))
    gifts(p,gone)
    ice=Facing('Ice cream vicinity',[135.46,-52.767,5.13],-.106)
    shots.append(ice.view(3511,(-3.4,-6.6,1.595),(0,0,1.318),84))
    csv_view(shots,'KioskView')
    p.notes=['The curved food and ticket windows use an estimated depth from the original footprint. Service booth details are interpretations, not current prices or menus. No assumed shop at a support anchor.']
    keep(p,gone)
if __name__=='__main__':run()
