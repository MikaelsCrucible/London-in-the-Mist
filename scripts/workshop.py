"""London brick and stone shop trades. Door leaves, bressummers, signage,
drainage and roof furniture measured in metres. Original kit extensions.
"""
import sys,functools,itertools,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from joinery import R,D,pk,Module,np,rotate,cos,sin,sqrt,pi,hash32,anchored
from lettering import sign,prism_xz
import shapely as sh
LACQUER=['English green','Oxblood','Tarred iron','London blue','Teal','Old oak','Bordeaux','Prussian']
FRAMING=['Portland','Lime','Stone sash','Stone','Stock','Cill white','Brick red','Victorian']
def fielded(m,x,y,z,w,h,paint,pale='Old oak',raised=True):
    # Six-panel door and fascia mouldings with recessed chamfers.
    m.box((x,y+.004,z),(w,.018,h),pale,.006,shade=.29)
    m.frame(x,y-.008,z,w-.002,h-.002,.024,.036,paint,.006)
    m.frame(x,y-.016,z,w-.044,h-.044,.011,.023,paint,.004)
    if raised:m.box((x,y-.004,z),(w-.062,.033,h-.073),paint,.012)
def studs(m,x,y,z,dx,dz,r,metal):
    for sx in (-1,1):
        for sz in (-1,1):
            a=x+dx*.5*sx;b=z+dz*.5*sz
            m.tube((a,y,b),(a,y-.005,b),r,metal,9,r1=.83*r)
def knock(m,x,y,z,metal):
    # Escutcheon, hinged ring and striker pad.
    for r,dy,h,ma in [(.064,0,.016,'Bronze'),(.055,.015,.011,metal),(.032,.025,.023,'Bronze')]:
        m.tube((x,y-dy,z),(x,y-dy-h,z),r,ma,19,r1=r*.892)
    m.arc(x,y-.055,z-.082,.063,.096,0,pi*2,.009,metal,22,8)
    m.tube((x-.047,y-.054,z+.008),(x+.047,y-.054,z+.008),.016,metal,12)
    m.tube((x,y,z-.185),(x,y-.036,z-.185),.029,metal,14,r1=.026)
def lock(m,x,y,z,metal):
    m.box((x,y,z),(.088,.019,.197),'Bronze',.006)
    m.tube((x,y,z+.036),(x,y-.022,z+.036),.042,metal,16)
    m.tube((x,y-.021,z+.036),(x,y-.091,z+.036),.017,'Bronze',10,.028)
    m.tube((x,y-.068,z+.036),(x,y-.09,z+.036),.027,metal,16,.039)
    m.tube((x,y-.09,z+.036),(x,y-.117,z+.036),.039,metal,16,.015)
    m.tube((x,y-.005,z-.047),(x,y-.023,z-.047),.019,metal,12)
    m.tube((x,y-.023,z-.047),(x,y-.024,z-.047),.007,'Tarred iron',10)
    m.box((x,y-.024,z-.058),(.005,.004,.019),'Tarred iron')
    studs(m,x,y-.011,z,.064,.165,.004,metal)
def letterslot(m,x,y,z,metal):
    m.box((x,y,z),(.362,.018,.104),'Bronze',.006)
    m.frame(x,y-.014,z,.352,.098,.019,.016,metal,.004)
    m.box((x,y-.012,z),(.314,.009,.061),'Rail',.003)
    m.box((x,y-.023,z+.003),(.31,.015,.055),metal,.005,rotate(-.24,'x'))
    studs(m,x,y-.021,z,.334,.074,.0048,'Bronze')
    sign(m,'LETTERS',x,y-.04,z+.001,.217,.026,'Bronze',face=0,space=91,depth=.012)

def bell(m,x,y,z):
    m.box((x,y,z),(.079,.043,.174),'Bronze',.013)
    m.box((x,y-.021,z+.028),(.053,.009,.033),'Cill white',.004)
    m.tube((x,y-.02,z-.024),(x,y-.034,z-.024),.023,'Old gilt',12)
    m.tube((x,y-.034,z-.024),(x,y-.041,z-.024),.014,'Cream' if 'Cream'in pk.palette else 'Bone china',13)
    studs(m,x,y-.021,z,.049,.138,.004,'Old gilt')

