"""Bridge Street / Westminster. Independent modules use the original pavement grade.
The existing arcade spans and ticket hall stay fixed. Do not infer a new lease
or replace an existing fascia solely from a business registered at the station.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_shopbook import *
from film_show import mug,bun,parcel,tagged,glass
from film_survey import csv_view
from film_grade import terrain,attach
WA=-.0184
SPAN=74.441/20.
BASEMENT=np.array([-289.21,-317.37,0.])
ENTRIES=[(0,4,'Tesco Express','shop'),(4,7,'Pret','cafe'),(12,14,"Lola's Cupcakes",'pastry'),(14,16,'Caffe Nero','cafe'),(16,19,'Treats','pastry'),(19,20,'News','shop')]
SOURCES=['https://www.lolas.co.uk/pages/store-location/westminster-underground-station',
'https://ratings.food.gov.uk/business/1843258','https://www.treatsfoods.co.uk/our-stores.html',
'https://www.tesco.com/store-locator/london/tesco-99d46844-eb70-4634-9d37-e6d74f05b2ba',
'https://www.accessable.co.uk/tesco/access-guides/tesco-westminster-express',
'https://www.caffenero.com/uk/stores/portcullis-house','https://tfl.gov.uk/tube/stop/940GZZLUWSM/westminster-underground-station/']
BLUE='Tube';BLACK='Black bronze';INDIGO='Cornflower';YEL='Wayline'
CUP=['Bordeaux','Clover','Porcelain','Civic cream','Linen','Corn','Roast','Burgundy']
def bs(x,y):
    p=BASEMENT+rotate(WA,'z')@np.array([x,y,0.])
    q=(p[0]+37)*cos(WA)+(p[1]+338.32)*sin(WA)
    p[2]=5.296+(10.57-1.82*(124.36/124.5)**2-5.161)*min(1.,max(0.,(297.41+q)/(297.41-124.36)))
    return p
def wave(m,x,z,r,flavour):
    # Scalloped paper and a tapered hand-piped swirl.
    m.band(x,0,z+.031,.038,.061,r.choice(['Roast',PAPER,'Walnut']),15,.052)
    for j in range(14):
        a=tau*j/14
        m.tube((x+.039*cos(a),.039*sin(a),z+.006),(x+.051*cos(a),.051*sin(a),z+.061),.0024,'Linen',4)
    mat=CUP[flavour]
    for j in range(5):
        m.band(x,0,z+.068+j*.01,.054-.007*j,.016,mat,12,.051-.008*j)
    for j in range(r.randrange(2,6)):
        a=tau*r.random();rho=r.uniform(.012,.031)
        sphere(m,x+cos(a)*rho,sin(a)*rho,z+.122-rho*.72,.003,.004,.004,r.choice([GOLD,WINE,'Claret','Roast']),6,4)
    if flavour%2:sphere(m,x,0,z+.122,.011,.012,.013,r.choice(['Cayenne','Roast']),8,5)
def brownie(m,x,z,i,r):
    m.box((x,0,z+.029),(.114,.095,.055),r.choice(['Roast','Walnut']),.008)
    m.box((x,0,z+.056),(.114,.094,.014),CUP[i],.005)
    for j in range(4):
        m.box((x+(j-1.5)*.021,.0,z+.064),(.004,.087,.004),r.choice([MILK,'Corn','Roast']),.001,rot=rotate(-.257,'z'))
def sandwich(m,x,z,i,r):
    # Bread triangles, filling, then transparent paper sleeve.
    for y,ma in [(-.039,'Vellum'),(-.017,'Clover'),(.002,'Cayenne'),(.021,'Rattan')]:
        f=[]
        for v in [y-.009,y+.01]:f.extend([(x-.067,v,z),(x+.063,v,z),(x-.062,v,z+.126)])
        face=np.array([[0,1,2],[5,4,3],[0,3,4],[0,4,1],[1,4,5],[1,5,2],[2,5,3],[2,3,0]])
        m.poly(f,face,ma)
    m.box((x,-.053,z+.036),(.139,.017,.046),WINE,.003)
    m.box((x,-.062,z+.036),(.092,.004,.015),PAPER)
def dessert(m,name,x,z,i,r):
    if name.startswith('Lola'):
        if i==1:brownie(m,x,z,r.randrange(5),r)
        else:wave(m,x,z,r,((i+1)*5+r.randrange(3))%len(CUP))
    elif name=='Pret':sandwich(m,x,z,i,r)
    elif name=='Treats':
        m.box((x,0,z+.063),(.116,.109,.122),r.choice([WINE,BLUE,'Claret',BLACK,'Linen']),.006)
        m.box((x,0,z+.13),(.122,.116,.017),PAPER,.003)
        m.box((x,-.058,z+.07),(.087,.009,.039),GOLD,.002)
        m.box((x,-.062,z+.067),(.053,.009,.011),INK)
    else:
        with basis(m,x,.0,z):
            if i==2:mug(m,0.,0.,0.,INDIGO,True)
            else:bun(m,'pine'if i==0 else 'pandan',r)
def showcase(m,x,y,w,name,r,tint):
    base=.551;d=.615;h=1.604
    with basis(m,x,y):
        m.box((0,0,.262),(w,d,.536),tint,.014)
        m.box((0,.261,1.01),(w-.033,.076,.966),INK,.004)
        m.box((0.,-.018,.081),(w+.013,d,.091),STEEL,.006)
        for s in [-1,1]:
            m.box((s*(w*.5-.013),0.,1.058),(.026,d,1.098),'Plate • shop',.003)
            for sg in (-1,1):m.box((s*(w*.5-.024),sg*.5*(d-.044),1.073),(.033,.038,1.099),STEEL,.004)
        m.box((0,-.303,1.066),(w-.062,.009,1.043),'Plate • shop',.002)
        for j in range(3):
            z=base+j*.314
            m.box((0,0,z),(w-.042,d,.022),PAPER,.005)
            m.box((0,-d/2,z+.004),(w-.058,.029,.034),STEEL,.004)
            m.box((0,-d/2+.139,z+.263),(w-.122,.017,.007),'White tube')
            n=max(5,int((w-.131)/.168))
            for k in range(n):
                u=(w-.096)*((k+.5)/n-.5)
                for layer in [-1.,1.]:
                    if (k*7+j*31+int(layer))%13==0:continue
                    with basis(m,u,r.uniform(-.009,.009)+layer*.104,z+.012,r.uniform(-.14,.14)):
                        dessert(m,name,0,0,j,r)
            for s in [-1,1]:
                xx=s*w*.267
                m.box((xx,-.265,z+.031),(.172,.011,.061),BLACK,.002)
                for k in range(2):m.box((xx,-.272,z+.042-.014*k),(.119-.027*k,.003,.006),PAPER)
        m.box((0,0,1.502),(w+.021,d+.018,.064),BLACK,.008)
        m.box((0.,-.287,1.538),(w,.043,.067),GOLD,.005)
        titles={'Treats':'TREATS','Pret':'FRESHLY MADE','Caffe Nero':'COFFEE'}
        trim_card(m,0,-.331,.318,min(1.18,w-.082),.24,PAPER,[titles.get(name,'CUPCAKES')],STEEL,tint)
def grocery(m,x,y,w,r,papers=False):
    with basis(m,x,y):
        m.box((0,.214,1.047),(w,.093,2.073),BLUE,.016)
        m.box((0.,0.,.205),(w,.545,.391),STEEL,.008)
        m.box((0.,0.,2.08),(w,.567,.153),BLUE,.006)
        print_line(m,'NEWS'if papers else 'FOOD TO GO',0,-.292,2.081,w*.691,.081,PAINT,1)
        for i in range(4):
            z=.412+.388*i
            m.box((0.,-.027,z),(w,.487,.042),PAPER,.004)
            m.box((0.,-.271,z),(w,.032,.043),STEEL,.003)
            m.box((0.,-.183,z+.343),(w-.113,.022,.012),'White tube')
            if papers:
                for u in np.linspace(-w*.5+.091,w*.5-.091,max(2,int(w/.159))):
                    ma=r.choice([BLUE,'Bordeaux','Rattan',INK,'White','Corn'])
                    with basis(m,u,-.031,z+.169,-.13,axis='x'):
                        m.box((0.,0.,0.),(.14,.021,.294),ma,.002)
                        m.box((0.,-.012,.1),(.129,.009,.03),WINE if ma=='White'else PAPER)
                        m.box((0.,-.013,-.003),(.104,.008,.123),r.choice(['Cedar',INK,'Lime','Linen']))
                        for j in range(3):m.box((0.,-.013,-.09-j*.013),(.124-.009*j,.006,.006),PAPER)
                m.box((0,-.103,z+.111),(w,.026,.033),STEEL,.004)
            else:
                for j,u in enumerate(np.linspace(-w*.5+.089,w*.5-.089,max(3,int(w/.139)))):
                    colour=r.choice([INDIGO,'Spruce','Lantern red','Burgundy','Corn'])
                    for sy in [-.148,.03]:
                        with basis(m,u,sy,z+.021,scale=(1.174,1.174,1.146)):
                            if i%2==0:glass(m,0.,0.,0.,colour)
                            else:
                                m.box((0.,0.,.108),(.098,.106,.214),PAPER,.003)
                                m.box((0.,-.056,.137),(.091,.009,.097),colour)
                                m.box((0.,-.063,.116),(.052,.007,.011),'Ivory')
                                m.box((0.,.0,.219),(.108,.112,.014),colour)
            for xx in np.linspace(-w*.41,w*.41,5):
                m.box((xx,-.297,z-.002),(.091,.013,.043),YEL,.002)
                m.box((xx,-.304,z-.003),(.052,.004,.022),PAPER)
        for sg in (-1,1):m.box((sg*w*.498,-.007,1.211),(.023,.546,1.745),STEEL,.003)
def barista(m,x,y,w,tint,r,coffee=True):
    with basis(m,x,y):
        m.box((0.,0.,.461),(w,.681,.904),tint,.014)
        for x0 in np.linspace(-w*.46,w*.46,max(6,round(w/.086))):
            m.box((x0,-.351,.487),(.026,.034,.754),GOLD if abs(x0)>w*.445 else OAK,.004)
        m.box((0.,0.,.942),(w+.058,.72,.061),PAPER,.006)
        if coffee:
            m.box((.047,.008,1.127),(.624,.427,.313),STEEL,.026)
            m.box((.047,-.203,1.098),(.577,.064,.164),BLACK,.011)
            m.box((.047,-.224,1.243),(.623,.097,.131),BLACK,.01)
            m.box((.047,-.277,1.001),(.61,.164,.04),STEEL,.004)
            for xx in [-.109,.198]:
                m.band(xx,-.252,1.191,.044,.059,STEEL,12)
                m.tube((xx,-.195,1.209),(xx+.089,-.342,1.186),.011,INK,9)
                mug(m,xx,-.282,1.019,'White')
                for b in range(4):
                    m.tube((xx+(b-1.5)*.039,-.273,1.24),(xx+(b-1.5)*.039,-.289,1.24),.012,INDIGO if b==1 else 'Lamp globe',9)
            for i in [-1,1]:
                for j in [0,1]:mug(m,.069+.132*i,.066-.182*j,1.288,'Ivory')
        for i in range(3):
            xx=-.544+.126*i
            if xx<-w*.46:continue
            m.band(xx,.044,1.133,.041,.316,'Ivory',14,.049)
            for k in range(11):m.band(xx,.044,1.127+k*.017,.052,.005,tint if k==0 else 'Porcelain',12)
        if not coffee:
            for i in range(2):
                for j in range(2):
                    for k in range(2):
                        parcel(m,.073+.217*i,-.114+.19*j,.975+k*.178,.192,r.choice([tint,PAPER,WINE]))
def doors(m,span,t,colour):
    n=2*max(2,round(span/2.93));sw=span/n
    for j in range(n):
        x=(j+.5)*sw-span*.5
        if abs(x)<.718*sw:
            s=1 if x>0 else -1
            m.box((x,.098,.247),(sw-.094,.027,.174),'Steel band',.005)
            m.box((x,.074,2.247),(.293,.081,.069),STEEL,.008)
            m.tube((x,.054,2.249),(x+s*.242,-.055,2.283),.009,STEEL,8)
            m.box((x+s*.251,-.006,2.283),(.083,.101,.063),STEEL,.004)
            for z0 in [.371,1.126,2.091]:
                m.band(x+s*(sw*.5-.071),.054,z0,.021,.137,STEEL,10)
            m.box((x,.428,.037),(sw-.091,.583,.05),'Rubber',.004)
            for k in range(12):
                m.box((x,.171+.046*k,.066),(sw-.119,.029,.006),'Dull lead')
        else:
            for z0 in [.31,2.197]:
                m.box((x,.057,z0),(sw-.073,.012,.032),colour,.002)
            m.box((x,-.037,.257),(sw-.071,.22,.032),STEEL,.004)
        for s in (-1,1):
            m.box((x+s*(sw*.5-.051),-.079,1.18),(.012,.028,2.237),INK,.002)
        m.box((x,-.083,2.37),(sw-.061,.042,.016),STEEL)
def gates(m):
    for j in range(10):
        x=(j-4.5)*1.247
        m.box((x,2.661,.633),(.26,.057,1.212),'Steel',.019)
        m.box((x,2.656,.157),(.277,.074,.208),BLACK,.024)
        for s in [-1.,1.]:
            m.box((x+s*.108,2.627,.616),(.012,.017,.676),'Dull lead')
            for z in [.293,.936,1.127]:
                m.tube((x+s*.093,2.647,z),(x+s*.093,2.618,z),.008,STEEL,7)
        m.box((x,2.622,1.011),(.204,.07,.191),INK,.024)
        m.box((x,2.578,1.014),(.152,.034,.143),'Black',.012)
        if j%4==1:
            for a in [-.7854,.7854]:m.box((x,2.554,1.014),(.131,.008,.027),'Stop red',.002,rot=rotate(a,'y'))
        else:
            m.box((x,2.554,1.017),(.022,.008,.099),'Go')
            for sg in [-1,1]:m.box((x+sg*.021,2.554,1.044),(.067,.008,.022),'Go',.002,rot=rotate(sg*.783,'y'))
        m.box((x,2.644,.709),(.189,.063,.117),BLUE,.008)
        print_line(m,str(1+j).zfill(2),x,2.601,.719,.095,.063,PAINT,1)
        for y in [3.204,4.105]:
            m.box((x,y,1.283),(.157,.309,.031),'Black',.01)
            for j1 in range(3):
                m.box((x,y+.058*j1-.054,1.305),(.121,.031,.006),'Dull lead',.002)
        m.band(x,2.929,1.298,.096,.022,INK,21)
        m.band(x,2.929,1.316,.087,.021,YEL,21)
        m.band(x,2.929,1.329,.048,.013,'Cornflower',20)
        m.box((x,2.929,1.337),(.081,.019,.006),PAINT)
        if j==9:continue
        for dx in (.361,.884):
            for z in [.417,.989]:
                m.box((x+dx,3.512,z),(.463,.039,.054),STEEL,.003)
            for sx in [-1,1]:
                m.box((x+dx+sx*.177,3.501,.712),(.021,.013,.49),BLUE,.003)
    for s in [-1,1]:
        u=s*(5*SPAN*.5-.211)
        for dx in (-.571,.571):
            x=u-s*1.276+dx
            trim_card(m,x,2.879,2.058,.862,.252,BLUE,['Tickets'],STEEL,'Civic cream')
            m.box((x,2.931,1.474),(.749,.051,.623),BLACK,.024)
            m.box((x,2.894,1.473),(.67,.024,.531),'Backlit',.005)
            m.box((x,2.876,1.641),(.626,.018,.119),BLUE,.004)
            print_line(m,'Tickets',x,2.857,1.643,.421,.069,PAINT,1)
            for i in range(3):
                for t in [-1,1]:
                    m.box((x+t*.148,2.863,1.499-i*.103),(.268,.031,.077),INDIGO if i!=2 else BLUE,.006)
                    m.box((x+t*.148,2.842,1.499-i*.103),(.181-.032*i,.013,.016),PAINT,.003)
            m.box((x,2.823,.81),(.581,.079,.197),STEEL,.013)
            m.box((x,2.764,.827),(.496,.042,.088),'Black',.005)
            m.box((x,2.751,.733),(.582,.124,.026),STEEL,.002)
            for sg in [-1,1]:
                m.box((x+sg*.339,2.936,.582),(.048,.091,.881),IRON,.004)
    # Glazed, ribbed tile returns on the *back* wall, avoiding the original names.
    for j in range(42):
        x=(j-20.5)*.412
        for z in [.893,3.194]:
            m.box((x,6.129,z),(.397,.069,1.281),'Ceramic',.004,shade=.033*(j%4))
            for v in [-.407,0,.412]:m.box((x,6.092,z+v),(.394,.022,.014),'Dull lead')
    for x in [-8.192,8.192]:
        m.box((x,1.863,2.588),(1.729,.096,.426),BLUE,.011)
        trim_card(m,x,1.799,2.587,1.683,.352,'White tube',['Tickets'],STEEL,BLUE)
        for s in [-1,1]:
            m.band(x+s*.561,1.87,3.311,.029,1.052,STEEL,9)
def build():
    p=Package('Arcade',SOURCES);plates=[]
    for v,(start,end,label,kind)in enumerate(ENTRIES):
        org=bs(SPAN*(start+end)*.5,3.741)
        assert abs(terrain(org))<.001
        w=SPAN*(end-start)-.086;ht=10.86-org[2];t=min(ht-.507,2.946)
        m=Module();r=Random(94642+v)
        tint=[BLUE,WINE,'Cornflower',INDIGO,'Burgundy',BLUE][v]
        doors(m,w,t,tint)
        if kind=='shop':
            if v==0:
                for x in (-w*.364,-w*.212,w*.202,w*.421):
                    grocery(m,x,.689,1.67,r)
            else:
                for s in (-1,1):grocery(m,s*w*.354,.692,.77,r,True)
            spots=[[-w*.371,.528,2.627,-w*.357,.789,1.074],[w*.356,.558,2.627,w*.336,.78,1.072]]
        else:
            x=w*.337
            sign_x=-w*.371
            xcase=min(2.595,w*.276)
            showcase(m,x,.846,xcase,label,r,tint)
            barista(m,-w*.258,1.549,min(w*.212,1.768),tint,r,kind=='cafe')
            trim_card(m,sign_x,3.999,2.229,1.322,.668,PAINT,['COFFEE','TEA']if kind=='cafe'else (['CUPCAKES','BROWNIES']if v==2 else ['TREATS']),GOLD,tint)
            for j in range(3):m.band(sign_x+(j-1)*.486,4.023,(ht+2.464)/2,.012,ht-2.464,INK,6)
            spots=[[x,.48,t-.14,x,.789,.897],[-w*.261,.868,t-.33,-w*.259,1.39,1.126]]
        for j,pose in enumerate(spots):
            x,y,z=pose[:3]
            m.band(x,y,(ht+z)*.5,.017,ht-z,INK,7)
            m.band(x,y,z+.066,.069,.146,INK,12,.049)
            m.band(x,y,z-.014,.053,.018,'Lamp globe',12)
            spot(p,type('Room',(),dict(name=label))(),*pose,[191,152][j],44,(1.,.892,.744),origin=(org,WA),name='arcade')
        attach(p,m,org,WA,label,'Street',True)
        for x0,y0,z0,tx,tz,fov in [(-1.61,-2.794,1.751,w*.122,1.69,82),(w*.286-.518,-1.228,1.697,w*.322,1.097,61),(w*.062,-1.759,1.623,0.,1.323,74)]:
            plates.append(view(org,WA,(x0,y0,z0),(tx,.666,tz),1740+len(plates),fov))
    m=Module();org=bs(9.5*SPAN,3.927);gates(m)
    for x in [-7.67,7.67,0.]:
        spot(p,type('Room',(),dict(name='Westminster'))(),x,2.243,3.434,x,3.771,1.073,196,57,(.818,.907,1.),origin=(org,WA),name='ticket hall')
    attach(p,m,org,WA,'Westminster ticket hall','Street',False)
    for x,y,z,tx,tz in [(.7,-2.182,1.686,1.721,1.71),(-5.864,-1.916,1.682,-7.691,1.332),(6.542,-.68,1.666,7.681,1.71),(2.321,-.711,1.563,2.039,.972),(-7.61,-3.472,1.644,-.173,1.615)]:
        plates.append(view(org,WA,(x,y,z),(tx,2.861,tz),1740+len(plates),68))
    csv_view(plates,'BridgeStalls')
    p.notes.append(dict(tenants=[a[2]for a in ENTRIES],doors=12,gates=10,machines=4,source='Retain existing retail intervals and back-of-house limits. Address verification is stronger than interior display evidence. The no-name news stall is not claimed as a current named lease.'))
    p.save()
if __name__=='__main__':build()
