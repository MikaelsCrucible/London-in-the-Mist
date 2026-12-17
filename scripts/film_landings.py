"""River cafe and entertaining quay. Local z is the relevant survey deck
in both cases. No change to the physics meshes of the wet steps or mooring."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_trade import *
from film_kitchen import pan
from equipment import decanter
from planters import bouquet
from shapely.geometry import Polygon
def glass(m,x,y,z,tint):
    m.band(x,y,z+.004,.036,.008,STEEL,12)
    m.band(x,y,z+.046,.004,.079,STEEL,7)
    m.band(x,y,z+.108,.017,.062,tint,15,.04)
    m.band(x,y,z+.146,.04,.032,'Plate • shop',15,.036)
    m.band(x,y,z+.164,.037,.0035,STEEL,14,.04)
def flask(m,x,y,z):
    m.band(x,y,z+.151,.046,.296,STEEL,16,.058)
    m.band(x,y,z+.301,.057,.019,INK,16)
    m.band(x,y,z+.329,.051,.048,'Tarred iron',16,.034)
    m.arc(x+.069,y,z+.236,.036,.084,-pi*.622,pi*.618,.009,INK,16,6)
def wedges(m,x,y,z,n=4):
    with basis(m,x,y,z):
        for j in range(n):
            with basis(m,(j-(n-1)/2.)*.073,0.,0.,pi*.5):
                for k,ma in enumerate([PAPER,LEAF,'Tea rose','Tea rose',C]):
                    width=.014 if k in (0,4)else .011
                    poly=Polygon([(-.081,.0),(.081,.0),(.065,.107)])
                    prism_xz(m,poly,(k-2.5)*.0127,width,ma)
                m.box((.015,.0,.013),(.134,.091,.023),'Tangerine',.002)
def lambeth(h,stats):
    m=h.m
    # Use the back half of the kiosk counter behind the cups already present.
    for j in range(3):
        x=3.858+j*.389
        pan(m,x,.334,1.029,.377,.197)
        wedges(m,x,.328,1.043)
        for s in [-1,1]:m.band(x+s*.159,.398,1.185,.008,.363,STEEL,7)
        stats['sandwiches']+=4
    m.box((4.253,.225,1.353),(1.205,.449,.023),'Plate • shop',.005)
    m.box((4.253,.205,1.332),(1.199,.035,.02),STEEL,.004)
    for j in range(3):
        x=6.491+j*.113
        m.band(x,.047,1.246,.042,.422,'White',13,.052)
        for k in range(13):m.band(x,.047,1.083+.031*k,.045+k*.0011,.008,PAPER,13)
        m.band(x,.047,1.492,.053,.011,INK,14)
    for j in range(2):
        flask(m,5.087+j*.154,.112,1.015)
    m.box((5.692,-.168,1.012),(.837,.031,.024),GOLD,.003)
    trim_card(m,4.243,-.19,.779,.431,.133,INK,['Sandwiches'],'London blue',PAPER,0)
    low_vent(m,6.247,-.038,.277,.683,INK)
    for j in range(4):
        x=3.783+j*.844
        m.box((x,.052,1.853),(.563,.063,.039),INK,.003)
        m.box((x,-.002,1.854),(.537,.03,.013),'Interior light',.002)
    # The five existing limestone steps have their own real collision.
    # Non-slip inlays are flush. Keep the open leaf and ramp clear.
    for k in range(5):
        y=-1.832-.328*(5.-k-.5);z=(k-4)*(.878/5.)
        for l in [.063,.088]:
            m.box((2.885,y-l,z+.002),(4.021,.012,.004),'Aberdeen granite',.001)
        for a in (1.091,2.296,3.516,4.661):
            m.band(a,y-.097,z+.004,.009,.006,BRASS,8)
    for x in [.247,5.199]:
        for s in (-1,1):
            m.box((x+s*.221,-1.961,.377),(.054,.026,.423),'Quayside blue',.004)
            for z in (.214,.494):m.tube((x+s*.221,-1.958,z),(x+s*.221,-1.991,z),.013,'Nickel',7)
    for i in range(2):
        for j in range(3):
            x=(2.054,3.746)[i];y=3.379+1.909*j
            m.band(x,y-.187,.927,.036,.202,'Bone china',13)
            m.band(x,y-.187,1.032,.041,.009,'London blue',13)
            for k in range(6):
                u=x+.025*cos(k*pi/3.)
                m.tube((u,y-.191,.964),(u+.016*cos(k*pi/3.),y-.183,1.152+.015*(k%3)),.0028,STEEL,5)
            stats['cafeTables']+=1
    # Brass straps and cable clips on the blue-painted public counters.
    for x in (1.028,2.034,3.335,6.883):
        for z in (.131,1.766):
            m.box((x,-.034,z),(.123,.069,.053),'Royal blue',.004)
            m.tube((x,-.048,z),(x,-.081,z),.012,BRASS,8)
BRASS='Bell metal'
def quay(h,stats):
    m=h.m
    # Dark-stained oak, individual settings and the long thin lamp bodies.
    for u in [5.396,12.731]:
        for j in range(7):
            x=u+(j-3)*.748
            for sign in (-1,1):
                y=3.793+sign*.411
                glass(m,x+.177,y-sign*.145,.874,'Claret glass')
                for k in range(3):
                    a=x-.146-.027*k
                    m.box((a,y,.878),(.012,.193,.008),STEEL,.002)
                    if k==0:
                        m.box((a,y+.082,.884),(.019,.056,.011),STEEL,.003)
                    elif k==1:
                        for dx in [-.008,0.,.008]:m.box((a+dx,y+.104,.88),(.004,.063,.005),STEEL,.001)
                    else:sphere(m,a,y+.114,.882,.017,.023,.004,STEEL,9,5)
                for k in [-1,1]:
                    m.band(x+.022*k,y,.889,.042,.011,PAINT,17)
                m.box((x,y-.016,.895),(.082,.103,.009),PAPER,.002)
                m.box((x,y,.901),(.102,.019,.006),GOLD,.001)
                stats['places']+=1
            if j%2:
                decanter(m,x,3.793,.871,.083,.304,.127,'Pine glass',C,GOLD)
                for s in [-1,1]:
                    m.band(x+s*.189,3.791,1.033,.013,.342,BRASS,11)
                    m.band(x+s*.189,3.791,1.23,.018,.203,PAPER,11)
                    m.band(x+s*.189,3.791,1.337,.012,.04,'Lamp globe',8,.002)
            else:
                r=np.random.default_rng(j+127)
                bouquet(m,r,(x,3.806,1.324),(.129,.112,.097),18,2,False)
    for j in range(12):
        x=35.119+j*.997
        m.box((x,2.86,1.194),(.628,.277,.021),INK,.007)
        for k in range(4):
            glass(m,x-.214+k*.135,2.847,1.208,'Plate • shop')
            stats['barGlasses']+=1
        for k in range(5):m.box((x+k*.07-.144,2.718,1.201),(.015,.025,.016),'Nickel',.002)
    # Service plate along the dry side of the counter, not on the gangway.
    for j in range(7):
        x=35.371+j*1.76
        m.box((x,1.818,.537),(1.698,.068,.468),'Walnut',.007)
        m.frame(x,1.771,.537,1.666,.417,.028,.046,BRASS,.003)
        low_vent(m,x,1.761,.519,.849,'Bronze')
def build():
    homes=shops(19,20);p=begin('Landings',homes)
    stats=Counter()
    for h in homes:
        (lambeth if h.index==19 else quay)(h,stats)
        h.commit(p)
    p.notes.append(dict(sites=[a.name for a in homes],parts=dict(stats),interpretation='The two deck levels and furniture anchors come from the previous river modules. Condiments, table settings, arrangement of provisions and fixings are inferred, not an observation of a specific function.'))
    print(dict(stats));p.save()
if __name__=='__main__':build()