def fan(m,x,y,z,w,h,paint):
    # A fanlight set into the top rail. The cast fan has its own glass below it.
    m.panel(x,y+.019,z+h*.5,w,h,'Office',208)
    m.frame(x,y,z+h*.5,w+.044,h+.07,.037,.066,paint,.006,.1)
    m.arc(x,y-.018,z,w*.49,h*.986,.027,pi-.027,.025,paint,24)
    m.arc(x,y-.026,z,w*.192,h*.367,.002,pi-.002,.017,'Old gilt',14)
    for a in np.linspace(.11,pi-.11,9):
        m.tube((x+cos(a)*w*.19,y-.02,z+sin(a)*h*.36),(x+cos(a)*w*.481,y-.02,z+sin(a)*h*.962),.009,paint,8)
    m.box((x,y,z-.027),(w+.127,.09,.076),paint,.012)
def lamp(m,x,y,z,small=0):
    # Wall light projecting a little under 30 cm. Panels are individual
    # opal pieces with metal mullions, cap finial and swan neck.
    mat='Tarred iron' if small else 'Black bronze'
    m.box((x,y,z+.133),(.114,.065,.304),mat,.014)
    m.tube((x,y,z+.149),(x,y-.188,z+.223),.022,mat,11)
    m.tube((x,y-.188,z+.223),(x,y-.222,z+.183),.023,mat,11)
    y-=.227
    m.band(x,y,z-.157,.096,.034,mat,8,.127)
    m.band(x,y,z-.124,.116,.019,'Bronze',8)
    m.band(x,y,z,.11,.234,'Interior light',8,.134)
    for angle in np.linspace(0,pi*2,8,endpoint=False):
        m.tube((x+cos(angle)*.109,y+sin(angle)*.109,z-.121),(x+cos(angle)*.135,y+sin(angle)*.135,z+.126),.008,mat,6)
    m.band(x,y,z+.132,.151,.019,mat,8,.157)
    m.band(x,y,z+.167,.158,.064,mat,8,.076)
    m.band(x,y,z+.222,.033,.063,'Old gilt',9,.015)
    m.band(x,y,z-.194,.061,.056,mat,8,.082)
    m.band(x,y,z-.244,.012,.047,'Old gilt',10,.028)

@functools.lru_cache
def doorstep(k):
    m=Module();box=m.box;paint=LACQUER[k%8]
    stone=['Portland','Lime','Stone','Dressed','Stone','Lime','Stock','Portland'][k%8]
    metal='Gilt' if k%4 in (0,2) else 'Old gilt'
    pale=['Stone sash','Cill white','Dressed','Stone sash'][k%4]
    # Opening at 1.04 × 2.13 on one or two stone steps, further reveal in the coved head.
    box((0,-.038,1.288),(1.381,.143,2.838),'Recess dark',.019,shade=.52)
    box((0,-.126,1.151),(1.084,.067,2.091),paint,.008,shade=.15)
    for s in (-1,1):
        x=.243*s
        for z,h in ((.452,.504),(1.398,.538),(1.908,.311)):
            fielded(m,x,-.161,z,.389,h,paint,'Black bronze')
    if k%4!=1:knock(m,0,-.168,1.535,metal)
    if k%4==1:
        m.tube((0.,-.155,1.512),(0.,-.181,1.512),.023,metal,14)
        m.tube((0.,-.181,1.512),(0.,-.183,1.512),.012,'Black bronze',12)
    letterslot(m,0,-.175,.832,metal);lock(m,.457,-.175,1.068,metal)
    for dz in [.267,1.132,1.957]:m.band(-.52,-.186,dz,.019,.124,'Bronze',10)
    box((0,-.167,.14),(1.015,.019,.064),metal,.005);studs(m,0,-.177,.14,.975,.034,.004,'Bronze')
    box((0,-.197,.183),(1.044,.087,.032),paint,.007,rotate(.18,'x'))
    # House numbers are separate surveyed meshes on this brass-edged bed.
    box((0,-.173,1.955),(.307,.033,.144),'Black bronze',.012)
    m.frame(0,-.187,1.955,.294,.127,.008,.017,metal,.003)
    for s in (-1,1):
        box((s*.561,-.176,1.401),(.093,.174,2.681),paint,.014)
        box((s*.584,-.27,1.41),(.069,.061,2.634),pale,.009)
        box((s*.688,-.113,1.41),(.166,.283,2.728),stone,.017)
        box((s*.664,-.265,1.41),(.043,.044,2.633),pale,.007)
        if k%3!=1:
            for j in range(4):
                m.band(s*(.635+j*.031),-.257,1.343,.014,2.02,'Reveals',9)
            box((s*.697,-.154,.177),(.204,.411,.268),stone,.023)
            box((s*.697,-.199,.338),(.215,.35,.057),pale,.009)
        else:
            for j in range(8):box((s*.687,-.153,.172+j*.316),(.217,.318,.298),stone,.019)
        box((s*.698,-.178,2.376),(.227,.36,.167),stone,.017)
        box((s*.698,-.193,2.486),(.234,.405,.055),pale,.009)
        box((s*.699,-.197,2.551),(.251,.426,.076),'Dressed',.011)
    bell(m,.681,-.302,1.302)
    if k%3==0:fan(m,0,-.189,2.251,1.055,.412,pale)
    else:
        m.panel(0,-.168,2.44,1.077,.476,'Reflect' if k%3==1 else 'Desk',204+k)
        m.frame(0,-.211,2.44,1.121,.491,.054,.066,paint,.006)
        for j in range(-2,3):box((j*.19,-.213,2.436),(.018,.059,.429),pale,.004)
        if k%3==1:
            for j in range(-2,2):
                box((j*.19+.094,-.221,2.441),(.269,.028,.012),pale,.004,rotate(.827))
    box((0,-.193,2.19),(1.239,.192,.074),pale,.009)
    box((0,-.155,2.724),(1.713,.471,.133),stone,.016)
    box((0,-.174,2.798),(1.775,.526,.065),pale,.011)
    box((0,-.182,2.847),(1.794,.543,.059),'Roof lead',.01)
    for tooth in range(-6,7):box((tooth*.124,-.356,2.631),(.071,.09,.09),pale,.008)
    box((0,-.138,-.046),(1.248,.496,.236),'Granite',.017)
    box((0,-.314,.068),(1.23,.286,.067),'Stone',.011)
    box((0,-.331,.105),(1.16,.028,.017),'Old gilt',.004)
    return m.block()

