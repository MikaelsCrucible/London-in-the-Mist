import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Level 2 terrace, fittings above the unmodified lower businesses.
The three riverside rails are retained. Their infills, sills and posts sit
a few centimetres inside the Victorian-style steel. Along the two flights
everything stops at the surveyed opening including the expansion joints."""
from riverhall import *
FRONTS=[(-3.76,12.337),(17.061,58.135),(62.869,81.299)]
JET=[21.911,30.427,-12.371,-6.185]
def run(m,lo,hi,y,z,d,h,k,r=.0,shade=.0):
    m.box(((lo+hi)*.5,y,z),(hi-lo,d,h),k,r,shade=shade)
def barrier(m,lo,hi):
    y=-17.344
    n=round((hi-lo)/1.323)
    xs=np.linspace(lo,hi,n+1)
    run(m,lo,hi,y,.069,.07,.127,D,.006)
    run(m,lo,hi,y,1.061,.066,.048,Q,.009)
    for i,(a,b) in enumerate(zip(xs[:-1],xs[1:])):
        c=(a+b)*.5
        pane(m,c,y,.577,b-a-.021,.956,LOW)
        run(m,a+.029,b-.029,y+.005,.827,.007,.017,L)
        for x in [a+.101,b-.101]:
            m.box((x,y,.171),(.067,.077,.159),Q,.009)
            m.tube((x,y+.034,.188),(x,y+.044,.188),.018,S,9)
        for j in range(4):
            with basis(m,c+(j-1.5)*.055,y+.004,.733,.386,'y'):
                m.box((0.,0.,0.),(.019,.009,.096),L)
        if i%3==0:
            run(m,c-.21,c+.21,y+.012,.084,.052,.059,D,.008)
            run(m,c-.188,c+.188,y+.039,.084,.007,.024,'Interior light')
def flags(m,lo,hi,y0,y1,count,r,kind=0):
    # Dark bonded pavers, saw-cut joints and the occasional replacement slab.
    # Four different runs meet each drain with a full rather than clipped tile.
    t=(y1-y0)/count
    for j in range(count):
        y=y0+(j+.5)*t;xs=[lo]
        length=[1.139,1.289,1.479,.882][(j if kind else j+1)%4]
        stagger=(.27+.301*(j%3))*length
        while True:
            x=xs[-1]+(stagger if len(xs)==1 else length)
            if x>=hi-.181:break
            xs.append(x)
        xs.append(hi)
        for i,(a,b)in enumerate(zip(xs,xs[1:])):
            dye=r.choice(['Teak','Teak','Teak',OAK]) if kind else r.choice(['Granite','Granite','Granite','Stone','Granite'])
            shade=(.217+r.uniform(-.074,.045)) if kind else .133+r.uniform(-.069,.085)
            run(m,a+.0025,b-.0025,y,.001,t-.005,.013,dye,.0,shade)
            if kind and (j+i)%3==0:
                for x in [a+.036,b-.036]:m.band(x,y,.008,.0052,.003,S,6)
    run(m,lo,hi,(y0+y1)*.5,-.002,y1-y0,.009,D)
def drain(m,a,b,y):
    run(m,a,b,y,.003,.108,.014,D)
    for d in [-.049,-.018,.018,.049]:run(m,a,b,y+d,.008,.012,.009,Q,.002)
    n=max(2,int((b-a)/.063))
    for i,x in enumerate(np.linspace(a+.009,b-.009,n)):
        m.box((x,y,.009),(.013 if i%15 else .034,.098,.008),Q if not i%15 else S)
def standard(m,c,x,y,t):
    # Twin spun aluminium bowls and an opal lower rim on a tapered post.
    with basis(m,x,y,.006),basis(c,x,y,.006):
        c.band(0,0,1.68,.104,3.373,S,10)
        m.band(0,0,.032,.221,.065,S,16,.192)
        for a in np.arange(6)*tau/6:
            m.band(.15*cos(a),.15*sin(a),.064,.019,.026,Q,6)
        m.band(0,0,.241,.119,.369,A,13,.106)
        m.band(0,0,2.641,.103,4.487,L,14,.064)
        m.band(0,0,4.88,.064,.066,Q,14,.047)
        lathe(m,0.,0.,[(.065,2.791),(.158,2.891),(.442,2.942),(.456,2.974),(.453,3.016),(.318,3.052),(.197,3.063),(.071,3.139)],A,23,smooth=True)
        lathe(m,0.,0.,[(.134,2.866),(.381,2.869),(.428,2.938),(.416,2.955)],OPAL,24,smooth=True)
        for z in [.48,2.743,3.138,3.868,4.294]:
            m.band(0,0,z,.112 if z<1. else .091,.023,S,12)
        if t:
            # Small single face tab advertises the bar without blocking the skyline.
            with basis(m,0.,0.,0.,.98 if t==1 else -.43):
                for z in [3.323,4.579]:m.tube((.0,.0,z),(.667,.0,z),.014,Q,7)
                vertical(m,.364,0.,3.952,.54,.017,1.221,'184040'if t==1 else 'bd3b36')
                for s in [-1,1]:
                    with basis(m,.364,0.,3.955,pi if s==1 else 0.):
                        sign(m,'FESTIVAL',0.,-.011,.384,.444,.067,'f6e9bf',0)
                        for i in range(7):
                            with m.coat('d7a342' if i%2 else 'eed78c'):
                                disk(m,.116*cos(i*.964),-.014, .191-i*.092,.06+.022*sin(i),.058,T,9)
def build(w):
    w.p.credit+=REF
    w.p.notes+=['Riverside Terrace. Dark bonded paving, timber café fields, anodised edge channels, glass rail infills and post lanterns. The original river tables and plants remain in situ.']
    r=Random(2473)
    for (l,q) in FRONTS:
        m=Surface();c=Module();barrier(m,l,q)
        flags(m,l,q,-17.272,-12.721,21,r,True)
        drain(m,l,q,-12.656)
        flags(m,l,q,-12.595,-6.738,18,r)
        w.add(RF,m,c if c.used else None)
    m=Surface();c=Module()
    # Two distinct zones either side of the clear strip. Dissimilar sheen
    # under the eaves is intentional. No extra collider across the threshold.
    for a,b in [(-3.79,12.406),(12.421,37.804),(37.821,60.507),(60.526,81.297)]:
        flags(m,a,b,-6.563,-2.212,10,r)
        drain(m,a,b,-6.633)
    for i,x in enumerate([2.121,10.972,18.644,36.311,42.664,56.271,64.281,72.317,79.407]):
        standard(m,c,x,-16.793,1+i%2 if i in [1,2,5,6] else 0)
        warm(w.p,RF,x,-16.667,2.848,(x,-15.203,.7),83,72,(1.,.885,.715))
    w.add(RF,m,c)
    for i,(eye,aim,angle)in enumerate([((77.342,-14.177,1.651),(63.,-14.668,1.671),71),((17.881,-15.936,1.647),(33.,-15.943,2.),76),((64.14,-8.719,1.649),(69.55,-13.,2.028),76),((44.995,-4.021,1.67),(60.91,-13.281,1.43),81)]):
        for sky in ([1,3] if i==0 else [1]):w.cameras.append(RF.view(7900+i,eye,aim,angle,sky))
