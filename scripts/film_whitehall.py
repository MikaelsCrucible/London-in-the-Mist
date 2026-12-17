"""North Whitehall and Charing Cross. Distinguishable storefronts and window furniture.
Only modelled forms, trim and original typography go to the pack. No panorama data.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from film_taphouse import *
from film_show import mug,booklet,parcel
from film_courts import collision
from film_tracklight import head
DEEP='Jack blue'; OX='Old oak.001'; BRASS='Old gilt'; RED='Post red'; CERAMIC='Ivory'; HUNTER='Bar tiles'
BURG='Burgundy';FROST='Dove';WARM='Vellum';BIRCH='Waxed wood'
NORTH='https://www.google.com/maps/@51.507133,-0.1275043,8a,75y,90h,90t/data=!3m7!1e1!3m5!1sPwmwj7Yxvl1NFqX7EzrvCA!2e0'
WINDOW='https://www.google.com/maps/@51.5071976,-0.1273256,8a,75y,123.55h,90t/data=!3m8!1e1!3m6!1sXxhFEVuH1s4k2vdNGcSKcQ!2e0!5s20260601T000000'
GIFT='https://www.google.com/maps/search/?api=1&query=Gift+Box+Britain+45+47+Whitehall+London'
KEN='https://www.google.com/maps/@51.4892147,-0.1113493,5a,75y,84h,100t/data=!3m8!1e1!3m6!1sF3uhaHn7j6BYIemDep1i9g!2e0!5s20260601T000000'
def tag(m,x,y,z,w,h,text,dye,fg=WHITE):
    m.box((x,y,z),(w,.025,h),dye,.003)
    print_line(m,text,x,y-.02,z,w*.886,h*.709,fg,1)
def bus(m,x,y,z,s,cols=3):
    # Small painted metal tourist miniature, fully three-dimensional.
    with basis(m,x,y,z,scale=(s,s,s)):
        m.box((0.,0.,.077),(.214,.078,.118),RED,.012)
        m.box((-.079,0.,.032),(.071,.086,.032),'Bordeaux',.007)
        for j in [-1,1]:
            for t in range(cols):
                for iz in (.064,.108):
                    m.box(((t-(cols-1)*.5)*(.184/cols),.041*j,iz),(.161/cols,.006,.027),NERO,.002)
            for i in [-1,1]:
                m.tube((i*.068,.035*j,.023),(i*.068,.047*j,.023),.021,JET,10)
                m.tube((i*.068,.046*j,.023),(i*.068,.05*j,.023),.009,'Nickel',8)
            m.box((.108*j,0.,.105),(.008,.067,.039),NERO,.002)
def luggage(m,x,y,z,dye,s=1.):
    with basis(m,x,y,z,scale=(s,s,s)):
        m.box((0,0,.09),(.271,.145,.18),dye,.021)
        m.box((0,-.064,.111),(.229,.041,.089),dye,.011)
        for a in [-1,1]:
            m.box((a*.076,-.08,.093),(.016,.013,.17),OX,.003)
            m.box((a*.076,-.093,.082),(.021,.009,.028),BRASS,.002)
        arc(m,0,-.02,.184,.108,.067,.012,OX,9)
        m.box((0,-.092,.129),(.061,.009,.023),BRASS,.004)
        if dye in ('Bordeaux','Jack blue','Verde'):
            for k in range(-2,3):m.box((k*.046,-.089,.11),(.005,.003,.072),WARM,.0008)
            for t in range(2):m.box((0,-.089,.092+t*.033),(.215,.003,.005),WARM,.0008)
def mannequin(m,x,y,z,r,dye,caption,light=False):
    m.band(x,y,z+.033,.154,.062,DARK,12)
    m.band(x,y,z+.438,.016,.831,'Nickel',8)
    # Dress forms under hoodies, with folded sleeves and stitched pockets.
    sphere(m,x,y,z+1.089,.191,.112,.372,dye,10,8)
    m.band(x,y,z+1.043,.175,.493,dye,16,.156)
    sphere(m,x,y,z+1.303,.212,.159,.145,dye,11,7)
    m.band(x,y,z+1.396,.076,.182,CERAMIC,10)
    sphere(m,x,y-.01,z+1.583,.095,.111,.134,CERAMIC,12,8)
    sphere(m,x,y+.019,z+1.665,.107,.124,.076,RED if light else DEEP,11,6)
    m.box((x,y-.112,z+1.645),(.161,.127,.018),RED if light else DEEP,.006)
    for a in [-1,1]:
        q=(x+a*.194,y-.004,z+1.32);el=(x+a*.268,y-.038,z+1.046);end=(x+a*.218,y-.148,z+.863)
        m.tube(q,el,.079,dye,12,.061);m.tube(el,end,.064,dye,12,.044)
        sphere(m,*q,.081,.083,.086,dye,9,6)
        sphere(m,*el,.065,.067,.065,dye,9,6)
        sphere(m,*end,.044,.057,.074,dye,9,5)
        m.tube((x+.032*a,y-.139,z+1.354),(x+a*.045,y-.171,z+1.251),.004,WARM,5)
    m.box((x,y-.153,z+.951),(.209,.047,.112),dye,.014)
    print_line(m,caption,x,y-.187,z+1.188,.297,.061,DARK if light else CERAMIC,1)
def stock(m,x,y,z,w,k,r,mat):
    if k==0:
        for j in range(4):mug(m,x+w*(j-1.5)/4,y,z,r.choice((DEEP,'Bordeaux',CERAMIC,'Spruce')))
    elif k==1:
        for j in [-1,1]:bus(m,x+w*j*.241,y,z,.91 if w<.57 else 1.28)
    elif k==2:
        for j in [-1,1]:luggage(m,x+j*w*.252,y,z,r.choice(('Verde','Bordeaux','Jack blue')),w*1.48)
    else:
        for k in range(3):
            u=x+w*(k-1)*.299
            m.box((u,y,z+.102),(.106,.083,.199),[WARM,DEEP,'Bordeaux'][k],.008)
            m.box((u,y-.044,z+.094),(.097,.009,.081),mat,.002)
            print_line(m,'TEA',u,y-.052,z+.093,.069,.038,BRASS,1)
def telephone(m,x,y,z,r):
    m.box((x,y+.15,z+.852),(.763,.065,1.718),RED,.011)
    for s in (-1,1):
        m.box((x+s*.357,y,z+.861),(.053,.328,1.721),RED,.009)
        m.box((x+s*.353,y-.172,z+.819),(.067,.042,1.598),'Claret',.009)
    m.box((x,y,z+1.733),(.794,.383,.26),RED,.011)
    tag(m,x,y-.197,z+1.743,.661,.135,'TELEPHONE',WARM,NERO)
    for i in range(9):
        w=.772*sqrt(max(.035,1-(i/9.)**2))
        m.box((x,y,z+1.863+i*.014),(w,.342,.023),RED,.006)
    m.box((x,y,z+.105),(.761,.35,.204),RED,.011)
    for j in range(5):
        top=z+.209+.274*j
        m.box((x,y,top-.024),(.742,.341,.042),RED,.006)
        stock(m,x,y-.035,top,.646,[3,2,0,1,0][j],r,NERO)
def clocktower(m,x,y,z,r):
    maple='Rattan';gold='Old gilt'
    m.box((x,y+.125,z+.651),(.547,.061,1.331),BIRCH,.005)
    for a in (-1,1):
        m.box((x+a*.276,y,z+.62),(.058,.302,1.218),maple,.007)
        m.box((x+a*.258,y-.148,z+.832),(.026,.04,1.642),gold,.003)
        m.band(x+a*.256,y-.125,z+1.776,.04,.294,maple,6,.002)
    for j in range(4):
        top=z+.074+j*.256
        m.box((x,y,top-.026),(.522,.32,.047),maple,.007)
        stock(m,x,y-.019,top,.457,j,r,NERO)
    m.box((x,y,z+1.348),(.562,.353,.572),maple,.01)
    # Fixed miniature. The separate Swiss clock remains animated.
    for i,(radius,mat)in enumerate(((.214,GOLD),(.19,NERO),(.179,CERAMIC))):
        m.tube((x,y-.164,z+1.348),(x,y-.189-.007*i,z+1.348),radius,mat,32)
    for t in range(12):
        a=pi*t/6
        rod(m,x+sin(a)*.128,y-.209,z+1.348+cos(a)*.128,x+sin(a)*.168,z+1.348+cos(a)*.168,.006,NERO,5)
    rod(m,x,y-.219,z+1.348,x+.093,z+1.403,.0075,NERO,7)
    rod(m,x,y-.221,z+1.348,x-.119,z+1.471,.0065,NERO,7)
    for i in range(6):
        m.band(x,y,z+1.68+i*.079,.398-.056*i,.091,maple,4,.353-.055*i)
    m.band(x,y,z+2.194,.048,.207,gold,6,.002)
def shades(m,x,y,z,r):
    m.band(x,y,z+.053,.203,.072,DARK,8)
    m.band(x,y,z+.832,.041,1.582,'Nickel',8)
    m.box((x,y,z+.851),(.427,.303,1.537),BIRCH,.009)
    for j in range(10):
        for s in (-1,1):
            u=x+s*.098
            f=r.choice([NERO,'Bordeaux','Cayenne','Old gilt','Dressed'])
            h=z+.199+j*.142
            for a in (-1,1):
                m.tube((u+a*.036,y,h),(u+a*.036,y-.211,h),.006,f,5)
                sphere(m,u+a*.034,y-.224,h,.033,.012,.026,f,9,6)
                sphere(m,u+a*.034,y-.229,h,.028,.009,.02,'Garnet',8,5)
            m.box((u,y-.226,h),(.026,.014,.008),f,.002)
    tag(m,x,y-.159,z+1.556,.416,.078,'SUNGLASSES',NERO)

def body(m,x,y,z,w,h,dye):
    m.box((x,y+.223,z+.5*h),(w,.447,h),dye,.009)
def pier(m,x,y,z,width,height,dye):
    p=width
    m.box((x,y,z+.5*height),(p,.368,height),dye,.011)
    for a in [-1,1]:
        m.box((x+a*p*.412,y-.193,z+.5*height),(.043,.071,height-.116),dye,.006)
    for zz,dy,hh in [(.098,.131,.191),(.279,.067,.167),(height-.163,.146,.126),(height-.063,.172,.086)]:
        m.box((x,y,z+zz),(p+dy,.377+dy,hh),dye,.01)
def column(m,x,y,z,h,rad,mat,carved=False):
    m.band(x,y,z+h*.5,rad,h-.384,mat,16,rad*.843)
    for dz,r,length in [(.128,1.28,.203),(.267,1.16,.073),(.328,1.012,.047),(h-.368,1.03,.071),(h-.246,1.16,.174),(h-.121,1.29,.088)]:
        m.band(x,y,z+dz,rad*r,length,mat,16)
    for elev in (.039,h-.046):
        m.box((x,y,z+elev),(rad*2.782,rad*2.782,.087),mat,.011)
    if carved:
        for j in range(9):
            a=tau*j/9.
            u=x+rad*sin(a);v=y+rad*cos(a)
            sphere(m,u,v,z+h-.325,.047,.048,.113,mat,6,5)
def balusters(m,x,y,z,w,r,dye='Cut stone',iron=False):
    n=max(3,round(w/(.122 if iron else .203)))
    mat=JET if iron else dye
    ztop=.838 if iron else .521
    for j in range(n):
        u=x+((j+.5)/n-.5)*w
        if iron:
            m.band(u,y,z+.439,.011,.832,JET,6)
            if j%2==0:
                for u0 in (.241,.617):
                    arc(m,u,y,z+u0,.174,.11,.016,JET,7)
                    arc(m,u,y,z+u0,.174,-.11,.016,JET,7)
        else:
            m.band(u,y,z+.253,.054,.427,dye,6,.042)
            m.band(u,y,z+.153,.063,.157,dye,6,.083)
            m.box((u,y,z+.397),(.127,.122,.062),dye,.005)
    for level in (.066,ztop):
        m.box((x,y,z+level),(w+.079,.061 if iron else .218,.046 if iron else .107),mat,.004)
def bandline(m,x,y,z,w,h,dye):
    # Full-depth boxing behind the fascia, including the return seen at the jamb.
    m.box((x,y+.215,z),(w,.431,h),dye,.008)
    for s in [-1.,1.]:
        m.box((x,y-.036,z+s*(h*.5-.006)),(w+.016,.166,.074),dye,.008)
def plaque(m,x,y,z,words):
    m.box((x,y,z),(.913,.062,.326),'Dressed',.009)
    print_line(m,words,x,y-.04,z+.037,.833,.118,NERO,1)
    print_line(m,'SW1',x,y-.04,z-.089,.221,.068,NERO,1)
def cornerStone(m,x,y,b,w,h,r,n=3):
    # Rusticated buff base to the upper storeys; windows are tucked behind piers.
    body(m,x,y,b,w,h,'Bath')
    for i in range(n):
        u=x+w*((i+.5)/n-.5)
        ww=w/n
        frame(m,u,y,b+1.074,ww*.54,h-1.707,r,1,False,False,False)
        if i==1 and n>2:
            for s in [-1,1]:m.box((u+s*ww*.122,y-.263,b+h*.522),(.071,.112,h-1.591),OX,.006)
        balusters(m,u,y-.34,b+.39,ww*.566,r)
    for i in range(n+1):
        u=x+w*(i/n-.5)
        off=.259 if i not in [0,n] else .202
        for j in range(int(h/.359)):
            m.box((u,y-.064,b+.184+j*.359),(off+.123,.258,.347),'Bath',.006)
        m.box((u,y-.201,b+h-.328),(.566,.347,.235),'Cut stone',.008)
        m.box((u,y-.168,b+.423),(.496,.369,.369),'Bath',.009)
    drip(m,x,y-.253,b,w,'Cut stone',True,.797)
    drip(m,x,y-.252,b+h-.29,w,'Bath',True,.93)
def caledon(m,h):
    x=h.x;w=h.w;r=h.r;c='Burgundy';brown='Sherry'
    for u in [.146,x-1.007,x+1.007,w-.146]:
        pier(m,u,-.338,.009,.263,4.209,'Cayenne')
    bandline(m,x,-.664,3.629,w-.022,1.119,c)
    for s in [-1,1]:
        u=x+s*1.779
        title(m,u,-.829,3.543,3.313,.667,'MAISON CALEDON',brown,'Pearl white')
        tag(m,u,-.426,2.887,2.859,.286,'LONDON SOUVENIRS','Claret',CERAMIC)
        m.box((x+2.228*s,-.215,.241),(2.789,.289,.48),'Dressed',.009)
        for j in range(8):m.box((x+s*2.129,-.154,2.254+j*.04),(2.199,.049,.021),c,.003)
    for u in (x-.653,x+.653):
        m.box((u,-.221,1.469),(.12,.251,2.94),c,.007)
        m.box((u,-.359,1.46),(.031,.038,2.81),BRASS,.003)
    pole(m,w-.346,-.456,3.883,.848,.801,'CALEDON',brown,'Pearl white')
    m.box((x,-.218,2.938),(1.351,.269,.264),c,.013)
    # The 2026 shop window has London apparel, a telephone shelf and a bus shelf.
    for u in (2.04,2.842,4.936,6.541):
        m.box((u,.379,.267),(.693,.573,.423),BIRCH,.011)
        m.box((u,.374,.497),(.724,.593,.046),'Ivory',.006)
    mannequin(m,2.083,.327,.521,r,'Dove','LONDON',True)
    mannequin(m,2.767,.412,.521,r,'Jack blue','LONDON')
    telephone(m,4.931,.327,.522,r)
    m.box((6.539,.391,1.181),(1.356,.416,1.241),RED,.047)
    for jj in (0,1):
        b=.79+jj*.473
        m.box((6.539,.159,b+.161),(1.244,.138,.336),NERO,.012)
        m.box((6.537,.144,b),(1.241,.247,.026),RED,.005)
        stock(m,6.544,.109,b+.017,1.149,jj,r,NERO)
    for u in (6.086,6.992):
        m.tube((u,.184,.625),(u,.071,.625),.141,JET,18)
        m.tube((u,.132,.625),(u,.059,.625),.083,'Nickel',16)
    tag(m,6.55,.159,1.745,1.035,.092,'LONDON',RED)
    cornerStone(m,x,-.592,4.03,w,5.791,r)
    cornerStone(m,x,-.596,9.803,w,4.677,r)
    # Follow the existing return segments instead of a square corner.
    for xx,yy,rr,ll,cols in ((-2.212,1.738,-.6665,2.814,1),(7.682,0.,.324,3.425,1)):
        with basis(m,xx,yy,.0,rr):
            cornerStone(m,ll*.5,-.621,4.046,ll+.087,5.777,r,cols)
            cornerStone(m,ll*.5,-.619,9.813,ll+.087,4.651,r,cols)
            drip(m,ll*.5,-.428,3.761,ll+.1,'Cut stone',False,1.138)
            plaque(m,.678,-.859,5.451,'CHARING CROSS'if xx<0 else 'WHITEHALL')
    # Make the corner sections meet on the outside of the convex break.
    for u in (.0,w):column(m,u,-.546,4.091,10.249,.264,'Bath')
def memento(m,h):
    x=h.x;w=h.w;r=h.r;stone='Cut stone'
    for j,u in enumerate((.334,2.869,5.221,7.714)):
        column(m,u,-.556,.016,4.058,.228 if j in(0,3)else .279,stone)
    bandline(m,x,-.318,3.343,w-.067,.942,'London blue')
    for u in [1.591,6.471]:
        tag(m,u,-.337,3.398,1.924,.373,'SOUVENIRS',DEEP,CERAMIC)
    m.box((x,-.394,3.226),(1.757,.243,1.526),'Post red',.009)
    for i,word in enumerate(['MEMENTO','LONDON']):
        tag(m,x,-.526,3.423-i*.446,1.624,.41,word,NERO,CERAMIC)
    m.box((x,-.337,4.116),(w,.854,.611),stone,.011)
    drip(m,x,-.656,4.292,w,stone,True,.911)
    body(m,x,-.526,4.447,w,8.073,'Weather bed')
    for i in range(3):
        u=1.547+i*2.474
        for j in range(2):
            frame(m,u,-.594,5.265+3.632*j,1.606,2.607,r,2,False,True)
        balusters(m,u,-.922,4.626,1.813,r)
        m.tube((u,-.636,8.382),(u,-.711,8.382),.183,'Cut stone',20)
    for u in [.263,2.859,5.222,w-.279]:
        column(m,u,-.868,4.633,7.634,.265,'Cut stone',True)
        pier(m,u,-.842,4.497,.487,.814,stone)
    drip(m,x,-.832,12.247,w,'Cut stone',True,1.079)
    for u,d in ((1.433,DEEP),(2.383,RED),(5.739,'Old oak')):
        # Spinning postcard stands, each with a different inventory.
        m.band(u,.259,.106,.213,.143,DARK,8)
        m.band(u,.259,1.006,.03,1.723,DARK,8)
        for i in range(5):
            z=.333+i*.292
            m.box((u,.259,z),(.653,.376,.051),d,.005)
            if u==1.433:stock(m,u,.191,z+.03,.624,i%4,r,DEEP)
            else:
                for j in [-1,0,1]:
                    shade=r.choice(('Ivory','Cayenne','Gilt','Jack blue','Claret'))
                    v=u+j*.19
                    m.box((v,.217,z+.135),(.165,.158,.226),shade,.008)
                    print_line(m,'LONDON',v,.124,z+.13,.144,.039,CERAMIC,1)
                    m.box((v,.121,z+.19),(.119,.014,.043),BRASS,.002)
        tag(m,u,.069,1.837,.647,.111,'SOUVENIRS',d)

def gifts(m,h):
    x=h.x;w=h.w;r=h.r
    bandline(m,x,-.724,3.65,w-.05,.984,HUNTER)
    title(m,x,-.752,3.661,w-.127,.833,'GIFT BOX BRITAIN',HUNTER,CERAMIC)
    for u in (x-1.009,x+1.009,.181,w-.181):
        pier(m,u,-.305,.021,.228,3.19,HUNTER)
    for u in [1.074,2.712,5.451,7.081]:
        for s in (-1,1):
            m.box((u+s*.706,-.229,1.822),(.024,.054,2.566),BRASS,.003)
        m.box((u,-.239,.292),(1.364,.237,.486),HUNTER,.011)
        m.box((u,-.363,.271),(1.218,.057,.303),HUNTER,.009)
    # A second real light sits inside the recessed doorway.
    for u in (x-.566,x+.566):
        m.band(u,-.507,3.121,.139,.076,HUNTER,12)
        m.band(u,-.512,3.068,.094,.037,'Lamp globe',12)
    for u in (2.518,5.459,7.097):
        m.box((u,.402,.337),(1.076,.637,.607),'Walnut',.009)
        m.box((u,.392,.659),(1.111,.667,.054),BIRCH,.007)
    clocktower(m,5.499,.371,.683,r)
    shades(m,5.021,.716,.072,r)
    mannequin(m,2.562,.319,.684,r,'Cayenne','LONDON',True)
    for v in range(4):
        z=.723+v*.379
        m.box((7.061,.41,z-.017),(1.16,.547,.036),BIRCH,.006)
        for i in [-1,0,1]:
            luggage(m,7.063+i*.346,.276,z,(('Verde','Bordeaux','Jack blue','Claret')[(v*3+i)%4]),1.107)
    for s in [-1,1]:m.box((7.065+.553*s,.588,1.372),(.034,.073,1.486),BIRCH,.004)
    body(m,x,-.585,4.081,w-.107,12.903,'Stock')
    for u in [1.008,3.045,5.097,7.152]:
        frame(m,u,-.612,4.81,1.014,2.276,r,1,False,True,True)
        archwalk(m,u,-.809,7.096,1.277,.68,REDBRICK,.146,17)
        m.box((u,-.734,4.413),(1.767,.759,.123),'Cut stone',.008)
        balusters(m,u,-1.103,4.478,1.807,r,iron=True)
        for k,z in enumerate((8.963,12.68)):
            frame(m,u,-.59,z,1.034,1.947-k*.189,r,1,False,True,True)
    for u in [.153,w-.153]:pipe(m,u,-.744,4.168,16.836)
    for z in [4.044,15.944,16.745]:
        drip(m,x,-.626,z,w-.024,'Dressed',z==15.944,.657)
def keepsakes(m,h):
    x=h.x;r=h.r;w=h.w
    for u in (.104,w-.112,x-.798,x+.798):
        pier(m,u,-.302,.03,.194,2.759,'Burgundy')
    if h.i==22:
        bandline(m,x,-.532,3.021,w-.018,.738,'Rattan')
        title(m,x,-.642,3.038,w-.139,.664,'MAJESTIC TREASURES','Rattan',NERO)
        for s in (-1,1):
            medal(m,x+s*3.546,-.777,3.061,.478,.628,BRASS,'Burgundy','MT',False)
        for i,u in enumerate([1.375,2.781,5.731]):
            m.box((u,.364,.223),(.981,.517,.401),OX,.011)
            m.box((u,.338,.424),(1.003,.566,.042),'Pearl white',.006)
            if i==0:
                for t in range(5):
                    m.box((u,.327,.473+t*.261),(.912,.326,.043),GOLD,.004)
                    stock(m,u,.287,.496+t*.261,.818,(t+2)%4,r,DEEP)
                for a in [-1,1]:m.band(u+a*.389,.399,1.027,.021,1.218,GOLD)
            elif i==1:mannequin(m,u,.396,.446,r,'Bordeaux','LONDON')
            else:
                for v in range(4):
                    for k in range(4-v):
                        parcel(m,u+(k-(3-v)*.5)*.224,.328,.449+.181*v,.214,('Claret','Jack blue','Verde','Sherry')[(k+v)%4])
                tag(m,u,.069,.377,.729,.141,'GIFTS',NERO,GOLD)
    else:
        bandline(m,x,-.563,3.024,w,.814,'Bar tiles')
        title(m,x,-.683,3.01,w-.063,.702,'CREST OF LONDON',HUNTER,'Vellum')
        for u in (2.442,5.081,6.574):
            m.box((u,.331,.338),(.806,.458,.531),HUNTER,.013)
            for j in range(5):
                z=.634+j*.305
                m.box((u,.332,z-.013),(.846,.443,.034),OX,.005)
                stock(m,u,.273,z+.004,.751,(j+int(u))%4,r,HUNTER)
            m.box((u,.521,1.262),(.856,.061,1.519),DARK,.006)
            tag(m,u,.123,.433,.751,.091,'LONDON',HUNTER,BRASS)
def londonHouse(m,h):
    # A single upper over three separately registered entrances at 7–11.
    # Three tall pink columns and deep balustraded window bays flank the centre.
    r=h.r;w=wallframes()['L'][h.wall]-.082;x=w*.5;y=-.629
    body(m,x,y,3.28,w,17.669,'Portland')
    for z in (3.295,6.877,14.514,18.776,20.66):
        drip(m,x,y-.215,z,w,'Cut stone',z in (3.295,14.514),.847)
    for j in range(7):
        u=x+(j-3)*2.639
        for k,(b,H) in enumerate([(3.997,2.394),(7.732,2.198),(10.936,2.244),(15.263,2.477)]):
            if k in (1,2)and j in (2,3,4):
                frame(m,u,y-.05,b,1.468,H,r,2,False,True,True)
                if k==2:archwalk(m,u,y-.383,b+H+.071,1.778,.917,WHITE,.112,18)
                if k==2:
                    m.box((u,y-.429,b-.144),(1.944,.85,.155),'Bath',.009)
                    balusters(m,u,y-.806,b-.058,1.861,r,'Cut stone')
                    for s in [-1,1]:m.box((u+s*.718,y-.411,b-.326),(.186,.652,.326),WHITE,.007)
            else:frame(m,u,y-.019,b,1.442 if j%3 else 1.194,H,r,2,False,True,k!=0)
        if j in [0,1,5,6]:
            for s in [-1,1]:
                m.box((u+s*1.016,y-.125,9.221),(.227,.359,11.008),'Cut stone',.005)
                for kk in range(6):
                    m.box((u+s*1.016,y-.277,3.969+kk*.534),(.284,.187,.524),'Bath',.006)
        m.box((u,y-.09,20.571),(.765,.181,.187),'Cut stone',.006)
    for j in [-1.5,-.5,.5,1.5]:
        column(m,x+j*2.639,y-.317,7.263,7.315,.297,'Cayenne',True)
    for u in (.117,w-.117):pipe(m,u,y-.117,3.546,20.848)
    for j in (3.997,9.971,15.145):
        for a in (1,.5):
            m.tube((j,y-.342,3.978),(j,y-.371-a*.14,3.978),a*.302,'Cut stone',16)
def upper_mall(m,h):
    x=h.x;w=h.w;r=h.r
    if h.i==21:
        for u,v,a,d,n in [(0,0,0,w,3),(-2.212,1.738,-.6665,2.814,1),(7.682,0.,.324,3.425,1)]:
            with basis(m,u,v,0,a):
                cornerStone(m,d*.5,-.584,14.415,d+.067,4.12,r,n)
                cornerStone(m,d*.5,-.578,18.485,d+.071,3.796,r,n)
                # Keep the existing roof envelope behind a lead mansard.
                body(m,d*.5,-.474,22.2,d+.064,3.717,'Roof lead')
                for j in range(n):
                    xx=(j+.5)*d/n
                    frame(m,xx,-.7,22.782,1.227,1.794,r,1,False,False)
                    for sign in [-1.,1.]:rod(m,xx,-.89,25.13,xx+sign*.834,24.727,.069,'Cut stone')
                drip(m,d*.5,-.368,25.509,d+.029,'Roof lead',False,.66)
        for u in (.0,w):column(m,u,-.52,14.357,7.946,.234,'Bath')
    elif h.i==18:
        body(m,x,-.575,12.563,w-.012,9.104,'Weather bed')
        for u in (1.514,x,6.547):
            relief(m,u,-.612,13.362,1.511,2.529,r,3,'Cut stone',False,True)
            relief(m,u,-.612,17.91,1.489,2.17,r,4,'Cut stone',False,False)
        for u in [.143,2.791,5.248,w-.143]:pier(m,u,-.724,12.522,.371,8.363,'Cut stone')
        for z in [17.135,20.817,21.484]:drip(m,x,-.781,z,w,'Bath',True,.793)

def finish(f,h):
    dye={18:'London blue',21:'Burgundy',20:'Bar tiles',24:'Bar tiles',22:'Burgundy'}[h.i]
    for a,k in h.items:
        t=k[0];paint={};delta=(0.,0.,0.)
        if t in ('Business','Fascia','Apron','DisplayLight'):
            paint={key:dye for key in ('PPC dark','Old oak.001','Walnut','Black bronze')}
            if h.i==21:paint['Steel']='Old gilt'
        elif t=='Goods'and k[1]=='cards':
            # Shift the repeated prefab away from the new window furniture.
            delta=(0.,{18:.774,21:1.109,20:1.166,22:.951,24:.729}[h.i],0.)
        if any(delta)or paint:f.edit(h,a,k,'Whitehall public front, 2026 survey',paint,delta)
def build():
    p=Package('Whitehall',certified([155981854],['© OpenStreetMap contributors, ODbL 1.0',NORTH,WINDOW,GIFT,'Visual check only: June 2026, northern end. Gift Box Britain 45–47 Whitehall, image dated May 2026. No maps images, geometry or textures distributed.']))
    f=Finish()
    rooms=[(21,caledon),(18,memento),(22,keepsakes),(24,keepsakes),(20,gifts)]
    for i,func in rooms:
        h=Outlet(book()['shops'][i]);m=Module()
        func(m,h);upper_mall(m,h)
        if i==22:londonHouse(m,h)
        h.display='Memento London'if i==18 else h.name
        finish(f,h)
        label='%03d | '%i+h.display
        p.block(m,h.p,h.a,label,'Blocks',True)
        g=Module()
        if i==18:
            for u in (.334,2.869,5.221,7.714):g.band(u,-.556,1.249,.297,2.52,JET,12)
        else:
            for u in [.141,h.w-.141]:g.box((u,-.24,1.2),(.32,.552,2.411),JET)
        collision(p,g,h.p,h.a,label)
        p.notes.append(dict(site=i,original=h.name,display=h.display,wall=h.wall,retail='Historic kit behind a surveyed street elevation. Side and upper-storey detail approximate.',photo=GIFT if i==20 else NORTH))
    f.save(p)
if __name__=='__main__':build()
