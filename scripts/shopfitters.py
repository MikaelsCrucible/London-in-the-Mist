"""Physical precinct fittings and display prototypes, local x across each
unit, y into building. Precinct colour is the recorded identity where known.
No generated business name, phone, advertising claim, price or opening time.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stockroom import *
# Material, trim, metal, lettering, typeface, style of glazing.
PAINT={
 'public':('Bar tiles','Black bronze','Old gilt','Ivory',2,'leaded'),
 'tavern':('Black bronze','PPC dark','Old gilt','Vellum',0,'leaded'),
 'polished':('Old oak.001','Walnut','Old gilt','Gilt',2,'wood'),
 'brass':('Black bronze','Bronze','Old gilt','Opal',2,'luxury'),
 'azure':('Oxford','London blue','Nickel','Ivory',0,'wood'),
 'ink':('PPC dark','Black bronze','Steel','Ivory',3,'metal'),
 'cream':('Civic cream','Stone sash','Old gilt','Black',2,'wood'),
 'porcelain':('Bone china','Ivory','Nickel','Black bronze',3,'metal'),
 'silver':('Steel','Dove','Nickel','Black',3,'metal'),
 'carbon':('Black','Rail','Steel','Ivory',1,'clear'),
 'wine':('Bordeaux','Claret','Old gilt','Ivory',0,'wood'),
 'sienna':('Old oak','Old oak.001','Bronze','Ivory',6,'wood'),
 'jade':('English green','Spruce','Bronze','White',2,'wood'),
 'ocean':('Oxford','Royal blue','Nickel','White',1,'clear'),
 'cobalt':('Cobalt','Blue steel','Nickel','Ivory',3,'metal'),
 'signal':('Post red','Garnet','Nickel','White',1,'metal'),
 'clay':('Cayenne','Black bronze','Steel','White',1,'metal'),
 'tea':('Black','Old oak','Old gilt','Ivory',5,'wood'),
 'aluminium':('White','Recess','Nickel','Cobalt',1,'metal'),
 'darkred':('Claret','Bordeaux','Nickel','Ivory',1,'clear'),
}
# Brand families only when this exact entity was independently retained as
# a sign. This colour guidance is never used to decide who occupies a unit.
TRADE_COLOURS={
    'Pret A Manger':'wine','Tesco Express':'aluminium',"Sainsbury's Local":'clay',
    'Starbucks':'jade','Caffè Nero':'azure','Boots':'ocean','itsu':'carbon','Costa':'darkred',
    'PizzaExpress':'carbon','Holland & Barrett':'jade',"McDonald's":'ink',"GAIL's":'signal',
    'Greggs':'cobalt','All Bar One':'brass',"Nando's":'tea','Ole & Steen':'ink','Barclays':'cobalt',
    'Franco Manca':'porcelain','LEON':'signal','Black Sheep Coffee':'carbon','Lloyds Bank':'jade',
    'Subway':'jade','Co-op Food':'cobalt','William Hill':'azure','Toni & Guy':'carbon',
    'Waterstones':'ink','Ryman':'signal','Charles Tyrwhitt':'azure','Wagamama':'carbon',
}
GROUPS={
 'books':'books stationery newsagent haberdashery',
 'grocer':'convenience supermarket variety_store frozen_food beverages',
 'deli':'butcher deli greengrocer health_food farm nutrition_supplements',
 'ice':'ice_cream',
 'cocoa':'chocolate confectionery',
 'bakery':'pastry bakery',
 'jewels':'jewelry fashion_accessories accessories pawnbroker ornament',
 'watches':'watch watches',
 'clothes':'clothes sports outdoor charity baby_goods',
 'tailor':'tailor dressmaker fabric',
 'bags':'bag leather',
 'shoes':'shoe_repair shoes',
 'salon':'hairdresser beauty',
 'perfume':'perfumery cosmetics',
 'pharmacy':'pharmacy chemist hearing_aids',
 'gallery':'art antiques frame auction collector photographer photo',
 'phone':'mobile_phone camera',
 'device':'computer electronics hifi electrical',
 'saleroom':'furniture interior_decoration carpet rugs bed kitchen bathrooms bathroom_furnishing lighting houseware',
 'office':'bank travel_agency bureau_de_change ticket estate_agent post_office bookmaker',
 'lobby':'nightclub cinema casino',
 'laundry':'dry_cleaning laundry',
 'wine':'wine alcohol',
 'bicycle':'bicycle',
 'tea':'tea',
 'optics':'optician',
 'florist':'florist',
 'gift':'gift toys',
 'pub':'pub','foyer':'unidentified',
 'bar':'bar',
 'fast':'food_court fast_food',
}
BY_TYPE={t:k for k,v in GROUPS.items()for t in v.split()}
WARM=('pub','bar','wine')
FOOD=('coffee','cafe','tea','brasserie','dining','noodles','wok','sushi','pasta','bakery','cocoa','fast','ice')
def activity(r):
    kind=r['type'];flavour=r['cuisine'].split(';')[0]
    if kind.startswith('dry_cleaning'):return 'laundry'
    if kind=='Bridal Shop':return 'tailor'
    if kind=='restaurant':
        return {'japanese':'sushi','sushi':'sushi','ramen':'noodles','chinese':'wok','korean':'wok',
                'noodle':'noodles','noodles':'noodles','thai':'wok','vietnamese':'noodles','pizza':'pasta',
                'italian':'pasta','french':'brasserie'}.get(flavour,'dining')
    if kind in ('coffee','cafe'):
        return {'ice_cream':'ice','bagel':'bakery','tea':'tea','coffee_shop':'coffee','coffee':'coffee','cake':'bakery'}.get(flavour,'cafe')
    return BY_TYPE.get(kind,'retail')
def colours(r,role,k):
    if r['sign']in TRADE_COLOURS:return TRADE_COLOURS[r['sign']]
    bright=k in(0,3)
    modern=k in (4,6,7)
    if role=='pub':return 'tavern' if bright else 'public'
    if role in ('wine','bar'):return 'brass' if modern else 'polished'
    if role=='bakery':return 'cream' if bright else 'sienna'
    if role in ('tea','coffee','cafe'):return 'ink' if modern else 'sienna' if bright else 'tea'
    if role=='pasta':return 'polished' if not modern else 'ink'
    if role in ('brasserie','dining'):return 'brass'if bright else 'ink' if modern else 'polished'
    if role in ('noodles','sushi','wok'):return 'ink' if modern else 'tea'
    if role in ('ice','deli','cocoa'):return 'porcelain'if modern else 'cream'
    if role in ('bags','watches','jewels','tailor'):return 'carbon' if modern else 'brass'
    if role in ('books','gallery'):return 'ink' if modern else 'azure' if not bright else 'polished'
    if role in ('florist',):return 'jade'
    if role in ('perfume','pharmacy','optics'):return 'porcelain'
    if role in ('salon','clothes','shoes','lobby'):return 'carbon' if modern else 'ink'
    if role in ('phone','device','office'):return 'silver' if modern else 'ink'
    return 'silver' if modern else 'ink' if bright else 'polished'
def closing(m,scheme,go=1):
    """1.000 m fraction of the frontage. 3.52 m reference storey."""
    wood,trim,metal,ink,face,style=PAINT[scheme]
    mod=style in ('clear','metal')
    m.box((0,.032,3.104),(1.,.318,.834),wood,.008)
    m.box((0,-.111,3.086),(.998,.095,.691),wood,.007)
    for v in (2.731,3.421):
        m.box((0,-.136,v),(1.002,.203,.048),metal if style!='metal' else trim,.006)
        m.box((0,-.144,v+.043),(1.001,.167,.04),trim,.004)
    if not mod:
        m.box((.0,-.214,3.497),(1.001,.318,.041),trim,.006)
        m.box((.0,-.123,3.463),(1.001,.272,.044),wood,.008)
        m.box((0,-.181,2.774),(1.,.053,.023),metal,.004)
        m.box((0,-.18,3.369),(1.,.043,.017),metal,.003)
    else:
        m.box((0,-.176,3.48),(1.,.229,.06),trim,.007)
    # A subtle downlight between the sign and glass.
    m.box((0,-.148,2.683),(.952,.051,.013),'Opal',.003)
    m.box((0,-.132,2.703),(1.,.154,.034),wood,.004)
def stile(m,scheme):
    wood,trim,metal,ink,face,style=PAINT[scheme]
    modern=style in('clear','metal')
    jamb(m,0,-.105,-.017,.185,2.737,.247,wood,trim,0 if modern else 1)
    m.box((0,-.175,.29),(.22,.233,.639),trim,.014)
    m.box((0,-.134,2.76),(.201,.196,.384),wood,.009)
    m.box((0,-.206,3.084),(.135,.092,.699),wood,.007)
    if not modern:
        m.box((0,-.179,2.699),(.257,.279,.117),metal,.007)
        for s in (-1,1):m.box((s*.074,-.241,1.619),(.019,.049,1.945),metal,.004)
        for k in range(3):m.box((0,-.172,3.365+k*.053),(.152+.029*k,.197+.042*k,.064),trim,.011)
    else:m.box((0,-.225,1.623),(.037,.047,2.12),metal,.005)
def shopdoor(m,scheme,double):
    wood,trim,metal,ink,face,style=PAINT[scheme]
    wide=1.766 if double else 1.134
    modern=style in('clear','metal','luxury')
    lead=style=='leaded'
    fwd=.106 if not modern else .046
    m.box((0,.026,.032),(wide+.19,.593,.087),'Scott granite',.012)
    m.box((0,-.124,.083),(wide+.096,.151,.022),metal,.005)
    for side in(-1,1):
        u=side*(wide-.049)*.5
        m.box((u,.034,1.368),(.087,.361,2.725),wood,.009)
        m.box((u,-.157,1.358),(.107,.065,2.713),trim,.006)
        m.box((u,-.192,1.389),(.021,.016,2.579),metal,.003)
    door(m,0,fwd,.079,wide-.154,2.241 if modern else 2.187,wood,metal,1,2 if lead else 1,4 if lead else 2 if style=='wood' else 1,1,.684 if lead else .423 if not modern else .139,double,modern)
    if modern:
        m.box((0,-.038,2.342),(wide-.106,.321,.083),wood,.009)
        glass(m,0,.009,2.541,wide-.121,.353)
        if double:
            m.box((0,-.068,2.351),(.277,.163,.049),'Recess dark',.011)
            for s in(-1,1):m.box((s*.311,-.018,1.316),(.331,.007,.024),'Bone china')
    else:
        m.box((0,-.061,2.319),(wide-.129,.331,.127),wood,.013)
        glass(m,0,.034,2.562,wide-.159,.478)
        grille(m,0,-.012,2.534,wide-.157,.316,4 if double else 3,1,wood,.033,lead)
        m.box((0,-.14,2.381),(wide-.132,.221,.052),metal,.009)
        bell(m,(wide-.092)*.5,-.207,1.354)
    m.box((0,.233,2.7),(wide,.531,.087),wood,.006)
def shoplight(m,scheme,size):
    wood,trim,metal,ink,face,style=PAINT[scheme]
    lead=style=='leaded';modern=style in('metal','clear','luxury')
    width=(1.126,1.763,2.381)[size]
    rows,cols=(4,size+3) if lead else (1,2 if size==2 and style=='wood'else 1)
    h0=.542 if lead else .48 if not modern else .176
    bay(m,0,-.156,.005,width,2.717,wood,h0,cols,rows,.303 if not modern else .0,lead,metal,.057 if not modern else .041)
    for s in (-1,1):
        m.box((s*(width-.039)*.5,-.142,1.375),(.063,.17,2.769),wood,.009)
        m.box((s*(width-.039)*.5,-.217,1.347),(.021,.053,2.613),metal,.004)
    if not modern:
        m.box((0,-.165,h0-.039),(width+.003,.309,.083),wood,.011)
        m.box((0,-.214,h0-.012),(width+.002,.263,.022),metal,.006)
    else:
        m.box((0,-.034,.012),(width,.394,.145),'Scott granite',.016)
    if lead:
        for j in range(cols):
            u=(j+.5-cols*.5)*width/cols
            m.box((u,-.196,2.524),(.139,.018,.139),'Old gilt',.005,rotate(pi/4))
def lining(m,theme):
    m0,wall,ceil,trim={
       'oak':('Old oak.001','Walnut','Civic cream','Old gilt'),
       'modern':('Dove','Stone sash','White','Steel'),
       'timber':('Oak','Dressed','Bone china','Bronze'),
       'studio':('Recess','PPC dark','Linen','Nickel'),
       'brasserie':('Waxed wood','Old oak','Civic cream','Gilt'),
    }[theme]
    # nominal 4.8 m wide/c.4 m deep, to be fitted to the surveyed lot
    m.box((0,2.,.009),(4.775,4.01,.092),m0,.006,shade=.088)
    m.box((0,2.,3.032),(4.77,4.,.134),ceil,.01,shade=.102)
    m.box((0,3.927,1.496),(4.77,.093,3.013),wall,.004,shade=.198)
    for s in (-1,1):
        u=s*2.337
        m.box((u,1.985,1.492),(.108,3.983,3.036),wall,.007,shade=.196)
        for h in (.142,2.757):
            m.box((u-s*.074,1.962,h),(.07,3.957,.112),trim,.006)
            m.box((u-s*.077,1.968,h+.087),(.042,3.962,.036),m0,.006)
        if theme in('oak','brasserie','timber'):
            for k in range(4):
                with basis(m,u-.073*s,.577+k*.928,0,-s*pi/2):
                    fielded(m,0,0,.681,.833,.81,wall,'Old oak.001')
                    if k%2==0:framed(m,0,-.039,1.847,.728,.951,k)
            m.box((u-s*.084,1.99,1.127),(.07,3.965,.063),trim,.008)
        else:
            for j in range(4):
                m.box((u-s*.089,.539+.887*j,1.562),(.071,.048,2.36),trim,.006)
                if theme=='modern':
                    m.box((u-s*.103,.501+.887*j,1.621),(.022,.019,1.473),'Opal',.004)
        for j in range(4):
            y=.701+.906*j
            m.band(s*1.47,y,2.931,.111,.044,trim,12)
            m.band(s*1.47,y,2.904,.082,.021,'Interior light',13)
    for j in range(13):
        u=.36*(j-6)
        m.box((u,2.,.054),(.358,3.878,.009),m0)
        if j%3!=0:m.box((u,2.+.647*sin(j*4),.062),(.329,.005,.003),'Recess dark')

def domestic(m,family,mode):
    # A measured entrance, with a representative surround. Width=1.71,
    # transom head=2.91. Threshold at pavement level.
    p,trim,metal={'brick':('Black bronze','Stone sash','Old gilt'),'residential':('English green','Dressed','Old gilt'),
        'portland':('PPC dark','Portland','Old gilt'),'pale':('Black','Lime','Bronze'),
        'modern':('Rail','Steel','Nickel'),'bronze':('Black bronze','Dressed','Alloy')}[family]
    modern=family in('modern','bronze') or mode=='office'
    service=mode=='service'
    m.box((0,.568,1.473),(1.648,.079,3.019),'Old oak'if not modern else 'Recess',.007,shade=.39)
    m.box((0,.139,.025),(1.729,.792,.111),'Scott granite' if modern else 'Stone',.016)
    m.box((0,-.208,.079),(1.673,.174,.041),metal,.008)
    for s in(-1,1):
        m.box((s*.736,.25,1.404),(.243,.572,2.866),trim,.014)
        m.box((s*.627,.211,1.487),(.099,.294,2.812),p,.011)
        jamb(m,s*.722,-.146,.068,.206,2.651,.351,trim,trim,0 if modern else 1)
        if not modern and not service:
            m.box((s*.672,-.318,1.277),(.047,.054,2.187),trim,.006)
            m.box((s*.739,-.247,.246),(.224,.277,.446),'Stone',.016)
        if modern:
            m.box((s*.687,-.331,1.416),(.027,.102,2.639),metal,.004)
    m.box((0,.253,2.83),(1.67,.591,.242),trim,.014)
    m.box((0,.088,2.343),(1.344,.221,.112),p,.012)
    if not service:
        m.panel(0,.153,2.571,1.183,.333,'Desk',12)
        grille(m,0,.103,2.576,1.19,.348,3 if not modern else 1,1,p,.032)
        m.frame(0,.093,2.564,1.221,.399,.037,.107,p,.004)
        m.box((0,.212,2.518),(.716,.132,.137),'Opal',.011)
    else:
        m.box((0,.113,2.581),(1.223,.127,.387),'Black bronze',.017)
        for j in range(8):m.box((0,.035,2.419+.045*j),(1.19,.058,.021),'Steel',.004,rotate(.279,'x'))
    m.box((0,-.157,2.751),(1.731,.341,.133),trim,.012)
    m.box((0,-.192,2.867),(1.762,.387,.096),trim,.008)
    m.box((0,-.155,2.928),(1.793,.463,.037),metal,.006)
    if modern and not service:
        door(m,0,.123,.085,1.188,2.241,p,metal,1,1,1,1,.204,False,True)
        for s in(-1,1):m.box((s*.238,.329,1.003),(.231,.022,1.94),'Walnut',.014)
        m.box((0,.381,2.168),(.906,.131,.06),'Interior light',.008)
        m.box((0,.108,1.437),(.893,.006,.082),'Ivory')
        m.box((0,.111,1.297),(.893,.006,.018),'Ivory')
    else:
        if service:
            m.box((0,.184,1.19),(1.169,.167,2.231),p,.012)
            for j in range(7):m.box(((j-3)*.156,.082,1.167),(.019,.033,2.213),metal,.002)
            pull(m,.451,.062,1.261,metal,.399)
            lock(m,.386,.06,.961,metal)
        else:
            door(m,0,.127,.085,1.163,2.214,p,metal,0,1,1,0)
            knock(m,0,.095,1.514,metal)
            letterslot(m,0,.089,.86,metal)
            lock(m,.453,.086,1.144,metal)
            m.tube((0,.078,1.163),(0,.012,1.163),.024,metal,9)
            sphere(m,0,.009,1.163,.053,.047,.053,metal)
    for s in(-1,1):
        m.box((s*.583,.023,1.218),(.044,.157,2.267),p,.009)
    # Intercom and number plate on the right-hand jamb.
    if not service:bell(m,.726,-.374,1.307)
    m.box((.729,-.353,1.615),(.191,.044,.155),'Black',.006)
    m.frame(.729,-.38,1.615,.188,.147,.008,.017,metal,.002)
    if not modern and family=='portland':
        pediment(m,.0,-.213,2.914,1.78,.276,'Portland',.209)
def rear_case(m,what):
    if what=='brew':drinkwall(m,0,0,1.784,.614,4)
    elif what=='crockery':
        for j in range(4):
            z=.69+.438*j
            m.box((0,0,z),(1.798,.369,.046),'Varnish',.006)
            m.box((0,-.137,z-.031),(1.627,.039,.017),'Interior light',.004)
            for k in range(7):
                u=(k-3)*.241
                if (k+j)%4==0:
                    for s in range(6):m.band(u,0,z+.041+s*.027,.105,.019,'Bone china',12,.116)
                elif (k+j)%4==1:
                    enamel(m,u,0,z+.026,.057)
                    enamel(m,u,.008,z+.123,.054)
                else:
                    m.band(u,0,z+.137,.069,.224,'Linen' if j%2 else 'Bar tiles',12,.073)
                    m.band(u,0,z+.257,.075,.023,'Old gilt',12)
                    sphere(m,u,0,z+.285,.027,.027,.026,'Bronze',7,5)
    elif what=='display':shopwall(m,0,0,1.799,.297,5)
    elif what=='collection':
        framed(m,-.466,0,1.411,.819,1.373,2)
        framed(m,.432,0,1.69,.776,.752,4)
        framed(m,.392,0,.992,.669,.516,1)
        m.box((0,.115,1.374),(1.865,.169,2.192),'Dressed',.007)
        m.box((0,-.091,2.364),(1.613,.114,.026),'Interior light',.003)
    elif what=='curtain':
        for j in range(24):
            m.box(((j-11.5)*.073,.027+.049*cos(2.18*j),1.411),(.086,.108,2.149),'Linen',.032)
        m.box((0,-.117,2.456),(1.762,.207,.144),'Old oak',.013)
        plant(m,-.51,-.167,.0,1.596,.183)
    elif what=='eyewear':eyewall(m)
    elif what=='bindery':reading(m)
    elif what=='coat':garments(m,'suit')
    else:gondola(m,what)
def exhibit(m,what):
    if what.startswith('seat-'):bistro(m,what[5:])
    elif what.startswith('pay-'):counter(m,what[4:])
    elif what=='craft':public_bar(m,0,.087,1.732,2.19,False,4)
    elif what=='cakes':pastry(m,0,0,0)
    elif what=='gelato':cone_bar(m)
    elif what=='phones':display_device(m,'phone')
    elif what=='laptops':display_device(m,'device')
    elif what=='chairs':salon(m)
    elif what=='easel':
        for s in(-1,1):
            m.tube((s*.496,-.151,.031),(0,.169,2.11),.027,'Varnish',9)
            m.tube((s*.238,.381,0),(0,.169,2.11),.022,'Old oak',8)
        m.box((0,-.19,.621),(1.287,.221,.075),'Waxed wood',.009)
        with basis(m,0,-.063,1.274,-.147,'x'):framed(m,0,-.087,0,1.094,1.233,1)
        plant(m,-.693,-.015,0,.694,.13)
    elif what=='plants':floristry(m)
    elif what=='fruit':fresh(m)
    elif what=='sofa':lounge(m)
    elif what=='cycles':bike(m)
    elif what in ('bags','jewels','watches','shoes'):show_luxury(m,what)
    elif what in ('clothes','suits'):
        m.box((0,0,.087),(1.765,.679,.176),'Ivory',.016)
        for s in(-1,1):
            with basis(m,s*.436,-s*.083,.18,-s*.334):
                tailor_form(m,0,0,0,'Commuter • trench' if s==1 else 'Navy moquette','tailor' if what=='suits' else 'coat',what=='clothes')
    elif what=='cards':
        cardspindle(m,-.538,0,0,.977)
        m.box((.362,.027,.371),(.827,.621,.742),'Old oak',.016)
        shopwall(m,.362,0,.741,.771,2,0)
        busmodel(m,.421,-.113,1.247,1.153)
    elif what=='books':reading(m,1)
    elif what=='stands':
        m.box((0,.025,.472),(1.588,.627,.944),'Dressed',.018)
        for j in range(4):
            u=(j-1.5)*.347
            framed(m,u,-.174,1.191,.303,.377,j)
        plant(m,-.162,.121,.963,.871,.177)
    elif what=='racks':garments(m,'laundry')
    elif what=='dispense':gondola(m,'perfume',1)
    elif what=='spectacles':eyewall(m)
    elif what=='parcel':
        for j in range(3):
            x=(j-1)*.533
            m.box((x,0,.389),(.464,.533,.778),'Old oak.001',.013)
            for k in range(2+j):
                m.box((x-.037*sin(k),0,.871+k*.17),(.342,.281,.167),PIGMENT[2+j*3+k],.009,rotate(.11,'z'))
                m.box((x-.036*sin(k),-.002,.871+k*.17),(.044,.321,.169),'Civic cream',.004,rotate(.11,'z'))
    else:raise KeyError(what)
def lowlight(m,theme):
    if theme=='modern':
        m.box((0,0,2.812),(1.364,.123,.11),'Steel',.017)
        m.box((0,-.016,2.744),(1.296,.112,.021),'Interior light',.004)
        for s in(-1,1):m.band(s*.471,0,2.911,.007,.184,'Rail',7)
    elif theme=='studio':
        m.box((0,0,2.894),(1.617,.068,.059),'Rail',.007)
        for j in (-1,0,1):
            with basis(m,.573*j,0,2.81,-.38*j,'y'):
                m.band(0,0,0,.065,.177,'Black bronze',11)
                m.band(0,0,-.091,.062,.018,'Opal',13)
    elif theme=='oak':pendant(m,0,0,2.269,2.951,.159,True)
    elif theme=='brasserie':
        for j in(-1,0,1):pendant(m,.336*j,0,2.291+.171*abs(j),2.956,.123,True)
    else:pendant(m,0,0,2.297,2.955,.217,False)
# near case, second bay, rear section, wall. Mixed schemes are tied to use.
PROPS={
 'pub':('seat-pub','craft','brew','oak'),
 'bar':('seat-bar','craft','brew','oak'),
 'wine':('pay-wine','seat-bar','brew','oak'),
 'cafe':('seat-cafe','cakes','crockery','timber'),
 'coffee':('seat-coffee','pay-coffee','crockery','timber'),
 'tea':('seat-tea','cakes','crockery','brasserie'),
 'bakery':('cakes','pay-bakery','crockery','timber'),
 'cocoa':('cakes','pay-cocoa','cocoa','brasserie'),
 'ice':('gelato','pay-ice','crockery','modern'),
 'dining':('seat-dining','seat-dining','collection','brasserie'),
 'brasserie':('seat-brasserie','seat-dining','brew','brasserie'),
 'pasta':('seat-pasta','seat-dining','brew','brasserie'),
 'noodles':('seat-ramen','seat-ramen','crockery','timber'),
 'wok':('seat-wok','seat-wok','collection','oak'),
 'sushi':('seat-sushi','seat-sushi','crockery','timber'),
 'fast':('seat-fast','pay-fast','crockery','modern'),
 'books':('books','stands','bindery','oak'),
 'gallery':('easel','stands','collection','modern'),
 'tailor':('suits','suits','coat','oak'),
 'clothes':('clothes','racks','coat','studio'),
 'bags':('bags','bags','coat','studio'),
 'watches':('watches','watches','collection','studio'),
 'jewels':('jewels','jewels','collection','studio'),
 'shoes':('shoes','shoes','coat','modern'),
 'laundry':('racks','pay-plain','coat','modern'),
 'grocer':('fruit','pay-plain','grocer','modern'),
 'deli':('fruit','fruit','grocer','timber'),
 'florist':('plants','plants','curtain','timber'),
 'bicycle':('cycles','cycles','display','studio'),
 'office':('stands','sofa','curtain','modern'),
 'lobby':('sofa','stands','curtain','studio'),
 'gift':('cards','cards','display','timber'),
 'salon':('chairs','chairs','salon','modern'),
 'perfume':('dispense','dispense','perfume','modern'),
 'pharmacy':('dispense','pay-plain','pharmacy','modern'),
 'optics':('spectacles','spectacles','eyewear','modern'),
 'device':('laptops','laptops','devices','modern'),
 'phone':('phones','phones','devices','modern'),
 'saleroom':('sofa','stands','collection','timber'),
 'foyer':('sofa','stands','curtain','timber'),
 'retail':('parcel','pay-plain','curtain','modern'),
}
def kit(code):
    name,*args=code;m=Module()
    registry={'Fascia':closing,'Apron':stile,'Business':shopdoor,'DisplayLight':shoplight,
              'Space':lining,'Entry':domestic,'Back':rear_case,'Goods':exhibit,'Island':lowlight}
    if name not in registry:return
    registry[name](m,*args)
    return m.block()
if __name__=='__main__':
    allmodels=[]
    for k in PAINT:
        allmodels.extend([('Fascia',k),('Apron',k),('Business',k,True),('Business',k,False)]+[('DisplayLight',k,i)for i in range(3)])
    for a,b,c,d in PROPS.values():allmodels.extend([('Goods',a),('Goods',b),('Back',c),('Space',d),('Island',d)])
    for f in ('brick','residential','portland','pale','modern','bronze'):
        for k in ('house','office','service'):allmodels.append(('Entry',f,k))
    tris=0
    for code in dict.fromkeys(allmodels):
        try:
            b=kit(code)
            tris+=len(b['f'])
            assert np.all(np.isfinite(b['p'])) and b['p'][:,2].max()<3.55
            if code[0]=='Goods':
                assert abs(b['p'][:,0]).max()<=.96 and abs(b['p'][:,1]).max()<=.531
        except Exception:
            print(code,b['p'].min(0),b['p'].max(0),flush=True)
            raise
    print(len(set(allmodels)),tris)
