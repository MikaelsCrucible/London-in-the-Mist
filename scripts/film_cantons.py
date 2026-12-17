"""Small enamel inlays for the moving drum in Swiss Court. Shapes are
original low relief studies at a 1.48 m radius. Not an official armorial.
The Schaffhausen/Appenzell/Luzern/Uri/Liechtenstein sequence is visible in
C192948486. Order on the reverse is inferred, not a claim of exact survey."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_trade import *
from shapely.geometry import Polygon,box
from carillon import cross,turn,BASE as BASE_HEIGHT,RADIUS
R='Fire engine red';Y='Sunflower gloss';K='West End door black';W='Ivory lacquer';B='Traffic blue';G='English green'
CRESTS=[
 [('Schaffhausen',Y,'ram')],
 [('Appenzell',W,'bear'),('St. Gallen',G,'reeds')],
 [('Luzern',W,'splitB'),('Obwalden',R,'keyW')],
 [('Uri',Y,'bull'),('Nidwalden',R,'keys')],
 [('Liechtenstein',Y,'splitR')],
 [('Zürich',W,'zurich'),('Zug',W,'band')],
 [('Bern',R,'bern'),('Fribourg',K,'splitW')],
 [('Glarus',R,'pilgrim'),('Schwyz',R,'swiss')],
 [('Genève',Y,'geneva')],
 [('Basel',W,'crook'),('Basel-Land',W,'staff')],
 [('Solothurn',R,'splitW'),('Tessin',R,'tessin')],
 [('Valais',W,'valais')],
 [('Neuchâtel',G,'neuchatel'),('Jura',W,'jura')],
 [('Schaffhausen',Y,'ram')],
 [('Graubünden',W,'grisons')],
 [('Thurgau',G,'thurgau'),('Vaud',W,'vaud')]
]
# Twenty-six cantons, plus the princely shield. Represent the two Appenzell
# cantons as separate coats, replacing the small placeholder on the rear face.
CRESTS[13]=[('Appenzell AR',W,'bearAR'),('Aargau',K,'aargau')]
def badge(m,x,z,w,h,colour,kind):
    y=-RADIUS-.012
    with basis(m,x,0.,z,scale=(w,1.,h)):
        base=Polygon([(-.5,.5),(.5,.5),(.5,-.117),(.453,-.315),(.305,-.446),(.0,-.548),(-.305,-.446),(-.453,-.315),(-.5,-.117)])
        def layer(shape,material,off):
            q=shape.intersection(base)
            if q.is_empty:return
            for p in getattr(q,'geoms',[q]):
                if p.geom_type=='Polygon' and p.area>.0001:prism_xz(m,p,y-off*.003,.004,material)
        def rect(cx,cz,s,t,ma,i=1):layer(box(cx-s*.5,cz-t*.5,cx+s*.5,cz+t*.5),ma,i)
        def motif(pts,col,i=1):layer(Polygon(pts),col,i)
        def plus(x,z,h,c):
            rect(x,z,h*.28,h,c,2);rect(x,z,h,h*.28,c,2)
        def star(xx,zz,d,c):
            motif([(xx+sin(t*pi/5)*d*(.477 if t%2 else 1.),zz+cos(t*pi/5)*d*(.477 if t%2 else 1.))for t in range(10)],c,3)
        def key(x,c,rev=False):
            rect(x,-.017,.068,.566,c,3);rect(x-.084,.197,.149,.192,c,3)
            m.arc(x,y-.013,-.279,.116,.114,0,2*pi,.038,c,14,6)
            if rev:rect(x+.087,.197,.151,.192,c,3)
        def beast(c):
            motif([(-.41,.297),(-.261,.36),(-.171,.463),(.041,.345),(.089,.209),(.257,.09),(.244,-.139),(.405,-.313),(.228,-.322),(.061,-.144),(-.16,-.301),(-.343,-.291),(-.236,-.184),(-.089,-.054),(-.136,.097),(-.345,.023),(-.413,.066),(-.236,.148),(-.134,.219),(-.32,.198)],c,3)
            rect(-.356,.198,.124,.036,R,4)
            m.arc(.206,y-.011,.157,.14,.112,-.47*pi,.817*pi,.022,c,14,6)
        prism_xz(m,base,y,.032,colour)
        if kind.startswith('split'):rect(0.,-.255,1.,.51,{'W':W,'R':R,'B':B}[kind[-1]])
        elif kind=='swiss':plus(-.238,.253,.328,W)
        elif kind=='bull':
            motif([(-.426,.41),(-.347,.21),(-.166,.164),(-.131,.276),(.132,.276),(.166,.164),(.347,.21),(.426,.41),(.396,.066),(.242,.0),(.16,-.276),(.0,-.352),(-.16,-.276),(-.242,.0),(-.396,.066)],K)
            m.arc(.0,y-.011,-.305,.082,.109,pi*.896,pi*2.095,.022,R,11,5)
            for x in [-.11,.11]:rect(x,.088,.037,.032,W,3)
        elif kind in ('bear','bearAR','ram','bern'):
            if kind=='bern':motif([(-.5,.48),(-.04,.5),(.5,-.025),(.5,-.41),(.191,-.42),(-.5,.152)],Y)
            beast(K)
            if kind=='ram':m.arc(-.034,y-.011,.271,.154,.131,.01,pi*1.54,.033,K,16,6)
            if kind=='bearAR':
                for s,txt in [(-1,'V'),(1,'R')]:print_line(m,txt,s*.348,y-.017,-.112,.144,.147,R,1)
        elif kind in ('keyW','keys'):
            if kind=='keyW':rect(0.,-.268,1.,.536,W)
            key(.0,R if kind=='keyW'else W,kind=='keys')
            if kind=='keyW':rect(.0,.129,.058,.281,W,4);rect(-.088,.187,.142,.189,W,4)
        elif kind=='band':rect(.0,.093,1.,.263,B)
        elif kind=='zurich':motif([(-.5,.5),(-.5,-.59),(.51,-.519)],B)
        elif kind in ('staff','crook'):
            c=R if kind=='staff'else K
            rect(.041,-.045,.121,.464,c)
            m.arc(-.079,y-.012,.235,.153,.158,-pi*.131,pi*1.54,.047,c,16,6)
            rect(.04,-.259,.473,.079,c,2)
            rect(.04,-.167,.304,.088,c,2)
        elif kind=='geneva':
            rect(.263,.0,.526,1.13,R);key(.261,Y)
            for z0 in [-.197,-.078,.006,.093,.18]:
                motif([(-.051,z0+.121),(-.443,z0+.016),(-.05,z0-.017)],K,2)
        elif kind=='jura':
            for j in range(4):rect(.25,.444-.24*j,.5,.11,R)
            rect(-.21,.0,.062,.691,R);m.arc(-.26,y-.011,.24,.105,.104,-.21*pi,pi*1.299,.043,R,14,6)
        elif kind=='valais':
            rect(.257,.0,.514,1.137,R)
            for j in range(4):
                for s in [-1,1]:star(s*.284,.342-.223*j,.072,W if s>0 else R)
            for j in range(5):star(.0,.432-.199*j,.067,R if j%2 else W)
        elif kind=='aargau':
            rect(.25,.0,.5,1.12,B)
            for t in [.13,.0,-.13]:rect(-.25,t,.5,.061,W,2)
            for u,v in [(.123,.123),(.375,.123),(.25,-.144)]:star(u,v,.096,W)
        elif kind=='neuchatel':
            rect(0.,.0,.356,1.1,W);rect(.327,.0,.348,1.1,R)
            plus(.334,.316,.236,W)
        elif kind=='vaud':
            rect(0.,-.258,1.,.525,G)
            print_line(m,'LIBERTE',0.,y-.011,.312,.661,.105,K,1)
            print_line(m,'PATRIE',0.,y-.011,.145,.486,.103,K,1)
        elif kind=='thurgau':
            motif([(-.51,.512),(.5,.517),(.499,-.55)],W)
            for x0,z0 in [(-.198,-.102),(.207,.269)]:star(x0,z0,.202,Y)
        elif kind=='grisons':
            rect(-.243,.379,.495,.267,K,2);rect(.254,.247,.49,.501,B)
            plus(.243,.239,.348,Y);rect(.0,-.203,.236,.269,K)
        elif kind=='tessin':rect(.25,0.,.5,1.14,B)
        elif kind=='reeds':
            for dx in range(-2,3):rect(dx*.044,.0,.037,.729,W)
            rect(.2,.197,.179,.218,W)
        elif kind=='pilgrim':
            rect(.0,.0,.211,.613,K);rect(.0,.104,.459,.158,K)
            rect(.211,.206,.065,.213,Y,2);rect(.0,.341,.153,.126,W,2)
def cylinder():
    m=Module()
    for r,z,h,ma in [(RADIUS,.496,.903,W),(RADIUS,.0,.084,IRON),(RADIUS,.987,.125,R),(RADIUS,1.244,.407,R)]:
        turn(m,0.,0.,.0,[(r-.01,z-h*.5),(r,z-h*.5+.008),(r,z+h*.5-.008),(r-.01,z+h*.5)],ma,112)
    m.band(0.,0.,-.039,1.441,.104,IRON,76)
    for k in range(10):
        a=k*.2*pi;x=1.071*cos(a);y=1.071*sin(a)
        m.band(x,y,-.089,.087,.039,STEEL,12)
        m.band(x,y,-.111,.057,.022,'White tube',13)
    for side in [0.,pi]:
        with basis(m,ang=side):
            badge(m,.0,.487,.434,.537,R,'')
            cross(m,-1.508,.487,.314,W)
            print_line(m,'SWITZERLAND',0.,-1.51,.127,.34,.038,INK,1)
    assert sum(map(len,CRESTS))==27
    for i,panel in enumerate(CRESTS):
        # Two national emblems occupy the front and back. Leave a real gap
        # beside each crest, including the last station on either semicircle.
        gap=.362
        pitch=(pi-2.*gap)/7.
        assert RADIUS*sin(gap)>.434*.5+.311*.5+.07 and 2*RADIUS*sin(pitch*.5)>.479
        a=pi*(i//8)+gap+(i%8)*pitch
        with basis(m,ang=a):
            for k,(name,colour,model)in enumerate(panel):
                solo=len(panel)==1
                badge(m,0.,.498 if solo else .684-.382*k,.311 if solo else .249,.354 if solo else .283,colour,model)
                label={'Appenzell AR':'Appenzell AR','Appenzell':'Appenzell IR'}.get(name,name)
                # Mount the legend on a facet of the red frieze.
                m.box((0.,-1.479,1.296-k*.139),(.472,.027,.133),R)
                print_line(m,label,0.,-1.501,1.293-k*.139,.446,.057,W,1,36)
            for z0 in [.092,1.382]:
                m.tube((-.224,-RADIUS,z0),(-.224,-1.502,z0),.009,STEEL,7)
    return m
