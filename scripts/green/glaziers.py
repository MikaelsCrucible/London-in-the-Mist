import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Queen's Walk. Portland plinths, vent grilles, aquatic glazing and display cases."""
from pavilions import *

def plinth(m,x,colour,z,span,vent):
    # Continuous granite, a splayed coping, iron vents and softer worn joints.
    for j in range(2):
        for k in range(3):
            with m.coat(colour):
                m.box((x+span*(k-1)/3,-.395,z*.25*(1+2*j)),(span/3-.006,.183,z*.5-.008),SILL if j==0 else ASH,.008,shade=.017*((k+2*j)%4))
    m.box((x,-.382,.087),(span,.281,.179),SILL,.012)
    m.box((x,-.371,z+.059),(span+.003,.358,.117),'Dressed',.009)
    m.box((x,-.391,z-.002),(span,.291,.052),'Limestone grey',.008)
    if vent:
        m.box((x,-.492,.814),(.793,.026,.294),'Inky',.006)
        rim(m,x,-.515,.814,.837,.326,.025,.038,'Dull lead')
        for j in range(15):
            u=x+(j-7)*.049
            m.box((u,-.511,.814),(.018,.033,.283),BRONZE,.003)
        for j in range(3):m.box((x,-.532,.814+(j-1)*.087),(.797,.019,.009),'Tarred iron')
    for k in (0,1):
        u=x+span*(.379*k-.379)
        m.box((u,-.553,z+.054),(.007,.009,.088),'Limestone grey')
def south_glazing(w):
    h=COUNTY.child('South windows',-.16,35.52,angle=-pi*.5)
    m=Surface();n=Module()
    for j in [2,3,4,5,6,-2,-3,-4,-5,-6]:
        x=j*4.1225
        plinth(m,x,'999694' if j%3 else 'a19d99',1.196,4.122,j in [2,-3,5,-6])
        if j>0:continue
        # New painted liners set inside a pale timber surround. Horizontal bars sit
        # on the weather side of the artwork and the reflections.
        with basis(m,x,0,2.733):
            aquatic(m,0,-.296,0,1.675,2.361,179-j,'SEA LIFE' if j==-5 else '')
            pane(m,0,-.34,0,1.686,2.369)
            rim(m,0,-.362,0,1.804,2.456,.065,.134,'Cill white')
            for i in range(3):
                u=(i-1)*.421
                m.box((u,-.367,0),(.036,.052,2.329),'Dressed',.003)
            for i in range(4):
                v=(i-1.5)*.467
                m.box((0,-.372,v),(1.687,.052,.044 if i==2 else .029),'Dressed',.003)
            for s in [-1.,1.]:
                m.box((s*.226,-.411,-.214),(.094,.043,.016),CHAMP,.003)
        for u in [-1.414,1.417]:
            for k in range(6):
                m.box((x+u,-.147,1.537+.486*k),(.792,.135,.457),ASH,.006,shade=.012*((j+k)%4))
        # Small pairs of projecting iron rosettes.
        if j in [-5,-3]:
            wall_light(m,x+1.592,-.198,3.642)
            warm(w.p,h,x+1.592,-.668,3.51,(x+1.611,-.284,1.182),18,52)
    for s in (-1,1):n.box((s*4.1225*4,-.318,.608),(20.603,.364,1.241),'Portland')
    w.add(h,m,n)
    w.cameras += [h.view(6525,(-13.696,-5.674,1.662),(-18.435,-.357,2.237),86)]
def thicket(m,seed):
    # Botanical relief with a cut-paper skyline on a green ground. No character art.
    r=Random(700+seed)
    m.box((0,0,0),(1.896,.027,1.924),'English green')
    for i in range(10):
        with m.coat(['34432c','34492a','35522b','455d2e','576d35','657c38','758d3f','8c9b57','94a36c','abaf7e'][i]):
            m.box((0,-.019,(i-4.5)*.192),(1.884,.013,.1924),'Enamel')
    with m.coat('e2c77a'):disk(m,.29 if seed%2 else -.29,-.031,.362,.278,.278,'Enamel',33)
    for i in range(9):
        u=(i-4)*.19
        z=r.uniform(-.287,.231)
        with m.coat('29432f'):
            m.box((u,-.037,z-.33),(.175,.011,.656),'Enamel')
            pierce(m,[(u-.103,z-.011),(u+.103,z-.011),(u+.02,z+r.uniform(.085,.328))],-.049,.01,'Enamel')
        for v in [.049,.126]:
            m.box((u-.047,-.056,z-v),(.027,.006,.041),'Ochre')
    for s in [-1.,1.]:
        for j in range(22):
            x=r.uniform(.665,.913)*s;z=r.uniform(-.811,.815)
            with basis(m,x,-.063-j*.001,z,r.uniform(-.88,.909),axis='y'):
                with m.coat(r.choice(['1e3629','2f4730','3d5927','243923','647339'])):
                    disk(m,0,0,0,r.uniform(.053,.152),r.uniform(.037,.084),'Enamel',12)
    with m.coat('334426'):m.box((0,-.094,-.369),(1.561,.016,.506),'Enamel',.007)
    for text,z,wd,ht in [("SHREK'S",-.268,1.237,.16),('ADVENTURE!',-.473,1.31,.129),('L O N D O N',-.767,.732,.062)]:
        words(m,text,0,-.124,z,wd,ht,'Civic cream',0)

