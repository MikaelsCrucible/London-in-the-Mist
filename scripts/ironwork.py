"""Street-scale fixtures. Metres. The street side is local -Y.
K2 dimensions, site and posture from the Kiosk No.2 survey, the five NHLE
entries on Broad Court, and C192803950/1 (9 May 2026). Painted glazing is
a reconstruction of the temporary configuration seen on that date.
Postal designs are selected from the survey apertures and cypher fields.
"""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from carillon import Module,basis,np,pi,sin,cos,turn,relief,sphere,disc,TRI
from craft import glass
from mixed_type import cast
from joinery import rotate
from lettering import prism_xz
import shapely as sh
RED='Post red';DARK='Black bronze';BLACK='Tarred iron';IRON='PPC dark';WHITE='Cill white';POL='Nickel';GOLD='Bell metal';CRIMSON='Fire engine red'
DEEP='Gunmetal';BRASS='Old gilt';INK='Black';SHADOW='Reveals'
def text(m,s,x,y,z,w,h,mat=WHITE,face=1,offset=.006):
    result=cast(m,s,x,y,z,w,h,mat,face,32,offset,0)
    assert result[0]>0,s
def crown(m,x,y,z,s=.8,col=GOLD):
    with basis(m,x,y,z,scale=(s,s,s)):
        for z1,w in [(-.046,.142),(-.027,.154)]:m.box((0.,0.,z1),(w,.011,.012),col,.003)
        m.arc(0.,0.,-.011,.074,.051,-.232,pi+.232,.0065,col,12,6)
        m.arc(0.,0.,-.008,.032,.051,-.502,pi+.502,.0058,col,11,6)
        for i in range(-2,3):
            u=i*.027
            m.tube((u,0.,-.035),(u*.96,0.,.032-abs(i)*.005),.004,col,6)
            disc(m,u,-.007,-.011,.014,col,.009,8)
        disc(m,0.,-.006,.042,.012,col,.01,12)
        m.box((.0,.0,.061),(.007,.009,.024),col,.001)
        m.box((.0,.0,.062),(.021,.009,.007),col,.001)
