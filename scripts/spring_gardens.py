"""16–18 Whitehall and the secondary elevation on Spring Gardens.
Different portals on each public pavement, within one measured footprint.
Exterior based on the two 2025 Ewan-M / 2025 frontage views and obliques.
The fit-out is representative. It is not a survey of public or private rooms.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from whitehall import *
from stockroom import framed,plant
from bill_of_fare import page
from mixed_type import print_line

def dentil(m,l,r,y,z,mat='Lime',dx=.194,run=.121,h=.116):
    n=max(1,int((r-l)/dx));pitch=(r-l)/n
    for j in range(n):
        x=l+pitch*(j+.5)
        m.box((x,y,z),(pitch*.527,run,h),mat,.008)
def ashlar(m,u,y,z,w,h,stone='Portland',every=.402,quoin=False,left=-1):
    count=max(1,round(h/every))
    step=h/count
    m.box((u,y+.089,z+h*.5),(w,.184,h),'Reveals')
    for j in range(count):
        ext=.189 if quoin and j%2==1 else 0.
        m.box((u+ext*left*.5,y-.035,z+step*(j+.5)),(w+ext,.113,step-.008),stone,.008)
def crown(m,x,y,z,w,stone='Brick red',peak=.671,carve=True):
    h=peak;u=w*.5
    pts=[(x+v*u,z+h*(1.-v*v))for v in np.linspace(-1.,1.,27)]
    profile_poly(m,pts,y,.418,stone)
    for dh,ry,wd in [(-.015,.021,.047),(.058,-.043,.061),(.149,.041,.041)]:
        relief(m,[(v,y+ry,t+dh)for v,t in pts],wd,stone,9)
    m.box((x,y-.063,z-.063),(w+.21,.417,.149),stone,.017)
    m.box((x,y-.071,z-.176),(w+.038,.356,.087),'Oxblood',.013)
    stone_foil(m,x,y-.061,z+h*.486,h*.314,stone,6)
    if carve:
        for side in (-1,1):
            for j in range(4):
                k=side*(.479+j*.223)
                m.arc(x+k,y-.083,z+.246-.032*j,.094-.007*j,.138-.017*j,.0,1.624*pi,.023,stone,12,7)
def sweep(m,u,y,spring,w,top,stone,trim,ratio=1.,mode=0,iron='Black bronze',fan=True):
    """Stone arch, radial springers and a glazed fanlight."""
    r=w*.5;h=ratio*r
    pts=[(u+r*math.cos(a),spring+h*math.sin(a)) for a in np.linspace(0,pi,35)]
    cap=pts+[(u-r,top),(u+r,top)]
    profile_poly(m,cap,y,.31,stone)
    for d,dy,wid,paint in [(.042,-.092,.043,trim),(.119,-.101,.056,stone),(.172,-.061,.032,trim)]:
        m.arc(u,y+dy,spring,r+d,h+d,0,pi,wid,paint,27,9)
    profile_poly(m,[(u-.126,spring+h-.072),(u+.126,spring+h-.072),(u+.192,spring+h+.196),(u-.192,spring+h+.196)],y-.204,.241,trim)
    if fan:
        pp=np.array([[x,y+.107,z]for x,z in pts]+[[u,y+.107,spring]])
        m.poly(pp,np.array([[len(pp)-1,j,j+1]for j in range(len(pp)-2)],'i'),'Plate • shop')
        m.arc(u,y+.021,spring,r-.019,h-.019,0,pi,.065,iron,29,9)
        m.arc(u,y-.037,spring,r*.63,h*.641,0,pi,.036,iron,25)
        m.box((u,y-.017,spring),(w+.048,.133,.084),iron,.009)
        for a in np.linspace(pi/6.,pi*5/6.,5):
            q=((.007,.927) if mode else (.607,.974))
            m.tube((u+r*q[0]*cos(a),y+.004,spring+h*q[0]*sin(a)),(u+r*q[1]*cos(a),y+.004,spring+h*q[1]*sin(a)),.021,iron,7)
        if mode==2:
            for j in range(-2,3):
                m.arc(u+r*.28*j,y-.079,spring+h*.211,.122,.138,0,2*pi,.015,iron,16,6)
    return h
def guardrail(m,u,y,bt,w,h,heavy=False):
    paint='Black bronze';n=max(3,round(w/.131));dx=w/n
    for z in (.046,.106,h-.231,h-.139):
        m.box((u,y,bt+z),(w,.042,.034),paint,.006)
    for j in range(n+1):
        x0=u+dx*(j-n*.5)
        thick=.021 if heavy and j%6==0 else .012
        m.band(x0,y,bt+h*.59,thick,h*.806,paint,8)
        m.tube((x0,y,bt+.247),(x0,y-.11,bt+.083),thick,paint,8)
        m.tube((x0,y-.112,bt+.087),(x0,y+.094,bt-.024),thick,paint,8)
        m.band(x0,y,bt+h-.098,thick*1.63,.037,paint,8)
        m.band(x0,y,bt+h-.041,thick*1.863,.087,'Old gilt' if heavy and j%6==0 else paint,7,.002)
        if j and j<n and j%3==0:m.arc(x0+dx*.451,y,bt+h-.316,dx*.406,.093,0,pi*2,.009,paint,12,5)
def bar_room(m,w,d,h,front):
    with basis(m,w*.5):
        room(m,w-.128,h-.022,d,'pub','Walnut')
        public_bar(m,0,d-1.512,w*.47,h-.061,False,6 if front else 4)
        for x in (-w*.263,0,w*.263):
            drinkwall(m,x,d-.461,w*.253,1.012,4)
            if front:chandelier(m,x,1.634,3.345,h-.243,.362)
            else:pendant(m,x,1.221,2.574,h-.255,.196)
        for side in (-1,1):
            table(m,side*1.503,1.686,.057,.402,2)
            table(m,side*3.406,2.272,.057,.362,2)
            plant(m,side*(w*.5-.717),1.896,.061,1.226,.17,'Oxide')
            for k in (0,1):
                with basis(m,side*(w*.5-.292),1.024+1.581*k,0,-side*pi*.5):
                    framed(m,0,-.043,2.286,1.167,1.399,k+2)

def principal(w):
    m=Module();c=w*.5;stone='Ashlar';dress='Lime';brick='Brick red';red='Oxblood';iron='Black bronze';wood='Court • mahogany'
    bar_room(m,w,6.324,5.273,True)
    spacing=(w-.876)/5.
    col=.663;pw=spacing-col
    axes=[.438+spacing*(j+.5)for j in range(5)]
    # Five rounded stone portals. Doors at the extremities, 3 large
    # central windows over the stepped area with a wrought iron guard.
    for j in range(6):
        u=.438+spacing*j
        jamb(m,u,-.11,.005,.627 if j in (0,5)else col,5.981,.429,stone,dress,2)
        m.box((u,-.177,.417),(.844,.569,.871),'Stone',.022)
        m.box((u,-.171,.91),(.747,.516,.136),stone,.012)
        for v,wide in ((4.024,.758),(5.364,.79),(5.515,.757)):
            m.box((u,-.209,v),(wide,.591,.092),stone,.017)
        if j not in (0,5):
            m.box((u,-.175,2.549),(.443,.331,2.896),stone,.049)
            m.band(u,-.279,2.481,.208,2.903,stone,18,.191)
            m.band(u,-.281,3.893,.231,.083,dress,17)
    for j,u in enumerate(axes):
        v=4.016
        sweep(m,u,-.214,v,pw,5.494,stone,dress,1.,j in(0,4),iron)
        if j in (0,4):
            # Looking up Whitehall, number 16 is on the right.
            for a in(-1,1):
                m.box((u+a*(pw*.5-.079),.167,2.029),(.188,.733,3.962),wood,.016)
            m.box((u,.106,3.691),(pw,.583,.589),wood,.027)
            m.box((u,-.159,3.457),(pw+.044,.217,.127),iron,.011)
            for k in range(3):
                m.box((u,-.224+.185*k,.064+.103*k),(pw+.106,.331,.136),'Scott granite',.011)
            door(m,u,.149,.308,pw-.203,3.086,wood,'Old gilt',int(j==0),2,3,1,.927,True)
            if j==4:
                shield(m,u,-.229,3.773,.656,.314,'Black',wood,'Bronze',.03)
                cast(m,'16',u,-.297,3.773,.541,.207,'Ivory',2,107,.025)
                for s in(-1,1):cast(m,'16',u+spacing*.5*s,-.492,2.318,.227,.193,'Bronze',2,31,.019)
                bell(m,u+1.261,-.482,1.587)
            else:
                m.tube((u,.039,4.309),(u,-.218,4.309),.609,iron,28)
                for dx in (-1,1):
                    m.tube((u-dx*.421,-.234,4.016),(u+dx*.421,-.234,4.694),.022,'Old gilt',8)
                for title,x0,v0 in [('H',u,4.583),('G',u,4.136),('&',u,4.351)]:cast(m,title,x0,-.273,v0,.221,.206,'Gilt',2,21,.021)
            page(m,u+(-1 if j else 1)*spacing*.5,-.517,1.968,.391,.674,True,'guards')
        else:
            m.box((u,.082,.647),(pw,.428,1.359),'Recess dark',.012)
            m.box((u,-.241,.861),(pw+.139,.568,.149),'Dressed',.021)
            bay(m,u,-.107,1.126,pw,2.939,iron,.348,3,2,.0,metal='Old gilt')
            for sg in(-1,1):m.box((u+sg*pw*.264,-.171,2.711),(.071,.123,2.722),iron,.012)
            m.box((u,-.213,1.346),(pw+.051,.562,.241),stone,.013)
            sweep0=.438
            m.arc(u,-.194,3.713,sweep0,.493,0,pi,.044,iron,24)
            bouquet(m,u,-.465,1.773,pw*.956,'Porcelain',1)
    guardrail(m,c,-.63,.711,3.*spacing+.053,1.413,True)
    m.box((c,-.453,.73),(spacing*3+.041,.642,.166),'Slate',.012)
    shield(m,c,-.729,1.435,1.644,.891,'Black',iron,'Old gilt',.035)
    print_line(m,'HORSE & GUARDSMAN',c,-.772,1.714,1.377,.115,'Ivory',2,48)
    print_line(m,'Independent',c,-.772,1.421,1.196,.243,'Vellum',7)
    print_line(m,'FAMILY BREWERS',c,-.772,1.205,1.125,.137,'Vellum',1)
    m.box((c,-.051,5.828),(w-.013,.514,.859),stone,.02)
    for z in(5.541,6.103):mould(m,.0,w,-.192,z,stone,1.044,dress)
    cast(m,'THE HORSE & GUARDSMAN',c,-.497,5.811,8.852,.318,'Bronze',2,107,.053)
    dentil(m,.0,w,-.365,6.174,brick,.221,.137,.103)
    # Exposed red brick upper floors with terracotta dentils, paired scrolls,
    # recessed white and brass window stops and segmental gable caps.
    surface(m,.01,w-.01,6.147,15.683,brick,-.031,.187)
    for a in (0,1,4,5):
        u=.438+a*spacing
        ashlar(m,u,-.173,6.159,.621,8.424,brick,.369)
        for v in(6.268,10.393,14.391):
            m.box((u,-.214,v),(.723,.313,.138),brick,.012)
    for j,u in enumerate(axes):
        gridwindow(m,u,-.263,8.373,1.259,2.551,'Stone sash',brick,'transom',2,2,.163,.055,head=False)
        gridwindow(m,u,-.254,12.401,1.217,1.979,'Stone sash',brick,'transom',2,2,.146,.056,head=False)
        for v in (7.022,9.936,11.305,13.49):
            m.box((u,-.207,v),(1.611,.376,.137),brick,.012)
            if v==7.022 or v==11.305:
                for sg in(-1,1):m.box((u+.533*sg,-.216,v-.203),(.155,.247,.279),brick,.012)
        if j in (0,4):
            for sg in(-1,1):
                m.arc(u+sg*.187,-.335,10.149,.151,.12,-pi*.673,pi*1.21,.026,brick,14)
                relief(m,[(u+sg*t0,-.33,10.24-.19*t0)for t0 in (.245,.656,.881)],.04,brick)
            stone_foil(m,u,-.311,6.578,.175,brick,5)
        else:dentil(m,u-.703,u+.703,-.336,9.838,red,.086,.131,.113)
        stone_foil(m,u,-.248,13.668,.124,brick,5)
    for v in (6.841,10.669,14.261,14.958):mould(m,.022,w-.022,-.119,v,brick,1.026,brick)
    dentil(m,.0,w,-.317,14.767,brick,.354,.316,.213)
    for u in np.linspace(.441,w-.441,23):
        m.box((u,-.179,14.512),(.307,.218,.262),brick,.021)
        stone_foil(m,u,-.278,14.516,.09,red,5)
    for j in (0,2,4):
        u=axes[j];width=3.117 if j!=2 else 3.236
        m.box((u,.449,15.801),(width,1.233,1.793),brick,.01)
        crown(m,u,-.271,16.634,width,brick,.859,j==2)
        gridwindow(m,u,-.263,15.681,.759,1.339,'Stone sash',brick,'fixed',2,1,.159,.034,head=False)
        for side in(-1,1):
            uu=u+side*1.296
            ashlar(m,uu,-.201,14.986,.231,1.67,brick,.237)
            if j!=2:gridwindow(m,u+side*.766,-.271,15.634,.368,1.257,'Stone sash',brick,'fixed',1,1,.144,.03,head=False)
            else:stone_foil(m,u+side*.871,-.227,15.769,.178,brick,6)
    m.box((c,3.784,16.484),(w-.615,3.139,2.131),brick,.014)
    m.box((c,3.78,17.546),(w-.485,3.22,.166),'Dull lead',.008)
    for u in (.213,w-.213):m.band(u,-.392,10.179,.052,8.214,iron,11)
    return m

def rear(w):
    m=Module();stone='Portland';dress='Stone sash';wood='Court • mahogany';iron='Black bronze';brick='Brick red'
    bar_room(m,w,4.912,4.838,False)
    # Spring Gardens, measured southwest return. Four apertures, second
    # from left is the red-lit pub door, right portal an independent leaf.
    c=w*.5
    edge=.915;pitch=(w-edge*2)/4.;pw=pitch-.627
    xx=np.arange(4)*pitch+edge+pitch*.5
    for j in range(5):
        width=.683 if j not in(0,4) else edge+.346
        u=edge+pitch*j if j not in (0,4) else width*.5 if j==0 else w-width*.5
        ashlar(m,u,-.154,.011,width,5.522,stone,.396)
        for v in (.271,.519,3.686,3.797):
            m.box((u,-.117,v),(width+.069,.411,.09),dress,.007)
        if j in (1,2):
            page(m,u,-.298,1.923,.477,.792,True,'guards')
            m.box((u,-.338,3.211),(.269,.179,.385),'Rail',.024)
            m.box((u,-.431,3.221),(.134,.051,.211),'Opal',.008)
        if j==3:bell(m,u,-.228,1.352)
    for j,u in enumerate(xx):
        sweep(m,u,-.205,3.641,pw,5.203,stone,dress,.965,2 if j==3 else 0,iron)
        if j in(1,3):
            for side in(-1,1):
                m.box((u+side*(pw*.5-.081),.167,1.815),(.184,.741,3.657),stone,.013)
            for step in range(3):
                m.box((u,-.171+step*.161,.079+step*.101),(pw+.07,.394,.131),'Scott granite',.013)
            m.box((u,.091,3.524),(pw,.354,.249),stone if j==3 else wood,.013)
            door(m,u,.155,.374,pw-.233,3.059,wood,'Old gilt',j==1,2,3,1,.945,True)
            if j==1:
                # Outline lettering in the Upper light.
                m.box((u,.114,3.118),(pw-.211,.124,.649),iron,.014)
                cast(m,'PUB',u,-.037,3.174,1.242,.434,'Lantern red',3,97,.029)
                cast(m,'PUB',u,-.051,3.174,1.171,.381,'Opal',3,97,.018)
            else:
                m.box((u,.117,3.077),(pw-.179,.381,.714),wood,.009)
                mould(m,u-pw*.5,u+pw*.5,-.122,3.037,stone,.911,dress)
                m.box((u-.09,-.128,.296),(pw,.438,.091),'Scott granite',.014)
        else:
            bay(m,u,-.112,.098,pw,3.609,wood,1.26,4,3,.422,False,'Bronze',.068)
            m.box((u,-.163,1.341),(pw+.15,.346,.166),stone,.013)
            guardrail(m,u,-.312,1.425,pw,1.874)
            if j==2:raised(m,u,-.19,.623,pw-.022,.971,stone,dress)
            else:
                for s in (-1,1):
                    m.box((u+s*pw*.221,-.188,.659),(pw*.428,.118,.834),wood,.006)
                    m.tube((u+s*.086,-.229,.729),(u+s*.086,-.298,.729),.037,'Old gilt',12)
    m.box((c,-.117,5.158),(w,.248,.658),stone,.019)
    mould(m,.0,w,-.216,5.399,stone,.936,'Reveals')
    dentil(m,.041,w-.041,-.387,5.257,stone,.124,.153,.069)
    # Projecting lamp and gilded board observed on the left springer.
    shield(m,.713,-.336,4.059,1.126,1.263,'Vellum',iron,'Old gilt',.064)
    m.box((.713,-.359,4.733),(.941,.108,.262),iron,.014)
    print_line(m,'McMULLEN',.713,-.423,4.729,.883,.115,'Old gilt',0)
    print_line(m,'The',.713,-.37,4.339,.326,.121,'Claret',6)
    print_line(m,'HORSE',.713,-.371,4.122,.708,.167,'PPC dark',2)
    print_line(m,'&',.713,-.373,3.971,.119,.105,'Oxblood',6)
    print_line(m,'GUARDSMAN',.713,-.373,3.763,.893,.124,'PPC dark',2)
    banner_lamp(m,.684,-.323,4.945,iron,.346)
    surface(m,0,w,5.475,13.577,brick,-.049,.233)
    for u in (.298,edge+pitch,edge+3*pitch,w-.298):
        ashlar(m,u,-.163,5.476,.397,7.633,dress,.352,True,1 if u<c else -1)
    for j,u in enumerate(xx):
        for idx,(v,h)in enumerate(((7.773,2.419),(11.426,2.174))):
            gridwindow(m,u,-.238,v,1.443,h,'Cill white',brick,'sash',3,4,.198,.036,sill=.088,head=False)
            # Splayed pale keystone above each Georgian double hung sash.
            v0=v+h*.5+.09
            profile_poly(m,[(u-.237,v0),(u-.423,v0+.44),(u+.422,v0+.44),(u+.237,v0)],-.273,.184,dress)
            m.box((u,-.227,v-h*.5-.093),(1.689,.193,.118),dress,.008)
            if idx==1:
                m.box((u,-.11,13.748),(1.604,.559,1.163),dress,.013)
                gridwindow(m,u,-.461,13.807,1.118,.896,'Cill white',dress,'fixed',2,1,.178,.031,sill=.05,head=False)
                pediment(m,u,-.448,14.311,1.89,.389,dress,.41)
    mould(m,0,w,-.243,13.208,dress,1.16,'Portland')
    dentil(m,.089,w-.089,-.336,13.016,dress,.22,.235,.128)
    for u in [xx[0],xx[-1]]:pediment(m,u,-.592,13.365,2.997,.641,'Lime',.344)
    for u in (.163,w-.163):
        m.band(u,-.309,9.429,.071,7.926,'Tarred iron',10)
        for z in (6.754,9.785,12.967):
            m.band(u,-.31,z,.093,.079,iron,11)
    # First metre of a steep slate roof and the solid masonry behind it.
    with basis(m,.073,0,0,pi*.5):
        profile_poly(m,[(.0,13.119),(2.114,15.849),(6.465,16.508),(6.465,12.721),(.0,12.721)],-(w-.146),w-.146,'Roof lead')
    return m
def add_sites(w,x):
    # Portal and service window positions retained separately on each side.
    w.cut.front_cut[4899]=float(x.ground[4899]+13.13)
    w.cut.front_cut[4901]=float(x.ground[4901]+15.039)
    for i in (4900,4902,4904):w.cut.party(i,0.,x.L[i],'Party wall of 16–18 Whitehall')
    info=['https://www.mcmullens.co.uk/local-pub/horse-guardsman/','https://www.london.camra.org.uk/viewnode.php?id=212772']
    w.elevation(4901,principal,'Horse and Guardsman | 16-18 Whitehall',6.392,5.376,[173946708,112182664],
        'Red-brick, five-arch front. Two opposed entrances, three central windows with wrought iron balconies. Paired terracotta pediments, central carved head. Fittings with menu based on the operator and CAMRA. Upper details estimated.',
        info,[1.741,12.17],reach=.392,bands=[(0.,3.15,.339),(3.15,10.78,.796),(10.78,13.908,.339)],
        fixtures=[(1.842,2.577,-1.482,341,5.9),(4.649,3.224,-1.122,468,5.9),(7.422,3.11,-1.514,417,6.2),(10.172,2.781,-1.144,384,6.1),
                  (6.93,2.891,-4.129,523,6.3),(3.047,2.491,-4.894,349,4.8),(11.171,2.49,-4.657,327,4.8)],osmid='w140469340')
    w.elevation(4899,rear,'Horse and Guardsman | Spring Gardens',4.975,4.982,[175435411,194832032],
        'The photographer locates this reverse side explicitly in Spring Gardens. Pale quoins, four sash axes, four stone arches, red illuminated pub sign at second opening and dark door at the right. Sign art reduced to lettering.',
        info,[4.965,10.374],.383,osmid='w140469340',side='Spring Gardens',
        fixtures=[(2.341,2.62,-1.264,252,5.6),(4.921,2.141,-.817,246,5.2),(7.519,2.331,-1.071,327,5.3),(6.674,2.589,-3.698,327,4.6)])
