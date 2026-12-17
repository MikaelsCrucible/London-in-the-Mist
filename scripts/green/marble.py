import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Street-level north portal, Embankment Place. Smooth fluted returns, the
pair of inset roundels and the dark columns observed from Northumberland Ave."""
from ventilate import *
EAST=-34.42
LEFT=-46.72
AXIS=-40.618
B=J.child('Embankment Place • portico',AXIS,7.364,G)
D=6.204
RAIL='Steel tubes';GREENSTONE=['554f47','45413a','34332e','474743','555349']
def column(m,n,x,y,r,seed):
    rng=Random(seed)
    z=3.94
    m.band(x,y,z*.5-.085,r-.006,z+.11,'Black bronze',28)
    for i in range(8):
        for j in range(4):
            a=(j+(i%2)*.5)*pi*.5
            t=np.linspace(a+.004,a+pi*.5-.004,10)
            k=.502*i
            with m.coat(rng.choice(GREENSTONE)):
                weave(m,[[(x+r*cos(v),y+r*sin(v),u)for v in t]for u in (k,k+.499)],T,False)
        m.band(x,y,k,.001+r,.008,'Granite',33)
    for rr,b,h in [(1.063,.126,.184),(1.071,.04,.106),(1.036,3.961,.107)]:
        m.band(x,y,b,r*rr,h,'Granite',34)
    n.band(x,y,1.952,r,4.423,P,16)
def canopy(m,x,y):
    # Rolled silver canopy, mesh tie screen, carbon blue maintenance shutters.
    with basis(m,x,y,.0):
        edge=np.linspace(-1.493,1.493,19)
        for i in range(4):
            w=i*.719
            thread(m,[(u,w,3.068+.261*(1.-(u/1.493)**2)) for u in edge],.047,RAIL,9)
            if i<3:
                weave(m,[[(u,h,3.121+.261*(1.-(u/1.493)**2)) for u in edge]for h in [w,w+.701]],'Balcony glass',False,False)
        for v in np.linspace(-1.493,1.493,7):
            m.box((v,1.071,3.104+.261*(1.-(v/1.493)**2)),(.033,2.277,.038),'Dull lead',.004)
        for a in np.arange(-1.321,1.412,.871):
            m.box((a,1.648,3.648),(.041,.049,.781),RAIL,.003)
            if a<.804:
                for sign in [-1,1]:m.tube((a,1.623,3.689+.311*sign),(a+.87,1.623,3.689-.31*sign),.013,RAIL,6)
            m.tube((a,1.643,3.539),(a,1.493,3.539),.048,'Nickel',10)
def pilaster(m,n,x,y,sg):
    with basis(m,x,y,.0):
        for k in range(6):
            a=k*.514
            m.box((0.,.357,a+.244),(1.266,.793,.514),P if k%2 else 'Black bronze',.006,shade=.04 if k%2 else 0.)
        m.box((.0,.241,5.88),(1.447,1.243,5.672),P,.012,shade=.113)
        m.box((.0,-.373,6.47),(.589,.067,1.834),'Stone',.007,shade=.13)
        m.frame(0.,-.397,6.474,.657,1.931,.059,.079,P,.005)
        for k in range(6):
            z=3.048+k*.924
            m.box((.0,-.379,z),(1.436,.017,.017),'Limestone grey')
        vertical(m,.0,-.432,3.671,.566,.161,.583,'3c4040')
        vertical(m,.0,-.536,3.675,.439,.081,.437,'97a69f')
        m.box((.0,.176,8.643),(1.661,1.399,.144),'Granite',.011)
        vertical(m,.0,.261,8.963,1.342,1.067,.587,'44736e',.011)
        m.box((.0,.226,9.288),(1.626,1.533,.133),'Dull lead',.007)
    n.box((x,y+.352,4.526),(1.251,.759,9.239),P)
def header(m,n):
    m.box((0.,1.093,5.567),(12.483,2.151,3.138),'Stone',.014,shade=.103)
    for i in range(10):
        for j,(u,t) in enumerate([(4.101,.303),(4.64,.756),(5.43,.804),(6.22,.739),(6.803,.382)]):
            m.box(((i-4.5)*1.229,-.073,u),(1.223,.198,t),P,.006,shade=.108+.024*(j%2))
    for z,w,d,colour in [(4.005,.124,.431,L),(4.263,.074,.41,'Granite'),(4.344,.104,.423,P),(6.655,.204,.473,P),(6.817,.072,.48,'Granite'),(7.018,.14,.523,P),(7.112,.108,.535,'Dull lead')]:
        m.box((0.,-.112,z),(12.503,d,w),colour,.009,shade=.088)
    m.frame(.0,-.22,5.544,7.814,1.656,.087,.162,'Stone',.012)
    m.frame(.0,-.327,5.544,7.988,1.819,.091,.142,P,.007)
    m.frame(.0,-.37,5.544,8.084,1.914,.048,.094,L,.007)
    sign(m,'EMBANKMENT',.0,-.186,5.817,6.38,.321,'5e5b54',3)
    sign(m,'P L A C E',.0,-.191,5.262,2.836,.349,'625d55',3)
    for side in [-1,1]:
        x=4.997*side
        for rr,w,y,d,k in [(.571,.072,-.301,.131,'Limestone grey'),(.642,.079,-.379,.221,P),(.72,.026,-.407,.249,'Granite')]:
            with basis(m,x,.0,5.483):sweep(m,rr,.0,rr,y,w,d,k,.0,tau,42)
        for off in (.0,1.311):
            column(m,n,3.151*side,.542+off,.425 if not off else .356,860+round(11*side+off*7))
        pilaster(m,n,side*6.327,.0,side)
        canopy(m,side*4.721,-.92)
    for s in [-1,1]:
        a=s*5.947
        with basis(m,a,-.021,.0):
            leaf(m,0.,.067,.817,2.969,True)
    # Recessed panels above the two oculi.
    m.box((0.,.893,8.404),(12.712,1.91,2.641),'Rail')
    for k in range(9):
        x=(k-4)*1.337
        vertical(m,x,-.084,8.286,1.321,.112,2.389,'343e40')
        m.box((x-.663,-.146,8.203),(.067,.127,2.128),'Steel band',.005)
    m.box((.0,-.03,9.372),(12.591,.406,.144),P,.012,shade=.17)
    m.box((.0,.723,9.489),(12.842,1.957,.118),'Dull lead',.008)
    n.box((0.,.931,6.766),(12.826,2.013,5.565),P)
def build(w):
    m=Surface();n=Module()
    header(m,n);w.add(B,m,n)
    for i,(p,t,a)in enumerate([((-41.32,-.37,6.876),(-40.55,7.752,8.823),87),((-47.291,1.438,6.762),(-35.062,7.482,8.148),78),((-37.772,-1.724,6.758),(-40.789,8.262,9.32),78),((-35.841,5.847,6.784),(-40.685,11.058,7.43),74),((-42.216,5.342,6.817),(-39.761,7.447,10.94),79)]):
        w.cameras.append(J.view(8250+i,p,t,a))
    w.p.notes+=['Embankment Place. Two inset circular medallions, curved glass canopies, black and cream bands and double columns frame the old service road landing.']
