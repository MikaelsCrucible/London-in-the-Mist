"""The eastern side of Wardour between Lisle and Gerrard Streets.
The 2026 photograph controls current signs. Adjacent stores are explicitly
separate with their own brick, window type, stall, doors and counters.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wardour import *
from lisle_street import edge,floor_plane,pavement_table,corner_house
import terraces as x
PHOTOS=[193155357,192948515]
CHED='Civic cream';WHITE='Cill white';BLACK='Tarred iron';ENAMEL='West End door ink'
DRAGON='West End door wine';LEAD='Roof lead';PAPER='Vellum';SILVER='Alloy'
GOLDEN='Nanking gold';GREEN='West End door green'
def downpipe(m,u,top,bottom=3.48):
    m.tube((u,-.209,bottom),(u,-.209,top-.411),.052,BLACK,13)
    for h in np.arange(bottom+.418,top-.314,1.604):
        m.band(u,-.209,h,.065,.068,BLACK,12)
        m.box((u,-.153,h),(.056,.175,.044),BLACK,.004)
    m.band(u,-.217,top-.447,.065,.194,LEAD,13,.115)
    m.band(u,-.212,top-.298,.113,.079,LEAD,13)
def upper(m,w,top,main,first,rows,palette):
    middle=w*.5
    slab(m,0,w,-.018,first-.085,top+.086,main,.179)
    step=(top-first-.483)/rows
    for j in range(rows):
        z=first+step*(j+.508)
        if palette=='song':
            if j==0:
                for k in range(2):
                    u=(k+.5)*w*.5
                    gridwindow(m,u,-.246,z,w*.353,step*.715,WHITE,CHED,'transom',3,2,.212,.063,head=False)
                    m.box((u,-.338,z+1.124),(w*.364,.28,.195),WHITE,.008)
                    m.arc(u,-.294,z+1.077,.786,.438,0,pi,.117,WHITE,24)
                    profile_poly(m,[(u-.823,z+1.11),(u+.823,z+1.11),(u+.57,z+1.445),(u,z+1.619),(u-.57,z+1.445)],-.244,.119,WHITE)
            else:
                for k in range(4):
                    u=w*(.125+k*.25)
                    if j==1:
                        m.box((u,-.153,z),(.81,.119,1.578),'Brick red',.019)
                        m.frame(u,-.202,z,.72,1.382,.074,.058,'Fired tile',.009)
                        m.box((u,-.215,z-.819),(.861,.219,.087),WHITE,.009)
                    else:gridwindow(m,u,-.241,z,.942,1.626,WHITE,'Brick red','sash',2,2,sill=.112,head=False)
        if palette=='ice':
            count=3
            h=step*(.726 if not j else .658)
            for k in range(count):
                u=middle+(k-1)*1.116
                gridwindow(m,u,-.218,z,.863,h,WHITE,WHITE,'sash',1,2,.204,.049,sill=.124,head=False)
                m.arc(u,-.303,z+h*.5,.543,.284,0.,pi,.101,WHITE,21,9)
                m.box((u,-.322,z+h*.5+.246),(.161,.137,.261),WHITE,.011)
                for sign in (-1.,1.):m.box((u+sign*.523,-.241,z),(.156,.226,h),WHITE,.014)
            m.box((middle,-.243,z-h*.5-.102),(3.612,.317,.113),WHITE,.013)
        if palette=='tea':
            gridwindow(m,middle,-.258,z,w*.768,step*.607,WHITE,'Civic cream','transom',4,2,.216,.059,head=False,sill=.097)
        if palette=='wu':
            for s in (-1.,1.):
                u=middle+s*1.112
                gridwindow(m,u,-.24,z,.763,step*.708,BLACK,'Lime','sash',1,2,.174,.069,sill=.038,head=False)
                m.box((u,-.137,z+step*.353),(.848,.253,.082),'Lime',.008)
    m.box((middle,-.161,top+.018),(w+.075,.366,.147),'Dressed',.013)
    mould(m,0,w,-.09,top-.296,main,.791,'Stone sash')
    downpipe(m,.075 if palette in('ice','wu')else w-.076,top)
    if palette=='wu':
        for j in range(3):
            u=middle+(j-1)*1.311
            m.box((u,-.154,top-.164),(.963,.461,.916),LEAD,.024)
            gridwindow(m,u,-.541,top-.176,.743,.683,BLACK,'Dressed','sash',1,2,.154,.034,sill=.044,head=False)
            m.box((u,-.243,top+.342),(1.069,.883,.093),LEAD,.011,rotate(.091,'x'))
def tables(m,x0,y0,theta,radius=.396):
    with basis(m,x0,y0,.064,theta):
        table(m,0,0,0.,radius,2,'Old oak',True)
        for s in (-1.,1.):
            food(m,s*.17,.049,.841,.111,0)
            st.enamel(m,s*.213,-.136,.823,.043,'Vellum',True)
def song(w):
    m=Module();c=w*.5;u=3.896;top=13.941
    with basis(m,c):room(m,w,3.422,8.14,'bistro','Old oak.001')
    for j in range(3):
        for k in range(2):
            xx=(1.271,w-1.423)[k];yy=1.336+j*1.733
            tables(m,xx,yy,.141 if k else -.64)
            pendant(m,xx,yy,2.162,3.293,.19,False)
        lantern(m,c,1.35+1.731*j,2.49,.201,'Lantern silk','')
    with basis(m,c,6.537,.07,scale=(1.937,1.,1.)):st.counter(m,'dining')
    for j in range(6):
        u0=.811+j*1.311
        with basis(m,u0,7.954,1.945):st.framed(m,0.,0.,0.,.937,1.466,j%3)
    frontage(m,w,BLACK,BLACK,u,1.324,4.21,.213,2,BRASS)
    for l,r in ((.22,u-.781),(u+.786,w-.253)):
        n=max(6,round((r-l)/.318))
        for k in range(n+1):
            xx=l+(r-l)*k/n
            m.box((xx,-.165,1.406),(.047,.13,2.605),BLACK,.009)
        for h in (.234,.914,1.641,2.327,2.673):m.box(((l+r)*.5,-.149,h),(r-l,.141,.058),BLACK,.009)
        for j in range(4):
            xx=l+(r-l)*(j+.5)/4
            m.box((xx,.162,.851),(.459,.09,.124),GOLDEN,.015)
            food(m,xx,.163,.911,.151,j%2)
    shield(m,c,-.269,3.414,w-.198,1.417,BLACK,BLACK,'Black bronze',.111)
    type0(m,'松鹤楼',c,-.391,3.657,2.621,.677,GOLDEN,8,29,.067)
    type0(m,'SONG HE LOU',c,-.398,3.097,2.376,.255,GILT,2,34,.049)
    type0(m,'松鹤楼',u,-.219,2.532,.741,.191,GOLDEN,8,19,.021)
    for x0 in (1.75,3.814,5.673,7.346):banner_lamp(m,x0,-.36,4.019,BLACK,.315)
    # Narrow hanging address blade, building number photographed over the blind.
    m.tube((w-.821,-.243,6.99),(w-.821,-1.237,6.99),.031,DARK,11)
    with basis(m,w-.821,-.784,6.39,-pi*.5):
        m.box((0,0,0),(.963,.107,1.079),BLACK,.011)
        for a in (0,pi):
            with basis(m,ang=a):
                type0(m,'22',0,-.070,.093,.685,.427,PAPER,1,19)
                type0(m,'WARDOUR STREET',0,-.073,-.268,.833,.072,PAPER,1,23)
    upper(m,w,top,'Brick red',4.139,3,'song')
    return m
def flourish(m,x,y,z,r):
    for a in np.arange(0,2*pi-.062,pi/4):
        disc(m,x+.676*r*cos(a),y,z+.676*r*sin(a),.219*r,'Vellum',.016,13)
    disc(m,x,y-.008,z,r*.232,'Vellum',.012,15)
def cone(m,x,y,z,tone,j=0):
    # Puffy Hong Kong egg waffle wrapped into a funnel, three toppings.
    m.band(x,y,z+.09,.031,.179,'Vellum',12,.081)
    m.band(x,y,z+.202,.073,.129,'Cafe gold',13,.125)
    for i in range(9):
        a=i*2*pi/9
        for k in range(3):
            r=.087+k*.024
            sphere(m,x+cos(a)*r,y+sin(a)*r,z+.213+k*.034+.031*sin(a),.029,.029,.031,'Roast'if i==j else 'Cafe gold',7,4)
    for j in range(2):
        sphere(m,x+.046*j,y,z+.31+.069*j,.073,.074,.071,tone if not j else 'Bone china',10,7)
    sphere(m,x+.055,y-.037,z+.441,.027,.023,.03,'Tea rose',7,5)
    for k in range(2):
        m.tube((x+.055,y,z+.341),(x-.062+k*.031,y-.017,z+.541),.013,'Roast',7)
def booth(m,w,d,wood,tea_shop=False):
    with basis(m,w*.5):room(m,w,3.218,d,'shop',wood)
    for k in range(3):
        u=(k+.5)*w/3
        pendant(m,u,1.437,2.474,3.09,.111,False)
        pendant(m,u,d-.896,2.573,3.09,.117,False)
    for i in range(4):
        u=w*.5+(i-1.5)*.829
        m.box((u,d-.26,2.049),(.81,.119,.991),DARK,.017)
        bg=['Ivory lacquer','Tea rose','Mint','Vellum'][(i+int(tea_shop))%4]
        m.box((u,d-.326,2.058),(.722,.021,.872),bg,.008)
        label=(['MILK TEA','FRUIT TEA','OOLONG','BROWN SUGAR']if tea_shop else ['VANILLA','MANGO','CHOCOLATE','GELATO'])[i]
        type0(m,label,u,d-.359,2.359,.626,.066,BLACK,1,17,.011)
        if tea_shop:
            with basis(m,u,d-.413,1.811,scale=(1.6,.61,1.66)):cup(m,0.,0.,0.,.189,['Vellum','Tangerine','Mint','Roast'][i])
        else:
            disc(m,u,d-.367,2.071,.177,['Vellum','Cafe gold','Roast','Bordeaux'][i],.027,19)
            for j in range(6):
                disc(m,u+.111*cos(j*1.048),d-.38,2.068+.12*sin(j*1.048),.038,'Ivory lacquer',.021,10)
        type0(m,'WOO TEA'if tea_shop else 'BUBBLEWRAP',u,d-.379,1.722,.487,.054,BLACK,2,19,.012)
def bubble(w):
    m=Module();u=3.446;c=w*.5
    booth(m,w,6.21,'Vellum')
    with basis(m,1.307,1.167,.07,scale=(1.093,1.,1.)):st.cone_bar(m)
    with basis(m,c,4.118,.069,scale=(1.611,1.,1.)):st.counter(m,'tea')
    m.box((1.426,.471,.829),(2.214,.264,.079),'Civic cream',.011)
    for j,tone in enumerate(['Mint','Roast','Tea rose','Lemon','Burgundy']):
        cone(m,.612+j*.386,.472,.89,tone,j)
    frontage(m,w,'Old oak','Vellum',u,1.152,3.807,.29,1,BRASS)
    m.box((c,-.253,3.319),(w-.35,.114,.773),'Ivory lacquer',.011)
    cloth(m,c,-.273,3.37,w-.374,.541,.223,'Bordeaux','Old gilt',False)
    type0(m,'BUBBLEWRAP',c,-.848,3.007,2.294,.156,'Vellum',1,22,.011)
    m.tube((.561,-.11,3.29),(.561,-1.027,3.298),.028,BLACK,9)
    with basis(m,.561,-.929,2.86,-pi*.5):
        for a in (0.,pi):
            with basis(m,ang=a):
                disc(m,0,-.056,0,.347,BLACK,.048)
                disc(m,0,-.072,0,.331,'Vellum',.049)
                for j in range(3):
                    for k in range(3):disc(m,(k-1)*.06,-.089,(j-1)*.06+.054,.022,'Bordeaux',.011,10)
                type0(m,'BUBBLEWRAP',0,-.092,-.114,.464,.051,BLACK,1,36,.009)
    upper(m,w,13.692,'Brick',3.784,3,'ice')
    return m
def cup(m,x,y,z,h,tone,a=0.):
    # Heat-sealed tea cup, pearls visible in the lower band and a wide straw.
    with basis(m,x,y,z,a):
        r=.276*h
        m.band(0,0,h*.5,r*.814,h,tone,19,r)
        for j in range(13):
            a=j*2*pi/13.
            sphere(m,r*.801*cos(a),r*.801*sin(a),h*(.086+.021*(j%3)),.0068,.0068,.007,DARK,6,4)
        m.band(0,0,h,r*1.071,.012,PAPER,18)
        disc(m,0,-r*.961,h*.6,.026,BLACK,.007,14)
        disc(m,0,-r,h*.598,.018,PAPER,.009,15)
        m.tube((0,0,h),(.033,0,h+.09),.008,BLACK,9)
def tea(w):
    m=Module();u=2.08;c=w*.5
    booth(m,w,6.436,'Old oak',True)
    tones=['Mint','Cafe gold','Tea rose','Vellum','Roast','Tangerine']
    with basis(m,c,3.581,.058,scale=(1.611,1.,1.)):st.counter(m,'checkout')
    for j in range(6):
        x0=.871+.198*j
        m.band(x0,3.42,1.356,.079,.44,tones[j],14)
        m.band(x0,3.42,1.563,.082,.04,BLACK,14)
        m.box((x0,3.411,1.641),(.035,.056,.129),SILVER,.009)
        m.box((x0,3.377,1.697),(.04,.151,.028),BLACK,.006)
    m.box((.858,.473,.63),(1.216,.36,1.078),CHED,.022)
    m.box((.851,.453,1.19),(1.263,.391,.051),'Dressed',.013)
    for j in range(6):
        cup(m,.381+j*.182,.411,1.219,.173+(j%2)*.011,tones[j],j*.237)
    for j in range(2):
        m.box((.83,.423,1.771+j*.583),(1.244,.047,.038),SILVER,.006)
    for j in range(4):
        x0=w-.503-j*.257
        m.box((x0,.559,.751),(.216,.246,1.399-j*.132),'Old oak',.012)
        cup(m,x0,.559,1.454-j*.066,.176,tones[4-j],-.131*j)
    for z in (.923,1.454,1.961):
        m.box((.337,2.053,z),(.539,1.57,.061),BLACK,.012)
        for j in range(7):
            m.band(.399,1.451+.202*j,z+.193,.071,.325,tones[j%6],14)
            m.band(.399,1.451+.202*j,z+.367,.077,.041,GILT,13)
    frontage(m,w,BLACK,'Ivory lacquer',u,1.212,3.842,.351,1,SILVER)
    m.box((c,-.248,3.251),(w-.221,.181,.872),'Ivory lacquer',.015)
    type0(m,'WOO TEA',c-.469,-.381,3.272,1.987,.325,BLACK,1,29,.042)
    type0(m,'乌叶',w-.796,-.384,3.282,.949,.493,BLACK,8,16,.048)
    for x0 in (.446,c,w-.435):banner_lamp(m,x0,-.28,3.799,'Stone sash',.401)
    m.tube((.561,-.11,3.69),(.561,-1.171,3.69),.03,BLACK,10)
    with basis(m,.544,-.782,3.139,pi*.5):
        m.box((0,0,0),(.749,.149,.752),BLACK,.016)
        for a in (0.,pi):
            with basis(m,ang=a):
                m.box((0,-.086,0),(.71,.036,.715),PAPER,.006)
                type0(m,'乌叶',0,-.119,.062,.479,.231,BLACK,8,16,.014)
                type0(m,'WOO TEA',0,-.119,-.154,.536,.081,BLACK,1,28,.012)
    upper(m,w,15.,'Civic cream',3.782,3,'tea')
    return m
def buffet(m,x,y,w,rot=.0):
    with basis(m,x,y,.054,rot):
        m.box((0,0,.491),(w,.903,.975),'Old oak.001',.027)
        m.box((0,-.032,1.04),(w+.06,.989,.131),SILVER,.025)
        m.box((0,-.551,.938),(w+.047,.211,.046),SILVER,.009)
        for s in (-1,1):
            m.tube((s*(w*.5-.059),0.,1.071),(s*(w*.5-.059),0,1.79),.035,SILVER,14)
            m.box((0,s*.284,1.617),(w,.019,.541),'Plate • shop',0.,rotate(-s*.532,'x'))
        m.box((0.,0.,1.816),(w+.047,.421,.142),SILVER,.024)
        m.box((0,0,1.741),(w-.065,.283,.028),'Lamp globe',.004)
        count=max(4,int(w/.39))
        for j in range(count):
            u=w*((j+.5)/count-.5);span=w/count
            for k in range(2):
                d=(k-.5)*.439
                m.box((u,d,1.124),(span-.017,.423,.043),'Nickel',.016)
                m.box((u,d,1.154),(span-.06,.369,.028),['Cafe gold','Roast','Tea rose','Cayenne','Vellum','Clover'][(j+3*k)%6],.011)
                for t in range(13):
                    c0=u+.124*sin(5.48*t+k)*((span-.115)/.32);c1=d+.151*cos(13.73*t)
                    sphere(m,c0,c1,1.167+.017*sin(t*5),.041,.022,.018,['Cayenne','Roast','Clover','Lemon','Ivory'][t%5],7,4)
                m.tube((u-.054,d+.057,1.211),(u+.097,d+.173,1.362),.008,SILVER,9)
                sphere(m,u-.054,d+.057,1.211,.046,.041,.017,SILVER,10,5)
def wu(w):
    m=Module();u=4.161;c=w*.5
    with basis(m,c):room(m,w,3.308,8.096,'bistro','Old oak')
    buffet(m,1.742,1.182,2.843)
    buffet(m,.704,3.614,2.789,-pi*.5)
    for j in range(2):
        for k in range(2):
            xx=1.384+k*2.141;yy=5.603+j*1.51
            tables(m,xx,yy,.78*j)
            pendant(m,xx,yy,2.223,3.171,.193,False)
        lantern(m,.843+1.642*j,1.152,2.47,.204)
    for j in range(6):
        u0=1.542+j*.338
        for k in range(6):
            m.band(u0,2.432,.951+.019*k,.102,.021,BONE,13,.117)
    m.box((2.352,2.426,.497),(2.091,.352,.908),'Old oak',.015)
    frontage(m,w,BLACK,WHITE,u,1.024,3.795,.226,1,'Nickel')
    m.box((c,-.246,3.217),(w-.281,.146,.993),WHITE,.023)
    type0(m,'MR WU',c,-.364,3.371,1.714,.393,BLACK,2,28,.042)
    type0(m,'CHINESE RESTAURANT',c,-.352,2.936,2.807,.176,BLACK,2,23,.026)
    type0(m,'HOT BUFFET',1.706,-.128,2.279,1.993,.216,'Vellum',1,25,.024)
    type0(m,'EAT AS MUCH AS YOU LIKE',1.713,-.124,1.977,2.091,.131,PAPER,1,24,.017)
    for x0 in (.654,1.52,2.439,3.373,4.352):banner_lamp(m,x0,-.365,3.721,BLACK,.304)
    upper(m,w,11.861,'Lime',3.71,2,'wu')
    return m
def register(w):
    for key,no,title,fn,h,d,top,role,du,desc,sites,finish in [
        ('n5418356721',22,'松鹤楼 Song He Lou',song,3.512,8.14,13.941,'wok',3.896,
         'Recessed brick blind windows and paired stucco pediments. Black gridded windows with gilt name and number blade.',
         [SITE+'song-he-lou/'],'black and gilt'),
        ('n4846261123',24,'Bubblewrap Waffle',bubble,3.29,6.21,13.692,'ice_cream',3.446,
         'Three arched windows, oxblood blind and circular blade. Hong Kong egg waffles behind glass.',
         ['https://www.bubblewraplondon.com/pages/chinatown-london','https://ratings.food.gov.uk/business/946313'],'cream and wine'),
        ('n13550924152',26,'乌叶 Woo Tea',tea,3.318,6.436,15.,'tea',2.08,
         'Wide modern upper lights, Chinese and Latin lettering and square blade. Tea station with cup display. Entrance station approximate.',
         ['https://londonwootea.carrd.co/','https://ratings.food.gov.uk/business/1264730'],'black and cream'),
        ('n13550924151',28,'Mr Wu',wu,3.383,8.096,11.861,'wok',4.161,
         'Narrow dark sashes on lime render. Right hand entrance, white band and hot counter behind glazing.',
         ['https://mrwugroup.com/','https://ratings.food.gov.uk/business/412169'],'white')]:
        width=w.unit[key]['e']-w.unit[key]['s']
        lights=[(width*.5,2.482,-1.39,341,5.43),(width*.46,2.41,-4.49,388,5.82),(width*.517,2.514,-d+.952,307,5.63)]
        if width>6.:
            lights.extend([(width*.164,2.341,-1.136,219,4.413),(width*.81,2.36,-1.183,227,4.402)])
        add(w,key,fn,'Wardour Street',title+' | '+str(no)+' Wardour Street',PHOTOS,desc,sites,h,d,top,role,[du],lights,reach=.284,col=finish)
