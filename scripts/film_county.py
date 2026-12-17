"""County Hall's river elevations. Retain the stone frame, survey axes and circulation.
The ticket vans and other free-standing props belong to street life, not this part.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_shopbook import *
from film_survey import certified
from film_gable import ring,band
from film_show import mug,glass,parcel,booklet
from math import pi,cos,sin
A=-.1042;CA=A-pi/2
CP=np.array([105.,-313.5,5.1])
ST='Portland';CH='Dressed';IRON='Tarred iron';SLATE='Roof lead';ROCK='Scott granite';DARK='Black label';NAVY='Tube'
def hall(x,y,z=0.):return CP+rotate(A,'z')@np.array([x,y,z])
def lineup(x):
    return [x,0.,0.]
def poster(m,u,y,z,tag,w,r):
    # Interpretive letterpress window panels. No character artwork or copied poster assets.
    c=r.choice(['Bordeaux','Marine','London blue','Cornflower'])
    m.box((u,y+.012,z),(w,.076,1.749),c,.006)
    for j in range(18):
        h=r.uniform(.131,.461)
        m.box((u+(j-8.5)*w/18.,y-.038,z-.861+h/2),(w/18-.004,.036,h),NAVY)
        for q in range(1,round(h/.079)):
            m.box((u+(j-8.5)*w/18.,y-.056,z-.86+.076*q),(.018,.015,.028),r.choice([PAPER,'Cafe gold']))
    ring(m,u,y-.059,z+.399,.224,.009,GOLD,27)
    # Simple architecture, luggage and railway travel.
    m.box((u,y-.067,z+.371),(.363,.016,.195),WINE,.009)
    m.frame(u,y-.077,z+.371,.359,.209,.026,.016,GOLD,.004)
    m.box((u,y-.079,z+.486),(.177,.013,.039),GOLD,.006)
    for s in [-1,1]:m.box((u+s*.099,y-.086,z+.369),(.022,.016,.201),'Linen')
    print_line(m,tag,u,y-.079,z+.014,w*.828,.124,PAINT,1)
    print_line(m,'COUNTY HALL',u,y-.08,z-.172,w*.617,.073,PAPER,1)
    m.box((u,y-.094,z-.084),(w*.719,.012,.011),GOLD)
    for i in range(3):m.box((u,y-.038,z-.301-.024*i),(w*.518-i*.124,.021,.006),PAPER)
def plinth(m,x,y,w,vent=True):
    m.box((x,y+.074,.614),(w,.312,1.279),ROCK,.006)
    m.box((x,y-.044,.514),(w+.013,.314,.121),'Aberdeen granite',.022)
    m.box((x,y-.155,.611),(w+.027,.172,.127),ST,.037)
    m.box((x,y-.074,1.219),(w+.021,.239,.082),'Granite',.009)
    for u in np.arange(1.18,w-.084,1.18):
        for z0 in [.272,.913]:m.box((x+u-w/2,y-.086,z0),(.009,.014,.49),SLATE)
    if vent:
        m.box((x,y-.097,.911),(.847,.027,.229),SLATE,.006)
        for j in range(12):m.box((x+.065*(j-5.5),y-.111,.911),(.033,.026,.209),IRON,.007)
def south_door(m):
    # Link n12114514287 to the original unnamed central opening at chainage 35.521.
    # Fit over the inherited trim without touching the facade texture elsewhere.
    r=Random(20260516);Y=-.847
    for s in [-1.,1.]:
        x=s*2.817;w=2.877
        for j in range(9):
            z=1.418+.308*j
            m.box((x,Y+.291,z),(w,.541,.301),ST if j%3 else 'Limestone grey',.007,shade=r.random()*.048)
            if j in (1,4,7):m.box((x,Y-.024,z+.129),(w+.031,.126,.079),CH,.012)
        plinth(m,x,Y,w,True)
        m.box((s*4.198,.408,1.931),(.158,2.513,3.961),ST,.012)
        for j in range(8):
            m.box((s*4.244,.456,1.269+j*.348),(.133,2.489,.288),ST,.004)
        m.box((x,Y-.041,2.315),(1.748,.186,1.961),'Reveals',.009)
        poster(m,x,Y-.161,2.321,'THE EXPERIENCE'if s<0 else 'BOX OFFICE',1.462,r)
        m.frame(x,Y-.269,2.317,1.601,1.929,.075,.106,'Cill white',.004)
        for u in [-.499,.499]:m.box((x+u,Y-.293,2.313),(.036,.047,1.837),'Cill white',.002)
        for z in [1.584,2.944]:m.box((x,Y-.291,z),(1.524,.046,.039),'Cill white',.002)
        m.box((x,Y-.106,1.293),(1.991,.337,.099),CH,.009)
        m.box((s*1.341,Y+.438,1.524),(.349,1.123,3.076),CH,.011)
        for j in range(8):m.box((s*1.339,Y-.107,.426+j*.32),(.438,.168,.294),ST,.004)
        for d in [.0,.061,.102]:
            m.box((s*(1.144+d),Y-.176,1.531),(.064,.117,3.051),CH,.003)
        m.box((s*1.341,Y-.122,.13),(.501,.416,.26),ROCK,.009)
        for z,w1 in [(2.767,.482),(2.913,.568),(3.036,.661)]:
            m.box((s*1.341,Y-.112,z),(w1,.544,.088),CH,.006)
        m.box((s*.607,Y+.504,1.404),(1.031,.086,2.807),INK,.003)
        m.panel(s*.607,Y+.454,1.577,.896,2.206,'Window',1565+int(7*s))
        m.frame(s*.607,Y+.429,1.552,.964,2.307,.057,.071,NAVY,.004)
        for z in [.279,.427,2.14,2.39,2.659]:m.box((s*.607,Y+.391,z),(.942,.072,.041),GOLD,.004)
        for z in [.834,1.299]:m.tube((s*.266,Y+.312,z),(s*.266,Y+.453,z),.019,GOLD,7)
        m.band(s*.266,Y+.294,1.067,.021,.532,GOLD,10)
        m.box((s*.603,Y+.401,1.561),(.394,.051,.17),NAVY,.005)
        print_line(m,'ENTRANCE',s*.603,Y+.364,1.56,.351,.061,PAPER,1)
    m.box((0,Y+.493,1.395),(.197,.101,2.859),NAVY,.006)
    m.box((0,Y+.326,.047),(2.491,1.282,.088),ROCK,.008)
    m.box((0,Y+.053,.099),(2.039,.481,.021),IRON,.002)
    for k in range(10):m.box((0,Y-.162+.047*k,.112),(2.036,.017,.008),'Rubber')
    m.box((0.,Y+.324,3.528),(8.603,.749,1.019),ST,.006)
    m.box((0.,Y+1.374,4.033),(8.601,2.748,.176),ST,.006)
    for z in [3.071,4.123]:
        m.box((0,Y-.161,z),(8.705,.383,.089),CH,.009)
        m.box((0,Y-.109,z+.116),(8.782,.587,.119),ST,.007)
    m.box((0,Y-.263,3.656),(3.712,.193,.926),DARK,.011)
    m.frame(0.,Y-.369,3.657,3.843,1.038,.093,.064,GOLD,.006)
    for j,(text,w,hgt)in enumerate([('THE',.509,.136),('PADDINGTON BEAR',3.388,.289),('EXPERIENCE',2.73,.254)]):
        z=[3.993,3.725,3.414][j]
        print_line(m,text,0.,Y-.412,z,w,hgt,'Cafe gold',1)
    for sg in [-1,1]:
        m.box((sg*1.997,Y-.184,3.772),(.201,.423,.154),GOLD,.009)
        m.band(sg*1.997,Y-.379,3.83,.051,.231,DARK,10)
        sphere(m,sg*1.997,Y-.383,3.984,.089,.089,.088,'Lamp globe',12,7)
def pipe(m,x,y,z,end):
    m.band(x,y,(z+end)/2,.061,end-z,'Cast',11)
    for t in np.arange(z+.246,end-.058,1.856):
        m.band(x,y,t,.074,.037,'Tarred iron',11)
        m.box((x,y+.091,t),(.199,.182,.057),IRON,.007)
        for sg in [-1,1]:m.tube((x+sg*.086,y-.017,t),(x+sg*.086,y+.043,t),.011,IRON,7)
    m.band(x,y,end-.099,.069,.233,IRON,11,.163)
    m.box((x,y,end+.027),(.328,.306,.073),'Cast',.013)
def wing(m,side,r):
    # Existing survey grid, excluding the recessed portico and the corner towers.
    for x in np.linspace(-32.98,32.98,17):
        if abs(x)>28.771:continue
        for j,(z,ht,w)in enumerate([(2.72,2.43,1.77),(7.34,3.64,1.88),(12.013,2.54,1.71),(15.562,2.19,1.62),(19.424,1.975,1.69),(21.94,1.404,1.397)]):
            if j==0 and ((side and x<-11.526)or (not side and abs(x)<4.85)):continue
            # Set unlit brass latches on the existing outer sash.
            for s in (-1.,1.):
                m.box((x+s*(w*.5-.053),-.271,z),(.037,.061,ht-.13),'Dull lead',.003)
                m.box((x+s*(w*.5+.127),-.203,z),(.049,.086,ht+.074),CH,.004)
            m.box((x,-.182,z-ht*.5-.075),(w+.366,.481,.088),ST,.008)
            m.box((x,-.323,z-ht*.5-.013),(w+.254,.277,.047),'Cill white',.003)
            if j==0:
                for t in [-1.,1.]:
                    m.box((x+t*.291,-.262,z-.12),(.109,.083,.019),GOLD,.002)
                plinth(m,x,-.208,4.114,r.random()<.43)
            if j==1:
                # Balcony guards under upper arched windows in the May 2026 view.
                y=-.449;b=z-ht*.5+.036
                for zz in [b,b+.492,b+.581]:m.box((x,y,zz),(w+.116,.052,.034),IRON,.005)
                for k in range(16):
                    v=x+(k/15-.5)*(w+.079)
                    m.band(v,y,b+.304,.011,.588,IRON,6)
                    if not k%3:m.band(v,y,b+.479,.023,.067,'Black bronze',7)
                for s in (-1,1):
                    m.box((x+s*(w*.5+.056),y+.161,b+.562),(.043,.332,.046),IRON,.004)
                m.box((x,-.452,z+ht*.5+.612),(.207,.183,.314),ST,.012)
        if round(x/4.1225)%4==0 and abs(x)>6.:
            pipe(m,x+1.953,-.477,.111,16.794)
def host(m):
    for s in [-1,1]:
        x=s*3.164
        m.box((x,.228,1.014),(1.024,.192,.039),GOLD,.005)
        for j in range(6):
            xx=x+(j-2.5)*.151
            if s<0:
                glass(m,xx,.239,1.034,['Spruce','Bordeaux','Clover'][j%3])
            else:
                mug(m,xx,.237,1.034,NAVY,True)
        m.box((x,.326,1.946),(1.239,.357,.041),INK,.006)
        m.box((x,.227,1.921),(.985,.082,.027),'White tube',.005)
        for q in [-1,1]:
            m.band(x+q*.478,.24,1.465,.009,.937,STEEL,7)
        m.box((s*.612,.014,.279),(.663,.04,.097),STEEL,.008)
        m.box((s*.612,.0,2.376),(.784,.061,.064),STEEL,.014)
    for x in [-3.97,-.922,.922,3.97]:
        m.box((x,-.122,.621),(.092,.031,.533),'Black bronze',.006)
        for z in [.413,.806]:m.tube((x,-.117,z),(x,-.149,z),.009,STEEL,7)
def archway(m):
    # The inherited entrance has a single plain lintel and two corner beacons.
    for s in [-1,1]:
        x=s*9.43
        for k in range(7):
            m.box((x,-.027,.212+.416*k),(.472,.739,.396),ST,.009)
        m.box((x,-.108,.168),(.771,.926,.273),ROCK,.023)
        for z,wid in [(2.676,.619),(2.779,.747),(2.89,.731),(3.124,.819)]:
            m.box((x,-.119,z),(wid,.893,.089),CH,.006)
        for j in range(4):
            u=s*(10.82+j*3.612)
            for z in [.537,2.866]:
                m.box((u,-.204,z),(2.934,.286,.086),ST,.009)
            for phase in (-1,1):
                m.box((u+phase*1.267,-.226,1.671),(.077,.218,2.384),CH,.005)
            for k in range(9):
                m.box((u+(k-4)*.289,-.216,.347),(.116,.02,.146),ROCK,.004)
    for x in [-8.683,-5.222,-1.769,1.769,5.222,8.683]:
        m.box((x,-.247,3.029),(1.767,.23,.053),SLATE,.009)
        m.box((x,-.253,2.982),(1.521,.119,.047),'Interior light',.005)
def build():
    src=certified([192560293,192559850,122819545],['https://www.openstreetmap.org/node/12114514287','https://paddingtonbearexperience.com/','https://southbank.london/see-and-do/the-paddington-bear-experience','https://www.openstreetmap.org/node/2456520028'])
    ps=Package('County',src);shots=[];r=Random(181929)
    for side in [0,1]:
        org=hall(-.79 if side else -.16,(155.42 if side else 0.)+35.52)
        m=Module();wing(m,side,r)
        ps.block(m,org,CA,'County Hall window returns '+str(side),'Street',True)
    for fun,label,org,targets in [
        (south_door,'Riverside south admission',hall(-1.926,35.521),[(.68,-8.6,2.4),(-4.15,-5.31,2.161),(5.61,-6.5,2.377),(-1.11,-3.478,1.741),(1.116,-4.112,3.688),(9.31,-6.728,3.541),(-12.473,-6.439,3.12)]),
        (host,'Zen Cafe',hall(-2.522,210.625),[(1.378,-5.785,1.961),(-3.143,-3.161,1.762),(3.429,-3.627,1.667)]),
        (archway,'Central portico entrance',hall(-8.522,112.455),[(1.1,-10.68,2.852),(-12.41,-6.415,1.963),(16.4,-7.413,3.432)])]:
        m=Module();fun(m);ps.block(m,org,CA,label,'Street',True)
        if fun==south_door:
            for s in (-1,1):spot(ps,type('Room',(),dict(name=label))(),s*1.97,-1.527,3.737,s*.19,-.634,1.112,104,48,(1.,.751,.51),origin=(org,CA),name='portico')
        elif fun==host:
            for s in (-1,1):spot(ps,type('Room',(),dict(name=label))(),s*3.177,.213,1.837,s*3.144,.286,1.131,63,41,origin=(org,CA),name='shelf')
        for u,y,d in targets:
            x=u*.647 if fun==host or fun==archway else u*.177
            shots.append(view(org,CA,(u,y,1.672),(x,-.217,d),1770+len(shots),79))
    for v in (18.,50.,66.,162.,181.,197.,218.):
        shots.append(view(hall(0.,v),CA,(-4.614,-11.362,1.682),(.476,0.,6.61),1770+len(shots),84))
    csv_view(shots,'QueenPortico')
    ps.notes.append(dict(checked=[192560293,192559850,122819545],sourceOSM=12114514287,reference='May 2026 pair of photos from opposite directions. Photo geo tag conflicts with the entrance. Using the mapped venue at local chainage 35.5 m, not the North Wing.',inferred='Entrance width and advertising typography adjusted to existing opening. Abstract travel illustration. Shop stock and details inferred.'))
    ps.save()
if __name__=='__main__':build()
