import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Festival Bar. The riverside cafe is centred on the OSM venue point.
Ebonised back bar, milk-chocolate oak counter, reeded lights and beer engines.
Depth beyond the public cafe is a set, not an open auditorium."""
from riverhall import *
from undercroft import shaft,drinks,drink,till
def chairs(m,c,x,y,rot,dye):
    with basis(m,x,y,0.,rot),basis(c,x,y,0.,rot):
        # One curved plywood shell with a rounded, flared waist.
        rings=[]
        for z,v,w,cu in [(.432,-.244,.189,.001),(.454,-.209,.228,-.015),
                (.45,.082,.221,-.023),(.47,.153,.181,-.033),(.529,.189,.137,-.013),
                (.62,.211,.171,-.033),(.759,.237,.239,-.074),(.823,.249,.228,-.067),(.848,.248,.191,-.051)]:
            rings.append([(u*w,v+cu*u*u,z+(.006 if z<.49 else -.01)*u*u)for u in np.linspace(-1,1,9)])
        p=np.array(rings)
        p2=p.copy();p2[:,:,2]-=.014;p2[:,:,1]+=.014
        with m.coat(dye):
            for aa,rev in [(p,False),(p2,True)]:
                ix=[]
                for i in range(len(p)-1):
                    for j in range(8):
                        k=i*9+j;ix+=[[k,k+1,k+9],[k+1,k+10,k+9]]
                m.skin(aa.reshape(-1,3),np.asarray(ix,'i')[:,::-1] if rev else np.asarray(ix,'i'),T)
            for k in [0,-1]:
                thread(m,p[k],.009,T,6)
                thread(m,p[:,k],.008,T,6)
        m.box((0.,0.,.413),(.361,.062,.039),D,.008)
        for u in [-1,1]:
            for v in [-1,1]:
                m.tube((u*.218,v*.182,.016),(u*.159,v*.081,.418),.012,D,7,.014)
                m.band(u*.218,v*.182,.015,.017,.022,D,8)
        c.box((0.,.0,.253),(.418,.42,.506),D)
        c.box((0.,.172,.63),(.446,.082,.478),D)
def table(m,c,x,y,ang,style,r):
    with basis(m,x,y,0.,ang),basis(c,x,y,0.,ang):
        m.band(0,0,.029,.268,.051,D,19,.244)
        m.band(0,0,.358,.043,.705,D,12)
        m.band(0,0,.694,.111,.068,D,12,.157)
        m.box((0.,.0,.738),(.716,.726,.041),'Teak',.012)
        with m.coat('d6b782'if style else 'd8d5c7'):m.box((0.,.0,.76),(.71,.721,.016),T,.006)
        c.box((0.,0.,.388),(.714,.724,.77),OAK)
        for v in [-1,1]:
            chairs(m,c,.016,v*(.559+r.uniform(0.,.126)),(pi if v<0 else 0.)+r.uniform(-.156,.141),'36342f'if style else '86523a')
        if r.random()<.68:
            for a in [-1,1]:
                u=a*.152;v=a*.183
                m.band(u,v,.816,.047,.096,L,12,.05)
                m.band(u,v,.866,.044,.003,'Roast',12)
                m.band(u,v,.772,.078,.009,L,12)
                with basis(m,u,v,.819,0.):
                    thread(m,[(.046+.03*sin(t),.0,.028*cos(t))for t in np.linspace(0,pi,8)],.006,L,6)
            m.box((-.191,.167,.771),(.114,.163,.005),'Vellum',rot=rotate(.285,'z'))
def backline(m,c,xc):
    x=xc
    with basis(m,x,0.,0.),basis(c,x,0.,0.):
        # Brass and dark walnut against channelled, warm backlit glazing.
        block(m,c,(0.,7.264,1.841),(16.742,.452,3.757),D,.023)
        for u in np.linspace(-7.21,7.21,7):
            m.box((u,7.001,1.948),(2.331,.197,2.107),'Light grey',.009,shade=.161)
            m.box((u,6.881,2.794),(2.291,.046,.134),'Interior light',.006)
            pane(m,u,6.809,1.993,2.29,2.144,LOW)
            for j in range(44):
                m.box((u-1.126+.052*j,6.818,1.977),(.007,.037,2.101),'Cladding',.003)
            for t in [-1,1]:
                m.box((u+t*1.169,6.799,1.992),(.062,.221,2.208),D,.004)
        m.box((0.,6.781,3.286),(16.692,.152,.547),'Old oak',.006)
        for j in range(195):
            m.box(((j-97)*.085,6.687,3.291),(.038,.048,.527),D,.005)
        for i,u in enumerate([-5.393,.0,5.396]):
            for v in [-1.921,-.717,.719,1.918]:
                m.box((u+v,6.288,1.936),(.041,.06,1.798),D,.006)
            for j,z in enumerate([1.113,1.596,2.099,2.583]):
                m.box((u,6.277,z),(4.302,.44,.034),S,.006)
                m.box((u,6.054,z),(4.312,.028,.049),D,.006)
                for a in [-1.326,.0,1.337]:
                    drinks(m,u+a,6.211,z+.023,5+(i+j)%4,j+i*7)
            for s in [-1,1]:
                v=u+s*.561
                m.tube((v,6.021,3.86),(v,6.021,2.787),.009,D,7)
                m.band(v,6.021,2.882,.111,.234,'Tarnished copper',12,.083)
                m.band(v,6.021,2.764,.087,.009,OPAL,12)
        block(m,c,(0.,6.536,.543),(16.714,.886,1.079),'Zinc',.006)
        # Long public counter with a recessed base and deep continuous worktop.
        block(m,c,(0.,4.937,.546),(16.663,.856,1.039),'Old oak',.014)
        for i in range(32):
            x=(i-15.5)*.5194
            m.box((x,4.484,.572),(.516,.066,.946),'Teak',.004,shade=.113+.075*sin(i*3.761))
            for k in range(12):
                m.box((x+(k-5.5)*.0428,4.449,.56),(.011,.012,.913),OAK,.002,shade=.112)
        m.box((0.,4.476,.052),(16.705,.117,.102),'Tarnished copper',.009)
        m.box((0.,4.893,1.099),(16.796,1.038,.077),L,.018)
        m.box((0.,4.453,1.051),(16.606,.037,.026),'Interior light',.004,shade=.082)
        for u in (-6.412,-2.353,3.141,6.976):
            for i in range(-2,3):shaft(m,u+.176*i,1.134,4.999)
        for x in [-4.432,.852,5.615]:
            till(m,x,4.817,1.138,.09)
            for z in [1.136,1.152,1.168,1.184]:
                m.band(x-.369,4.591,z,.147,.016,L,15,.159)
        plaque(m,-4.187,4.426,.696,2.921,.301,'34332e','FESTIVAL BAR','f4eee3',.512)
def service(w):
    m=Surface();n=Module();backline(m,n,41.093)
    for i,x in enumerate([33.861,37.494,41.127,44.671,48.274]):
        warm(w.p,RF,x,5.173,3.594,(x,6.287,1.83),261,69,(1.,.807,.595))
        if i in (0,2,4):
            warm(w.p,RF,x,3.128,3.638,(x,4.477,1.198),269,83,(1.,.776,.553))
    w.add(RF,m,n)
def posters(m,x,y,z,w,h,k):
    # Original abstract season posters on recessed paper, under protective glass.
    with basis(m,x,y,z):
        pal=[['173c50','ed7246','f3d25f'],['a93b37','eda835','ebd9bf'],['164836','e9c559','b15488'],['2a244c','bd75ad','5b9797']][k%4]
        m.box((.0,.0,0.),(w+.044,.082,h+.04),D,.009)
        vertical(m,0.,-.046,0.,w,.012,h,pal[0])
        for j in range(7):
            with m.coat(pal[1+j%2]):
                disk(m,-.081*w+.188*w*cos(.869*j),-.056-.001*j,.011*h+sin(1.01*j)*.121*h,(.23-j*.019)*w,(.155-j*.012)*h,T,19)
        sign(m,['SUMMER','LIVE','POETRY','CLASSICAL'][k%4],.0,-.069,.334*h,.862*w,.108*h,'eee7d0',0)
        sign(m,'SOUTHBANK CENTRE',0.,-.069,-.383*h,.824*w,.047*h,'eee5d6',0)
        pane(m,0.,-.079,0.,w,h,LOW)
def build(w):
    service(w)
    r=Random(18731)
    for part,xx in enumerate([[3.617,5.694,11.687,14.124,16.453,19.51,23.48,25.785,27.99],[31.487,33.678,36.154,39.809,42.66,45.11,47.598,49.873,52.115],[55.394,57.641,60.213,62.973,69.841,72.137]]):
        m=Surface();n=Module()
        for i,x in enumerate(xx):
            table(m,n,x,1.781,r.uniform(-.121,.114),i%2,r)
        if part!=1:
            for i,x in enumerate(xx[::2]):
                if abs(x-21.)<1.:continue
                table(m,n,x-.168,4.897,.636+r.uniform(-.146,.233),(i+1)%2,r)
        w.add(RF,m,n)
    m=Surface()
    for j,x in enumerate([1.87,4.785,17.21,24.115,28.948,55.38,58.776,62.116,73.138]):
        posters(m,x,7.179,1.777,.986,1.528,j)
    for i,x in enumerate([3.17,20.82,29.397,54.528,63.769]):
        at=3.568 if x in [3.17,29.397,54.528] else 3.392
        for z in [1.456,2.129]:m.box((x,at-.267,z),(.189,.121,.051),D,.007)
        with basis(m,x,at-.296,0.,0.):plaque(m,0.,-.032,1.792,.479,.861,'1e2225','LEVEL 2','efc444',.098)
    w.add(RF,m)
    for i,(eye,aim,angle)in enumerate([((39.206,3.063,1.632),(36.742,5.951,1.543),73),((43.513,3.261,1.671),(42.641,5.281,1.319),78),((27.819,.211,1.66),(47.,1.861,1.664),74),((56.271,6.196,1.639),(48.,2.031,1.667),78),((39.152,-5.166,1.667),(41.048,3.722,1.712),77),((9.233,1.785,1.67),(11.823,-2.37,1.381),68)]):
        for sky in [1,5]if i in [0,4] else [1]:w.cameras.append(RF.view(7820+i,eye,aim,angle,sky))
