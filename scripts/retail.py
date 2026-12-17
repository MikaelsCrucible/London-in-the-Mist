"""Street-level glazed bays with separate real display cases, glass sheets,
transoms, fascia lettering, shop lamps and shop-specific stock. Invented trade
names and displays are scenic dressing, not a directory of London businesses.
"""
import sys,math,functools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from workshop import *
from random import Random
WRAPPING=['Bordeaux','Oxblood','Marl','Blue steel','Dove','English green','Cedar','London blue','Old gilt','Oxblood','Reveals','Bronze','Walnut']
NAMES=[
# sign, subline, lacquer, goods, style
('MORTIMER & CO','BOOKSELLERS','English green',0,0),
('THE OLD QUAY','ALES & STOUTS','Oxblood',1,0),
('PIPER & SONS','TEA MERCHANTS','London blue',2,0),
('WILLOW GALLERY','PRINTS & FRAMES','Old oak',3,2),
('FIELD NOTES','BOOKS & MAPS','Prussian',0,1),
('THE HALFPENNY','TAVERN','Burgundy',1,0),
('TURNER STREET','COFFEE ROASTERS','Teal',2,3),
('MERCER','FINE ART','Black bronze',3,2),
('BLACKBIRD BOOKS','NEW & RARE','Bordeaux',0,0),
('THE WATERMAN','PUBLIC HOUSE','English green',1,0),
('GROVE & BELL','TEA & COFFEE','Oxblood',2,2),
('BANKSIDE PRINTS','FINE ART','Blue steel',3,0),
('PAPER & INK','STATIONERS','Teal',0,1),
('THISTLE & CROWN','REAL ALES','Tarred iron',1,0),
('WHARF COFFEE','ROASTERY','Old oak',2,1),
('PORTER STUDIO','FRAMING','English green',3,2),
('MILL LANE','BOOK SHOP','Cedar',0,0),
('THE WREN','WINE & SPIRITS','Bordeaux',1,2),
('KETTLE & SPOON','LOOSE LEAF TEA','English green',2,0),
('THE PRINT ROOM','ART & DESIGN','Prussian',3,1),
('READING ROOM','BOOKS','Tarred iron',0,2),
('THE TWO BELLS','FREE HOUSE','Teal',1,0),
('SOUTH ROAST','COFFEE & COCOA','Marine',2,3),
('TURN THE PAGE','PRINTS','Burgundy',3,1)]
def merch(k):
    table={'bookshop':0,'books':0,'library':0,'stationery':0,'newsagent':0,'convenience':0,
      'pub':1,'bar':1,'alcohol':1,'wine':1,'beverages':1,'restaurant':1,
      'cafe':2,'bakery':2,'coffee':2,'tea':2,'pastry':2,'deli':2,'food':2,'fast_food':2,
      'gallery':3,'art':3,'gift':3,'photo':3,'craft':3,'clothes':3,'furniture':3}
    return table.get(k)
def bottle(m,x,y,z,ma,sz=1.):
    h=.182*sz
    r=.036*sz
    m.band(x,y,z+h*.503,r,h,ma,12)
    m.band(x,y,z+h*1.143,r,h*.29,ma,12,r*.409)
    m.band(x,y,z+h*1.479,r*.41,h*.39,ma,10)
    m.band(x,y,z+h*1.68,r*.46,h*.149,'Old gilt',10)
    m.band(x,y,z+h*.524,r*1.016,h*.392,'Civic cream' if ma!='Cedar' else 'Dressed',12)
    m.band(x,y,z+h*.947,r*1.069,h*.044,'Bronze',12)
