import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Detail seen through the ticket hatches and along the pedestrian approach."""
from kit import *
from film_courts import collision
from film_arcade import bs,SPAN,WA
from film_grade import attach as graded
BLUE='Travel • cased blue';CYAN='Travel • tide';SHELL='Travel • sail';RUBY='Red cloth'
def reader(m,x,y,z,tint=CYAN):
    m.box((x,y,z+.032),(.131,.172,.056),INK,.011)
    with basis(m,x,y,z+.086,ang=.281,axis='x'):
        m.box((0,0,0),(.107,.167,.031),JET,.008)
        m.box((0,.042,.021),(.086,.054,.012),tint,.003)
        for i in range(3):
            for k in range(4):
                m.box(((i-1)*.026,-.062+k*.018,.02),(.018,.013,.009),('Go' if i==2 else 'Stop red')if k==0 else STEEL,.001)
def literature(m,x,y,z,w,n,r):
    m.box((x,y+.031,z+.141),(w,.041,.262),STEEL,.004)
    m.box((x,y-.034,z),(w,.166,.021),STEEL,.003)
    m.box((x,y-.101,z+.039),(w,.023,.083),JET,.003)
    for i in range(n):
        u=x+(i+.5-n*.5)*w/n
        with basis(m,u,y-.037,z+.147,ang=-.13,axis='x'):
            postcard(m,0,0,.0,w/n-.017,.238,[NAVY,CYAN,WINE,'Lemon','Cornflower'][i%5],IV,GOLD,r,'TIDE' if i%3==2 else '')
    for s in [-1,1]:m.box((x+s*w*.489,y-.03,z+.091),(.018,.164,.181),STEEL,.002)
def mapcard(m,x,y,z,w,h,r):
    m.box((x,y,z),(w,.046,h),'Porcelain',.005)
    rim(m,x,y-.031,z,w+.024,h+.024,.025,.042,INK)
    m.box((x,y-.029,z+.382*h),(w-.047,.018,h*.174),BLUE)
    words(m,'RIVER   SERVICES',x,y-.047,z+.385*h,w*.81,h*.077,IV)
    last=None
    for j,v in enumerate([-.041,.094,.086,-.016,-.161,-.11,.033]):
        u=x+w*(j-3)*.127;zz=z+h*v;pt=np.array((u,y-.047,zz))
        if last is not None:m.tube(last,pt,.019,CYAN,7)
        m.tube(pt-[0,.002,0],pt-[0,.023,0],.025,BLUE if j!=4 else RUBY,9)
        for k in range(2):m.box((u,y-.042,zz+.087-k*.024),(w*(.087-k*.017),.013,.009),INK)
        last=pt
    for j in range(4):m.box((x-.09*w,y-.041,z-h*(.268+.039*j)),(w*r.uniform(.557,.704),.012,.008),INK)
def tellers(p):
    r=Random(702641)
    h=TICKET.child('Thames river cruise tickets',1.598,0,angle=pi/2,w=7.397)
    m=Module()
    for i in range(5):
        x=(i-2)*1.4794
        m.box((x,.003,2.173),(1.251,.101,.182),BLUE,.007)
        words(m,('CRUISES','TICKETS','TICKETS','TICKETS','COLLECTION')[i],x,-.056,2.173,.865,.086,SHELL)
        m.tube((x-.494,-.054,2.174),(x-.494,-.069,2.174),.073,CYAN,18)
        words(m,str(i+1),x-.494,-.072,2.172,.042,.065,BLUE)
        # Intercom, recessed ticket tray, location-specific countertop equipment.
        m.tube((x,.017,1.497),(x,-.024,1.497),.092,STEEL,22)
        m.tube((x,-.026,1.497),(x,-.032,1.497),.074,JET,22)
        for j in range(7):
            a=(j-3)*.018
            m.box((x,-.036,1.496+a),(.132-.018*abs(j-3),.008,.006),STEEL,.001)
        m.box((x,-.087,.999),(.521,.249,.022),BRASS,.004)
        m.box((x,-.076,1.014),(.449,.184,.013),INK,.005)
        for s in [-1,1]:
            m.box((x+s*.231,-.089,1.032),(.022,.233,.041),STEEL,.005)
        if i in [0,4]:
            mapcard(m,x+.474,-.053,1.647,.413,.526,r)
        else:
            reader(m,x+.434,-.079,1.007,'Cornflower')
            m.box((x+.44,-.104,1.216),(.254,.025,.127),BLUE,.003)
            words(m,'CARDS',x+.44,-.123,1.212,.194,.037,PAPER)
        literature(m,x-.433,.173,1.023,.392,3,r)
        m.box((x-.416,.533,1.093),(.213,.218,.146),JET,.015)
        m.box((x-.416,.421,1.115),(.147,.021,.019),IV)
        m.box((x-.416,.398,1.087),(.113,.038,.078),PAPER,.002,rot=rotate(.211,'x'))
        for s in [-1,1]:
            m.box((x+s*.631,.0,.546),(.021,.126,.58),STEEL,.003)
        for j in range(4):
            m.box((x,-.05,.441+j*.043),(1.138,.032,.012),NAVY,.003)
        if i%2==0:
            m.box((x,.423,2.447),(.869,.114,.042),'White tube',.007)
            warm(p,h,x,.408,2.386,(x,.497,1.071),89,54,(.901,.944,1.))
    h.add(p,m)
    m=Module();b=TICKET.child('Ticket office route chart',-1.598,0,angle=-pi/2)
    for x in [-2.962,2.962]:mapcard(m,x,-.066,1.618,1.11,1.044,r)
    for j,name in enumerate(['THE   PIER','LONDON','RIVER  TRIPS']):
        u=(j-1)*1.4794
        postcard(m,u,.049,1.589,.766,1.043,[BLUE,CYAN,NAVY][j],IV,'Cornflower',r,name)
        rim(m,u,.02,1.586,.799,1.076,.023,.061,STEEL)
    b.add(p,m)
def boxoffice(p):
    h=HATCH;m=Module();r=Random(4101);n=14;w=h.w/n
    for i in range(n):
        if i in [6,7]:continue
        x=w*(i+.5-n/2)
        if i%3==0:
            m.box((x,1.051,1.928),(.884,.081,.157),NAVY,.007)
            words(m,'TICKETS   '+str(i//3+1),x,1.004,1.929,.667,.073,IV)
            reader(m,x-.378,.974,1.087)
            literature(m,x+.428,1.027,1.084,.362,3,r)
            m.box((x,.214,.711),(w-.127,.204,.282),NAVY,.008)
            words(m,'BOX   OFFICE',x,.104,.713,.812,.082,IV)
            warm(p,h,x,.246,2.478,(x,1.111,1.011),119,57)
        elif i%3==1:
            with basis(m,x,0,0):
                m.box((0,.726,.516),(.895,.572,.912),TEAK,.011)
                m.box((0,.713,.979),(.938,.594,.054),BRASS,.007)
                literature(m,0,.577,1.008,.833,6,r)
                for j in range(3):
                    postcard(m,(j-1)*.308,.674,1.581,.284,.478,[WINE,NAVY,'Teal'][j],IV,BRASS,r)
                m.box((0,.674,1.316),(1.019,.23,.061),OAK,.007)
        else:
            for j in range(3):
                literature(m,x,.627,.62+.344*j,.913,6,r)
            for sg in [-1,1]:m.band(x+.443*sg,.7,.939,.024,1.831,STEEL,9)
            m.box((x,.672,1.813),(.947,.083,.137),NAVY,.007)
            words(m,'GUIDES',x,.622,1.811,.577,.063,PAPER)
            warm(p,h,x,.284,2.423,(x,.631,1.233),91,51)
        for s in [-1,1]:
            for z in [.441,2.125]:
                m.box((x+s*w*.409,.093,z),(.047,.059,.112),BRASS,.004)
    m.box((0,.323,2.69),(2.519,.091,.183),NAVY,.006)
    words(m,'ENTRANCE',0.,.271,2.687,1.26,.09,IV)
    h.add(p,m)
def receptions(p):
    # The three original records around the small building are adjacent rooms, not new shops.
    r=Random(4227)
    for j,h in enumerate(foyers()):
        m=Module()
        if j==2:
            m.box((0.,-.249,3.112),(h.w-.171,.131,.411),OAK,.011)
            rim(m,0.,-.316,3.117,h.w-.287,.376,.024,.046,BRASS)
            words(m,'RECEPTION',0.,-.348,3.121,2.207,.167,PAPER)
            m.box((.938,.243,.747),(1.108,.112,.074),TEAK,.005)
            for s in [-1,1]:
                m.box((.938+.448*s,.258,.481),(.031,.082,.494),BRASS,.005)
            with basis(m,.934,.202,.786,ang=-.096):
                literature(m,0.,0.,0.,.799,5,r)
            for x in [.598,1.209]:pendant(m,x,.338,2.749,2.207 if x<1. else 2.051,0,BRASS,.087)
            m.box((-1.461,-.274,1.596),(.411,.039,.806),WINE,.008)
            rim(m,-1.461,-.291,1.596,.413,.81,.022,.019,BRASS)
            words(m,'OPEN',-1.461,-.303,1.873,.327,.074,IV)
            card(m,-1.46,-.315,1.526,.307,.403,['VISIT','RIVER','MAPS'],r,OAK,PAPER,INK)
            warm(p,h,.81,.511,2.486,(.979,.303,1.146),76,43)
        # The two narrow returns have almost no pavement clearance. Fit the surfaces behind glass.
        else:
            for s in [-1,1]:
                x=s*.973
                with basis(m,x,.304,.0):
                    m.box((0.,0.,.555),(.681,.251,.942),TEAK,.006)
                    m.box((0.,0.,1.033),(.713,.293,.042),BRASS,.005)
                    if (j==1)==(s==1):
                        literature(m,0.,.011,1.056,.633,4,r)
                    else:
                        pots(m,.051,.021,1.058,r,'Porcelain',.678)
                        bollamp(m,-.197,.018,1.058)
                    postcard(m,0,.131,1.892,.432,.65,'Teal' if s==1 else NAVY,PAPER,WINE,r)
                    rim(m,0,.12,1.892,.472,.701,.021,.05,BRASS)
        for i in range(6):
            m.box((0.,.564+i*.073,.094),(1.051,.039,.026),INK,.002)
        h.add(p,m)
    h=RECEPTION;m=Module()
    # Door returns, brass lamps and enamel direction cards stand clear of the front glazing.
    for s in [-1,1]:
        x=s*1.331
        m.box((x,-1.134,1.824),(.233,.079,.622),NAVY,.012)
        rim(m,x,-1.174,1.831,.24,.651,.021,.039,GOLD)
        m.tube((x,-1.183,1.967),(x,-1.416,2.116),.028,BRASS,11)
        m.band(x,-1.42,2.114,.084,.069,BRASS,14)
        sphere(m,x,-1.42,2.241,.119,.119,.128,'Lamp globe',14,7)
        m.band(x,-1.42,2.368,.045,.04,GOLD,12)
        words(m,'IN',x,-1.201,1.737,.116,.084,PAPER)
        for z in [.387,1.878,2.461]:
            m.box((s*1.055,-.517,z),(.078,.113,.143),BRASS,.005)
            m.band(s*1.051,-.578,z,.022,.172,GOLD,9)
        for k in range(3):
            m.box((s*.604,-.48,.604+k*.031),(.691,.052,.014),BRASS,.003)
        # Fluted base and rolled top rail.
        for k in range(14):
            u=s*(1.961+k*.142)
            m.box((u,-1.149,.577),(.013,.083,.357),IRON,.003)
        for zz in [.366,.793]:m.box((s*2.854,-1.146,zz),(1.994,.046,.027),BRASS,.004)
        m.box((s*.607,-.551,2.58),(.453,.105,.063),GOLD,.005)
    m.box((0,-.849,2.851),(2.072,.111,.071),NAVY,.006)
    for j in range(11):
        m.band((j-5)*.18,-.852,2.801,.029,.038,'Deck light',10)
    h.add(p,m)
def station(p):
    m=Module();r=Random(1135);h=Facing('Westminster booking hall',bs(9.5*SPAN,3.927),WA)
    for s in [-1,1]:
        for dx in (-.571,.571):
            u=s*(5*SPAN*.5-.211-1.276)+dx
            m.box((u,2.759,1.066),(.641,.121,.175),'Dull lead',.012)
            m.tube((u+.172,2.695,1.065),(u+.172,2.655,1.065),.073,INK,19)
            m.tube((u+.172,2.653,1.065),(u+.172,2.638,1.065),.062,'Wayline',19)
            m.box((u-.127,2.694,1.064),(.249,.031,.048),JET,.004)
            m.box((u-.127,2.672,1.066),(.198,.019,.016),BRASS,.002)
            m.box((u,2.719,.473),(.513,.094,.282),STEEL,.007)
            for k in range(7):
                m.box((u,2.669,.401+jitter(k)),(.426,.019,.006),INK)
        u=s*6.731
        m.box((u,2.617,1.357),(.891,.183,2.619),INK,.016)
        mapcard(m,u,2.503,1.633,.786,.967,r)
        literature(m,u,2.515,.812,.771,5,r)
        m.box((u,2.515,2.303),(.863,.067,.218),'Tube',.005)
        words(m,'WESTMINSTER',u,2.472,2.306,.761,.078,IV)
        m.box((s*4.152,1.324,2.731),(2.819,.111,.26),'Tube',.004)
        words(m,'TICKETS',s*4.152,1.251,2.734,1.21,.12,PAPER)
        for sg in (-1,1):
            m.band(s*4.152+sg*1.173,1.339,3.296,.013,.931,STEEL,8)
    graded(p,m,h.p,h.a,h.name,'Street',False)
    return h
def jitter(k):return k*.023
def run():
    p=Package('Visitors',['Surveyed Queen’s Walk kiosk OSM 489689381','County Hall and Westminster Station from the retained project','https://tfl.gov.uk/tube/stop/940GZZLUWSM/westminster-underground-station/'])
    tellers(p);boxoffice(p);receptions(p);st=station(p)
    shots=[]
    for h,eyes in [(st,[(-6.77,-.923,1.61),(6.29,-1.62,1.61)]),(TICKET.child('T',1.598,0,angle=pi/2),[(2.503,-2.771,1.62),(-.69,-2.166,1.61)]),(HATCH,[(5.666,-1.539,1.61),(-3.417,-1.646,1.57)]),(RECEPTION,[(2.16,-3.63,1.62)]),(list(foyers())[2],[(2.,-3.861,1.608)])]:
        for eye in eyes:
            for sky in (1,4):shots.append(h.view(3240+len(shots),eye,(eye[0]*.9,2.69 if h==st else .284,1.484),71.,sky))
    csv_view(shots,'QuayDesk')
    p.notes+=['The two rear foyer returns 124 and 125 occupy the service void behind County Hall, outside normal lines of sight. Foyer 126 faces the public walk. No new entrance is assumed.']
    p.save()
if __name__=='__main__':run()
