"""Additional details on the two multi-street Chinatown sites, Whitehall
and Spring Gardens. The fascia belongs to the base shop, never place a
duplicate nameboard. Conditional shots cover both sides of each corner."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_trade import *
from film_kitchen import teapot,coils,pan,pandan,tart,bun
from planters import bouquet
from equipment import decanter
BR='Bronze'
def rim(m,x,y,z,r=.044,glass='Plate • shop'):
    # Solid beer, a separate thin rim and the head inside the glass.
    m.band(x,y,z+.012,r*.689,.024,STEEL,15,r*.674)
    m.band(x,y,z+.089,r*.67,.143,glass,18,r*1.071)
    m.band(x,y,z+.071,r*.648,.097,'Amber glass',15,r*.904)
    m.band(x,y,z+.13,r*.934,.027,PAPER,16,r*.988)
    m.band(x,y,z+.164,r*1.06,.004,STEEL,18)
def place(m,x,y,z,turn):
    with basis(m,x,y,z,turn):
        m.box((0.,0.,.004),(.128,.128,.007),C,.003)
        m.band(.0,.0,.009,.054,.003,'Lantern red',13)
        rim(m,.0,.0,.008)
def little_sister(h,p,stats):
    for side in (0,1,2):
        def plate(m,w):
            r=np.random.default_rng(144+side)
            # Pendant foliage on the strip already under the first-floor bays.
            for x in np.linspace(.226,w-.226,max(2,round(w/.531))):
                bouquet(m,r,(x,-.436,4.075),(.273,.208,.19),39,int(r.integers(0,3)),r.random()<.573)
            if side==1:
                filigree(m,.158,-.447,1.454)
                filigree(m,w-.158,-.447,1.454)
                m.box((w*.5,-.294,.062),(.877,.287,.034),'Stone sash',.007)
                m.box((w*.5,-.304,.083),(.823,.225,.013),IRON,.006)
                for i in range(12):m.box((w*.5+.061*(i-5.5),-.308,.091),(.008,.196,.006),BR,.001)
                return
            for j,x in enumerate([1.178,3.58]if not side else[1.097,2.931,8.321]):
                y=(-.722 if j==0 else -.716)if side==0 else -.761
                if j<2:place(m,x-.227,y,.748,1.46*j)
                if j!=1:place(m,x+.201,y-.065,.748,.467)
                with basis(m,x,y+.159,.756,.125-j*.157):
                    m.box((0.,0.,.084),(.121,.026,.157),OAK,.003)
                    trim_card(m,0.,-.013,.091,.109,.146,INK,["Waxy's",'Lisle Street'],WINE,PAPER,0)
                    m.box((0.,0.,.015),(.142,.084,.025),INK,.004)
                stats['pubTables']+=1
            for j in np.arange(.427,w-.193,.447):m.band(j,-.302,3.008,.022,.067,'Interior light',9)
        h.corner(p,side,plate)
def gerrard(h,p,stats):
    # Cut the four frontages at their surveyed returns. The Wardour fascias
    # carry a different division from the main entrance on Gerrard Street.
    for j in (1,3,5):
        def plate(m,w):
            if j==1:
                for x in (1.442,2.431):
                    for i in range(3):
                        m.box((x,.304,1.603+i*.243),(.536,.197,.013),GOLD,.002)
                        for s in [-1,1]:m.band(x+s*.215,.284,1.555+i*.241,.013,.166,GOLD,7)
                    m.band(x,.276,2.037,.024,1.037,GOLD,7)
                    m.band(x,.276,1.961,.131,.036,'Lantern red',13)
                for x in [.41,3.236]:filigree(m,x,-.271,2.231,GOLD)
            else:
                for k,x in enumerate([1.078,3.226]if j==3 else[3.167,5.445]):
                    m.box((x,.769,.422),(1.374,.736,.741),'Table green',.013)
                    m.box((x,.759,.828),(1.454,.775,.078),PAPER,.017)
                    teapot(m,x+.424,.581,.876,MILK,GOLD)
                    coils(m,x-.36,.781,.877,h.r,2 if k else 3)
                    m.band(x-.125,.474,.918,.037,.084,MILK,16,.048)
                    m.band(x-.125,.474,.958,.042,.012,CLAY,16)
                    for a in range(4):
                        m.band(x+.115,.641,.892+a*.02,.114,.012,BONE,16,.123)
                    m.box((x,.613,.214),(1.139,.084,.049),BR,.005)
                    stats['teaTables']+=1
                if j==3:
                    for s in (-1,1):
                        catch(m,5.927+s*1.133,-.34,1.051,GOLD)
                        m.band(5.927+s*1.133,-.349,1.466,.022,.721,GOLD,9)
                        m.band(5.927+s*1.133,-.349,1.865,.056,.091,BR,12,.01)
            for i in range(2):
                x=(.194 if not i else w-.172)
                m.box((x,-.316,3.896),(.136,.137,.189),'Old gilt',.018)
                m.band(x,-.326,3.897,.105,.047,'Bordeaux',8)
        h.corner(p,j,plate)
def urn_rail(m,r,x,y,z,w,height=.185):
    m.box((x,y,z),(w,.271,height),IRON,.014)
    for dz in [-.067,.069]:
        m.box((x,y-.133,z+dz),(w+.039,.052,.027),INK,.006)
    for xx in np.linspace(x-w*.46,x+w*.46,max(2,round(w/.585))):
        m.box((xx,y-.151,z),(.043,.058,height+.018),INK,.005)
        m.tube((xx,y-.084,z-.086),(xx,y+.186,z-.261),.018,IRON,7)
    for xx in np.linspace(x-w*.42,x+w*.42,max(2,round(w/.387))):
        bouquet(m,r,(xx,y-.044,z+.156),(.237,.217,.159),25,int(r.integers(0,3)),r.random()<.44)
def guard(m,h,stats):
    w=h.w;r=np.random.default_rng(71942)
    pitch=(w-(.876 if h.index==0 else 1.83))/(5 if not h.index else 4)
    edge=.438 if h.index==0 else .915
    for j in range(5 if not h.index else 4):
        x=edge+(j+.5)*pitch
        d=pitch-(.663 if not h.index else .627)
        door=j in ((0,4) if not h.index else (1,3))
        if not door and h.index==0:
            for dx in np.linspace(-.58,.58,4):
                bouquet(m,r,(x+dx,-.526,1.814),(.245,.196,.185),28,1,dx<-.392)
            stats['planters']+=1
        if not door:
            # Cable at the centre of the arch, with a small reflector cap.
            m.band(x,.76,3.698,.006,.951,IRON,7)
            m.band(x,.76,3.205,.097,.094,BR,12,.036)
            m.band(x,.76,3.097,.051,.149,'Lamp globe',12,.078)
            m.band(x,.76,3.022,.069,.024,BR,11)
        elif (not h.index or j==1):
            # Very shallow applied kick bars on the existing first stone.
            for z in (.473,.861):
                for q in (-1,1):
                    m.box((x+q*d*.239,.071,z),(d*.371,.122,.034),GOLD,.004)
            for q in [-1,1]:
                filigree(m,x+q*(d*.5+.165),-.406,2.062,BR)
        for k in range(1,10):
            a=pi*k/10
            x0=x+cos(a)*(d*.5+.115)
            m.tube((x0,-.331,4.063+sin(a)*(d*.5+.144)),(x0,-.363,4.063+sin(a)*(d*.5+.144)),.018,'Dressed',7)
        stats['archedReturns']+=1
def silver(m,h,stats):
    w=h.w
    rng=np.random.default_rng(694727)
    # Four vertical breaks in the single OSM parcel. The right hand section
    # is the deep red projecting bay at 33. Do not block either entrance.
    for a,b,d,z in [(.18,3.991,.521,5.338),(4.221,7.991,.442,4.335),(8.211,11.543,.529,4.338),(11.743,w-.201,.536,5.358)]:
        urn_rail(m,rng,(a+b)*.5,-d,z,b-a);stats['plantRails']+=1
    for x in [2.072,13.578]:
        for s in [-1,1]:
            xx=x+s*1.263
            m.box((xx,-.327,2.492),(.174,.122,.066),INK,.013)
            m.band(xx,-.365,2.444,.033,.092,'Interior light',9)
        for i in range(5):
            m.box((x,-.22+.033*i,.087),(1.52,.016,.017),IRON,.004)
    for x in (5.117,7.103,9.239,10.916):
        m.box((x,.754,.724),(.883,.427,.864),OAK,.017)
        m.box((x,.749,1.173),(.946,.517,.072),'Walnut',.008)
        for k in range(5):
            decanter(m,x+(k-2)*.136,.742,1.216,.078,.269+.04*(k%2),k*.271,['Pine glass','Amber glass','Ruby glass'][k%3],PAPER,GOLD)
        for s in [-1,1]:m.band(x+s*.361,.517,1.276,.012,.164,BR,7)
        m.tube((x-.367,.517,1.322),(x+.367,.517,1.322),.012,BR,7)
        stats['bottleShelves']+=1
def miniature(m,x,y,z,kind):
    # Souvenir miniatures. Wheel rims, grille, two rows of glass and
    # destination board on the bus. Distinct base and clock faces on the tower.
    red='Post red';navy='London blue'
    with basis(m,x,y,z):
        if kind==0:
            for height,d,w,t,ma in [(.019,.096,.097,.038,'Stone'),(.108,.073,.073,.149,'Lime'),(.196,.087,.087,.034,'Stone sash'),(.237,.084,.084,.071,'Lime'),(.274,.098,.098,.021,BR)]:
                m.box((0.,0.,height),(w,d,t),ma,.002)
            m.band(.0,.0,.321,.061,.086,'English green',4,.018)
            m.band(.0,.0,.387,.012,.063,GOLD,7,.002)
            for j in range(4):
                with basis(m,ang=j*pi/2):
                    m.tube((.0,-.04,.238),(.0,-.047,.238),.033,GOLD,16)
                    m.tube((.0,-.047,.238),(.0,-.05,.238),.028,C,16)
                    m.tube((.0,-.052,.238),(-.009,-.052,.226),.0019,INK,5)
                    m.tube((.0,-.052,.238),(.017,-.052,.253),.0019,INK,5)
                    for i in (-1,1):m.box((i*.021,-.037,.112),(.008,.011,.113),BR,.001)
        else:
            m.box((0.,.0,.088),(.248,.106,.139),red,.009)
            for s in [-1,1]:
                for z0 in [.078,.131]:
                    for i in range(6):
                        m.box(((i-2.5)*.039,s*.053,z0),(.032,.006,.031),navy,.001)
                for xx in [-.078,.078]:
                    m.tube((xx,s*.037,.026),(xx,s*.061,.026),.024,INK,11)
                    m.tube((xx,s*.061,.026),(xx,s*.062,.026),.012,STEEL,10)
                m.box((s*.123,.0,.083),(.003,.093,.04),INK,.001)
                m.box((s*.123,.0,.132),(.003,.093,.034),navy,.001)
            m.box((.0,-.058,.104),(.173,.006,.021),MILK,.001)
            print_line(m,'LONDON',.0,-.063,.104,.13,.017,WINE,1)
def gifts(m,w,stats):
    for x,n in [(.951,3),(3.936,2)]:
        # A shallow shelf inside the original reveal. Preserve both doorways.
        width=.314*n
        for z in [.661,1.19]:
            m.box((x,.177,z),(width,.176,.021),'Old oak',.004)
            m.box((x,.081,z),(width+.019,.026,.021),GOLD,.003)
            for j in range(n):
                pos=x+.302*(j-(n-1)*.5)
                miniature(m,pos,.17,z+.012,0 if (j+int(z))%2 else 1)
                stats['miniatures']+=1
        for s in (-1,1):m.box((x+s*width*.5,.174,.882),(.021,.181,.966),BR,.005)
        trim_card(m,x,.062,.51,width-.062,.181,INK,['LONDON','Souvenirs'],WINE,PAPER,0)
    for u in (.228,w-.172):catch(m,u,-.209,1.441,STEEL)
def serving(m,x,y,z,ornate=True):
    for j in range(3):
        r=.127-j*.019
        m.band(x,y,z+.016+j*.123,r-.016,.013,BONE,21,r)
        m.band(x,y,z+.024+j*.123,r,.004,GOLD,21)
        for i in range(3 if j<2 else 2):
            a=i*pi*(.6666 if j<2 else 1.)
            u=x+r*.49*cos(a);v=y+r*.49*sin(a)
            if j==1:
                with basis(m,u,v,z+.031+j*.123,a,scale=(.56,.55,.61)):pandan(m,0.,0.,0.)
            elif j==2:
                sphere(m,u,v,z+.053+j*.123,.024,.024,.027,'Poppy',9,6)
                m.band(u,v,z+.04+j*.123,.029,.012,'Tea rose',12)
            else:
                m.band(u,v,z+.037,.044,.029,'Cafe gold',14)
                m.band(u,v,z+.054,.042,.017,'Vellum',13)
                sphere(m,u+.006,v,z+.072,.031,.03,.013,'Ruby glass',10,5)
    m.band(x,y,z+.17,.006,.327,GOLD,7)
    m.arc(x,y,z+.361,.032,.032,.0,2*pi,.005,GOLD,14,6)
def concert(m,h,stats):
    cx=(h.w+3.354)*.5
    for s in (-1,1):
        # Side plates and afternoon tea on the existing round tables. Preserve
        # the candle at each centre and the seating aisle under the canopy.
        for xx,yy in [(2.573,1.141),(2.341,2.882),(1.191,2.079)]:
            x=cx+s*xx
            serving(m,x,yy+.219,.835)
            teapot(m,x,yy-.225,.836,BONE,GOLD);stats['afternoonTea']+=1
        for dx in [-1,1]:
            x=cx+2.143*s+dx*.15
            m.band(x,-.842,.859,.069,.009,BR,14)
            m.band(x,-.842,.91,.052,.091,BONE,17,.063)
            m.band(x,-.842,.958,.057,.009,'Roast',16)
            m.band(x,-.842,.964,.042,.007,'Cafe gold',16)
        m.box((cx+3.284*s,-.828,3.273),(.041,.881,.033),BR,.004,rotate(.142,'x'))
        m.box((cx+3.284*s,-1.479,3.16),(.041,.567,.026),GOLD,.004,rotate(-.148,'x'))
    m.box((1.675,-.287,2.65),(1.261,.052,.013),GOLD,.002)
    catch(m,.494,-.286,1.309,BR)
def dark_oak(m,stats):
    for x in [.21,1.412,3.488,4.778]:
        filigree(m,x,-.346,1.83,BR)
    for j,x in enumerate([1.771,2.485,3.176]):
        m.box((x,.152,1.072),(.634,.411,.086),'Walnut',.011)
        m.box((x,.069,1.113),(.637,.221,.013),BR,.003)
        for k in (-1,0,1):
            decanter(m,x+.119*k,.087,1.121,.081,.286+.019*(j+k),.153*k,['Amber glass','Pine glass','Ruby glass'][j],C,BR)
        stats['oakWineDisplays']+=1
    place(m,2.274,1.363,.829,.101)
    place(m,2.683,1.442,.829,-.193)
    # Bright metal hinges and deep oak return at 39.
    for z in [.363,1.141,2.06]:
        m.band(4.542,-.228,z,.017,.164,BR,9)
        m.box((4.491,-.211,z),(.142,.035,.053),BR,.003)
def build():
    homes=shops(0,5)+shops(13,13)+shops(18,18)
    stats=Counter();p=begin('Inns',homes)
    for h in homes:
        m=h.m
        if h.index in (0,1):guard(m,h,stats)
        if h.index==2:silver(m,h,stats)
        if h.index==3:gifts(m,h.w,stats)
        if h.index==4:dark_oak(m,stats)
        if h.index==5:concert(m,h,stats)
        if h.index==13:little_sister(h,p,stats);continue
        if h.index==18:gerrard(h,p,stats);continue
        h.commit(p)
    p.notes.append(dict(sites=[h.name for h in homes],parts=dict(stats),interpretation='The corner leases are treated across multiple survey edges. Ironwork details, glassware, arrangement of shelves, seasonal foliage and table service are inferred. Original shop and licence references in the source ledger.'))
    print(dict(stats));p.save()
if __name__=='__main__':build()