def playbill(m,i):
    # Staff announcements, theatre and dining boards behind laminated glass.
    bg,edge,title,sub,base=[
        ('192d36',CHAMP,"GILLRAY'S",'S T E A K H O U S E','&   B A R'),
        ('45212c',CHAMP,'COUNTY HALL','T H E A T R E','S O U T H   B A N K'),
        ('1b3035','Dull lead','COUNTY HALL','T H E    L I B R A R Y','A F T E R N O O N   T E A')][i]
    with m.coat(bg):m.box((0,0,0),(1.381,.089,1.874),'Enamel',.01)
    rim(m,0,-.063,0,1.332,1.814,.022,.021,edge)
    for u in [-.609,.609]:
        for z in [-.814,.814]:disk(m,u,-.081,z,.017,.017,CHAMP,9)
    for t,z,wd,ht in [(title,.536,1.16,.147),(sub,.333,1.064,.068),(base,.161,.923,.046)]:
        words(m,t,0,-.092,z,wd,ht,IV if z>.4 else CHAMP,0)
    for k in range(2):
        m.box(((k-.5)*.539,-.064,-.36),(.487,.018,.784),'Civic cream',.005)
        for j in range(13):
            wd=.318 if j%4 else .201
            m.box(((k-.5)*.539,-.079,-.041-j*.052),(wd-.007*((j+k)%3),.008,.011 if j%4 else .016),BRONZE if j%4 else 'Blood red')
    pane(m,0,-.121,0,1.357,1.83)
def showcase(m,j):
    # Slim bronze returns to the windows and unlit reveal shadow.
    for s in [-1.,1.]:
        m.box((s*1.172,-.418,1.649),(.092,.183,2.271),BRONZE,.009)
        m.box((s*1.122,-.516,1.649),(.019,.031,2.213),CHAMP,.002)
    m.box((0,-.318,1.676),(2.281,.102,2.33),'Inky',.003)
    m.box((0,-.433,2.784),(2.415,.311,.076),'Tarred iron',.006)
    m.box((0,-.522,2.741),(1.704,.074,.022),'Interior light',.003)
    if abs(j) in [1,2] and j!=2:
        with basis(m,0,-.417,1.677):thicket(m,j)
    elif j in (2,4,-4):
        # Full stone piers instead of shop displays beneath constant black windows.
        for i in range(5):
            m.box((0,-.438,.77+i*.44),(2.23,.131,.431),ASH,.004,shade=.012*(i%3))
        with basis(m,0,-.581,1.672):playbill(m,{2:0,4:1,-4:2}[j])
    else:
        for s in [-1.,1.]:
            m.box((s*.534,-.407,1.713),(1.053,.03,2.17),'Dark glass')
            rim(m,s*.531,-.506,1.68,1.064,2.184,.073,.133,BRONZE)
            m.box((s*.537,-.513,1.138),(1.027,.136,.083),BRONZE,.006)
            m.box((s*.151,-.621,1.448),(.056,.084,.45),'Steel',.013)
            for k in [-1,1]:
                m.tube((.153*s,-.56,1.443+k*.162),(.153*s,-.64,1.443+k*.162),.019,CHAMP,9)
        words(m,'THE QUEEN’S WALK',0,-.502,2.228,1.634,.092,'Civic cream')
    if abs(j)<3 and j!=2:pane(m,0,-.571,1.66,2.205,2.122)
    m.box((0,-.469,.481),(2.541,.357,.159),'Dressed',.008)
    for i in range(14):
        u=(i-6.5)*.142
        m.box((u,-.453,.283),(.099,.13,.136),'Tarred iron',.004)
def centre(w):
    h=HATCH.child('County Hall riverside displays')
    m=Surface()
    for s in [-1.,1.]:
        for j in range(4):
            x=s*(10.82+j*3.612)
            with basis(m,x,0,0):showcase(m,int(s*(j+1)))
            if j>0:
                u=x-1.814*s
                for k in range(6):m.box((u,-.231,.264+k*.515),(.886,.428,.505),ASH if k else SILL,.008)
            warm(w.p,h,x,-.665,2.709,(x,-.442,1.39),19,67,(1.,.913,.791))
    w.add(h,m)
    w.cameras += [h.view(6526,(-18.061,-4.365,1.673),(-10.891,-.239,1.796),81),h.view(6527,(19.737,-5.497,1.62),(14.1,-.321,1.843),83)]
def build(w):
    south_glazing(w);centre(w)
    w.p.notes.append('Reworked windows on the river walk. Illustrated designs, lettering and notice interiors are invented layout studies based on the adjacent real venues, not an assertion of the current poster contents.')