def goods(m,x,z,w,kind,seed):
    y=-.238
    r=Random(6821+seed)
    wood='Old oak' if seed%3==0 else 'Walnut'
    booklist=['OXFORD','LONDON','RIVERS','ATLAS','THAMES','BIRDS','WOOD','NATURE']
    # Four small framed prints on a gallery wall.
    if kind==3:
        for i in range(2):
            for j in range(2):
                u=x+(i-.5)*w*.487;v=z+.375+j*.721
                ww=w*.397;hh=.566
                m.box((u,y,v),(ww,.031,hh),'Linen',.009)
                m.frame(u,y-.031,v,ww+.037,hh+.035,.036,.051,'Old gilt'if j else wood,.007)
                m.box((u,y-.022,v),(ww*.81,.022,hh*.739),'Dove' if j else 'Sill chalk')
                # Graphic landscape print, separate mount and gilt inner liner.
                m.box((u,y-.036,v-.088),(ww*.81,.011,hh*.432),'Dusk' if j else 'London blue')
                m.tube((u+ww*.196,y-.047,v+.086),(u+ww*.196,y-.052,v+.086),.069,'Old gilt',24)
                for k in range(7):
                    h=r.uniform(.025,.181)
                    m.box((u+(k-3)*ww*.109,y-.051,v-.053+h*.5),(ww*.095,.019,h),'Rail')
                m.box((u,y-.062,v-.043),(ww*.782,.017,.017),'Old gilt',.003)
                m.box((u,y-.058,v-hh*.443),(.11,.014,.038),'Reveals',.002)
        return
    # A range of products on shelves in front of the parallax volume.
    for j in range(3):
        zz=z+j*.366
        m.box((x,y,zz),(w,.321,.054),wood,.008)
        m.box((x,y-.155,zz-.013),(w,.025,.025),'Old gilt',.005)
        if kind==0:
            if j and (j+seed)%3==1:
                # Forward-facing books with printed gilt titles and paper edges.
                for i in range(4):
                    u=x+(i-1.5)*w/4.;h=r.uniform(.255,.304)
                    tone=r.choice(WRAPPING)
                    m.box((u,y-.033,zz+.026+h*.5),(.191,.061,h),'Dressed',.004)
                    m.box((u,y-.069,zz+.026+h*.5),(.2,.014,h+.009),tone,.004)
                    m.frame(u,y-.08,zz+.026+h*.5,.172,h-.023,.006,.008,'Old gilt')
                    sign(m,r.choice(booklist),u,y-.087,zz+.037+h*.643,.156,.023,'Civic cream',1,48,.008)
                continue
            u=x-w*.471;end=x+w*.48
            while u<end-.093:
                h=r.uniform(.172,.326);width=r.uniform(.038,.092)
                xx=u+width*.5
                tone=r.choice(WRAPPING)
                m.box((xx,y,zz+.029+h*.5),(width-.004,.178,h),tone,.005)
                for v in (.14,.814):
                    m.box((xx,y-.09,zz+.029+h*v),(width*.828,.009,.007),'Old gilt',.001)
                m.box((xx,y-.09,zz+.029+h*.595),(width*.652,.009,.041),r.choice(['Reveals','Old gilt','Cill white']),.002)
                u+=width
        if kind==1:
            for k in range(8):
                if r.random()<.16:continue
                u=x+(k-3.5)*w/8.
                bottle(m,u,y-.027,zz+.026,r.choice(['Cedar','English green','Walnut','Bronze','Teal']),r.uniform(.713,1.026))
        if kind==2:
            for k in range(6):
                u=x+(k-2.5)*w*.16
                tone=r.choice(['Oxblood','English green','Fascia','Teal','Bordeaux'])
                h=r.uniform(.154,.252)
                if (j+seed)%2:
                    m.band(u,y,zz+.027+h*.5,.078,h,tone,14)
                    m.band(u,y,zz+.045+h*.463,.08,h*.474,'Linen',14)
                    m.band(u,y,zz+.037+h,.082,.023,'Old gilt',14)
                else:
                    m.box((u,y,zz+.027+h*.5),(.152,.134,h),tone,.009)
                    m.box((u,y-.067,zz+.027+h*.53),(.128,.005,h*.556),'Linen',.002)
                    m.box((u,y-.072,zz+.048+h*.53),(.071,.005,.027),'Old gilt',.002)
                    m.box((u,y,zz+.026+h),(.166,.023,.026),'Bronze',.003)
    for s in (-1,1):
        m.box((x+(w*.5-.017)*s,y+.039,z+.533),(.036,.179,1.084),wood,.006)
def fascia(m,label,x,z,w,paint,face,subtitle=False):
    m.box((x,-.236,z),(w,.566,.518),paint,.016)
    m.frame(x,-.534,z,w-.039,.487,.04,.047,'Black bronze',.006)
    m.frame(x,-.547,z,w-.149,.383,.009,.017,'Old gilt',.003)
    for s in (-1,1):
        m.box((x,-.319,z+s*.277),(w+.007,.527,.057),'Bronze',.009)
        m.box((x,-.378,z+s*.309),(w+.007,.435,.024),'Old gilt',.004)
    sign(m,label,x,-.565,z,w-.416,.212,'Civic cream' if face in (1,3) else 'Old gilt',face,91,.046)
    for dx in (-w*.401,w*.401):
        m.tube((x+dx,-.492,z+.274),(x+dx,-.815,z+.366),.017,'Black bronze',9)
        m.tube((x+dx,-.815,z+.366),(x+dx,-.857,z+.302),.017,'Black bronze',9)
        m.band(x+dx,-.851,z+.273,.093,.087,'Black bronze',12,.043)
        m.band(x+dx,-.851,z+.237,.08,.022,'Lamp bay',12)

