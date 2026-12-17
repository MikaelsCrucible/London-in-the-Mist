"""At Parliament Street and Bridge Street. Fittings follow the inherited frontage survey.
Retain private shop interval widths and public accesses. Taller details use the station slope.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_shopbook import *
from film_survey import certified
from film_show import glass,mug,booklet
from film_prints import Print
from film_add import shift
from film_grade import attach,terrain
from film_gable import ring
RL=np.array([-320.593,-209.934,5.12]);A=-1.598
SECTIONS=[(96.092,-.813,0.,14.781,5,3),(104.888,.672,.8,4.162,1,3),(106.24,7.636,pi*.5,11.26,4,0),(106.284,14.814,pi*.5,3.18,1,1),(105.678,20.564,pi*.5,8.512,3,2)]
REGISTER=['https://www.shop.parliament.uk/pages/shop-opening-hours','https://www.ststephenstavern.co.uk/', 'https://www.allinlondon.co.uk/directory/dispensing-chemists/18843-boots-the-chemist','https://rbkc.moderngov.co.uk/committees/documents/g4197/Public%20reports%20pack%2018th-Jun-2025%2018.30%20Adult%20Social%20Care%20Health%20Select%20Committee.pdf?T=10#page=70']
DARK='Black bronze';NAVY='Marine';WHITE='Dressed';LONDON='Spruce';STONE='Portland';BROWN='Walnut';BRASS='Old gilt';WH='Bone china'
def grade(p):
    x,y,z=np.array(p).T
    u=(x+37)*cos(-.0184)+(y+338.32)*sin(-.0184)
    e=.155+(10.57-1.82*(124.36/124.5)**2-5.161)*np.clip((297.41+u)/(297.41-124.36),0.,1.)
    return e*np.clip((-y-304.166)/11.263,0,1)*np.clip((x+333.861)/8.279,0,1)*np.clip((19.22-z)/9.322,0.,1.)*(y<-304)*(x<-295)
def chain(m,s,z):
    m.box((0.,.029,z),(.152,.269,.07),DARK,.017)
    for i in range(6):
        with basis(m,.0,.0,z-.054-i*.053,pi*.5 if i%2 else 0.):
            ring(m,.0,.0,.0,.034,.0057,BRASS,10)
def face(m,x,y,z,r):
    m.tube((x,y+.011,z),(x,y-.021,z),r,BRASS,22)
    m.tube((x,y-.021,z),(x,y-.028,z),r*.839,INK,22)
    for i in range(12):
        a=tau*i/12.
        m.box((x+r*.689*sin(a),y-.031,z+r*.689*cos(a)),(.009,.009,r*.158),PAPER,rot=rotate(a,'y'))
    for v in [-.83,.917]:
        m.box((x+.227*r*sin(v),y-.041,z+.227*r*cos(v)),(.016,.017,r*.69),GOLD,.003,rot=rotate(v,'y'))
def mini(m,x,y,z,colour,small=False):
    with basis(m,x,y,z,scale=(.79,.79,.79)if small else(1.,1.,1.)):
        m.box((0.,0.,.019),(.31,.274,.038),'Walnut',.009)
        m.box((0.,0.,.258),(.184,.189,.464),colour,.004)
        for level in [.053,.112,.209,.327,.456,.519,.666,.731]:
            m.box((0.,.0,level),(.222,.215,.023),GOLD,.003)
        for j in range(5):
            m.box(((j-2)*.031,-.097,.287),(.011,.019,.286),BRASS)
        m.box((0.,0.,.587),(.219,.221,.217),DARK,.004)
        face(m,0.,-.117,.589,.09)
        for j in range(7):
            s=.179-.023*j
            m.box((0.,0.,.744+j*.021),(s,s,.024),colour,.002)
        m.band(0.,0.,.939,.021,.151,GOLD,8,.004)
def folio(m,x,z,w,letter,dye):
    with basis(m,x,.637,z,-.109,axis='x'):
        m.box((0.,0.,0.),(w,.081,.391),dye,.004)
        m.box((0.,.0,.192),(w-.011,.061,.009),WH,.002)
        m.box((-w/2+.022,-.039,0.),(.039,.016,.389),GOLD,.002)
        m.frame(.011,-.045,.0,w-.062,.359,.009,.014,GOLD,.002)
        print_line(m,letter,.011,-.067,.119,w-.076,.039,PAPER,1)
        for i in [-1,0,1]:
            m.box((.013,-.059,-.093+.016*i),(w*.566-.017*i,.004,.007),PAPER)
        ring(m,.007,-.058,.02,.043,.006,GOLD,14)
def shelves(m,w,n,kind,r):
    sw=w/n
    for j in range(n):
        x=sw*(j+.5-n/2);t=sw*.684
        with basis(m,x,0.):
            if j==0 and kind==0:
                for s in (-1,1):
                    m.box((s*.433,.401,.236),(.672,.036,.198),STEEL,.004)
                    for z in [.997,1.329]:
                        m.tube((s*.131,.303,z),(s*.131,.41,z),.023,GOLD,10)
                    m.box((s*.369,.327,1.742),(.284,.018,.143),LONDON,.009)
                    print_line(m,'PUSH',s*.369,.309,1.741,.193,.062,WH,1)
                m.box((.0,.69,.081),(1.467,.52,.023),DARK,.006)
                trim_card(m,.0,.346,2.463,.77,.236,PAPER,['ENTRANCE'],GOLD,LONDON)
                continue
            # Sill at .844 behind the glass. Use the space before the books.
            m.box((0.,.719,.843),(t-.197,.413,.044),LONDON,.006)
            m.box((0.,.478,.478),(t-.331,.023,.142),LONDON,.004)
            m.box((0.,.528,1.371),(t-.147,.04,.039),GOLD,.005)
            for s in [-1.,1.]:
                m.band(s*(t/2-.092),.577,1.617,.013,1.569,GOLD,9)
                m.box((s*(t*.5-.051),.257,2.017),(.062,.038,3.676),DARK,.004)
            for z in (1.386,2.039):
                m.box((0.,.721,z),(t-.142,.389,.018),'Plate • shop',.003)
                m.box((0.,.513,z),(t-.123,.023,.026),BRASS,.002)
                m.box((0.,.617,z-.022),(t-.277,.022,.014),'White tube',.003)
            mode=(j+kind)%3
            for k in range(4):
                u=(k-1.5)*min(t*.212,.331)
                folio(m,u,1.069,.274,['LONDON','PARLIAMENT','WESTMINSTER','THE THAMES'][k],r.choice([LONDON,WINE,NAVY,DARK]))
                with basis(m,u,.737,2.054,scale=(1.42,1.42,1.42)):
                    mug(m,.0,.0,.0,[WINE,LONDON,NAVY,GOLD][k])
                    mug(m,.009,.004,.115,[LONDON,WINE,GOLD,NAVY][k])
            if mode==0:
                for k in [-1,0,1]:
                    with basis(m,k*.403,.712,1.394,scale=(.603,.657,.557)):
                        mini(m,0.,0.,0.,[LONDON,BRASS,WINE][k],k!=0)
            elif mode==1:
                for k in [-1,1]:
                    with basis(m,k*.289,.748,1.712,-.087,axis='x',scale=(.703,.76,.714)):
                        Print(m,j+k+4,r).show('skyline'if k<0 else 'sail','LONDON')
            else:
                for k in range(6):
                    u=(k-2.5)*.232
                    m.band(u,.688,1.479,.083,.173,DARK,15)
                    m.band(u,.688,1.49,.086,.089,[LONDON,WINE,PAPER][k%3],14)
                    m.band(u,.688,1.58,.088,.027,BRASS,14)
            trim_card(m,.0,.177,.443,min(1.264,t-.239),.224,GOLD,[['GIFTS','PRINTS','BOOKS'][mode]],GOLD,LONDON)
            for k in range(3):
                m.band((k-1)*.447,.717,2.613,.042,.073,IRON,10)
                m.band((k-1)*.447,.717,2.574,.031,.011,'White tube',10)
            m.box((0.,.766,2.698),(t-.142,.481,.099),DARK,.01)
def eleven(m):
    # The closed chemist's sign is occluded by an address panel.
    m.box((0.,-.753,4.15),(3.077,.082,.496),DARK,.008)
    m.frame(0.,-.803,4.15,2.809,.398,.017,.026,BRASS,.002)
    print_line(m,'11   BRIDGE STREET',0.,-.827,4.146,2.347,.149,GOLD,1)
    for s in (-1,1):
        m.box((s*.475,.536,1.543),(.91,.021,2.434),'Dull lead',.006)
        for k in range(16):
            z=.427+k*.141
            m.box((s*.476,.506,z),(.881,.033,.138),'Stone sash',.006,shade=.163)
        m.box((s*.473,.402,.197),(.842,.031,.233),DARK,.006)
    m.box((0.,.418,2.747),(.344,.071,.301),INK,.006)
    print_line(m,'11',0.,.363,2.743,.211,.164,GOLD,1)
def saloon(m,x,w,j):
    with basis(m,x,0.):
        # Edwardian brass, baked tile and window inlays, warm interior window table.
        for s in (-1,1):
            u=s*w*.417
            m.box((u,-.273,1.817),(.141,.247,3.523),STONE,.013)
            for v in np.linspace(-.067,.067,4):
                m.band(u+v,-.396,1.789,.012,2.426,WHITE,6)
            for h,d,wid in [(.317,.142,.227),(.49,.083,.241),(2.917,.051,.216),(3.11,.171,.261),(3.589,.127,.299)]:
                m.box((u,-.316,h),(wid,.254,d),WHITE,.009)
            for z in [3.303,3.518]:
                ring(m,u,-.452,z,.063,.016,'Paine',14)
        if j==1:
            for s in (-1.,1.):
                m.band(.183*s,-.21,1.201,.025,.563,BRASS,9)
                for z in [.96,1.436]:
                    m.tube((s*.183,-.228,z),(s*.183,.188,z),.023,BRASS,7)
                m.box((s*.513,-.113,.236),(.879,.096,.286),DARK,.006)
            m.box((0.,.341,.096),(1.774,.628,.039),INK,.004)
        else:
            m.box((.0,.781,.543),(1.847,.699,.046),BROWN,.012)
            m.box((.0,.817,.612),(1.682,.635,.183),'Bordeaux',.034)
            m.box((.0,1.084,.956),(1.702,.146,.562),'Burgundy',.036)
            for n in range(6):
                m.box(((n-2.5)*.274,1.006,.957),(.263,.069,.523),WINE,.027)
            m.band(.0,.516,.564,.066,.937,'Cast',12)
            m.band(.0,.516,1.014,.346,.062,BROWN,27)
            m.band(.0,.516,1.021,.35,.023,GOLD,27)
            for k in [-1,1]:
                m.band(k*.172,.478,1.054,.073,.009,WINE,13)
                m.band(k*.172,.478,1.146,.03,.173,'Sherry',13,.048)
                m.band(k*.172,.478,1.232,.048,.027,'Ivory',13,.04)
            glass(m,0.,.615,1.047,LONDON)
            booklet(m,.0,.317,1.047,.211,'MENU',GOLD,BROWN)
            for s in [-1,1]:
                m.box((s*w*.357,-.14,1.639),(.046,.037,1.819),BRASS,.003)
                for k in range(5):
                    u=s*w*.31;z=.858+k*.342
                    m.box((u,-.153,z),(.096,.011,.096),GOLD,.005,rotate(pi/4,'y'))
                    m.box((u,-.161,z),(.061,.011,.061),'By the glass',.004,rotate(pi/4,'y'))
            for z in [.738,2.523]:
                m.box((0.,-.131,z),(w*.723,.029,.027),BRASS,.003)
            print_line(m,'ST STEPHEN’S',0.,-.161,2.293,1.451,.124,BRASS,1)
        m.box((0.,-.137,2.716),(w*.829,.249,.139),BROWN,.007)
        for k in range(7):
            m.box(((k-3)*.304,-.173,3.257),(.037,.054,.859),BROWN,.004)
        m.box((0.,-.237,3.694),(w*.942,.268,.081),STONE,.009)
def tavern(m,w,n):
    for j in range(n):saloon(m,w/n*(j+.5-n/2),w/n,j)
    # Photograph C174384180, etched letters in light stone above the pub glazing.
    m.box((0.,-.742,4.142),(w-.054,.123,.526),STONE,.011)
    for z in [3.874,4.421]:
        m.box((0.,-.772,z),(w,.182,.043),WHITE,.005)
        for k in range(43):m.box((((k+.5)/43-.5)*w,-.824,z+.043),(.083,.106,.046),'Paine')
    print_line(m,'ST STEPHEN’S TAVERN',0.,-.817,4.143,5.962,.261,BROWN,1)
def build():
    p=Package('Herald',certified([174384180],REGISTER));r=Random(530228);cameras=[]
    for dx,dy,theta,w,n,kind in SECTIONS:
        origin=RL+rotate(A,'z')@np.array([dx,dy,0.]);a=A+theta
        m=Module()
        if kind in (0,3):shelves(m,w,n,kind,r)
        if kind==1:eleven(m)
        if kind==2:tavern(m,w,n)
        if not m.p:continue
        g=shift(m.block(),origin,a)
        g['p'][:,2]+=grade(g['p'])
        label=['12 Bridge Street','11 Bridge Street','Saint Stephen’s Tavern','Parliament Street'][kind]
        attach(p,g,np.zeros(3),.0,label,'Street',False)
        for j in range(n):
            u=w/n*(j+.5-n/2)
            if kind!=1:
                h=type('Room',(),dict(name=label,p=origin,a=a))()
                dz=grade(origin+rotate(a,'z')@np.array([u,.512,0.]))
                z=2.713 if kind==2 else 2.622
                spot(p,h,u,.576,z+dz,u,.782,1.139+dz,140 if kind!=2 else 179,44,(1.,.806,.561),name='arcade')
            for px,y,d,fov in [(u-.321,-1.791,1.419,64),(u+1.343,-3.629,2.086,77)]:
                co=origin+rotate(a,'z')@np.array([px,y,0.]);dz=grade(co)
                cameras.append(view(origin,a,(px,y,1.681+dz),(u,.414,d+grade(origin)),1810+len(cameras),fov))
        cameras.append(view(origin,a,(2.148,-7.292,1.684+grade(origin)),(0.,-.611,3.491+grade(origin)),1810+len(cameras),79))
    csv_view(cameras,'ParliamentDoors')
    p.notes.append(dict(displayBays=9,shop='12 Bridge Street confirmed by UK Parliament.',tavern='10 Bridge Street. Stone treatment based on the return face in Aug 2025.',address11='Former Boots. Current tenant not established. Covered obsolete sign in the first-edition package only, with a neutral number panel.'))
    p.save()
if __name__=='__main__':build()
