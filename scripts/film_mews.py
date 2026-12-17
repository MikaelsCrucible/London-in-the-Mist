"""Close detail for the original, measured brick mews. Street elevations
are read in the same orientation as their source. No extrapolation of an
address plaque from one house to another."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_sashes import *
from mixed_type import print_line
from row_joinery import clip,C,I,S,J,B,M,E,P,PAINT
from shapely.geometry import Polygon
from planters import bouquet
REFS_M=['https://www.english-heritage.org.uk/visit/blue-plaques/winifred-atwell/',
        'https://commons.wikimedia.org/wiki/File:WINIFRED_ATWELL_-_18_Bourdon_Street_Mayfair_W1K_3PJ.jpg']
IRON='West End door black'
BRICK='Brick red'
def roundel(m,x,y,z):
    # A single memorial at 18. Concentric fired ceramic rings, rim lettering,
    # small brass fixings. The measured sign diameter is approximate.
    for j,(r,d,c)in enumerate([(.258,.026,I),(.252,.02,C),(.244,.014,'Paifang blue')]):
        m.tube((x,y-d,z),(x,y+.003,z),r,c,68)
        y-=d
    for size,offset in [(.219,-.016),(.233,-.011)]:
        m.arc(x,y+offset,z,size,size,0.,2*pi,.0026,C,58,5)
    for zz,s,w,h in [(.176,'ENGLISH HERITAGE',.192,.013),(.105,'WINIFRED',.325,.045),(.051,'ATWELL',.302,.048),(.002,'d. 1983',.115,.026),(-.047,'Pianist, entertainer',.356,.024),(-.084,'and entrepreneur',.306,.023),(-.133,'lived here',.179,.027)]:
        print_line(m,s,x,y-.004,z+zz,w,h,'Porcelain',0,38)
    m.tube((x,y-.009,z-.183),(x,y+.002,z-.183),.013,'Porcelain',16)
    for q in [.0,pi]:
        m.tube((x+.226*cos(q),y-.009,z),(x+.226*cos(q),y+.002,z),.0043,M,7)
def downpipe(m,x,y,b,t):
    h=t-b
    m.band(x,y,(b+t)*.5,.0607,h,IRON,12)
    for z in np.arange(b+.34,t-.2,1.487):
        for dz,r,a in [(.0,.073,.111),(.059,.079,.013),(-.051,.077,.013)]:
            m.band(x,y,z+dz,r,a,IRON,10)
        m.box((x,y+.014,z-.117),(.219,.054,.047),I,.006)
        for dx in [-.087,.087]:m.tube((x+dx,y-.025,z-.117),(x+dx,y+.009,z-.117),.012,B,6)
    for z,r,h0,top in [(t-.052,.078,.148,.162),(t+.06,.193,.089,.219),(t+.127,.237,.039,.237)]:
        m.band(x,y,z,r,h0,I,8,top)
    m.box((x,y,t+.085),(.456,.328,.128),I,.016)
    m.box((x,y-.173,t+.077),(.198,.028,.094),B,.008)
    for s in (-1,1):
        for j in [-1,0,1]:m.box((x+s*.157+j*.018,y-.171,t+.072),(.007,.032,.084),B,.001)
def pad(m,x,z,r,h,y,ma):
    for dy,dd,rr,c in [(.008,.031,r,I),(-.012,.023,r*.78,ma)]:
        m.tube((x,y+dy,z),(x,y+dy-dd,z),rr,c,9)
def carriage(m,finish,x0=0.,w=1.976,poster=False):
    # Pair of timber leaves fitted inside the measured existing reveal.
    # Regular 3 x 3 lites in the upper part of each leaf.
    y=-.267
    m.box((x0,y+.045,1.334),(w+.023,.084,2.575),I,.008)
    for s in (-1,1):
        x=x0+s*w*.25;wid=w*.5-.011
        for dx in (-wid*.5+.043,wid*.5-.043):
            m.box((x+dx,y,1.334),(.084,.069,2.554),finish,.008)
        for z,h in [(.153,.166),(1.615,.126),(2.547,.128)]:
            m.box((x,y,z),(wid,.061,h),finish,.006)
        for j in range(8):
            a=(wid-.163)*.125
            m.box((x+(j-3.5)*a,y,.897),(a-.004,.029,1.343),finish,.004,shade=(j%3)*.031)
        m.panel(x,y-.013,2.083,wid-.125,.84,'Office',21)
        if finish==IRON:
            m.box((x,y-.021,2.083),(wid-.129,.007,.824),'Dark glass')
        for j in [-1,1]:
            m.box((x+j*(wid-.158)/6,y-.023,2.085),(.018,.036,.864),I,.003)
            m.box((x,y-.023,2.085+j*.139),(wid-.151,.036,.019),I,.003)
        for z in [.199,2.56]:
            x1=x0+s*(w/2-.056)
            m.band(x1,y-.031,z,.022,.154,B,10)
            m.box((x1-.231*s,y-.045,z),(.458,.034,.04),I,.005)
            for dx in [.042,.133,.299,.411]:pad(m,x1-dx*s,z,.009,.023,y-.06,B)
            prism_xz(m,Polygon([(x1-.392*s,z-.02),(x1-.452*s,z-.031),(x1-.518*s,z),(x1-.452*s,z+.031),(x1-.392*s,z+.02)]),y-.068,.016,I)
        a=x0+.074*s
        for z in [1.258,1.382]:pad(m,a,z,.025,.017,y-.029,'Bronze')
        for j in range(8):
            q=pi*j/8;k=pi*(j+1)/8
            m.tube((a,y-.046-.046*sin(q),1.32+.062*cos(q)),(a,y-.046-.046*sin(k),1.32+.062*cos(k)),.0095,'Old gilt',7)
    pad(m,x0-.08,1.152,.023,.022,y-.036,M)
    m.box((x0,y-.044,1.04),(.205,.053,.081),I,.014)
    if poster:
        xc=x0+.52*w/2
        m.box((xc,y-.041,1.158),(.458,.038,.264),C,.004)
        for z,word,wi in [(1.214,'NO PARKING',.365),(1.146,'These Garages',.351),(1.098,'in constant use',.356)]:
            print_line(m,word,xc,y-.064,z,wi,.032,'Maroon',1)
        m.box((xc,y-.036,1.347),(.077,.093,.096),'Nickel',.009)
        pad(m,xc,1.347,.024,.019,y-.082,I)
    for s in (-1,1):
        m.box((x0+s*(w/2+.016),y+.013,1.345),(.047,.083,2.577),C,.003)
def masonry(m,h,white=False):
    # A second plaster/brick skin around the existing openings.
    mat=P if white else BRICK
    for a,k in h.items:
        family=k[0]
        if family not in ('HouseSash','HouseDoor','HouseGarage'):continue
        with h.axes(m,a):
            if family=='HouseGarage':
                w,b,e=2.,-.059,2.632
            elif family=='HouseDoor':
                w,b,e=1.316,.019,2.785
            else:
                b,height,w=pane(k);e=b+height+(.437 if k[4]=='arch' else .0)
            outer=(W-w)*.5
            for s in [-1,1]:
                clip(m,s*(W-outer)*.5,-.236,-.005,outer,H+.005,mat,.043)
            if b>.025:clip(m,0.,-.237,0.,w,b,mat,.043)
            clip(m,0.,-.237,e,w,H-e,mat,.043)
            if family=='HouseSash':
                if white:
                    m.box((0.,-.267,b-.169),(w+.086,.116,.243),P,.006)
                    m.box((0.,-.271,e-.059),(w+.352,.149,.138),I,.006)
                    for s in [-1,1]:
                        m.box((s*(w/2+.032),-.266,b+(e-b)*.5),(.097,.125,e-b),P,.006)
                else:
                    x=w/2+.01
                    apron=Polygon([(-x,b-.05),(-x+.066,b-.208),(-x+.112,b-.282),(-.31,b-.317),(-.298,b-.367),(-.176,b-.416),(-.029,b-.459),(.081,b-.449),(.206,b-.406),(.312,b-.357),(.318,b-.313),(x-.118,b-.26),(x-.067,b-.211),(x,b-.045)])
                    prism_xz(m,apron,-.363,.117,BRICK)
                    # Red sill returns around the surviving stone bed.
                    m.box((0.,-.408,b-.059),(w+.266,.047,.112),BRICK,.006)
                    for j in range(-5,6):
                        left,right=(j-.49)/5.5,(j+.49)/5.5
                        def arch(s,q):return (s*(w*.506+q*.084),e-.287-.123*s*s+q*.28)
                        prism_xz(m,Polygon([arch(left,0),arch(left,1),arch(right,1),arch(right,0)]),-.298-.002*(j%2),.078,BRICK if j else 'Beyond • Clay')
                    m.box((0.,-.272,b-.043),(W,.087,.043),BRICK,.005)
                    m.box((0.,-.269,e+.082),(W,.074,.063),BRICK,.005)
def studios(m,h,r,stats):
    n=h.record['number']
    home18=n=='18';home20=n=='20'
    masonry(m,h,home20)
    for a,k in h.family('HouseGarage'):
        with h.axes(m,a):
            # Widen the red brick pier on the left of the memorial premises.
            left=home18 and a[1]<h.door
            if left:
                clip(m,-.722,-.304,.033,.552,2.602,BRICK,.219)
                for j in range(16):
                    clip(m,-.719,-.309,.045+j*.121,.547,.01,BRICK,.021,shade=.47)
            carriage(m,IRON if home18 else (PAINT['navy'] if home20 else PAINT[k[1]]),.262 if left else .0,1.463 if left else 1.977,left)
            m.box((0.,-.324,2.735),(W,.184,.174),P,.004)
            m.box((0.,-.323,2.829),(W,.212,.046),I if home20 else BRICK,.006)
            m.box((0.,-.296,2.895),(W,.153,.097),P if home20 else BRICK,.004)
            stats['fittedCarriagePairs']+=1
    if home18:
        # The west pier projects beyond the old survey's unbroken header.
        # Align the widened masonry, hopper and plaque on the new face so
        # there is no stone moulding through the middle of the inscription.
        clip(m,.426,-.459,h.base-.118,.916,3.793,BRICK,.341)
        clip(m,.426,-.47,h.base+3.676,.944,.067,BRICK,.311,.004)
        clip(m,.128,-.455,h.base+3.737,.254,2.751,BRICK,.262)
        clip(m,.426,-.468,h.base+1.747,.909,.058,BRICK,.192,.003)
        downpipe(m,.141,-.547,h.base-.054,h.base+6.37)
        roundel(m,.582,-.466,h.base+3.208);stats['bluePlaques']+=1
        # Paired straps flanking the dormer.
        for s in [-1,1]:
            a=h.width*.5+s*1.54
            for side in [-1,1]:
                for up in [-1,1]:
                    m.arc(a+side*.106,-.337,h.top+up*.137,.104,.085,-pi*.5,pi*1.18,.016,I,15,6)
                m.box((a,-.34,h.top),(.031,.062,.592),B,.004)
    if home20:
        downpipe(m,h.width-.155,-.354,h.base,h.base+6.387)
        # The transom below already carries this address.
    if not home20:
        # Conceal the grey cement strings at the top of the brick gable.
        m.box((h.width*.5,-.281,h.top-.228),(h.width-.06,.179,.184),BRICK,.015)
        m.box((h.width*.5,-.318,h.top-.307),(h.width-.075,.169,.059),'Beyond • Clay',.005)
def box_flowers(m,r,w,y,z,v):
    k=.196
    m.box((.0,y,z),(w,.244,.174),I,.011)
    for dz,extra in [(-.073,.021),(.061,.037),(.092,.017)]:
        m.box((.0,y,z+dz),(w+extra,.247+extra,.021),B,.004)
    for s in [-1,1]:
        x=s*w*.309
        m.box((x,y+.054,z-.101),(.031,.385,.039),I,.003)
        m.tube((x,y-.115,z-.137),(x,y+.173,z-.321),.014,I,6)
    for j in range(3):
        bouquet(m,r,((j-1)*w*.32,y-.037,z+.139),(w*.219,.163,.151),22,v,j==1)
def build():
    p=Package('Mews',source()+[{'page':a}for a in REFS_M]);stats=Counter()
    for h in index():
        if h.street not in ('Bourdon Street','Groom Place'):continue
        m=Module();r=np.random.default_rng(h.i+171)
        if h.street=='Bourdon Street':studios(m,h,r,stats)
        else:
            # The newer view is of the street, not confirmation of this house.
            for a,k in h.family('HouseSash'):
                b,dh,w=pane(k)
                if k[2]=='low':continue
                with h.axes(m,a):box_flowers(m,r,w-.057,-.456,b+.041,1);stats['mewsBoxes']+=1
        p.block(m,h.org,h.yaw,h.name,'Street',False)
    assert stats['bluePlaques']==1
    p.notes.append(dict(parts=dict(stats),interpretation='18 Bourdon and visible edge of 20 follow plaque photographs. The arch widths, iron anchors, curtains and garage layout are approximate. Other street details are period studies, not field verification of each house.'))
    print(dict(stats));p.save()
if __name__=='__main__':build()
