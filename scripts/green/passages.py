import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Fix the two surviving legacy shells and dress previously unseen room returns."""
from handwork import *
from loft import lathe,loop,thread
from film_pastry import bun

def plank(m,x,y,z,w,d,h,mat,width=.169):
    n=round(w/width);step=w/n
    for j in range(n):
        u=x+step*(j-(n-1)*.5)
        m.box((u,y,z),(step-.0017,d,h),mat,.0016,shade=.014*(j%5))

def framed_print(m,x,y,z,w,h,facing='Tarred iron',theme=0):
    m.box((x,y,z),(w,.031,h),'Vellum',.003)
    rim(m,x,y-.012,z,w+.024,h+.023,.024,.045,facing)
    m.box((x,y-.02,z+.033*h),(w*.865,.005,h*.718),['Marine','Old oak.001','English green','Verde'][theme%4])
    # Small relief of a skyline, printed with two tints and a pale moon.
    r=Random(813+theme)
    m.tube((x+w*.191,y-.021,z+h*.19),(x+w*.191,y-.026,z+h*.19),w*.097,'Corn',20)
    for j in range(14):
        xp=x+(j-6.5)*w*.059
        a=h*(r.uniform(.095,.19) if j!=4 else .422)
        m.box((xp,y-.027,z-h*.169+a/2),(w*.061,.005,a),'Civic cream' if j%4 else 'Cill white')
        if j==4:
            m.box((xp,y-.032,z-h*.169+a),(w*.084,.005,h*.026),IV)
            m.box((xp,y-.034,z-h*.135+a),(w*.017,.005,h*.067),IV)
        if j%2:m.box((xp,y-.031,z-h*.186-a*.22),(w*.049,.005,a*.43),'Dove')
    m.box((x,y-.035,z-h*.158),(w*.826,.008,h*.017),IV)
    words(m,['LONDON','WESTMINSTER','THE THAMES','SOUTH BANK'][theme%4],x,y-.021,z-h*.417,w*.716,h*.054,INK)

def tea(w):
    e=w.E[14]
    # One shared back-wall instance bisected the entrance at 1.06 m.
    n=w.isolate(e.h,[-.425,.985,.314],[.425,1.34,2.05],'Shelter inside threshold',remove={'c0e496'},tiers={'Terraces'})
    assert n==1,n
    h=e.h.child('Cabmen tea room • glazed divider',0,0,e.level)
    m=Module()
    m.box((0,1.436,-.042),(5.008,2.921,.081),'Teak')
    plank(m,0,1.441,.001,4.986,2.89,.012,'Old oak.001',.128)
    m.box((0,1.714,2.617),(5.01,3.385,.082),'Civic cream')
    for y in (.07,.92,1.827,2.69):
        m.box((0,y,2.548),(4.993,.09,.087),'English green',.008)
    green='English green';wood='Old oak.001'
    for s in [-1,1]:
        m.box((s*2.487,1.66,1.29),(.053,3.204,2.616),'Civic cream')
        m.box((s*2.44,1.471,.432),(.053,2.917,.861),green)
        for j in range(22):
            m.box((s*2.405,.098+j*.124,.477),(.029,.018,.777),green,.004)
        m.box((s*2.395,1.45,.888),(.086,2.889,.062),wood,.008)
        m.box((s*.635,1.056,1.262),(.084,.204,2.518),green,.006)
        m.box((s*.635,.942,1.157),(.044,.033,2.32),wood,.006)
        for zh in (.085,.91,2.121,2.226):
            m.box((s*.635,.978,zh),(.115,.178,.046),green,.004)
        m.box((s*1.56,1.05,1.25),(1.746,.107,2.491),'Civic cream')
        plank(m,s*1.563,.977,.438,1.73,.051,.882,green,.104)
        m.box((s*1.562,.945,.902),(1.72,.113,.06),wood,.006)
        if s>0:
            framed_print(m,1.28,.935,1.623,.63,.795,wood,2)
            framed_print(m,2.006,.935,1.623,.586,.797,wood,1)
        else:
            card(m,-1.51,.93,1.587,1.207,1.006,['TEA  ROOM','BREAKFAST','TEA   AND   COFFEE','CAKES'],Random(41),wood,CHALK,IV)
    m.box((0,1.019,2.322),(1.291,.088,.337),green,.004)
    words(m,'TEA',0,.959,2.308,.321,.089,'Old gilt')
    for j in (-1,1):
        m.box((j*.925,2.737,.364),(1.811,.066,.718),green)
        m.box((j*1.467,2.704,1.982),(1.898,.029,1.179),'Civic cream')
    w.add(h,m)
    warm(w.p,h,0,.643,2.434,(.062,1.402,.36),33,76)
    w.cameras += [h.view(6500,(-.21,.27,1.596),(.104,2.8,1.387),93),h.view(6501,(.027,1.75,1.472),(.122,-.73,1.425),89)]

def zen(w):
    e=w.E[15];h=e.h.child('Zen • tiled pass and menu',0,0,e.level)
    # Remove only these particular legacy cups and letters. Other shops share the same prototypes.
    n=w.isolate(e.h,[-2.514,1.36,.31],[3.539,2.044,2.627],'Zen old suspended shelves',
        remove={'b64e2f','57c461','62b109','9d6025','b05029','460fba','a71488','9bb796'},tiers={'Detail'})
    assert n>2,n
    m=Module()
    for side in [-1,1]:
        x=-2.372 if side<0 else 3.307
        with basis(m,x,2.659,0,ang=-pi/2 if side>0 else pi/2):
            plank(m,0,-.023,.46,2.578,.034,.88,'Teak',.069)
            m.box((0,-.059,.927),(2.596,.086,.053),'Old oak',.006)
            m.box((0,-.09,2.359),(2.615,.164,.081),'Teak',.006)
            m.box((0,-.163,2.311),(2.3,.029,.015),'Interior light')
            if side>0:
                for j in range(3):framed_print(m,(j-1)*.788,-.047,1.652,.67,.921,INK,j+1)
            else:
                for j,words_ in enumerate([['COFFEE','ESPRESSO','CAPPUCCINO','LATTE'],['KITCHEN','SANDWICHES','PASTRIES','SALADS'],['TEA','EARL GREY','GREEN TEA','ENGLISH BREAKFAST']]):
                    card(m,(j-1)*.786,-.048,1.646,.739,1.021,words_,Random(47+j),BRASS,CHALK,IV)
    # The counter has its own backing, so the original freestanding text never crosses the new aisle.
    for i,(x,width) in enumerate([(-1.713,1.267),(2.139,2.27)]):
        m.box((x,1.365,.947),(width,.04,.132),'Teak',.003)
        with basis(m,x,1.472,0,ang=pi):
            framed_print(m,0,.0,1.659,.634,.765,'Teak',i)
    w.add(h,m)
    w.cameras += [h.view(6502,(.30,1.6,1.55),(-.89,3.76,1.486),95),h.view(6503,(.02,2.08,1.5),(2.68,2.83,1.31),88)]

def passage(w):
    for j in [18,19]:
        e=w.E[j];h=e.h.child('Civic prints '+str(j),0,0,e.level);m=Module()
        if j==18:
            with basis(m,-1.018,3.141,0,ang=pi/2):
                for i in range(2):framed_print(m,(i-.5)*.911,-.053,1.678,.66,.856,'Walnut',i+1)
            m.box((2.478,1.926,1.49),(1.747,.119,1.098),'English green',.008)
            rim(m,2.478,1.84,1.49,1.801,1.18,.042,.072,'Old gilt')
            words(m,'PARLIAMENT',2.478,1.841,1.68,1.32,.142,IV)
            words(m,'BOOKS    /    GIFTS',2.478,1.841,1.272,1.164,.079,'Old gilt')
        else:
            with basis(m,-1.672,2.117,0,ang=pi/2):
                for i in range(3):framed_print(m,(i-1)*.898,-.038,1.649,.604,.805,BRASS,i+1)
            m.box((-.87,2.756,.006),(1.44,1.307,.01),'Bordeaux')
            for shade,d in [('Old gilt',.0),('Corn',.021)]:
                with basis(m,-.87,2.756,.013,ang=pi/2,axis='x'):rim(m,0,0,0,1.308-d*2,1.18-d*2,.014,.002,shade)
        w.add(h,m)
def lettering(w):
    # The former static PUSH decals were independent of the glazing and survived the cuts.
    # Keep the engraved, moving brass plates on the actual doors.
    for e in w.E:
        if e.i not in (*range(12),15,16):continue
        w.isolate(e.h,[-e.r+.065,-.66,.82],[e.r-.065,e.y+.58,2.08],
            'Legacy door lettering '+str(e.i),remove={'1c75db','b5cfe7','e9c75e'},tiers={'Detail'})
def build(w):
    lettering(w);tea(w);zen(w);passage(w)