def k2(painted=False):
    m=Module()
    # Cast sill, vented jambs and radiused corner stiles
    for h,w,z,col in [(.098,.992,-.009,IRON),(.045,.969,.041,BLACK),(.029,.969,.076,RED)]:
        m.box((0.,0.,z),(w,w,h),col,.008)
    for x in (-.441,.441):
        for y in (-.441,.441):
            m.box((x,y,1.238),(.098,.098,2.356),RED,.013)
            m.box((x*1.087,y*1.087,1.104),(.032,.032,2.139),CRIMSON,.009)
    # Shallow compound vault. The four curved wrap-around pediments
    # grow continuously into a single iron crown.
    a=np.linspace(-.508,.508,25);X,Y=np.meshgrid(a,a)
    Z=2.744-.156*((X/.508)**2+(Y/.508)**2)
    ids=np.arange(X.size).reshape(X.shape)[:-1,:-1]
    q=np.stack([ids,ids+1,ids+26,ids+25],axis=2).reshape(-1,4)
    m.poly(np.column_stack([X.ravel(),Y.ravel(),Z.ravel()]),q[:,TRI].reshape(-1,3),CRIMSON)
    m.box((0.,0.,2.222),(.823,.823,.107),RED,.009)
    m.box((0.,0.,2.153),(.623,.511,.032),'Opal',.016)
    for j in range(4):
        with basis(m,ang=j*pi*.5):
            for zz,h,d,w in [(2.409,.036,.062,.991),(2.391,.011,.071,.998),(2.211,.038,.086,.981),(2.173,.023,.067,.944),(2.149,.016,.043,.94)]:
                m.box((0.,-.459,zz),(w,d,h),RED,.004)
            m.box((0.,-.453,2.297),(.916,.073,.183),RED,.008)
            m.frame(0.,-.489,2.299,.763,.163,.011,.014,RED,.002)
            m.box((0.,-.489,2.299),(.741,.01,.142),'Opal',.003)
            text(m,'TELEPHONE',0.,-.499,2.3,.68,.112,IRON,2,.0052)
            top=2.588-.156*(a/.508)**2
            poly=sh.Polygon([(-.508,2.417),(.508,2.417),*zip(a[::-1],top[::-1])])
            prism_xz(m,poly,-.5,.036,RED)
            for zoff,r,col in [(-.002,.013,RED),(-.026,.005,'Blood red')]:
                relief(m,[(xx,-.504,zz+zoff)for xx,zz in zip(a,top)],r,col,6)
            disc(m,0.,-.504,2.484,.058,INK,.004,18)
            crown(m,0.,-.514,2.48,.86)
            if j==2:
                m.box((0.,-.445,1.112),(.842,.049,2.131),RED,.009)
                m.frame(0.,-.476,1.107,.746,1.937,.027,.024,RED,.007)
                continue
            m.frame(0.,-.444,1.09,.84,2.098,.048,.084,RED,.008)
            m.frame(0.,-.467,1.092,.736,2.036,.021,.052,CRIMSON,.003)
            m.box((0.,-.453,.189),(.738,.051,.259),RED,.004)
            m.frame(.0,-.486,.194,.642,.174,.018,.026,RED,.005)
            m.box((0.,-.462,2.036),(.716,.052,.16),RED,.006)
            m.frame(.0,-.486,1.146,.677,1.64,.019,.024,RED,.005)
            # 18 equal panes on the K2. K6s use the original Blender
            # unequal-pane model instead and have a different height.
            for u in (-.108,.108):m.box((u,-.478,1.147),(.019,.031,1.614),RED,.004)
            for k in range(1,6):m.box((0.,-.478,.344+1.604*k/6),(.655,.034,.019),RED,.004)
            glass(m,.0,-.471,1.147,.663,1.616,'Atrium glass')
            if j==0:
                disc(m,-.363,-.509,1.096,.033,DARK,.033,16)
                disc(m,-.363,-.517,1.096,.021,POL,.021,12)
                for h in (.28,1.075,1.951):m.band(.418,-.483,h,.01,.092,RED,9)
                m.box((-.363,-.534,1.004),(.021,.023,.182),POL,.005)
                for h in (.923,1.094):m.tube((-.363,-.531,h),(-.363,-.473,h),.009,POL,9)
            if painted:
                shades=['Old Town purple','Jack blue','English green','Cafe gold','TPT orange','Fire engine red']
                for k,col in enumerate(shades):
                    if j!=0:
                        m.box((0.,-.442,.345+(k+.5)*1.604/6),(.668,.018,.269),col)
                    else:
                        m.box((-.33+(k+.5)*.11,-.444,1.155),(.111,.019,1.625),col)
                if j==0:
                    for k,col in enumerate(['Black','Old oak','White tube','TPT orange','Cill white']):
                        h=1.092+k*.138
                        poly=sh.Polygon([(-.332,h+.38),(.0,h),(.332,h+.38),(.332,2.28),(-.332,2.28)])
                        poly=poly.intersection(sh.box(-.33,.339,.33,1.964))
                        if poly.area>.001:prism_xz(m,poly,-.455-k*.003,.002,col)
    if not painted:
        m.box((.0,.309,1.291),(.471,.199,.672),DEEP,.019)
        m.box((.0,.19,1.31),(.368,.051,.584),POL,.013)
        m.box((.0,.159,1.497),(.302,.017,.115),DARK,.013)
        for i in range(12):
            m.box((.047+(i%3-1)*.045,.147,1.252+(i//3)*.046),(.038,.029,.035),INK,.008)
        for z in (1.18,1.484):m.box((-.184,.113,z),(.105,.145,.101),DARK,.035)
        m.box((-.184,.055,1.326),(.056,.048,.326),DARK,.016)
        relief(m,[(-.18+.021*sin(v*32),.06+.011*cos(v*32),1.15-v*.54)for v in np.linspace(0.,1.,34)]+[(0.,.225,.762),(.098,.222,1.)],.011,'Black rubber',6)
        m.box((.0,.257,.84),(.623,.257,.051),IRON,.009)
    return m

def oval(m,span,profile,col,segments=24):
    # Straight front and back, semicircular ends, separate fluted cap.
    k=segments
    a=np.linspace(-pi*.5,pi*.5,k+1)
    u=np.concatenate([a,a+pi])
    shoulder=np.repeat([span,-span],k+1)
    p=np.stack([np.column_stack([np.cos(u)*r+shoulder,np.sin(u)*r,np.full(len(u),z)])for r,z in profile])
    idx=np.arange((len(profile)-1)*len(u)).reshape(-1,len(u));n=len(u)
    b=np.roll(idx,-1,axis=1)
    q=np.stack((idx,b,b+n,idx+n),-1).reshape(-1,4)
    m.poly(p.reshape(-1,3),q[:,TRI].reshape(-1,3),col)
def mailbox(double=True,cypher='EIIR',fleet=False):
    # Twin and single aperture designs differ in plan, lock and panel layout.
    m=Module()
    r=.281 if double else .299
    span=.183 if double else .0
    def ring(profile,col=RED):
        if double:oval(m,span,profile,col)
        else:turn(m,.0,.0,.0,profile,col,54)
    ring([(r+.014,-.072),(r+.014,.286),(r+.021,.321),(r+.021,.355),(r+.014,.371),(r,.374)],BLACK)
    ring([(r,.37),(r,1.26)],RED)
    ring([(r,1.178),(r+.023,1.184),(r+.023,1.209),(r+.011,1.217),(r+.012,1.28),(r+.027,1.318),
          (r+.061,1.343),(r+.068,1.354),(r+.068,1.373),(r+.061,1.38),(r+.065,1.421),
          (r+.075,1.425),(r+.075,1.445),(r+.046,1.459),(r*.63,1.48),(.028,1.49),(.0,1.49)],RED)
    for side in (-1,1):
        for a in np.linspace(-1.522,1.522,26):
            x=(span+cos(a)*(r+.064))*side;y=sin(a)*(r+.064)
            m.band(x,y,1.399,.009,.045,CRIMSON,6,.007)
        if double:
            for x in np.linspace(-span,span,9):m.band(x,(r+.065)*side,1.399,.009,.045,CRIMSON,6,.007)
    for number,x in enumerate(([-.171,.171]if double else [.0])):
        with basis(m,x,-r,0.):
            m.box((0.,.013,1.292),(.32,.075,.082),RED,.009)
            m.box((0.,-.032,1.296),(.29,.017,.056),WHITE,.004)
            text(m,'OTHER POST' if number else 'LETTERS',0.,-.044,1.296,.256,.032,INK,1,.004)
            # Recessed throat and hood.
            m.box((.0,-.011,1.227),(.282,.028,.069),INK,.011)
            m.frame(0.,-.023,1.228,.297,.086,.012,.051,RED,.005)
            m.box((.0,-.05,1.27),(.305,.066,.019),CRIMSON,.006)
            if not fleet or number:
                u=(.051 if number else -.051)if double else .0
                m.box((u,-.004,1.016),(.155,.028,.276),RED,.009)
                m.frame(u,-.022,1.015,.139,.261,.007,.013,IRON,.003)
                m.box((u,-.023,1.015),(.126,.006,.251),'Vellum',.002)
                text(m,'POST',u,-.029,1.105,.076,.022,RED,1,.003)
                for j in range(11):
                    m.box((u-.007*(j%4==0),-.028,.931+.0137*j),(.101-.031*(j%4==0),.003,.0046 if j!=9 else .008),DEEP)
                m.box((u,-.028,.913),(.045,.004,.013),RED)
    if cypher and cypher!='no':
        key=cypher[:1]+' R'
        text(m,key,.0,-r-.026,.615,.202,.131,RED,2,.027)
        if len(cypher)>2:text(m,cypher[1:-1],.0,-r-.029,.665,.086,.043,RED,2,.026)
        crown(m,0.,-r-.021,.767,1.142,RED)
    if fleet:
        # The Fleet Street bicentenary plate wraps toward the right end.
        with basis(m,.182,0.,0.,ang=1.121):
            m.box((0.,-r,.982),(.274,.027,.167),POL,.009)
            text(m,'ANTHONY',0.,-r-.018,1.024,.196,.023,INK,1,.004)
            text(m,'TROLLOPE',0.,-r-.018,.99,.196,.023,INK,1,.004)
            text(m,'1815 - 1882',0.,-r-.018,.954,.155,.021,INK,1,.004)
    for hand in (-1,1):
        with basis(m,span*hand,.0,.0,ang=hand*.771):
            m.box((0.,-r,.775),(.012,.008,.773),DARK)
            m.band(.0,-r-.013,.813,.018,.158,RED,10)
            for z in (.477,.812,1.091):
                m.box((.0,-r-.01,z),(.061,.028,.061),RED,.01)
                disc(m,.0,-r-.028,z,.008,POL,.007,8)
    disc(m,.102,-r-.018,.842,.022,DARK,.027,15)
    disc(m,.102,-r-.022,.842,.012,POL,.017,15)
    return m
def bollard(style='cast'):
    m=Module()
    if style in ('rising','red','steel'):
        col=CRIMSON if style=='red'else POL
        for z,h,r,mat in [(-.017,.095,.124,DEEP),(.449,.852,.087,col),(.78,.051,.09,WHITE),(.896,.054,.091,col)]:
            m.band(.0,.0,z,r,h,mat,22)
        m.band(.0,.0,.924,.077,.005,DEEP,22)
        m.band(.0,.0,.928,.045,.006,DARK,18)
        for a in np.arange(6)*pi/3:
            m.band(.104*cos(a),.104*sin(a),.037,.008,.009,BLACK,6)
    elif style=='stone':
        m.box((.0,.0,.281),(.31,.31,.713),'Granite',.017)
        m.box((.0,.0,.644),(.33,.33,.096),'Portland',.021)
    else:
        turn(m,0.,0.,0.,[(.101,-.089),(.101,.037),(.093,.058),(.091,.105),(.082,.126),(.072,.138),
          (.072,.161),(.086,.177),(.086,.195),(.071,.215),(.056,.626),(.065,.643),(.066,.679),
          (.056,.69),(.055,.75),(.07,.761),(.07,.803),(.061,.815),(.061,.821),(.073,.835),(.077,.847),(.065,.863),(.018,.872)],BLACK,20)
        for h,r in [(.208,.077),(.692,.058),(.758,.061),(.811,.063)]:m.band(.0,.0,h,r,.012,BRASS,18)
        sphere(m,.0,.0,.893,.065,.065,.074,IRON,18,9)
        for k in range(12):
            a=k*pi/6
            m.tube((.071*cos(a),.071*sin(a),.214),(.055*cos(a),.055*sin(a),.629),.005,IRON,5)
    return m

def reliner(style='pair'):
    m=Module()
    # Split stream fluted steel litter bin with two sloped inlets.
    width=1.068 if style=='pair'else .602
    top=.862
    for z,h,w,d,col in [(.012,.093,width-.067,.519,BLACK),(.069,.046,width,.56,DEEP),
                (.432,.726,width-.033,.512,IRON),(.761,.027,width,.549,POL),
                (.819,.083,width-.011,.55,DARK),(.866,.02,width,.552,POL)]:
        m.box((0.,0.,z),(w,d,h),col,.014)
    for a in (0.,pi):
        with basis(m,ang=a):
            N=round(width/.028)
            for x in np.linspace(-width*.468,width*.468,N):
                m.box((x,-.257,.427),(.011,.018,.657),DEEP,.004)
            for j in range(2 if width>1. else 1):
                x=width*(j-.5)*.499 if width>1. else 0.
                m.box((x,-.279,.646),(.432,.017,.111),'Teal'if j==0 else'Post blue',.003)
                text(m,'RECYCLING'if j==0 else 'LITTER',x,-.29,.654,.343,.04,WHITE,1,.004)
                m.box((x,-.277,.467),(.434,.012,.203),DARK,.002)
                for i in (-1,0,1):
                    u=x+i*.114
                    disc(m,u,-.292,.484,.038,'Vellum',.006,14)
                    disc(m,u,-.298,.485,.024,IRON,.007,10)
                    m.box((u,-.292,.412),(.078,.008,.013),POL)
                m.box((x,-.281,.319),(.43,.016,.06),RED,.005)
                m.box((x,-.293,.32),(.381,.009,.009),WHITE)
            for x in np.linspace(-width*.489,width*.489,3 if width>1. else 2):
                m.box((x,-.274,.428),(.017,.031,.642),IRON,.007)
                for z in (.125,.73):disc(m,x,-.296,z,.009,POL,.008,8)
    for s in (-1.,1.):
        with basis(m,ang=s*pi*.5):
            for x in np.arange(-.235,.239,.028):
                m.box((x,-width*.5+.01,.424),(.011,.018,.674),DEEP,.004)
    for j in range(2 if width>1. else 1):
        x=width*(j-.5)*.499 if width>1. else 0.
        m.box((x,0.,.882),(.501,.511,.023),BLACK,.017)
        m.box((x,0.,.969),(.471,.146,.189),DEEP,.064)
        for y in (-.2,.2):
            m.box((x,y,.942),(.481,.089,.146),POL,.029)
        for y in (-.14,.14):m.box((x,y,.94),(.39,.042,.084),INK)
        for dx in (-.205,.205):m.box((x+dx,.0,.963),(.05,.369,.132),POL,.015)
        m.box((x,.0,1.047),(.49,.361,.059),POL,.027)
        m.box((x,.0,1.076),(.405,.204,.019),DEEP,.006)
    return m
def pole(style='swiss'):
    m=Module()
    h=8.631 if style=='swiss'else 6.153
    col='Steel'if style=='swiss'else 'Gunmetal'
    for z,r,l,paint in [(.015,.148,.121,DARK),(.084,.126,.029,DEEP),(.612,.106,1.087,col)]:
        m.band(.0,.0,z,r,l,paint,20)
    m.band(.0,.0,(1.121+h)*.5,.103,h-1.121,col,18,.079)
    m.band(.0,.0,h,.08,.044,DEEP,18)
    for a in np.arange(6)*pi/3:
        m.band(.131*cos(a),.131*sin(a),.087,.01,.024,POL,7)
    for z in (1.165,1.197):m.band(.0,.0,z,.107,.016,POL,16)
    m.box((.0,-.101,.601),(.087,.016,.434),DEEP,.009)
    m.box((.0,-.112,.601),(.073,.007,.419),col,.006)
    for z in (.412,.783):disc(m,.0,-.118,z,.008,BLACK,.006,8)
    if style=='swiss':
        # dark slotted in-pole lighting unit with a flush face
        m.box((0.,-.074,h-.71),(.115,.062,1.313),BLACK,.019)
        for k in range(6):
            m.box((0.,-.109,h-.252-k*.176),(.083,.016,.152),'Opal',.012)
            for i in (-1,0,1):m.box((0.,-.121,h-.25-k*.176+i*.041),(.089,.023,.008),IRON)
        for z in (3.006,3.267):m.band(0.,0.,z,.109,.018,POL,20)
        m.box((-.36,-.114,3.134),(.842,.036,.278),IRON,.012)
        m.frame(-.36,-.139,3.134,.812,.251,.009,.019,WHITE)
        text(m,'SWISS COURT',-.366,-.154,3.156,.721,.082,WHITE,1,.007)
        text(m,'WC2',-.081,-.153,3.06,.096,.048,CRIMSON,1,.005)
    else:
        m.tube((0.,0.,h-.157),(0.,-.263,h-.088),.047,col,11)
        m.box((0.,-.531,h-.074),(.346,.655,.111),col,.04)
        m.box((0.,-.561,h-.132),(.281,.488,.024),'White tube',.009)
        for i in range(7):m.box((.0,-.32-i*.069,h-.013),(.197,.016,.033),DARK,.004)
    return m
def rope(link=False):
    m=Module()
    width=2.996
    for x in ((width,) if link else (0.,width)):
        m.band(x,0.,.022,.162,.039,DEEP,23,.122)
        m.band(x,0.,.482,.035,.923,BLACK,11)
        m.band(x,0.,.941,.046,.087,DARK,16)
        m.band(x,0.,.988,.036,.014,POL,12)
    m.box((width*.5,0.,.941),(width,.021,.058),BLACK,.005)
    return m

def zone():
    m=Module()
    for x in (-.286,.286):
        m.band(x,0.,1.964,.036,4.071,DEEP,12)
        m.band(x,0.,.064,.063,.182,BLACK,12)
    for z in (2.483,2.945,3.674):
        m.tube((-.374,.032,z),(.374,.032,z),.017,POL,8)
    m.box((0.,-.054,2.923),(1.016,.065,1.824),DEEP,.019)
    m.box((0.,-.095,2.923),(.993,.022,1.792),'Porcelain',.017)
    m.frame(.0,-.115,3.042,.961,1.491,.018,.006,INK)
    text(m,'PEDESTRIAN',.0,-.126,3.679,.841,.116,INK)
    text(m,'ZONE',0.,-.126,3.53,.406,.103,INK)
    disc(m,0.,-.135,3.118,.314,RED,.013,46)
    disc(m,0.,-.143,3.118,.252,'Porcelain',.009,42)
    text(m,'Except',0.,-.122,2.687,.391,.096,INK)
    text(m,'for loading',0.,-.122,2.546,.598,.101,INK)
    m.box((0.,-.119,2.178),(.915,.011,.195),'Cafe gold',.01)
    m.box((0.,-.046,1.623),(.616,.071,.709),'Traffic blue',.014)
    m.frame(0.,-.087,1.623,.6,.682,.016,.019,WHITE,.004)
    prism_xz(m,sh.Polygon([(-.071,1.379),(.071,1.379),(.071,1.697),(.205,1.697),(0.,1.892),(-.205,1.697),(-.071,1.697)]),-.099,.012,WHITE)
    return m
def stone_bench(metal=False):
    m=Module()
    for side in (-1.,1.):
        m.box((side*.65,.0,.185),(.281,.382,.473),'Granite',.019)
    if not metal:m.box((0.,.0,.425),(1.851,.47,.169),'Portland',.033)
    else:
        for k in range(13):
            m.box((0.,-.224+.037*k,.437),(1.775,.029,.061),'Gunmetal',.008)
        for sign in (-1.,1.):
            relief(m,[(sign*.771,-.204,.421),(sign*.771,-.238,.658),(sign*.771,.17,.669),(sign*.771,.184,.423)],.022,'Gunmetal',8)
    return m
def hoop():
    m=Module()
    m.band(.0,.0,.419,.043,.976,DEEP,16)
    m.band(.0,.0,.884,.053,.062,DARK,17)
    m.band(.0,.0,.924,.032,.024,POL,17,.011)
    for i in (-1,1):
        m.arc(.167*i,0.,.531,.171,.171,0.,2*pi,.021,'Steel',24,9)
    return m

def bus_flag():
    m=Module()
    m.band(.0,.0,1.843,.056,3.817,'Steel',16)
    m.band(.0,.0,.067,.101,.248,'Gunmetal',17,.066)
    for i,h in enumerate((.436,.981,1.622,2.176,2.417,3.186,3.412)):
        m.band(0.,0.,h,.063,.051,POL,16)
    # Enamel flag, point letter and route board. No placeholder route strings.
    m.box((.0,.0,2.755),(.579,.151,.987),RED,.024)
    m.box((.0,.0,1.339),(.361,.142,.867),DEEP,.019)
    m.box((.0,.0,1.34),(.348,.158,.852),POL,.013)
    disc(m,.0,-.074,3.51,.201,RED,.148,40)
    for a in (0.,pi):
        with basis(m,ang=a):
            m.box((0.,-.079,2.978),(.553,.009,.508),'Porcelain',.004)
            m.box((0.,-.079,2.429),(.553,.008,.319),'Porcelain',.004)
            m.box((0.,-.085,2.694),(.554,.027,.204),'Guide black',.006)
            m.box((0.,-.083,1.341),(.327,.015,.821),'Porcelain')
            m.frame(0.,-.092,1.341,.319,.824,.011,.01,IRON)
            for z in [3.51,3.106]:
                disc(m,.0,-.094,z,.194 if z>3.2 else .111,RED,.014,36)
            disc(m,.0,-.099,3.106,.068,'Porcelain',.006,32)
            m.box((.0,-.106,3.106),(.303,.012,.043),RED,.006)
            text(m,'BUS STOP',.0,-.095,2.927,.399,.059,INK,1,.006)
            for k in (-1.,1.):
                for j in range(12):
                    m.box((k*.072,-.092,1.071+.049*j),(.127,.004,.004),IRON)
                    m.box((k*.072,-.092,1.088+.049*j),(.119,.004,.007),'Post blue')
                m.box((k*.072,-.092,1.661),(.123,.005,.044),RED)
            m.box((0.,-.096,1.011),(.283,.006,.038),DEEP)
            m.box((.0,-.091,1.708),(.287,.011,.018),IRON)
            m.box((.0,-.091,1.361),(.012,.007,.564),DEEP)
            for j in range(4):m.box((0.,-.089,2.583-j*.079),(.528,.004,.004),POL)
    return m
def flag_line(m,stop,letter,numbers):
    import re
    from mixed_type import convert,layout
    # Keep street names on both sides. Use the ordered service list from OSM.
    name=convert(stop).strip()
    name=name.replace(' / ','\n')
    if '\n'not in name and len(name)>18:
        hh=[i for i,s in enumerate(name)if s==' ']
        if hh:
            split=min(hh,key=lambda v:abs(len(name)*.5-v));name=name[:split]+'\n'+name[split+1:]
    labels=name.split('\n')
    if len(labels)>2:labels=[labels[0],' / '.join(labels[1:])]
    for a in (0.,pi):
        with basis(m,ang=a):
            if letter:text(m,letter,.0,-.101,3.512,.312,.228,WHITE,1,.006)
            for j,line in enumerate(labels):
                if not line:continue
                text(m,line,.0,-.104,2.697+((len(labels)-1)*.5-j)*.078,.517,.068,WHITE,1,.005)
            cols=3 if len(numbers)>8 else 2
            if len(numbers)>12:cols=math.ceil(len(numbers)/4.)
            for j,code in enumerate(numbers):
                xx=.533*((j%cols+.5)/cols-.5)
                zz=2.542-(j//cols)*.079
                if code.startswith('N'):
                    m.box((xx,-.09,zz),(.507/cols,.012,.074),'Guide black',.002)
                text(m,code,xx,-.101,zz,.482/cols,.061,WHITE if code.startswith('N')else INK,1,.004)
