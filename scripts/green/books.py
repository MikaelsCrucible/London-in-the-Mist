"""Royal Festival Hall waterfront. The lettering and all dust jackets are new meshes."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kit import *
from film_courts import collision
from film_taphouse import drip
from river_refit import refit
COVERS=[('Cayenne','Peach'),('Marine','Ivory'),('Tea rose','Bordeaux'),('Lemon','Inky'),('Teal','Vellum'),('Claret','Ivory'),('Vellum','Cornflower'),('Table green','Lemon'),('Red cloth','Lemon'),('Porcelain','Spruce')]
COVERS=[(a,b if b in pk.palette else IV)for a,b in COVERS]
TITLES=['RIVER','LONDON','THE SEA','BIRDS','NIGHT','GARDEN','TIDE','PLAYS','MUSIC','SOUTH','POETRY','ISLANDS','JAZZ','ART']
def display(m,x,y,z,w,n,levels,r,low=False):
    m.box((x,y+.062,z+.047),(w,.419,.094),TEAK,.009)
    for s in [-1,1]:
        m.box((x+s*(w*.5-.017),y+.07,z+.078+.171*levels),(.036,.379,.342*levels+.07),TEAK,.005)
    for j in range(levels):
        zz=z+.136+j*.344
        m.box((x,y+.045,zz-.019),(w-.064,.384,.035),'Rattan',.004)
        m.box((x,y-.146,zz+.015),(w-.04,.033,.048),GOLD if j==0 else BRASS,.003)
        for i in range(n):
            ww=(w-.087)/n
            u=x+ww*(i+.5-.5*n)
            a,b=r.choice(COVERS)
            height=r.uniform(.218,.294)
            with basis(m,u,y-r.uniform(.002,.064),zz+.5*height,ang=-.182,axis='x'):
                postcard(m,0,0,0,ww*r.uniform(.743,.941),height,a,b,r.choice([BRASS,b]),r,r.choice(TITLES)if not low and j>0 and i%2 else '')
    m.box((x,y+.071,z+.124+.344*levels),(w+.023,.409,.037),TEAK,.004)
def rack(m,x,y,base,w,n,r,lit=False):
    h=n*.348+.258
    m.box((x,y+.139,base+h/2),(w,.092,h),OAK,.004)
    m.box((x,y,base+.069),(w,.282,.134),OAK,.008)
    for sg in [-1,1]:m.box((x+sg*(w-.037)*.5,y,base+h*.5),(.037,.359,h),TEAK,.005)
    for j in range(n+1):
        z=base+.144+j*.348
        m.box((x,y-.011,z),(w-.064,.322,.033),TEAK,.003)
        if j==n:continue
        if lit and j%2==0:m.box((x,y-.138,z+.309),(w-.104,.021,.019),'Interior light')
        u=x-w*.5+.057
        while u<x+w*.5-.129:
            width=r.uniform(.028,.09)
            ht=r.uniform(.185,.314);yy=y-r.uniform(.006,.042)
            tint=r.choice(COVERS)
            m.box((u+width*.5,yy,z+.019+ht/2),(width-.003,.218,ht),tint[0])
            if width>.046:m.box((u+width*.5,yy-.112,z+.071),(width*.837,.009,.026 if r.random()>.55 else .009),tint[1])
            u+=width
def foyer_doors(m):
    # Removable paired leaves, hinge centres are the reference for the live version.
    for s in (-1,1):
        x=1.031*s
        with basis(m,x,.047,.08):leafdoor(m,s)
def leafdoor(m,side):
    x=-.504*side
    rim(m,x,0,1.218,1.001,2.425,.058,.069,'Nickel')
    pane(m,x,.002,1.224,.894,2.302)
    m.box((x,0,.106),(.906,.066,.119),STEEL,.006)
    for t in [-1,1]:
        m.band(-side*.886,t*.093,1.166,.016,.817,STEEL,10)
        for h in [.809,1.514]:m.tube((-side*.886,0,h),(-side*.886,t*.094,h),.014,STEEL,8)
    m.box((x,-.02,1.524),(.228,.038,.104),WINE,.003)
    words(m,'PUSH',x,-.043,1.523,.148,.046,IV)
    m.box((-side*.235,0,2.332),(.309,.092,.073),INK,.008)
    for z in [.214,1.137,2.134]:m.band(0,.0,z,.024,.132,BRASS,9)
def front(p,h,m,r,dynamic):
    m.box((0.,.02,3.193),(11.962,.233,1.192),JET,.007)
    m.box((0.,-.117,3.418),(11.957,.027,.543),'Inky',.003)
    m.box((0.,-.123,3.737),(11.968,.076,.063),STEEL,.003)
    m.box((0.,-.133,2.617),(11.938,.078,.073),STEEL,.005)
    words(m,'FOYLES',0.,-.169,3.068,2.527,.342,'Cayenne')
    for s in [-1,1]:
        for j in range(3):
            t=(1.071+(j+.5)*1.607)*s
            pane(m,t,.036,1.342,1.607,2.509)
            m.box((t,.047,.111),(1.606,.134,.102),STEEL,.004)
            m.box((s*(1.071+(j+1)*1.607),.024,1.333),(.029,.071,2.501),STEEL,.003)
            for z in (.928,1.446):
                for b in range(5):m.tube((t+(b-2)*.085,.022,z),(t+(b-2)*.085,.01,z),.011,IV,7)
        m.box((s*1.075,.018,1.319),(.083,.151,2.539),STEEL,.007)
        m.box((s*5.889,.009,1.376),(.204,.315,2.721),INK,.012)
        m.box((s*1.158,.359,1.332),(.066,.756,2.59),STEEL,.002)
    m.box((0,.296,2.558),(2.177,.616,.079),STEEL,.003)
    m.box((0,.433,.083),(2.182,1.311,.022),INK,.003)
    for i in range(22):m.box((0,-.191+.054*i,.101),(2.134,.006,.015),JET)
    if not dynamic:foyer_doors(m)
    # One floating entrance directory with the same proportions as the obelisk on the walk.
    m.box((-1.732,-3.37,.892),(.447,.173,1.798),STEEL,.016)
    m.box((-1.732,-3.37,1.675),(.463,.176,.978),'Dull lead',.006)
    for j,t in enumerate('FOYLES'):words(m,t,-1.732,-3.468,2.034-j*.137,.126,.102,PAPER)
    card(m,-1.732,-3.467,.958,.353,.416,['BOOKS','NEW','ART'],r,INK,PAPER,JET)
    clip=Module();clip.box((-1.732,-3.37,1.),(.451,.175,2.),JET)
    clip.box((0.,.515,1.3),(11.967,.19,2.6),INK)
    collision(p,clip,h.p,h.a,h.name+' | threshold')
def bookroom(p,h,m,r):
    for j in range(8):rack(m,(j-3.5)*1.394,7.731,.109,1.382,7,r,j%2==0)
    for s in [-1,1]:
        for j in range(4):
            with basis(m,s*5.549,2.39+j*1.431,0,ang=-pi*.5*s):
                rack(m,0,0,.107,1.41,7,r,j<2)
        for j in range(2):
            u=s*(2.362+2.093*j)
            rack(m,u,3.293,.1,1.777,4,r)
            for k in range(3):
                m.box((u+r.uniform(-.49,.49),3.236,1.791+k*.04),(.263,.197,.038),r.choice(COVERS)[0],.003,rot=rotate(r.uniform(-.21,.21),'z'))
        for i in range(3):
            x=s*(1.44+.66*i)
            pendant(m,x,1.609,3.367,2.108+.218*(i%3),0,STEEL,.152+.029*i)
        m.box((s*2.17,1.574,3.363),(3.01,.063,.059),INK,.005)
        warm(p,h,s*3.226,.37,2.652,(s*3.47,1.173,.936),184,57,(1.,.859,.653))
        warm(p,h,s*3.311,4.828,3.139,(s*3.344,7.316,1.261),156,63)
    display(m,-3.407,.571,.102,2.116,9,3,r)
    display(m,3.942,.577,.102,2.81,11,4,r)
    for x,n,t in [(-5.06,'MUSIC',0),(-1.84,'RIVER',1),(1.847,'STAGE',2)]:
        stand(m,x,.552,.804,1.543,'Rattan')
        with basis(m,x,.506,1.141,ang=-.14,axis='x'):
            postcard(m,0,0,0,.583,.799,['Cornflower','Marine','Lemon'][t],PAPER,WINE,r,n)
        m.box((x,.477,.744),(.726,.122,.054),TEAK,.005)
    m.box((3.814,1.027,2.348),(2.774,.063,.298),WINE,.006)
    words(m,'NEW   BOOKS',3.814,.989,2.353,1.848,.139,IV)
    m.box((.113,6.017,.614),(3.454,.716,.965),TEAK,.011)
    m.box((.113,6.017,1.121),(3.62,.856,.074),PAPER,.007)
    words(m,'FOYLES',.113,5.643,.721,1.093,.182,'Red cloth')
    for x in [-.55,.67]:
        m.band(x,6.033,1.342,.029,.333,INK,9)
        m.box((x,5.981,1.537),(.428,.064,.287),INK,.008)
        m.box((x,5.945,1.537),(.331,.012,.209),'Desk',.003)
    for j in range(3):m.box((-.667+j*.792,6.009,2.784),(.73,.147,.043),'White tube',.004)
    warm(p,h,.082,4.44,2.955,(0,5.926,.718),214,49)
def run(dynamic=False):
    p=Package('Books',['https://www.foyles.co.uk/shops/london-royal-festival-hall','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.506143%2C-0.117571&heading=122.9','Street View June 2026. Foyles replaces the placeholder restaurant. Original book covers, indicative layout.'])
    h=terrace[3].child('Foyles',w=terrace[3].w)
    m=Module();r=Random(717)
    front(p,h,m,r,dynamic);bookroom(p,h,m,r)
    h.add(p,m)
    p.notes+=['The two threshold leaves can be replaced by the runtime hinges.' if not dynamic else 'Runtime hinges active.']
    p.save()
    refit(p.name)
if __name__=='__main__':run('--live' in sys.argv)