@functools.lru_cache
def office_entry(k):
    # Two deep bronze-clad glass doors with thresholds, panic rails, floor
    # pivots, tower intercom and individual overhead downlights.
    m=Module();box=m.box
    metal=['Nickel','Black bronze','Steel','Old gilt'][k%4]
    trim=['Rail','Bronze','Tarred iron','Old oak'][k%4]
    box((0,-.054,1.406),(2.784,.153,3.391),'Inky',.016)
    for x in (-.533,.533):
        m.panel(x,-.134,1.362,1.044,2.474,'Office'if k%2 else 'Reflect',204+k)
        m.frame(x,-.198,1.327,1.061,2.542,.068,.139,trim,.008)
        m.frame(x,-.208,1.331,.949,2.385,.023,.086,metal,.004)
        box((x,-.236,.175),(1.022,.088,.247),trim,.008)
        box((x,-.274,.227),(1.017,.036,.088),metal,.006)
        box((x,-.188,1.21),(.967,.042,.047),metal,.008)
        for j in range(7):
            u=x+.118*(j-3)
            m.tube((u,-.136,1.451),(u,-.139,1.451),.019,'Frost',12)
        xx=.165*np.sign(x)
        for z in (.582,1.868):m.tube((xx,-.14,z),(xx,-.341,z),.022,trim,12)
        m.tube((xx,-.333,.385),(xx,-.333,2.066),.027,metal,17)
        for z in (.391,2.063):m.band(xx,-.333,z,.025,.012,trim,16)
        for z in (.418,2.303):m.band(x*1.957,-.272,z,.021,.176,metal,12)
        box((x,-.232,2.451),(.279,.136,.096),trim,.011)
        m.tube((x,-.259,2.499),(x+.287,-.282,2.584),.017,metal)
    for s in (-1,1):
        box((s*1.234,-.203,1.459),(.29,.424,3.114),trim,.016)
        for j in range(5):box((s*(1.133+j*.05),-.418,1.453),(.016,.023,3.092),metal,.004)
    box((1.242,-.435,1.29),(.162,.067,.476),metal,.013)
    box((1.242,-.468,1.383),(.119,.015,.168),'Inky',.006)
    for i in range(3):
        for j in range(4):box((1.201+.041*i,-.479,1.237-.041*j),(.031,.013,.031),trim,.006)
    m.panel(0,-.134,2.79,2.163,.396,'Reflect',214)
    m.frame(0,-.237,2.792,2.2,.414,.052,.146,trim,.008)
    box((0,-.287,3.051),(2.875,.653,.221),trim,.024)
    box((0,-.524,3.168),(2.914,.364,.046),metal,.008)
    for x in (-.641,.641):
        m.band(x,-.491,2.932,.097,.025,metal,16)
        m.band(x,-.491,2.918,.076,.006,'Lamp bay',16)
    box((0,-.136,-.041),(2.221,.483,.177),'Granite',.014)
    box((0,-.325,.056),(2.21,.139,.029),metal,.005)
    return m.block()

