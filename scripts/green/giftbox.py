import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Souvenir shop at 23–26 Embankment Place. The red shopfittings really
are a double decker and a telephone kiosk in the reference. Miniatures rest
on two shelves with postcards and enamel badges. Narrow window boxes only."""
from marble import *
from kit import postcard
from random import Random
DOS='bd2026';TIN='d5c5a7';OB='202324';ES='ffd159';CREAM='f8e6ce';NAV='142339'
def enamel(m,x,y,z,width,height):
    vertical(m,x,y,z,width,.031,height,NAV,.006)
    with basis(m,x,y-.023,z):
        for s in [-1.,1.]:
            m.tube((-width*.47,.0,-height*.45*s),(width*.47,.0,height*.45*s),height*.057,'Vellum',7)
            m.tube((-width*.475,-.013,-height*.44*s),(width*.475,-.013,height*.44*s),height*.022,'Red cloth',6)
        vertical(m,.0,-.019,.0,width,.039,height*.247,CREAM,.002)
        vertical(m,.0,-.018,.0,width*.133,.038,height,CREAM,.002)
        vertical(m,.0,-.038,.0,width,.023,height*.157,DOS,.002)
        vertical(m,.0,-.039,.0,width*.077,.023,height,DOS,.002)
def bus(m,x,y,z,s):
    with basis(m,x,y,z,scale=(s,s,s)):
        vertical(m,.0,0.,.611,1.361,.311,.976,DOS,.046)
        for u in (-.433,.432):
            for t,r,k in [(-.127,.174,'Rubber'),(-.212,.089,'Dull lead'),(-.235,.049,'Red cloth')]:
                m.tube((u,t,.186),(u,t-.059,.186),r,k,16)
        for k in (0,1):
            for n in range(5):
                a=.243*(n-2);b=.502+.367*k
                vertical(m,a,-.164,b,.214,.027,.223,OB,.017)
                vertical(m,a,-.183,b+.045,.198,.011,.019,'947858',.003)
                for j in range(3):
                    t=a+(j-1)*.057
                    vertical(m,t,-.195,b-.052,.045,.026,.109-.008*j,[TIN,DOS,NAV,'2a4d45'][(j+k+n)%4],.004)
        vertical(m,0.,-.174,.679,1.201,.022,.103,TIN)
        sign(m,'LONDON',0.,-.19,.688,.832,.067,'a02e20',3)
        vertical(m,-.507,-.174,.276,.18,.028,.096,'1a2021')
        sign(m,'15',-.503,-.195,.273,.083,.063,'f6cc9a',1)
        for a in(-.599,.582):m.tube((a,-.15,.318),(a,-.185,.318),.029,'Lamp globe',9)
        vertical(m,.0,-.016,1.091,1.252,.316,.061,'c53734',.024)
def kiosk(m,x,y,z):
    with basis(m,x,y,z):
        vertical(m,0.,.0,.777,.553,.385,1.541,DOS,.012)
        vertical(m,0.,-.186,.779,.421,.032,1.121,'26323c',.021)
        for i in range(8):
            h=.227+i*.145
            vertical(m,0.,-.205,h,.438,.044,.023,DOS,.004)
            for u in range(3):
                vertical(m,(u-1)*.135,-.204,h+.063,.099,.017,.082,('283548','847151','c4936a')[(u+i)%3])
        for u in [-.067,.067]:vertical(m,u,-.208,.715,.018,.026,1.04,DOS)
        vertical(m,0.,-.204,1.387,.441,.038,.103,'f0e1c0')
        sign(m,'TELEPHONE',0.,-.227,1.387,.387,.047,NAV,1)
        vertical(m,0.,.0,1.507,.593,.431,.063,'961420',.012)
        with m.coat(DOS):
            pierce(m,[(-.301,1.536),(.301,1.536),(.221,1.626),(.01,1.677),(-.205,1.635)],-.222,.444,T)
        sign(m,'LONDON',0.,-.228,1.594,.194,.036,TIN,3)
def package(m,pos,chip,scale=1.):
    x,y,z=pos
    with basis(m,x,y,z,scale=(scale,scale,scale)):
        vertical(m,.0,.0,.067,.117,.116,.132,chip,.007)
        vertical(m,.0,-.001,.122,.126,.124,.029,'dbc595',.005)
        vertical(m,.0,-.063,.068,.02,.009,.138,CREAM,.001)
def gifts(m,c):
    g=Random(23722+c)
    # Rear shelves are visible through the transom and partly between displays.
    for i in range(4):
        u=(i-1.5)*.604
        for j in range(5):
            z=.401+.361*j
            m.box((u,1.332,z),(.593,.319,.033),'Waxed wood',.004)
            for k in range(4):
                code=(c*3+j+2*i+k)%5
                x=u+(k-1.5)*.133
                shade=g.choice([DOS,TIN,NAV,'2c6057','d99024','a23727'])
                package(m,(x,1.233,z+.024),shade,g.uniform(.811,1.042))
                if not code:package(m,(x,1.233,z+.166),TIN,.74)
            if j%2:vertical(m,u,1.169,z,.401,.017,.046,'d3c6a2')
    if c==3:
        bus(m,-.285,.543,.341,1.219)
        kiosk(m,.968,.472,.241)
        vertical(m,.0,.714,.136,2.499,1.118,.277,'884136',.014)
        enamel(m,-1.07,.332,.791,.438,.497)
    elif c==2:
        for x,z in [(-.989,.368),(.832,.46)]:
            vertical(m,x,.391,.223,.491,.382,.399,NAV)
            for i in range(9):
                a=x+.194*cos(i*2.311)
                with basis(m,a,.347,z+.146*i,ang=.11*sin(i*3.24)):enamel(m,0.,0.,0.,.316,.177)
        bus(m,-.261,1.082,.008,.647)
        vertical(m,.231,1.114,1.6,1.154,.323,.413,'ae573b')
        sign(m,'GIFTS',.214,.943,1.621,1.,.219,CREAM,3)
    elif c==1:
        enamel(m,0.,.893,1.602,1.534,.661)
        # The two red silhouettes are separate scale models, set on a timber stepped plinth.
        for j in range(3):
            vertical(m,.0,.528+.194*j,.224+.114*j,2.322,.266,.411+.18*j,'805a37')
            for k in range(6):
                bus(m,(k-2.5)*.356,.409+j*.203,.441+.21*j,.216)
    else:
        for i in range(3):
            x=(i-1)*.769
            for j in range(4):
                z=.353+j*.418
                m.box((x,.381,z),(.721,.366,.028),'Black bronze',.004)
                for k in range(4):
                    q= x+(k-1.5)*.168
                    r=['Marine','Marine','Vellum','Bordeaux','Cayenne','Corn'][g.randrange(6)]
                    postcard(m,q,.302,z+.161,.146,.272,r,'Corn','Red cloth',g)
                m.tube((x-.358,.23,z+.057),(x+.358,.23,z+.057),.009,'Old gilt',7)
def giftname(m,c):
    vertical(m,0.,-.111,3.057,2.597,.067,.356,'241e25',.019)
    if c in (0,2):
        sign(m,'GIFT BOX BRITAIN',-.0,-.152,3.051,2.445,.206,'e7d9be',1)
    else:
        with m.coat('c99d47'):
            pierce(m,[(-.17,3.161),(-.09,3.097),(.0,3.206),(.09,3.097),(.17,3.161),(.123,3.014),(-.123,3.014)],-.17,.027,T)
        vertical(m,.0,-.149,2.98,.273,.013,.03,'ceaa50',.002)
        for x in [-.178,.0,.178]:m.tube((x,-.174,3.162 if x else 3.211),(x,-.183,3.162 if x else 3.211),.018,'Old gilt',9)
