"""Wardour Street. The food is real geometry designed to be viewed through
the actual shopfronts. Display cases, working counters and entrances align
with the parent mesh. Table settings and menus are not current price lists."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_trade import *
from planters import leaves,unit
from east_wardour import cup
from wardour import tart
SOURCES=['https://chinatown.co.uk/en/brands/'+s+'/'for s in ('chinatown-bakery','cafe-tpt','four-seasons','bunsik','pochawa-grill','noodle-and-beer')]
SOURCES+=['https://www.noodleandbeer.com/restaurants/chinatown','https://www.bunsik.co.uk/locations/chinatown']
def disk(m,x,y,z,rr,h,ma,tilt=0.):
    m.tube((x,y,z),(x,y-.007,z),rr,ma,17)
def coils(m,x,y,z,r,n=3):
    m.band(x,y,z+.027,.133,.054,'Old oak',20,.142)
    for step in range(n):
        h=z+.068*step
        m.band(x,y,h+.034,.14,.067,'Tangerine' if step%2 else 'Cafe gold',24)
        for dh in [.002,.057]:m.band(x,y,h+dh,.143,.009,OAK,24)
        for i in range(16):
            a=pi*i/8.
            m.band(x+.139*cos(a),y+.139*sin(a),h+.035,.003,.037,'Teak',5)
    h=z+n*.068
    m.band(x,y,h,.136,.012,CLAY,24)
    for a in (0.,1.31,2.57,3.87,5.116,6.4):
        lo=.078 if a<6.3 else .0;u=x+lo*cos(a);v=y+lo*sin(a)
        sphere(m,u,v,h+.034,.042,.039,.029,BONE,11,6)
        for j in range(7):
            q=2*pi*j/7.
            m.tube((u+.036*cos(q),v+.035*sin(q),h+.039),(u+.008*cos(q+.28),v+.008*sin(q+.28),h+.068),.008,PAPER,6,.005)
def bun(m,x,y,z,v):
    m.band(x,y,z+.019,.064,.036,'Rattan',16,.073)
    sphere(m,x,y,z+.035,.073,.063,.034,'Corn' if v else 'Rattan',16,7)
    for j in range(-2,3):
        for k in range(-2,3):
            q=j*j+k*k
            if q>5:continue
            m.box((x+j*.022,y+k*.019,z+.065-q*.0022),(.02,.017,.009),'Lemon'if v else 'Rattan',.003,rotate(.1*j,'y'))
def pandan(m,x,y,z):
    for d,mat in enumerate(('Mint',BONE,'Green candy',PAPER)):
        m.box((x,y,z+.009+d*.016),(.083,.114,.016),mat,.002)
    sphere(m,x,y,z+.075,.021,.024,.023,'Poppy',10,5)
    m.tube((x,y,z+.082),(x+.021,y-.008,z+.109),.0023,LEAF,5)
def pan(m,x,y,z,w,d,ma=STEEL):
    m.box((x,y,z),(w,d,.021),ma,.008)
    for s in (-1,1):
        m.box((x,y+s*(d*.5-.007),z+.014),(w-.014,.013,.027),ma,.005)
        m.box((x+s*(w*.5-.008),y,z+.014),(.015,d-.022,.027),ma,.005)
def bread(h,stats):
    m,x=h.m,h.w-.889
    # Case tiers in wardour.cakecase. Dark clips and bilingual cards.
    for j,(a,b,c,d)in enumerate([('菠蘿包','Pineapple buns','叉燒包','BBQ pork buns'),('蛋撻','Egg tarts','奶黃包','Custard buns'),('斑蘭蛋糕','Pandan cake','蛋撻','Egg tarts'),('奶黃包','Custard buns','菠蘿包','Pineapple buns')]):
        z=.688+j*.274
        for s,cn,en in [(-1,a,b),(1,c,d)]:
            u=x+s*.336
            m.box((u,.34,z+.012),(.285,.033,.029),STEEL,.005)
            trim_card(m,u,.312,z+.064,.216,.098,INK,[cn,en],WINE,PAPER,1)
            m.tube((u,.323,z-.048),(u,.323,z+.018),.006,INK,7)
            stats['cakeTags']+=1
    # Pastries on the real cabinet top with a discrete folded glass guard.
    for s in (-1,1):
        pan(m,x+.308*s,.62,1.808,.562,.467)
        for a in range(3):
            for b in [-1,1]:
                u=x+.308*s+(a-1)*.167;v=.619+b*.097
                if s==1 and a==0:pandan(m,u,v,1.821)
                elif s<0:
                    from film_pastry import bun as fresh
                    with basis(m,u,v,1.821,h.r.uniform(-.35,.35),scale=(1.09,1.09,1.09)):fresh(m,'tart',h.r)
                else:bun(m,u,v,1.821,b==1)
                stats['counterPastry']+=1
    for s in [-1,1]:
        m.box((x+s*.627,.644,1.921),(.024,.561,.248),STEEL,.006)
        m.box((x+s*.652,.651,1.309),(.016,.461,.691),WINE,.003)
    m.box((x,.343,1.929),(1.268,.014,.236),'Plate • shop',.003)
    m.box((x,.631,2.055),(1.305,.654,.023),'Plate • shop',.005)
    m.box((x,.326,2.055),(1.273,.029,.016),GOLD,.005)
    m.box((x,.341,2.034),(1.057,.017,.018),'Lamp globe',.003)
    trim_card(m,.306,-.214,1.284,.243,.322,INK,['唐人餅家','BAKERY','25'],WINE,PAINT)
    # Hinged pastry boxes with a window, folded returns and label strips.
    for j in range(6):
        xx=.378+j%2*.378;y=3.693
        m.box((xx,y,.913+(j//2)*.139),(.336,.28,.123),PAPER,.014)
        m.box((xx,y-.145,.929+(j//2)*.139),(.181,.012,.048),WINE,.003)
def meat(h,x,w,stats):
    m=h.m;y=.631;n=max(1,round(w/.309))
    # Brushed return, heat-panel perforations and a wooden chopping block.
    for u in np.arange(-w*.41,w*.41,.029):
        m.box((x+u,y-.246,2.168),(.014,.011,.04),INK,.002)
    m.box((x,y-.317,1.032),(w+.081,.059,.042),STEEL,.009)
    m.box((x,y-.32,1.061),(w+.052,.037,.011),INK,.004)
    for j in range(n):
        a=x+w*((j+.5)/n-.5)
        m.arc(a,y-.01,1.978,.024,.048,-pi*.37,pi*1.22,.006,STEEL,13,6)
        m.band(a,y-.01,1.923,.005,.083,STEEL,6)
        if j%3==1:continue
        # Warm reflected edge and diagonal lattice on the skin.
        with basis(m,a,y-.018,2.034,sin(j*2.94)*.395):
            for s in (-1,1):
                sphere(m,s*.063,-.027,-.277,.041,.052,.101,'Roast',13,6)
                m.tube((s*.041,-.047,-.267),(s*.093,-.042,-.405),.022,'Roast',8,.014)
                for v in range(4):
                    m.tube((s*.093,-.062,-.276-v*.016),(s*.069,-.074,-.296-v*.014),.003,'Cafe gold',5)
        pan(m,a,y-.19,1.068,w/n-.018,.194)
        for k in range(7):
            u=a+(k-3)*.026
            m.box((u,y-.182,1.105),(.031,.122,.042),'Roast',.009,rotate(.422,'y'))
            m.box((u+.008,y-.188,1.126),(.021,.107,.011),'Tangerine',.002,rotate(.422,'y'))
        stats['roastTrays']+=1
    for a in [-1,1]:
        u=x+a*w*.241
        title=['燒味','ROASTS'] if h.index==7 else ['燒鴨','ROAST DUCK']
        trim_card(m,u,.174,.836,w*.319,.154,WINE,title,WINE,C,1)
    for z in [.304,.517,.715]:m.box((x,y-.316,z),(w-.135,.043,.019),STEEL,.005)
    if h.index==7:
        coils(m,x+w*.32,.413,1.136,h.r,3)
        for j in range(6):m.band(x+.477,1.28,1.1+j*.021,.118,.033,BONE,17,.131)
    else:
        coils(m,x-.672,.397,1.137,h.r,2)
        m.band(x-.154,.38,1.171,.159,.126,'Teak',21)
        m.band(x-.154,.38,1.236,.138,.009,'Old oak',21)
    stats['steamerStacks']+=1
def teapot(m,x,y,z,colour,accent):
    with basis(m,x,y,z,.247):
        m.band(.0,.0,.011,.056,.022,colour,14,.081)
        sphere(m,0.,0.,.062,.082,.082,.061,colour,16,10)
        m.band(0.,0.,.097,.051,.034,colour,16,.052)
        m.band(0.,0.,.112,.057,.007,accent,16)
        m.band(0.,0.,.126,.054,.014,colour,16,.023)
        sphere(m,0.,0.,.145,.014,.014,.016,accent)
        m.tube((-.051,0.,.037),(-.111,0.,.081),.027,colour,10,.017)
        m.tube((-.111,0.,.081),(-.132,0.,.117),.017,colour,10,.012)
        m.arc(.077,0.,.067,.046,.042,-pi*.64,pi*.67,.008,colour,17,6)
        for j in range(8):
            a=j*pi/4
            m.tube((.08*cos(a),.08*sin(a),.047),(.081*cos(a+.13),.081*sin(a+.13),.082),.004,accent,6)
def bowl(m,x,y,z,r):
    with basis(m,x,y,z):
        for za,ra,rb,height,c in [(.009,.061,.063,.019,INK),(.038,.065,.103,.043,BONE),(.073,.103,.116,.032,BONE),(.09,.122,.121,.006,WINE)]:
            m.band(.0,.0,za,ra,height,c,22,rb)
        m.band(.0,.0,.095,.114,.006,CLAY,21)
        for j in range(4):
            q=1.309*j
            for l in range(6):
                def point(a):return (.036*cos(q)+.043*cos(q+a),.034*sin(q)+.047*sin(q+a),.101+.008*sin(q+a))
                m.tube(point(l*.9451),point((l+1)*.9451),.0031,'Corn',5)
            for _ in range(3):
                x0=r.uniform(-.061,.061);y0=r.uniform(-.055,.055)
                m.box((x0,y0,.108),(.012,.024,.009),r.choice([LEAF,'Cayenne','Garden shade']),.002,rotate(r.random()*pi,'z'))
        for d in (.033,.046):m.tube((-.124,d,.103),(.128,d+.027,.102),.004,'Teak',6,.002)
def place(m,x,y,z,meal,r):
    with basis(m,x,y,z,pi*.5):
        if meal=='grill':
            for h,b,t,ma in [(.013,.177,.022,STEEL),(.029,.165,.017,INK),(.035,.122,.008,'Burgundy')]:
                m.band(0.,.0,h,b,t,ma,22)
            for j in range(-5,6):
                u=.022*j;b=(.143*.143-u*u)**.5
                m.tube((u,-b,.051),(u,b,.051),.0034,STEEL,6)
            for i in range(4):
                t=i*pi/2.
                m.box((.081*cos(t),.081*sin(t),.061),(.053,.077,.024),CLAY,.006,rotate(t,'z'))
            for j in (-1,1):
                m.band(.212,.121*j,.018,.05,.035,STEEL,12,.062)
                m.band(.212,.121*j,.039,.051,.006,'Cayenne'if j>0 else LEAF,14)
        elif meal=='noodle':
            bowl(m,.119,-.073,.0,r)
            m.band(-.163,-.18,.091,.039,.172,'Amber glass',14,.041)
            m.band(-.163,-.18,.178,.042,.023,PAPER,14)
        else:
            teapot(m,.118,-.16,0.,MILK,'Paifang blue')
            m.band(-.164,-.155,.037,.031,.063,PAPER,14,.042)
            m.band(-.164,-.155,.066,.032,.013,CLAY,14)
        w=-.032 if meal=='grill'else .0
        for i in [0,1]:
            m.tube((-.229+w,-.121+.018*i,.008),(-.219+w,.111+.018*i,.008),.004,OAK,6,.0025)
def grill_front(m,x,y):
    # Fluted detail below the existing brushed extractors, plus a flexible
    # connector, clips and cable. The bowls below remain visible at eye level.
    for j in range(11):
        m.band(x,y,2.059+.048*j,.096,.017,'Tarnished copper',18,.101)
    for j,h in enumerate([1.455,1.659,1.689,2.607,2.651,2.694]):
        m.band(x,y,h,.209 if not j else .107,.017,STEEL,18)
    m.band(x,y,1.396,.18,.008,'Interior light',19)
    m.tube((x+.095,y,2.712),(x+.101,y-.082,1.884),.008,INK,7)
    m.box((x+.102,y-.078,1.856),(.047,.049,.073),STEEL,.008)
def dining(h,stats):
    m,w,r=h.m,h.w,h.r
    role={6:'town',7:'tpt',8:'roast',10:'noodle',11:'grill',14:'jiangsu'}[h.index]
    for s in [-1,1]:
        if w<4.484 and s==1:continue
        for j in range(3):
            x=1.092 if s<0 else w-1.092;y=1.328+j*1.735;z=.851
            if role=='jiangsu':x=(1.271 if s<0 else w-1.423);y=1.336+j*1.733;z=.889
            elif j==0 and ((role=='tpt'and s<0)or(role=='roast'and s>0)or abs(x-h.doors[0])<1.144):continue
            if role=='grill':
                grill_front(m,1.152 if s<0 else w-1.152,y)
                stats['grills']+=1
            place(m,x,y,z,role,r)
            stats['tableSettings']+=1
    # The restaurant has a shallow interior shelf at each side. Lay the
    # menus against the reveal, leaving the original glazed doorway open.
    x,y,z,menu={
        'town':(.566,-.178,1.481,['OLD TOWN','97','Rice','Noodles']),
        'tpt':(1.807,-.169,1.703,['大排檔','CAFE TPT','Hong Kong','Street food']),
        'roast':(3.621,-.149,1.363,['文興酒家','FOUR SEASONS','Roast duck','Cantonese BBQ']),
        'noodle':(.762,-.163,1.477,['NOODLE','AND BEER','Sichuan','Noodles']),
        'grill':(.48,-.177,1.459,['POCHAWA','GRILL','Korean BBQ']),
        'jiangsu':(.679,-.168,1.477,['松鶴樓','SONG HE LOU','Noodles'])}[role]
    # Menu holder attached to the shop glass with two suction fittings.
    trim_card(m,x,y,z,.364,.473,INK,menu,WINE if role!='town'else 'Old Town purple',PAPER)
    for sign in (-1,1):
        u=x+sign*.146
        m.tube((u,y+.015,z+.187),(u,.045,z+.187),.011,STEEL,7)
        m.tube((u,-.015,z+.187),(u,.006,z+.187),.029,INK,11)
def dogs(h,stats):
    m,w=h.m,h.w
    # Korean corn dogs, breaded ridges and a little zig-zag of sauce.
    x,y=1.338,.577
    m.box((x,y,.582),(1.815,.696,.41),'Bunsik lemon',.014)
    m.box((x,y,.873),(1.898,.721,.217),STEEL,.008)
    m.box((x,y,.996),(1.907,.776,.056),INK,.014)
    for i in range(6):
        a=x+(i-2.5)*.268
        pan(m,a,.57,1.033,.249,.545)
        with basis(m,a,.573,1.128,h.r.uniform(-.13,.13)):
            m.tube((0.,-.221,0.),(0.,.126,0.),.006,'Teak',7)
            m.tube((0.,-.071,0.),(0.,.114,0.),.045,'Tangerine',11,.043)
            for v in [-.071,.114]:sphere(m,.0,v,.0,.045,.044,.045,'Tangerine',11,7)
            for j in range(35):
                angle=h.r.uniform(0.,pi)
                m.box((.039*cos(angle),h.r.uniform(-.092,.122),.039*sin(angle)),(.014,.016,.014),'Cafe gold' if i%2 else 'Corn',.002)
            for j in range(10):m.tube(((-1)**j*.032,-.066+.016*j,.049),((-1)**(j+1)*.032,-.05+.016*j,.049),.0049,'Cayenne' if i%2 else MILK,6)
        stats['cornDogs']+=1
    for s in (-1,1):m.box((x+s*.926,y,1.219),(.017,.604,.412),'Plate • shop')
    m.box((x,y,1.429),(1.868,.651,.017),'Plate • shop')
    m.box((x,y-.301,1.439),(1.884,.042,.029),'Bunsik lemon',.005)
    lightbox(m,x,y-.44,.686,1.619,.218,'KOREAN CORN DOGS','Bunsik letters','Bunsik lemon','Bunsik letters')
def takeaway(h,stats):
    m=h.m;r=h.r
    if h.index==15:
        for j in range(5):
            x=.612+j*.386
            m.band(x,.476,.899,.083,.028,STEEL,13)
            m.band(x,.476,.946,.027,.096,GOLD,8)
            price(m,x,.314,.826,.241,'WAFFLE',WINE)
            for i in range(4):
                sphere(m,x+.079*cos(i*1.55),.467+.06*sin(i*1.55),1.146+r.random()*.022,.021,.021,.017,r.choice(['Tea rose','Poppy','Roast',BONE]),8,5)
        trim_card(m,2.332,-.102,1.493,.405,.367,INK,['BUBBLEWRAP','Bubble waffles'],CLAY,PAPER)
    elif h.index==16:
        # Clear lids, pearls, straws and specimen tins on the existing shelf.
        for j in range(6):
            x=.381+j*.182
            for k in range(8):
                az=k*.786
                sphere(m,x+cos(az)*.041,.412+sin(az)*.04,1.24+j%2*.011,.006,.007,.006,INK,8,4)
            m.tube((x-.016,.41,1.373),(x+.022,.41,1.548),.0079,r.choice([WINE,C,INK]),7)
        for j,s in enumerate(['烏龍茶','奶茶','手作茶']):
            trim_card(m,.466+.348*j,.238,1.084,.218,.132,INK,[s],INK,C)
        for j in range(3):
            x=2.92+j*.356
            m.box((x,.354,.816),(.204,.114,.255),OAK,.012)
            m.box((x,.287,.816),(.177,.028,.216),C,.005)
            print_line(m,'TEA',x,.268,.817,.146,.064,INK,1)
    elif h.index==17:
        for j in range(7):
            x=1.742+2.843*((j+.5)/7-.5)
            m.box((x,.723,1.062),(.179,.035,.078),C,.006)
            m.box((x,.701,1.062),(.166,.006,.053),WINE,.003)
            m.tube((x,.781,1.179),(x-.136,.592,1.233),.009,STEEL,7)
            m.band(x,.781,1.197,.037,.018,STEEL,12)
        for j in range(12):
            for x in [.627,1.04]:
                m.band(x,.942,1.201+j*.018,.086,.019,BONE,14,.111)
        trim_card(m,2.941,-.162,1.578,.473,.55,WINE,['MR WU','BUFFET','CHINATOWN'],WINE,C)
    stats['counterDressing']+=1
def build():
    homes=shops(6,12)+shops(14,17)
    p=begin('Kitchen',homes,SOURCES);stats=Counter()
    for h in homes:
        i=h.index;m=h.m
        if i in (6,7,8,10,11,14):dining(h,stats)
        if i==9:bread(h,stats)
        if i==7:meat(h,.891,1.293,stats)
        if i==8:meat(h,h.w-1.148,1.717,stats)
        if i==12:dogs(h,stats)
        if i in (15,16,17):takeaway(h,stats)
        entry(m,h.doors[0],GOLD if i in (6,9,14,15)else STEEL,
              {6:1.046,7:1.038,8:1.194,9:.997,10:1.121,11:.922,12:1.104,14:1.324,15:1.152,16:1.212,17:1.024}[i])
        stats['doorFittings']+=1
        h.commit(p)
    p.notes.append(dict(parts=dict(stats),sites=[h.name for h in homes],interpretation='Real retail frontage anchors and operator product families. Presentation, cards and food are artistic reconstructions. No live prices or claimed unpublished menus.'))
    print(dict(stats));p.save()
if __name__=='__main__':build()
