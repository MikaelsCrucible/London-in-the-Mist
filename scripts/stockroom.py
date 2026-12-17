
"""Shop displays matched to the recorded use, in 1.9 m modules."""
from equipment import *
from mixed_type import print_line
def tailor_form(m,x,y,z,shade,style='tailor',head=True):
    """Articulated wooden tailor's form dressed in an overcoat."""
    with basis(m,x,y,z):
        m.band(0,0,.022,.183,.044,'Black bronze',15,.169)
        m.band(0,0,.525,.016,1.003,'Nickel',9)
        if style=='tailor':
            for s in (-1,1):
                m.band(s*.102,0,.524,.079,.882,'Navy moquette',9,.104)
                m.box((s*.107,-.059,.091),(.146,.279,.107),'Old oak',.037)
        rings=[(.671,.254,.151),(.689,.258,.158),(.916,.213,.145),(1.09,.196,.127),(1.27,.211,.154),(1.382,.234,.161),(1.451,.263,.138),(1.50,.118,.109),(1.531,.091,.084)]
        p=[];f=[]
        for j,(h,u,v)in enumerate(rings):
            for k in range(16):
                a=2*pi*k/16.
                p.append([u*cos(a),v*sin(a),h])
                if j:
                    a=(j-1)*16+k;b=(j-1)*16+(k+1)%16
                    f.extend([(a,b,a+16),(b,b+16,a+16)])
        m.poly(p,np.asarray(f,'i'),shade)
        m.band(0,0,1.533,.08,.169,'Rattan',12,.065)
        if head:sphere(m,0,-.016,1.697,.087,.095,.128,'Stone sash',11,8)
        else:m.band(0,0,1.63,.087,.037,'Old gilt',14,.059)
        for s in (-1,1):
            m.tube((s*.218,.003,1.421),(s*.31,-.044,1.146),.079,shade,11,.068)
            m.tube((s*.31,-.044,1.146),(s*.278,-.084,.882),.068,shade,11,.063)
            m.tube((s*.278,-.084,.892),(s*.266,-.092,.84),.064,'Linen',10,.056)
            m.tube((s*.26,-.144,.919),(s*.286,-.138,.894),.012,'Gilt',8)
            shape=[(s*.121,1.501),(s*.193,1.411),(s*.139,1.375),(s*.176,1.334),(-s*.011,1.117)]
            profile_poly(m,shape,-.169,.058,'Black' if shade!='Black'else 'Navy moquette')
        profile_poly(m,[(-.096,1.488),(.096,1.488),(0,1.196)],-.153,.047,'Ivory')
        profile_poly(m,[(-.034,1.485),(.033,1.485),(.024,1.448),(.041,1.329),(0.,1.24),(-.039,1.332),(-.022,1.449)],-.161,.021,'Claret')
        for j in range(3):m.tube((0,-.147,.822+.103*j),(0,-.157,.822+.103*j),.012,'Bronze',7)