@functools.lru_cache
def gutter(k=0):
    # Section height 3.52 m. The top and shoe pieces are separate meshes
    # so they keep their proportions on buildings with different floor heights.
    m=Module()
    dark=['Tarred iron','Bronze','Rail'][k%3]
    pale=['Cast','Black bronze','Zinc'][k%3]
    y=-.158
    m.band(0,y,1.76,.058,3.53,dark,16)
    for z in (.364,2.151):
        m.box((0,-.067,z),(.226,.151,.071),dark,.009)
        m.band(0,y,z,.068,.077,pale,16)
        for i in (-1,1):
            m.band(0,y,z+.041*i,.074,.016,dark,16)
            m.tube((i*.088,-.122,z),(i*.088,-.167,z),.015,pale,7,smooth=False)
            m.tube((i*.088,-.167,z),(i*.088,-.179,z),.012,dark,6,smooth=False)
    m.band(0,y,.535,.068,.138,dark,16,.081)
    m.band(0,y,.608,.084,.031,pale,16)
    return m.block()
@functools.lru_cache
def rainhead(k=0):
    m=Module()
    dark=['Tarred iron','Bronze','Rail'][k%3]
    m.band(0,-.158,-.709,.083,.42,dark,12)
    m.tube((0,-.158,-.561),(0,-.277,-.361),.079,dark,12)
    m.band(0,-.277,-.342,.097,.081,'Black bronze',13)
    m.band(0,-.277,-.218,.107,.197,dark,8,.181)
    m.box((0,-.223,-.117),(.362,.337,.182),dark,.01)
    for z in (-.059,-.173):m.box((0,-.223,z),(.389,.364,.028),'Black bronze',.006)
    m.tube((0,-.375,-.101),(0,-.424,-.101),.051,'Bronze',16,.029)
    return m.block()
@functools.lru_cache
def shoe(k=0):
    m=Module()
    m.box((0,-.181,.012),(.363,.434,.064),'Recess dark',.014)
    for x in range(-4,5):m.box((x*.036,-.201,.049),(.016,.371,.019),'Cast',.003)
    m.band(0,-.158,.243,.071,.386,'Tarred iron',13)
    m.tube((0,-.158,.214),(0,-.269,.096),.074,'Tarred iron',13,.08)
    m.tube((0,-.253,.112),(0,-.279,.083),.086,'Cast',13)
    return m.block()

@functools.lru_cache
def coping(k=0):
    # Stack of courses returned around the whole parapet line. Total span 3.52.
    m=Module()
    a=['Portland','Stock','Brick red','Lime','Steel','Brick','Rail','Stone'][k]
    b=['Dressed','Stone','Portland','Cill white','Nickel','St James red','Steel','Portland'][k]
    if k in (4,6,7):
        for z,dy,h,mat in [(-.266,.43,.11,b),(-.169,.296,.083,'Inky'),(-.015,.49,.19,a),(.147,.336,.149,'Slate'),(.239,.585,.075,b),(.29,.52,.026,'Zinc')]:
            m.box((0,-.051,z),(3.522,dy,h),mat,.007)
        if k==6:
            for j in range(-2,3):m.box((j*.686,-.232,-.007),(.023,.247,.417),b,.004)
    else:
        for z,dy,h,mat in [(-.445,.39,.067,b),(-.359,.283,.115,a),(-.268,.432,.082,b),(-.169,.551,.086,b),(-.076,.643,.107,'Reveals'),(-.021,.739,.074,b),(.102,.327,.192,a),(.228,.42,.068,b),(.279,.47,.055,'Roof lead')]:
            m.box((0,-.092,z),(3.526,dy,h),mat,.011)
        for i in range(16):
            m.box(((i-7.5)*.22,-.351,-.211),(.114,.122,.108),b,.014)
        if k in (0,3,5):
            for x in (-1.306,-.438,.438,1.306):
                for j in range(3):m.box((x,-.214-.041*j,-.399+j*.061),(.187+j*.021,.142+j*.035,.065),b,.009)
    return m.block()
