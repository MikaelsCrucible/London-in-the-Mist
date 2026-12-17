import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The other three entrances on the Thames: weathered brass, iron and modern enamel.
See also estuary.py for the separate SEA LIFE entrance. All print art original."""
from estuary import *
from vestibule_light import foyer

def course(m,x1,x2,deep,low=False):
    for j in range(7):
        ht=.611
        z=(j+.5)*ht
        near=deep-.026*(j==1)
        m.box(((x2+x1)*.5,near+.317,z),(abs(x2-x1),.63,ht-.014),SILL if j<2 else ASH,.007,shade=.008*((j*3+1)%5))
        if j in [1,4,6]:
            m.box(((x2+x1)*.5,near+.011,z+ht*.5-.02),(abs(x2-x1)+.017,.105,.073),ASH,.011)
        for x in np.arange(x1+.44+.674*(j%2),x2-.041,1.351):
            m.box((x,near,z),(.006,.012,ht-.051),'Reveals')
    for j in range(6):
        m.box(((x1+x2)*.5+(j-2.5)*.068,deep-.005,3.902),(.024,.012,.124),'Reveals',.002)

def wall_light(m,x,y,z):
    # A sconce with a scrolled return and cut-out rain shield.
    for i in [-1,1]:
        a=z+.142*i
        m.tube((x,y+.111,a),(x,y-.126,a),.08,BRONZE,14)
        m.tube((x,y-.129,a),(x,y-.159,a),.037,CHAMP,10)
    thread(m,[(x,y-.131,z-.153),(x,y-.246,z-.098),(x,y-.43,z+.141),(x,y-.538,z+.141)],.021,BRONZE,9)
    m.tube((x,y-.119,z+.139),(x,y-.556,z+.139),.024,BRONZE,10)
    u=y-.505
    lathe(m,x,u,[(.039,z-.175),(.082,z-.123),(.116,z+.08),(.111,z+.104)],'Lamp globe',12,smooth=True)
    lathe(m,x,u,[(.021,z+.233),(.079,z+.157),(.152,z+.118),(.162,z+.084),(.119,z+.086)],BRONZE,18)
    for i in range(4):
        a=i*pi*.5+.785
        m.tube((x+.065*cos(a),u+.065*sin(a),z-.145),(x+.127*cos(a),u+.127*sin(a),z+.104),.009,BRONZE,6)
    lathe(m,x,u,[(.02,z-.219),(.083,z-.154),(.081,z-.132)],BRONZE,14)
    orb(m,x,u,z+.242,.022,.022,.042,CHAMP,8,6)

def base_steps(m,n,width,top,front,count,run,riser,trim,rail):
    paving(m,n,width,top,front,count,run,riser,trim)
    y=(front-.335)*.5
    for u in range(6):
        m.box(((u-2.5)*width/6,y,top*.5-.02),(width/6-.002,abs(front+.335),top+.039),riser,.004,shade=.01*(u%3))
    n.box((0,y,top*.5-.02),(width,abs(front+.335),top+.039),'Portland')
    n.box((0,-.289,1.66),(4.82,.414,3.341),'Portland')
    if rail:
        for x in [-width*.5+.075,0.,width*.5-.075]:
            handrail(m,x,top,front,count,run,rail)
            m.tube((x,front+.238,top+.868),(x,-.592,top+.868),.028,rail,10)
            m.band(x,-.605,top+.433,.023,.874,rail,9)
            m.band(x,-.605,top+.042,.056,.091,rail,12)
    for i in [-1,1]:
        for j in (0,count-1):
            y=front-(j+.617)*run
            for k in range(4):m.band((width*.5-.102)*i,y-k*.017,top*(1-j/count)+.004,.006,.009,trim,6)

def fanlight(m,width,z,rise,finish):
    for j in range(13):
        u=j/6.-1
        m.tube((width*u*.39,-.479,z),(width*u,-.474,z+rise*(1.-u*u)+.013),.013,finish,7)
    thread(m,[(width*t*.675,-.482,z+rise*.58*(1.-t*t)) for t in np.linspace(-1.,1.,25)],.016,finish,8)
    for j in [-1.,1.]:
        disk(m,.491*j,-.502,z+.07,.033,.033,CHAMP,10)

def bridgehead(w):
    h=inputcut(w,0);m=Surface();n=Module()
    arch(m,2.203,2.815,.524,.571,'Window',BRONZE)
    foyer(m,2.203,.571,2.815,0)
    fanlight(m,2.205,2.824,.521,CHAMP)
    base_steps(m,n,5.972,.571,-1.692,4,.329,SILL,'Black bronze',CHAMP)
    for s in [-1.,1.]:
        x=2.459*s
        course(m,*sorted([s*2.571,s*5.419]),-.587)
        m.box((x,-.829,1.985),(.388,.697,2.969),BRONZE,.013)
        m.box((x,-1.182,1.985),(.342,.021,2.863),JET,.008)
        rim(m,x,-1.206,1.983,.315,2.821,.008,.013,CHAMP)
        with basis(m,x,-1.217,2.011,pi*.5,axis='y'):
            words(m,'COUNTY  HALL',0,0,0,2.421,.173,'New gilt',0)
        for z in [.609,.74,3.367]:
            m.box((x,-.828,z),(.409,.712,.036),CHAMP,.004)
        wall_light(m,s*3.166,-.639,3.26)
        m.box((s*3.617,-.692,1.572),(.597,.152,.718),BRONZE,.005)
        rim(m,s*3.617,-.778,1.572,.579,.696,.019,.037,CHAMP)
        for j,(t,lh) in enumerate([('COUNTY',.074),('HALL',.075),('RIVERSIDE',.039),('ENTRANCE',.039)]):
            words(m,t,s*3.617,-.803,1.769-j*.113,.458,lh,'New gilt',0)
        for j in range(4):
            x=s*(.531+j*.35)
            m.box((x,-.502,.718),(.324,.029,.111),CHAMP,.002)
        warm(w.p,h,s*.73,.024,2.603,(s*.41,1.72,1.65),84,54,(1.,.758,.491))
        warm(w.p,h,s*3.166,-1.154,3.087,(s*2.723,-.61,1.231),33,65)
    # Door kick rails, raised mitts, chequered bronze threshold.
    for i in range(4):
        x=(i-1.5)*1.101
        rim(m,x,-.503,1.69,1.046,2.137,.024,.022,BRONZE)
        m.box((x,-.504,2.221),(.974,.027,.032),CHAMP,.003)
    for j in range(27):m.box(((j-13)*.053,-.986,.574),(.031,.54,.006),'Tarred iron')
    w.add(h,m,n)
    w.cameras += [h.view(6522,(-1.36,-6.166,1.658),(0,-.5,2.253),74)]

def dungeon(w):
    h=inputcut(w,2);m=Surface();n=Module()
    assert w.isolate(h,[-3.18,-.92,4.51],[3.29,-.651,5.29],'Correct riverside entrance',remove={'e5ff68'},tiers={'Detail'})==1
    arch(m,1.987,3.133,.48,.833,'Inky',BRONZE)
    foyer(m,1.987,.833,3.133,1)
    base_steps(m,n,6.272,.833,-1.689,6,.305,'Limestone grey',BRONZE,'Tarred iron')
    # Iron grille over each half of the glazed vestibule.
    for i in range(19):
        x=(i-9)*.211
        height=.486*(1.-(x/2.)**2)
        m.box((x,-.838,3.101+height*.5),(.052,1.213,.18+height),BRONZE,.006)
        pierce(m,[(x-.039,3.145),(x+.039,3.145),(x+.039,3.001),(x,2.947),(x-.039,3.001)],-1.457,.111,BRONZE)
        m.tube((x,-1.453,3.102),(x,-1.492,3.102),.023,'Dull lead',8)
    m.box((0,-.958,3.182),(4.027,.937,.279),BRONZE,.021)
    with m.coat('211e1b'):
        pierce(m,[(-.73,3.018),(-.54,2.894),(.581,2.894),(.716,3.038),(.619,3.355),(.052,3.532),(-.514,3.422)],-1.494,.196,'Tarred iron')
    for line,z,wd,ht in [('THE LONDON',3.279,.846,.098),('DUNGEON',3.094,1.163,.183)]:
        words(m,line,0,-1.517,z,wd,ht,'Blood red',0)
        with m.coat('d8683a'):words(m,line,0,-1.529,z+.013,wd*.984,ht*.931,'Enamel',0)
    for s in (-1,1):
        course(m,*sorted((s*2.383,s*6.38)),-.629)
        wall_light(m,s*2.872,-.701,3.452)
        m.box((s*1.314,-1.487,3.112),(1.067,.029,.152),BRONZE,.006)
        words(m,'Box Office'if s<0 else 'Entrance',s*1.314,-1.511,3.114,.956,.087,IV,0)
        m.box((s*1.,-.518,1.081),(1.954,.067,.342),BRONZE,.013)
        for j in range(8):
            x=s*(.121+j*.241)
            m.tube((x,-.56,.982),(x,-.592,.982),.014,'Dull lead',8)
        x=s*4.044
        with basis(m,x,-1.197,0.,ang=-s*.12):
            m.box((0,0,1.438),(.784,.756,2.87),BRONZE,.019)
            for a in [0,pi*.5,-pi*.5,pi]:
                with basis(m,0,0,0,ang=a):
                    u=-.408
                    for z in [.15,.45,2.215,2.735]:
                        m.box((0,u,z),(.73,.021,.026),'Tarred iron',.002)
                    words(m,'THE LONDON',0,u-.025,2.593,.53,.063,'Lantern red',0)
                    words(m,'DUNGEON',0,u-.026,2.48,.657,.096,'Lantern red',0)
                    m.box((0,u,1.468),(.671,.029,1.291),'Inky',.012)
                    with m.coat('632918'):disk(m,0,u-.023,1.746,.21,.22,'Enamel',19)
                    for j in range(8):
                        t=.654*((j+.5)/8-.5)
                        ht=[.453,.542,.635,.445,.39,.42,.626,.476][j]
                        m.box((t,u-.029,1.066+ht*.5),(.079,.007,ht),BRONZE)
                        if j in [2,6]:
                            pierce(m,[(t-.043,1.065+ht),(t+.043,1.065+ht),(t,1.357+ht)],u-.033,.005,BRONZE)
                        for k in [0,1]:m.box((t+.013*(k-.5),u-.037,1.003+ht-.08*k),(.01,.006,.037),'Ochre')
                    words(m,'LONDON',0,u-.039,.938,.495,.081,'Civic cream')
                    for j in range(3):m.box((0,u-.039,.746-.061*j),(.467-j*.084,.009,.009),'Dull lead')
        n.box((x,-1.197,1.421),(.79,.805,2.901),'Portland')
        warm(w.p,h,s*.902,.063,2.938,(s*.657,1.59,1.833),53,56,(1.,.38,.169))
        warm(w.p,h,s*1.022,-1.321,2.943,(s*.89,-.398,1.663),40,58,(1.,.396,.139))
    w.add(h,m,n)
    w.cameras += [h.view(6523,(1.407,-6.378,1.651),(0,-.678,2.162),87)]

def end(w):
    h=inputcut(w,3);m=Surface();n=Module()
    arch(m,2.093,2.857,.517,.167,'London blue','Nickel')
    foyer(m,2.093,.167,2.857,2)
    base_steps(m,n,5.257,.167,-1.123,1,.355,'Dressed','Steel',None)
    with m.coat('173962'):
        pierce(m,[(-2.093,2.634),(2.093,2.634)]+[fan(t,2.093,2.85,.486)for t in np.linspace(1.,-1.,31)],-1.027,.57,NAVY)
    for k in range(3):
        thread(m,[(2.084*t,-1.041,2.831+.489*(1.-t*t)-.052*k)for t in np.linspace(-1,1,29)],.012,'Steel' if k!=1 else 'London blue',8)
    words(m,'LONDON EYE',.17,-1.082,3.037,1.791,.177,IV)
    words(m,'T I C K E T    O F F I C E',.17,-1.083,2.796,1.556,.092,IV)
    for s in [-1.,1.]:
        course(m,*sorted([s*2.467,s*(4.527 if s>0 else 5.66)]),-.602)
        for k in [0,1]:
            x=s*(1.839+.119*k)
            m.box((x,-1.024,2.71),(.091,.067,.094),'London blue',.004)
        m.box((s*2.234,-.854,1.449),(.261,.615,2.689),BRONZE,.013)
        for k in range(4):
            m.box((s*2.234,-1.171,.351+k*.645),(.224,.03,.613),'Steel band',.006)
        wall_light(m,s*2.859,-.61,3.119)
        x=s*3.191
        m.box((x,-.689,1.669),(.851,.183,1.462),BRONZE,.008)
        rim(m,x,-.805,1.669,.819,1.411,.03,.102,'Steel band')
        m.box((x,-.793,1.669),(.76,.019,1.375),NAVY)
        with basis(m,x,-.816,1.849):
            loop(m,0,0,0,.291,.291,.009,IV,39,6)
            for j in range(16):
                a=j*tau/16
                m.tube((0,0,0),(.29*cos(a),0,.29*sin(a)),.003,IV,5)
                disk(m,.311*cos(a),0,.311*sin(a),.019,.014,'Dove',7)
            for s2 in [-1.,1.]:m.tube((0,-.022,0),(.179*s2,-.024,-.378),.009,IV,6)
            words(m,'LONDON EYE',0,0,-.486,.646,.079,IV)
            words(m,'TICKETS'if s<0 else 'INFORMATION',0,0,-.621,.583,.057,IV)
        warm(w.p,h,s*.859,.254,2.686,(s*1.056,2.001,1.353),87,69,(.798,.847,1.))
        warm(w.p,h,s*1.32,-1.041,2.575,(s*1.215,-.489,1.39),27,61,(.736,.894,1.))
    with basis(m,-1.024,-1.061,2.93):
        loop(m,0,0,0,.128,.128,.009,IV,28,6)
        for k in range(15):disk(m,.156*cos(tau*k/15),0,.156*sin(tau*k/15),.015,.012,IV,8)
    w.add(h,m,n)
    w.cameras += [h.view(6524,(-2.102,-5.919,1.681),(0,-.617,2.144),77)]
def build(w):
    bridgehead(w);dungeon(w);end(w)
    w.p.notes.append('Four distinct pavilion façades. Older panos for the stone arch, rails and step arrangement; current venue information for London Eye and the London Dungeon. Drawn motifs and type, no copied art. County Hall exhibit interiors remain closed behind these façades.')