def garments(m,kind):
    tone=['Bordeaux','Commuter • trench','Oxford','Coat black','Dove','Navy moquette','Claret']
    for s in (-1,1):
        m.tube((s*.823,0,.0),(s*.823,0,1.921),.023,'Old gilt',8)
        m.box((s*.823,0,.036),(.111,.554,.063),'Bronze',.016)
    m.tube((-.85,0,1.907),(.85,0,1.907),.021,'Bronze',8)
    for j in range(12):
        with basis(m,(j-5.5)*.119,0,.0,1.239+.071*cos(j*.927)):
            m.arc(0,0,1.886,.035,.062,-pi*.29,1.502*pi,.007,'Nickel',9,6)
            m.tube((0,0,1.841),(0,0,1.776),.006,'Nickel',6)
            for s in(-1,1):m.tube((0,0,1.79),(s*.263,0,1.667),.015,'Old oak',8)
            dye=tone[(j//2+int(kind=='laundry'))%len(tone)]
            h=.682+(j%4)*.061
            profile_poly(m,[(-.134,1.767),(-.272,1.679),(-.306,1.167),(-.228,1.143),(-.203,1.276),(-.212,1.77-h),(.213,1.77-h),(.201,1.289),(.229,1.143),(.311,1.176),(.268,1.671),(.123,1.764),(.0,1.698)],-.041,.081,dye)
            m.box((0,-.044,1.654-h*.41),(.012,.015,h*.752),'Recess')
            m.box((.116,-.071,1.516),(.056,.024,.089),'Bone china',.002,rotate(.148))

def pendants(m,x,y,z,theme):
    with basis(m,x,y,z):
        m.band(0,0,.048,.094,.092,'Gilt',13,.068)
        m.band(0,0,.151,.071,.134,'Navy moquette',12,.201)
        m.band(0,0,.255,.201,.085,'Navy moquette',13,.153)
        m.band(0,0,.342,.151,.11,'Navy moquette',13,.067)
        m.band(0,0,.412,.073,.061,'Navy moquette',13,.074)
        for j in range(2):
            run=[(u*.139,-.206+.141*u*u,.151+.199*abs(u)**1.46+j*.042) for u in np.linspace(-1,1,25)]
            relief(m,run,.0045,'Nickel'if theme==2 else 'Old gilt',6)
            for n0,(u,v,h) in enumerate(run):
                if n0%3==0:sphere(m,u,v,h,.007,.008,.007,'Porcelain',7,4)
        m.tube((0,-.209,.138),(0,-.218,.138),.024,'Gilt',10)
        m.tube((0,-.218,.138),(0,-.224,.138),.017,['Verde','Bordeaux','Sapphire'][theme%3],8)
def shoes(m,x,y,z,dye):
    with basis(m,x,y,z,-.68):
        for s in (-1,1):
            m.box((s*.071,0,.017),(.101,.261,.035),'Black',.016)
            sphere(m,s*.071,-.011,.059,.057,.146,.056,dye,10,6)
            m.box((s*.071,.056,.083),(.104,.107,.081),dye,.022)
            m.band(s*.071,.067,.127,.045,.013,'Recess dark',11)
            for d in range(4):
                m.tube((s*.071-.026,-.069+.018*d,.109),(s*.071+.026,-.062+.018*d,.109),.0036,'Dressed',6)
def satchel(m,x,y,z,dye):
    with basis(m,x,y,z,.092):
        m.box((.0,.0,.129),(.317,.121,.258),dye,.023)
        m.box((.0,-.061,.186),(.308,.03,.139),dye,.012)
        m.tube((0,-.073,.137),(0,-.083,.137),.021,'Old gilt',10)
        m.arc(0,0,.243,.086,.154,0,pi,.012,'Old oak.001',15)
        m.box((0,-.022,.256),(.27,.01,.01),'Old gilt',.002)
def show_luxury(m,role):
    m.box((0,0,.276),(1.789,.714,.552),'Ivory',.016)
    for j in range(3):
        u=(j-1)*.531
        h=.679+(1-abs(j-1))*.183
        m.box((u,.01,h-.137),(.469,.432,.287),'Dressed',.012)
        m.box((u,.01,h+.012),(.477,.443,.024),'Old gilt',.004)
        if role=='jewels':pendants(m,u,.042,h+.028,j)
        elif role=='watches':
            for s in(-1,1):
                with basis(m,u+s*.097,-.023,h+.129,-.377,'x'):
                    m.box((0,.00,.0),(.11,.124,.194),'Navy moquette',.017)
                    m.box((0,-.07,.003),(.053,.03,.191),'Old oak',.006)
                    m.tube((0,-.069,.006),(0,-.091,.006),.043,'Old gilt',16)
                    m.tube((0,-.091,.006),(0,-.099,.006),.037,'Vellum',16)
                    m.tube((0,-.102,.006),(.008,-.103,.034),.0023,'Black',6)
        elif role=='bags':satchel(m,u,0,h+.027,('Burgundy','Black','Varnish')[j])
        else:shoes(m,u,0,h+.027,('Burgundy','Old oak','Black')[j])
        m.box((u,-.237,h+.071),(.089,.028,.063),'Bone china',.003,rotate(-.487,'x'))
    for s in (-1,1):
        m.box((s*.893,.008,1.021),(.025,.674,.921),'Old gilt',.006)
        m.box((s*.893,.012,1.492),(.039,.712,.034),'Bronze',.005)
    m.box((0,.004,1.494),(1.792,.695,.023),'Bone china',.005)
    m.box((0,-.287,1.468),(1.699,.042,.022),'Interior light',.003)
    glass(m,0,-.33,1.013,1.788,.907,'Plate • shop')
def framed_glasses(m,x,y,z):
    for s in (-1,1):
        m.arc(x+s*.034,y,z,.029,.023,.0,pi*2,.0038,'Black',14,5)
        m.tube((x+s*.062,y,z+.011),(x+s*.06,y+.107,z+.009),.003,'Bronze',5)
    m.tube((x-.009,y,z+.006),(x+.009,y,z+.006),.0035,'Bronze',6)
def eyewall(m):
    m.box((0,.147,1.189),(1.778,.196,1.816),'Civic cream',.015)
    for s in(-1,1):m.box((s*.867,.013,1.19),(.018,.107,1.703),'Interior light',.005)
    for j in range(6):
        h=.697+j*.221
        m.box((0,-.056,h),(1.607,.214,.024),'Metal' if 'Metal'in pk.palette else 'Steel',.003)
        for k in range(7):framed_glasses(m,(k-3)*.221,-.119,h+.039)

PIGMENT=('Burgundy','Marine','English green','Black','Ivory','Old oak','Navy moquette','Sherry','Oxford','Cayenne','Bone china','Bordeaux','Dove','Bar tiles')
METAL=('Bronze','Alloy','Old gilt','Black bronze','Nickel','Rail')
def plant(m,x,y,z,h=.845,r=.164,material='Dressed',bloom=False,pot=True):
    if pot:
        m.band(x,y,z+r,r*.692,r*1.994,material,16,r)
        m.band(x,y,z+r*1.937,r*1.06,r*.19,material,16,r*1.04)
        m.band(x,y,z+r*2.04,r*.956,.019,'Recess dark',14)
    root=z+r*1.835 if pot else z
    for j in range(14):
        ang=2.397*j
        extent=(h-root+z)*(.692+.279*cos(j*1.931))
        out=r*(1.154+.317*sin(j*1.931))
        with basis(m,x,y,root,ang):
            m.tube((0,0,0),(0,out*.56,extent),.005,'Spruce',5)
            for side in (-1,1):
                p=extent*(.517+.183*side);d=out*(1.056 if side==1 else .834)
                leaf=[(0,out*.25,p),(r*.368,d*.769,p+.084),(.013,d,p+.097),(-r*.338,d*.72,p+.088),(.017,d*.747,p+.121)]
                f=np.array([(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'i')
                m.poly(np.array(leaf),np.r_[f,f[:,::-1]],('Spruce','Mint','Privet','Hedge')[j%4])
            if bloom:
                for k in range(5):
                    a=k*2*pi/5.
                    sphere(m,cos(a)*.024,out*.56+sin(a)*.024,extent+.016,.024,.023,.021,('Red cloth','Porcelain','Cayenne','Poppy','Fuchsia')[j%5],6,4)
def framed(m,x,y,z,w,h,theme=0):
    m.box((x,y,z),(w,.058,h),'Vellum',.004)
    m.frame(x,y-.045,z,w,h,.043,.083,'Old gilt' if theme%2 else 'Old oak.001',.007)
    m.frame(x,y-.059,z,w-.095,h-.095,.008,.028,'Recess',.003)
    m.box((x,y-.039,z),(w*.758,.016,h*.735),'Civic cream')
    t=['Cayenne','Burgundy','Inky','Verde','Dove','Gilt']
    with basis(m,x,y-.054,z,scale=(w,.99,h)):
        for j in range(4):
            ox=.177*sin(.9*(theme+j));oz=.161*cos(1.228*(theme+j))
            if (j+theme)%3==0:m.tube((ox,-.006*j,oz),(ox,-.006*j-.005,oz),.138,t[(theme+j)%6],19)
            else:m.box((ox,-.006*j,oz),(.177,.005,.239),t[(j+theme)%6],0,rotate(.91*j))
        for s in (-1,1):m.tube((s*.294,-.033,-.265),(-s*.216,-.033,.276),.005,'Civic cream',6)
def enamel(m,x,y,z,r=.055,tone='Bone china',espresso=False):
    m.band(x,y,z+.006,r*1.319,.011,tone,15,r*1.656)
    m.band(x,y,z+.018,r*.588,.013,tone,13)
    m.band(x,y,z+.052,r*.636,.067,tone,15,r*1.016)
    m.arc(x+r*.936,y,z+.057,r*.385,.026,-pi*.646,pi*.68,.006,tone,10,6)
    m.band(x,y,z+.086,r*.941,.006,'Roast' if espresso else 'Sherry',13)
    m.tube((x-r*1.292,y-.031,z+.012),(x-r*.752,y+.072,z+.012),.004,'Nickel',6)
def espresso(m,x,y,z):
    with basis(m,x,y,z):
        m.box((0,.055,.223),(.769,.328,.424),'Alloy',.034)
        m.box((0,-.12,.331),(.783,.241,.215),'Bordeaux',.039)
        m.box((0,-.111,.037),(.808,.379,.074),'Nickel',.015)
        for k in range(11):m.box(((k-5)*.066,-.221,.082),(.014,.151,.012),'Rail')
        for side in (-1,1):
            u=side*.146
            m.band(u,-.166,.232,.071,.053,'Black bronze',12)
            m.tube((u,-.154,.218),(u+side*.147,-.316,.235),.016,'Black bronze',8,.022)
            for j in range(4):m.tube((u+(j-1.5)*.046,-.237,.348),(u+(j-1.5)*.046,-.25,.348),.014,'White'if j else 'Burgundy',9)
            enamel(m,u,-.171,.086,.039,espresso=True)
            m.tube((side*.328,-.126,.218),(side*.399,-.231,.094),.009,'Nickel',7)
        m.tube((0,-.211,.317),(0,-.256,.317),.049,'White',17)
        m.tube((0,-.257,.317),(.018,-.258,.345),.004,'Rail',5)
        for k in range(6):
            u=(k-2.5)*.118
            m.band(u,-.057,.477,.049,.074,'Ivory',12,.036)
            m.arc(u+.044,-.05,.473,.015,.021,-pi*.646,pi*.68,.005,'Ivory',8,6)
        m.box((.564,-.056,.207),(.165,.193,.398),'Black',.016)
        m.band(.564,-.052,.478,.074,.186,'Roast',14,.132)
        m.band(.564,-.052,.583,.137,.036,'Black bronze',14)
def pastry(m,x,y,z,k=0):
    with basis(m,x,y,z,.07):
        m.box((0,0,.433),(1.646,.722,.864),'Waxed wood',.022)
        for j in range(22):m.box(((j-10.5)*.072,-.363,.416),(.024,.043,.699),'Old oak.001',.005)
        m.box((0,0,.848),(1.699,.747,.055),'Stone',.009)
        for s in (-1,1):
            for u in (-1,1):m.box((s*.804,u*.314,1.202),(.029,.029,.651),'Bronze',.005)
            with basis(m,s*.819,0,1.202,s*pi*.5):glass(m,0,0,0,.639,.636,'Plate • shop')
        m.box((0,0,1.533),(1.685,.681,.057),'Bronze',.012)
        for row in range(2):
            h=.891+row*.298
            m.box((0,0,h),(1.584,.618,.022),'Alloy',.004)
            m.box((0,-.301,h+.265),(1.567,.014,.012),'Interior light',.003)
            for a in range(4):
                u=.383*(a-1.5)
                m.box((u,0,h+.031),(.365,.518,.033),'Bone china',.009)
                for j in range(3):
                    v=.155*(j-1);c=(a+row+k)%4
                    for s in (-1,1):
                        ux=u+s*.078;bt=h+.057
                        if c in (0,3):
                            for n0 in range(-3,4):
                                sphere(m,ux+n0*.016,v-n0*n0*.005,bt+.024,.015,.026-.003*abs(n0),.023-.002*abs(n0),'Sherry' if c==3 else 'Corn',8,4)
                        if c==1:
                            m.band(ux,v,bt+.022,.058,.046,'Roast',12,.061)
                            m.band(ux,v,bt+.053,.061,.017,'Vellum',10)
                            sphere(m,ux,v,bt+.079,.019,.019,.023,'Claret',7,4)
                        if c==2:
                            m.band(ux,v,bt+.028,.055,.057,'Red tiles',12,.059)
                            m.band(ux,v,bt+.071,.059,.035,'Bone china',14,.039)
                            sphere(m,ux+.01,v,bt+.104,.019,.017,.025,'Jack red',7,4)
                m.box((u,-.279,h+.057),(.125,.013,.056),'Black',.002,rotate(-.42,'x'))
                for a0 in range(2):m.box((u,-.292,h+.052+.013*a0),(.061+.022*a0,.003,.005),'Vellum')
        glass(m,0,-.311,1.19,1.61,.641,'Plate • shop')
        for j in range(3):
            m.band(-.523+j*.132,-.107,1.636,.049,.168,'Ivory',12,.062)
            m.band(-.523+j*.132,-.107,1.659,.055,.076,'Bordeaux' if j==0 else 'Walnut',12,.063)

def bistro(m,role):
    formal=role in ('dining','brasserie','pasta','bistro')
    with basis(m,.0,.0,0,.112 if formal else -.228):
        table(m,0,0,0,.386 if formal else .347,2,'Walnut' if formal else 'Waxed wood',formal)
        if role in ('coffee','tea','cafe'):
            for s in (-1,1):enamel(m,s*.202,s*.05,.772,.051,espresso=role!='tea')
        elif role in ('ramen','sushi','wok'):
            for s in (-1,1):
                m.band(.197*s,0,.817,.072,.093,'Bone china',15,.12)
                m.band(.197*s,0,.857,.109,.009,'Roast',15)
                for u in (-1,1):
                    m.tube((.102*s,.132+u*.009,.782),(.297*s,.097+u*.012,.797),.004,'Bronze',7)
        elif formal:
            for s in (-1,1):
                m.band(s*.192,-.152,.774,.039,.005,'Nickel',9)
                m.band(s*.192,-.152,.826,.004,.103,'Alloy',8)
                m.band(s*.192,-.152,.929,.022,.11,'Wine',12,.047)
                m.band(s*.192,-.152,.973,.046,.039,'Ivory',12,.041)
        else:
            for s in(-1,1):
                m.band(s*.156,.047,.854,.036,.175,'Sherry',12,.049)
                m.band(s*.156,.047,.948,.05,.023,'Porcelain',12)
def counter(m,role):
    m.box((0,.0,.504),(1.845,.739,1.004),'Old oak',.022)
    m.box((0,-.013,1.016),(1.892,.805,.071),'Stone sash',.013)
    for j in range(3):fielded(m,(j-1)*.59,-.375,.512,.553,.87,'Old oak.001','Walnut')
    if role in ('coffee','bakery','tea','cafe','cocoa'):espresso(m,-.191,.047,1.057)
    elif role in ('pub','wine','bar'):
        for j in range(6):
            decanter(m,(j-2.5)*.151,-.08,1.053,.094,.313,.23*j,('English green','Old oak.001','Claret glass')[j%3],'Vellum','Old gilt')
    else:
        m.box((-.346,.0,1.102),(.459,.341,.081),'Black bronze',.009)
        m.box((-.346,.033,1.209),(.057,.072,.203),'Steel',.005)
        m.box((-.346,.061,1.357),(.485,.071,.321),'Rail',.015,rotate(-.227,'x'))
        m.box((.151,-.086,1.101),(.13,.2,.095),'Black bronze',.007,rotate(-.24,'x'))
        for j in range(3):
            for u in range(3):m.box((.121+.034*u,-.125+.048*j,1.156-.011*j),(.021,.031,.01),'Ink' if 'Ink'in pk.palette else 'Black',.001)
        plant(m,.604,.012,1.052,.571,.107,'Ivory')
def reading(m,theme=0):
    m.box((0,.162,1.137),(1.811,.078,2.271),'Old oak',.013)
    for k in range(4):
        x=(k-1.5)*.598
        m.box((x,-.007,1.138),(.036,.421,2.276),'Old oak.001',.006)
        m.box((x,-.216,1.116),(.049,.038,2.21),'Bronze',.004)
    for row in range(6):
        z=.109+row*.416
        m.box((0,-.001,z),(1.836,.413,.028),'Walnut',.006)
        m.box((0,-.211,z),(1.833,.024,.024),'Old gilt',.004)
        if row==5:break
        for c in range(-1,2):
            a=c*.598
            if (c+row+theme)%3==2:
                for j in range(3):
                    u=a+.179*(j-1)
                    with basis(m,u,-.129,z+.161,-.169,'x'):
                        m.box((0,0,0),(.161,.048,.253),PIGMENT[(3*row+j+c)%14],.004)
                        m.box((0,-.026,.028),(.117,.008,.072),'Old gilt',.001)
                        m.box((0,-.028,.027),(.078,.007,.039),'Ivory')
                        m.box((0,-.026,-.081),(.068,.004,.012),'Civic cream')
            else:
                pos=-.265
                for j in range(18):
                    wide=.028+.007*((j+2*row+c)%5)
                    if pos+wide>.271:break
                    hi=.201+.019*((j+5*row+c)%7)
                    u=a+pos+wide*.5
                    m.box((u,-.026,z+.018+hi*.5),(wide-.002,.229,hi),PIGMENT[(3*j+5*c+row)%14])
                    m.box((u,-.142,z+hi*.776),(wide-.007,.005,.021),'Gilt' if j%4 else 'Ivory')
                    m.box((u,-.142,z+hi*.39),(.009,.005,.064),'Civic cream')
                    pos+=wide

def gondola(m,role,style=0):
    drug=role in ('pharmacy','perfume','salon')
    food=role in ('grocer','deli','cocoa')
    trim='White' if drug else 'Old oak' if food else 'PPC dark'
    m.box((0,.179,1.135),(1.833,.093,2.193),'Dressed'if drug else 'Walnut'if food else 'Dove',.009)
    m.box((0,-.023,.118),(1.816,.484,.236),trim,.013)
    for side in(-1,1):m.box((side*.913,-.023,1.128),(.043,.419,2.203),trim,.007)
    for k in range(6):
        h=.226+k*.391
        m.box((0,-.005,h),(1.818,.396,.041),trim,.006)
        m.box((0,-.207,h),(1.849,.018,.062),'Alloy',.002)
        if k:
            m.box((0,-.164,h-.024),(1.711,.021,.015),'Interior light',.002)
        if k>=5:continue
        count=16 if drug else 11
        for j in range(count):
            u=1.743*((j+.5)/count-.5)
            if (j+k*2+style)%19==4:continue
            identity=(j//(3 if drug else 2)+3*k+style)
            color=(['Ivory','Pale'if 'Pale'in pk.palette else 'Linen','Teal','Sky'if 'Sky'in pk.palette else 'Oxford','Porcelain','White','Dressed','Cobalt'] if drug else PIGMENT)
            tone=color[identity%len(color)]
            depth=-.039+.023*sin(k*7.175+j*4.772)
            hh=.173+.032*(identity%5)
            if role=='perfume' or (drug and identity%4==1)or (food and identity%4==2):
                r=.041 if drug else .056
                hh*=.867
                m.band(u,depth,h+.029+hh*.374,r,hh*.75,tone,9)
                m.band(u,depth,h+.029+hh*.786,r,hh*.084,tone,9,r*.474)
                m.band(u,depth,h+.029+hh*.909,r*.529,hh*.176,'Old gilt' if role=='perfume'else 'Ivory',9)
                m.band(u,depth,h+.029+hh*.319,r*1.022,hh*.262,'Vellum'if tone!='Ivory' else 'Burgundy',9)
            else:
                sx=.092 if drug else .133
                m.box((u,depth,h+.031+hh*.5),(sx,.173,hh),tone,.004)
                m.box((u,depth-.088,h+.031+hh*.71),(sx*.866,.006,.039),'Civic cream'if tone!='Ivory' else 'Claret')
                m.box((u,depth-.089,h+.031+hh*.264),(sx*.706,.006,.016),'PPC dark'if drug else 'Vellum')
            if j%2==0:
                m.box((u,-.221,h),(.09,.008,.049),'Vellum')
                m.box((u-.014,-.227,h+.003),(.047,.003,.013),'Rail')
def display_device(m,role):
    m.box((0,0,.469),(1.772,.752,.936),'Lime',.032)
    m.box((0,0,.947),(1.81,.776,.054),'White',.014)
    count=6 if role=='phone'else 3
    for j in range(count):
        x=1.714*((j+.5)/count-.5)
        m.box((x,.021,1.013),(.11,.167,.08),'Steel',.007)
        with basis(m,x,-.033,1.131,-.482,'x'):
            w=.091 if role=='phone'else .354;h=.177 if role=='phone'else .214
            m.box((0,0,0),(w,.014,h),'Black',.006)
            m.box((0,-.007,0),(w-.009,.006,h-.023),('Teal','Marine','Oxford')[j%3],.002)
            m.box((0,-.011,h*.244),(w*.678,.003,h*.082),'Storm' if 'Storm'in pk.palette else 'Ivory')
        if role!='phone':m.box((x,-.119,.991),(.34,.183,.024),'Alloy',.003)
def salon(m):
    m.band(0,-.071,.059,.319,.109,'Nickel',22,.216)
    m.band(0,-.071,.29,.074,.437,'Bronze',15)
    m.box((0,-.063,.518),(.571,.539,.174),'Leather hide',.047)
    m.box((0,.17,.786),(.571,.111,.521),'Leather hide',.043,rotate(-.097,'x'))
    for s in(-1,1):
        m.box((s*.291,-.124,.721),(.086,.474,.067),'Leather hide',.018)
        m.box((s*.291,-.236,.632),(.033,.059,.129),'Nickel',.006)
        m.tube((s*.176,-.182,.492),(s*.213,-.383,.185),.018,'Nickel',9)
    m.box((0,-.383,.191),(.472,.124,.04),'Alloy',.008)
    m.box((0,.37,.814),(1.561,.194,.089),'Old oak',.022)
    m.frame(0,.385,1.554,1.177,1.331,.056,.064,'Old gilt',.013)
    m.panel(0,.397,1.556,1.151,1.302,'Reflect',7)
    for side in (-1,1):
        for lampz in np.linspace(1.021,2.132,6):sphere(m,side*.672,.322,lampz,.041,.041,.041,'Lamp globe',8,5)
def bike(m):
    for s0 in (-1,1):
        for r,ma,t in ((.321,'Rail',.024),(.289,'Nickel',.008)):
            m.arc(s0*.539,0,.345,r,r,0,2*pi,t,ma,31,7)
        for a in np.linspace(0,2*pi,19)[:-1]:
            m.tube((s0*.539,0,.345),(s0*.539+.286*cos(a),0,.345+.286*sin(a)),.0028,'Steel',5)
    for a,b in [((-.539,.345),(-.065,.307)),((-.539,.345),(-.216,.83)),((-.065,.307),(-.226,.881)),((-.193,.783),(.345,.774)),((-.065,.307),(.37,.625)),((.539,.345),(.316,.938))]:
        m.tube((a[0],0,a[1]),(b[0],0,b[1]),.021,'Cobalt',8)
    m.tube((.31,-.261,.935),(.31,.261,.935),.016,'Nickel',7)
    m.box((-.226,0,.883),(.231,.127,.054),'Black',.022)
    m.tube((-.065,-.019,.307),(-.065,-.05,.307),.087,'Nickel',14)
def floristry(m):
    for j in range(2):
        h=.262+.436*j
        m.box((0,-.167+j*.362,h*.5),(1.681,.349,h),'Old oak',.016)
        for k in range(4):plant(m,(k-1.5)*.397,-.166+j*.362,h,.864+.075*sin(j+k),.122,'Gilt' if k%2 else 'Alloy',True)
def lounge(m):
    m.box((0,0,.225),(1.621,.726,.421),'Navy moquette',.07)
    m.box((0,.29,.617),(1.538,.18,.497),'Navy moquette',.076,rotate(-.184,'x'))
    for s0 in(-1,1):
        m.box((s0*.368,-.084,.424),(.713,.573,.117),'Marine',.049)
        m.box((s0*.799,0,.435),(.113,.751,.443),'Marine',.052)
        m.box((s0*.511,.052,.644),(.333,.122,.339),'Linen',.059,rotate(s0*.347)@rotate(-.353,'x'))
def fresh(m):
    for j in range(3):
        h=.338+.211*j;v=(j-1)*.237
        m.box((0,v,h*.5),(1.742,.243,h),'Old oak.001',.006)
        for a in range(3):
            k=j*3+a
            with basis(m,.57*(a-1),v,h,.247,'x'):
                m.box((0,0,0),(.537,.252,.102),'Varnish',.005)
                m.box((0,-.137,.029),(.526,.018,.102),'Waxed wood')
                for row in range(2):
                    for t in range(6):
                        u=(t-2.5)*.083
                        sphere(m,u,(row-.5)*.091,.082+.006*sin(t*33+k),.041,.042,.046,('Plant • orange','Corn','Clover','Garnet','Apple'if 'Apple'in pk.palette else 'Mint','Red')[k%6],7,5)
def cone_bar(m):
    m.box((0,0,.427),(1.807,.789,.854),'White',.031)
    for j in range(8):
        u=(j-3.5)*.216
        m.box((u,0,.863),(.207,.601,.104),'Nickel',.011)
        for k in range(4):
            sphere(m,u,(k-1.5)*.132,.905,.089,.089,.069,('Civic cream','Mint','Burgundy','Roast','Cayenne','Dressed','Tangerine','Lemon')[j],9,6)
    for s in (-1,1):m.box((s*.882,.02,1.073),(.036,.722,.483),'Steel',.005)
    m.box((0,.02,1.337),(1.784,.695,.056),'Vellum',.009)
    glass(m,0,-.346,1.096,1.752,.457,'Plate • shop')
