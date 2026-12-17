import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Small display vestibules visible from the public pavement. No implied visitor access."""
from ornament import *
from passages import framed_print
DARK='Black bronze'
FELT='Tarred iron'
PLAIN='Limestone grey'
OIL='Old oak.001'
BRONZED='Tarnished copper'
def lantern(m,x,y,h,bar,drop):
    m.band(x,y,h-.5*drop,.007,drop,bar,7)
    m.band(x,y,h-.022,.089,.044,bar,12)
    b=h-drop
    orb(m,x,y,b,.084,.084,.166,'Lamp globe',11,8)
    for a in range(4):
        u=.098*cos(.5*pi*a);v=.098*sin(.5*pi*a)
        m.tube((x+u,y+v,b-.142),(x+u,y+v,b+.146),.008,bar,6)
    lathe(m,x,y,[(.034,b-.198),(.129,b-.138),(.128,b-.122)],bar,8)
    lathe(m,x,y,[(.128,b+.122),(.129,b+.147),(.017,b+.231)],bar,8)

def darkpanels(m,x,width):
    n=max(4,round(width/.155))
    for j in range(n):
        m.box((x+width*((j+.5)/n-.5),.0,1.177),(width/n-.007,.112,2.553),OIL,.006,shade=.016*(j%4))
    for z in [.126,.923,2.178]:m.box((x,-.079,z),(width,.078,.056),DARK,.004)
    for j in range(4):
        x0=x+(j-1.5)*.238*width
        for k in range(4):m.tube((x0,-.013,.389+k*.462),(x0,-.076,.389+k*.462),.016,'Dull lead',8)
def brass(m,x,y,z,offset,step):
    for c in range(2):
        u=x+(c*2-1)*offset
        m.band(u,y,z+.421,.013,.753,step,11)
        for d in [.111,.748]:m.tube((u,y,z+d),(u,y+.107,z+d),.012,step,9)
def foyer(m,half,b,top,design):
    h=top-b
    dx=[1.847,2.162,2.496][design]
    mat=['Portland','Brick','Limestone grey'][design]
    trim=[BRONZED,FELT,'Steel band'][design]
    floor=['Granite','Reveals','Concrete flags'][design]
    tone=['Old oak','Black label','Marine'][design]
    # The back wall sits over a metre behind the glass so the reveal changes in parallax.
    with basis(m,0,0,b):
        m.box((0,dx*.5-.246,-.063),(2*half+.116,dx+.572,.127),floor,.004)
        m.box((0,dx*.5-.191,h+.057),(2*half+.287,dx+.711,.177),'Ivory'if design!=1 else DARK,.003)
        m.box((0,dx+.045,h*.5),(2*half+.274,.128,h+.137),mat)
        for j in range(1,6):
            y=-.382+j*(dx+.389)/6
            m.box((0,y,.003),(2*half,.011,.007),'Limestone grey' if design!=1 else 'Lead drop')
        m.box((0,.135,.007),(half*1.569,1.217,.012),['Bordeaux','Tarred iron','Marine'][design],.004)
        for s in [-1.,1.]:
            x=s*(half+.046)
            m.box((x,dx*.5-.231,h*.496),(.146,dx+.61,h+.071),mat)
            for k in [0,1]:
                ht=.639 if k else .182
                m.box((s*(half-.042),dx*.5-.177,ht),(.08,dx+.441,.051),trim,.009)
            m.box((s*1.721,dx-.018,h*.486),(.12,.178,h),tone,.011)
            m.box((s*1.71,dx-.164,h*.811),(.222,.185,.041),'Interior light',.006)
            if design==0:
                with basis(m,x-.071*s,.61,0,ang=-pi*.5*s):framed_print(m,0,-.002,1.319,.762,.927,'Old gilt',3 if s<0 else 2)
                for j in [.052,.86,1.837]:
                    m.box((s*1.384,dx-.082,j),(.538,.136,.051),BRONZED,.007)
                for j in range(3):m.box((s*1.391,dx-.112,.693+.366*j),(.315,.07,.237),'West End door green',.007)
                lantern(m,s*1.276,.608,h,trim,.313)
            elif design==1:
                with basis(m,s*1.441,dx-.064,0):darkpanels(m,0,1.05)
                for k in range(6):m.box((s*(1.16+.136*k),1.136,1.032),(.029,.029,2.281),FELT,.003)
                for k in range(3):
                    x1=s*(1.538+.171*k)
                    m.band(x1,.794,.352,.054,.688,'Old oak',11)
                    with m.coat('be4316'):m.band(x1,.794,.721,.056,.171,'Lamp globe',11)
                lantern(m,s*1.319,.331,h,trim,.216)
            else:
                m.box((s*1.371,dx-.714,.491),(1.102,.665,.971),tone,.014)
                m.box((s*1.378,dx-.779,1.04),(1.134,.78,.113),'Dressed',.014)
                for k in range(4):m.box((s*1.37,dx-1.055,.273+.158*k),(.952,.038,.018),'Steel band',.004)
                m.box((s*1.377,dx-.687,1.155),(.084,.076,.334),DARK,.008)
                m.box((s*1.377,dx-.735,1.375),(.423,.083,.29),DARK,.014)
                m.box((s*1.377,dx-.783,1.375),(.377,.009,.251),'Post blue',.005)
                for k in range(4):m.box((s*1.377,dx-.798,1.342+.038*k),(.319-.047*k,.012,.018),'Interior light')
                m.box((s*1.307,.79,h-.063),(.047,2.122,.056),'Interior light',.006)
        if design==0:
            m.box((0,dx-.037,1.031),(2.169,.123,2.077),'Old oak.001')
            for s in (-1.,1.):
                x=s*.513
                for z,ht in [(.361,.389),(1.354,1.361)]:
                    rim(m,x,dx-.141,z,.777,ht,.044,.059,trim)
                    m.box((x,dx-.11,z),(.701,.026,ht-.059),'Tenancy'if z>1 else 'Teak')
                m.box((x,dx-.208,1.801),(.467,.059,.025),'Interior light',.003)
            brass(m,0,dx-.287,.607,.097,trim)
            m.box((0,dx-.035,2.085),(2.322,.275,.133),trim,.011)
            words(m,'COUNTY HALL',0,dx-.237,1.461,1.347,.12,IV,0)
        elif design==1:
            m.box((0,dx-.227,1.007),(1.871,.437,2.084),FELT)
            for j in range(7):
                m.box((0,dx-.466,.167+j*.241),(1.791,.073,.025),'Old oak',.002)
            m.box((0,dx-.536,1.411),(1.552,.134,.567),'Old oak.001',.032)
            words(m,'THE DUNGEON',0,dx-.613,1.453,1.264,.124,'Lantern red',0)
            for i in range(2):m.box((0,.637+.758*i,h-.059),(.721,.089,.113),'Interior light',.009)
        else:
            m.box((0,dx-.106,1.354),(3.899,.189,2.453),NAVY,.004)
            m.box((0,dx-.216,1.914),(2.969,.036,.594),'Post blue',.006)
            words(m,'T I C K E T S',0,dx-.251,1.947,1.569,.179,IV)
            for j in [-1.,1.]:
                m.box((1.108*j,dx-.253,1.859),(.462,.039,.145),'Civic cream',.006)
                words(m,'01' if j<0 else '02',j*1.104,dx-.293,1.847,.29,.095,NAVY)
    # Individual lock stiles, glazing beads, metal kick plates and closing mechanisms.
    for k in range(4):
        x=(k-1.5)*half*.5
        wd=half*.5-.048
        rim(m,x,-.477,(b+top)*.5,wd,h-.054,.031,.079,trim)
        m.box((x,-.495,b+.167),(wd-.018,.043,.226 if design==1 else .083),tone,.006)
        m.box((x,-.533,top-.139),(.193,.061,.051),trim,.007)
        if design!=2:
            for z in [b+.323,top-.325]:m.band(x+wd*.46,-.526,z,.014,.123,trim,8)
        if design==1:
            for j in range(4):m.tube((x+(j-1.5)*.193,-.531,b+.211),(x+(j-1.5)*.193,-.548,b+.211),.017,'Dull lead',8)
        if design==2:
            m.box((x,-.519,b+1.022),(wd,.01,.049),'Dove',.003)
            m.box((x,-.512,b+2.158),(wd,.014,.047),'Steel',.002)