@functools.lru_cache
def shop(i):
    # nominal opening 3.52 m × 3.68 m. Timber cases and the projecting
    # glass occupy 44 cm. Fits over inherited shop windows as well.
    m=Module();box=m.box;sheet=Module()
    name,subtitle,paint,kind,face=NAMES[i]
    metal='Old gilt' if face!=1 else 'Nickel'
    box((0,-.039,1.383),(3.513,.104,3.126),'Black bronze',.013,shade=.42)
    for s in (-1,1):
        x=1.638*s
        box((x,-.227,1.298),(.241,.483,3.041),paint,.027)
        for u in (-.068,-.034,0,.034,.068):
            box((x+u,-.477,1.419),(.017,.045,2.183),paint,.006)
        box((x,-.274,.15),(.267,.527,.352),'Black bronze',.011)
        box((x,-.302,.353),(.281,.494,.085),metal,.009)
        for z,ww in [(2.508,.271),(2.582,.291),(2.669,.316)]:
            box((x,-.215,z),(ww,.558,.075),paint,.009)
        box((x,-.262,2.776),(.337,.603,.172),metal,.013)
        x=.991*s
        box((x,-.207,.154),(1.011,.39,.521),paint,.014)
        fielded(m,x,-.411,.215,.945,.291,paint,'Bronze')
        box((x,-.229,.421),(1.063,.462,.087),'Black bronze',.012)
        box((x,-.269,.451),(1.072,.429,.047),metal,.008)
        # Window back, real shop stock, lamp and finally the exterior plate.
        m.panel(x,-.094,1.588,1.066,2.263,'Curtain' if kind==1 else 'Desk',233+i+int(s))
        m.frame(x,-.375,1.582,1.101,2.338,.057,.117,paint,.008)
        m.frame(x,-.417,1.582,1.049,2.273,.022,.053,metal,.004)
        box((x,-.37,2.218),(1.063,.124,.081),paint,.008)
        box((x,-.358,2.275),(1.047,.105,.058),metal,.005)
        for j in (-1,0,1):box((x+j*.253,-.392,2.478),(.021,.074,.401),metal,.004)
        m.box((x,-.319,2.672),(.972,.117,.047),'Lamp bay',.005)
        m.tube((x,-.244,2.417),(x,-.244,2.057),.009,'Tarred iron',8)
        m.band(x,-.244,2.004,.149,.139,'Bronze',13,.043)
        m.band(x,-.244,1.944,.124,.054,'Interior light',14)
        goods(m,x,.491,.964,kind,i+(57 if s<0 else 0))
        pane(sheet,x,-.399,1.568,1.017,2.219)
    # Entry between displays with a projecting belfry and brass threshold.
    box((0,-.109,1.328),(.988,.191,2.826),paint,.015)
    for s in (-1,1):
        box((.504*s,-.261,1.236),(.117,.273,2.709),paint,.011)
        box((.507*s,-.397,1.24),(.076,.059,2.618),'Black bronze',.009)
    m.panel(0,-.218,1.415,.859,1.547,'Office' if kind!=1 else 'Lamp bay',267+i)
    m.frame(0,-.242,1.409,.887,1.614,.051,.073,paint,.009)
    m.frame(0,-.254,1.417,.814,1.532,.022,.048,metal,.004)
    for j in (-1,0,1):box((j*.206,-.262,1.852),(.016,.031,.616),metal,.003)
    box((0,-.277,1.562),(.832,.069,.055),paint,.006)
    m.panel(0,-.218,2.476,.872,.439,'Lamp bay',247+i)
    m.frame(0,-.249,2.476,.929,.482,.052,.091,paint,.007)
    sign(m,subtitle,0,-.25,2.456,.756,.087,'Civic cream',1,36,.035)
    pane(sheet,0,-.223,1.412,.775,1.486)
    for s in [-1,1]:fielded(m,s*.207,-.214,.37,.356,.373,paint)
    for h in [.771,1.358]:m.tube((.366,-.221,h),(.366,-.37,h),.017,metal,10)
    m.band(.366,-.369,1.058,.022,.737,metal,11)
    m.box((0,-.231,.13),(.923,.039,.071),metal,.006)
    m.box((0,-.196,-.114),(1.033,.442,.363),'Granite',.011)
    m.box((0,-.268,.069),(1.068,.326,.031),metal,.004)
    m.box((0,-.18,2.803),(3.521,.416,.433),paint,.011)
    fascia(m,name,0,3.016,3.514,paint,face)
    m.box((0,-.295,3.372),(3.526,.66,.112),paint,.011)
    m.box((0,-.311,3.446),(3.533,.725,.057),'Roof lead',.012)
    box((0,-.094,3.479),(3.511,.246,.038),'Black bronze',.006)
    for j in range(18):box(((j-8.5)*.186,-.607,3.315),(.083,.142,.089),'Bronze',.008)
    return m.block(),sheet.block()