@functools.lru_cache
def corbel(k=0):
    m=Module()
    for z,dy,h,ma in [(-.094,.258,.051,'Reveals'),(-.042,.283,.071,'Lime'),(.039,.383,.118,'Stone' if k==0 else 'Dressed'),(.117,.433,.036,'Stone sash')]:
        m.box((0,-.082,z),(3.528,dy,h),ma,.009)
    return m.block()
@functools.lru_cache
def plinth(k=0):
    m=Module()
    a=['Tidal granite','Granite','Paine','Tournai','Slate','Tidal granite','Slate','Tournai'][k]
    b=['Portland','Lime','Victorian','Portland','Zinc','Stone','Steel','Stone sash'][k]
    m.box((0,-.043,-.257),(3.52,.189,1.164),a)
    m.box((0,-.117,.32),(3.525,.147,.072),b,.009)
    m.box((0,-.081,.391),(3.522,.086,.079),a,.005)
    for i in [-1.331,-.451,.451,1.331]:
        m.box((i,-.14,.116),(.863,.043,.264),a,.009)
    return m.block()

@functools.lru_cache
def stack(k=0):
    # Lead apron, stepped flaunching, tapered clay pots, and a dark open mouth.
    m=Module();brick=['Stock','Brick red','St James red','Brick'][k%4]
    pot=['Fired tile','Corten','Redding','Cedar'][k%4]
    m.box((0,0,.592),(1.373,.682,1.865),brick,.029)
    m.box((0,0,.073),(1.562,.918,.388),'Roof lead',.017)
    for z,w,h in [(1.206,1.431,.119),(1.339,1.539,.106),(1.472,1.63,.145)]:
        m.box((0,0,z),(w,w-.703,h),brick,.024)
    m.box((0,0,1.566),(1.721,.937,.093),'Stone',.022)
    for j in range(3):
        x=(j-1)*.469;h=[.66,.552,.617,.72][(k+j)%4]
        m.band(x,0,1.627,.208,.096,'Reveals',14,.183)
        m.band(x,0,1.68+h*.5,.164,h,pot,15,.121)
        m.band(x,0,1.857,.175,.052,pot,15,.168)
        m.band(x,0,1.661+h,.131,.066,pot,15,.15)
        m.band(x,0,1.706+h,.153,.049,pot,15,.147)
        m.band(x,0,1.732+h,.112,.009,'Tarred iron',15)
    return m.block()
@functools.lru_cache
def address(number):
    m=Module()
    sign(m,number,0,-.206,1.954,.239,.085,'Old gilt',0,38,.021)
    return m.block()

@functools.lru_cache
def juliet(k=0):
    # Juliet guard on an upper sill. Scrolled supports and capped uprights.
    m=Module();mat='Tarred iron'if k==0 else 'Bronze'
    m.box((0,-.359,.021),(2.237,.68,.071),'Roof lead',.016)
    m.box((0,-.671,.003),(2.278,.125,.104),mat,.014)
    for z in (.121,.695,.814):
        m.box((0,-.651,z),(2.217,.045,.042),mat,.007)
        for s in (-1,1):m.box((s*1.087,-.336,z),(.039,.614,.035),mat,.005)
    for j in range(19):
        x=(j-9)*.12
        cap=j in(0,9,18)
        m.band(x,-.65,.432,.027 if cap else .013,.854,mat,7)
        m.band(x,-.65,.621,.034 if cap else .022,.062,mat,7,.017)
        if cap:
            m.band(x,-.65,.857,.038,.078,'Old gilt',10,.006)
            m.band(x,-.65,.807,.044,.046,mat,10)
        if j%2==1:
            m.arc(x,-.653,.413,.111,.174,0,2*pi,.008,mat,15,5)
    for s in (-1,1):
        for j in range(4):m.band(1.087*s,-.145-j*.124,.453,.014,.777,mat,7)
        m.tube((.818*s,-.061,-.464),(.818*s,-.62,-.041),.027,mat,8)
    return m.block()