def pane(m,x,y,z,w,h):
    q=np.asarray([(x-w*.5,y,z-h*.5),(x+w*.5,y,z-h*.5),(x+w*.5,y,z+h*.5),(x-w*.5,y,z+h*.5)])
    m.poly(q,np.array([[0,1,2],[0,2,3]],'i'),'Plate • shop')
@functools.lru_cache
def canopy(i):
    # Short striped awning with gussets, paired hand-cranked enameled arms,
    # rolled front rail and a scalloped valance. Top origin at the transom.
    m=Module();paint=NAMES[i][2]
    for x in (-1.574,1.574):
        m.box((x,-.431,-.077),(.089,.179,.431),'Black bronze',.009)
        m.tube((x,-.457,-.012),(x,-1.333,-.286),.027,'Black bronze')
        m.tube((x,-.509,-.248),(x,-.931,-.159),.017,'Bronze')
        m.tube((x-.036,-.921,-.151),(x+.036,-.921,-.151),.038,'Old gilt')
    m.tube((-1.716,-1.337,-.268),(1.716,-1.337,-.268),.032,paint,12)
    for j in range(17):
        tone='Linen' if j%2 and i%5 else paint
        x=(j-8)*.196
        m.box((x,-.877,-.104),(.197,.973,.033),tone,.003,rotate(.284,'x'))
        outline=[(x-.098,-.237),(x+.098,-.237)]
        for a in np.linspace(0,pi,10):outline.append((x+.098*cos(a),-.316-.076*sin(a)))
        prism_xz(m,sh.Polygon(outline),-1.389,.035,tone)
        m.arc(x,-1.386,-.316,.098,.076,pi,2*pi,.006,'Old gilt',10,6)
    return m.block()

@functools.lru_cache
def pendant(i):
    # Double-sided sign; a forged volute supports a suspended painted shield.
    m=Module();name,subtitle,paint,kind,face=NAMES[i]
    m.box((0,-.088,.036),(.164,.223,.454),'Tarred iron',.014)
    for z in (0.,.107):
        m.tube((0,-.114,z),(0,-1.366,z),.021,'Tarred iron',10)
    m.tube((0,-1.377,.054),(0,-1.449,.054),.068,'Old gilt',11,.014)
    for z in (.01,.09):
        for dx in (-1,1):
            m.tube((dx*.067,-.114,z),(dx*.067,-.24,z),.013,'Old gilt',7)
    m.xform=rotate(pi*.5,'z')
    m.arc(-.472,0,.169,.239,.189,0.,1.86*pi,.014,'Tarred iron',28)
    m.arc(-.867,0,.137,.134,.11,pi*.374,pi*1.91,.012,'Tarred iron',19)
    for x in (-1.167,-.451):
        m.arc(x,0,-.091,.047,.111,0,2*pi,.012,'Black bronze',14)
    m.box((-.809,0,-.521),(.973,.111,.717),paint,.045)
    for side in (1,-1):
        m.xform=rotate(pi*.5*side,'z')
        x=-.809*side
        m.frame(x,-.071,-.521,.928,.687,.026,.046,'Bronze',.009)
        m.frame(x,-.071,-.521,.861,.616,.013,.043,'Old gilt',.005)
        m.tube((x,-.055,-.419),(x,-.074,-.419),.171,'Old gilt',26)
        m.tube((x,-.074,-.419),(x,-.091,-.419),.159,paint,26)
        word=name.split()[-1]
        sign(m,word[0],x,-.111,-.421,.213,.221,'Old gilt',2,78,.03)
        sign(m,subtitle,x,-.104,-.702,.753,.082,'Civic cream',1,24,.057)
    return m.block()
