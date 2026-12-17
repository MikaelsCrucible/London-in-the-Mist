import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Bridge Street arcade. Public-facing shutters and different counter silhouettes.
Interior joinery is a scene interpretation, without assertions about current stock.
"""
from handwork import *
from loft import Surface,lathe,loop,thread
from passages import framed_print,plank
from film_arcade import dessert
from film_show import mug

def display(m,x,y,z,label,w,r):
    # Refrigerated return with a curved laminated hood, stainless kick and two lit decks
    depth=.54;edge=y-depth/2
    m.box((x,y,z+.035),(w,depth,.07),'Nickel',.008)
    for sign in [-1.,1.]:
        u=x+sign*(w/2-.018)
        m.box((u,y,z+.281),(.032,depth,.519),'Black bronze',.007)
        m.box((u,edge-.006,z+.283),(.034,.033,.433),'Nickel',.004)
    for j in range(2):
        zi=z+.092+.207*j
        m.box((x,y,zi),(w-.051,.496,.021),'Dove',.002)
        m.box((x,edge+.028,zi+.004),(w-.026,.043,.038),'Nickel',.004)
        m.box((x,edge+.061,zi+.18),(w-.048,.014,.017),'Interior light')
        n=round((w-.066)/.188)
        for i in range(n):
            u=x+(i-(n-1)*.5)*(w-.06)/n
            with basis(m,u,y-.079,zi+.016,ang=r.uniform(-.14,.14)):
                dessert(m,label,0,0,(i+j)%3,r)
            if i%3==1:
                m.box((u,edge,.021+zi),(.12,.009,.04),PAPER,.002)
                m.box((u,edge-.006,.027+zi),(.083,.004,.006),INK)
    pane(m,x,edge-.017,z+.277,w-.052,.44)
    with basis(m,x,y,z+.511,.5*pi,'x'):pane(m,0,0,0,w,.525)
    for u in (-1,1):m.box((x,y+u*.258,z+.525),(w,.018,.021),'Steel')
    words(m,'PREPARED HERE' if label=='Pret'else 'CUPCAKES',x,edge-.012,z+.034,w*.419,.027,INK)
def paper(m,x,y,z,n,tint,r):
    # Consecutive broadsheets sit at different depths, clipped under the lip of the rack.
    names=['LONDON','TODAY','NEWS','SPORT','CITY','WEEKEND']
    with basis(m,x,y,z,.105,'x'):
        m.box((0,.02,.151),(.214,.044,.31),PAPER,.002)
        m.box((0,-.004,.272),(.208,.004,.053),tint)
        words(m,names[n%len(names)],0,-.009,.272,.185,.027,IV)
        m.box((-.017,-.005,.169),(.145,.004,.119),r.choice(['Cornflower','Teak','Verdigris','Dove','Spruce']))
        for j in range(6):
            m.box((-.014,-.007,.1-j*.014),(r.uniform(.12,.188),.002,.005),'Dull lead')
            m.box((.077,-.007,.218-j*.014),(.033,.002,.005),'Dull lead')
def printed(w,e):
    h=e.h;m=Surface();n=Module();r=Random(10+e.i)
    ends=e.i==5
    width=2.862 if ends else 7.021
    y=3.561 if ends else 3.824
    m.box((0,y+.057,1.425),(width+.12,.117,2.782),'Civic cream'if ends else 'Enamel',.012)
    n.box((0,y-.309,1.364),(width,.643,2.688),'Portland')
    if ends:
        m.box((0,y-.088,2.338),(2.81,.169,.328),'Marine',.007)
        words(m,'PAPERS     &     MAGAZINES',0,y-.18,2.338,2.426,.091,'Civic cream')
        m.box((0,y-.123,1.158),(2.755,.217,1.94),'Walnut')
        for j in range(5):
            z=.277+j*.366
            m.box((0,y-.343,z),(2.748,.402,.04),'Teak',.005)
            for i in range(11):
                u=(i-5)*.24
                paper(m,u,y-.46,z+.018,i+3*j,r.choice(['Bordeaux','Marine','Post red','English green']),r)
            for s in (-1,1):m.box((s*1.38,y-.345,z+.134),(.035,.4,.368),'Teak',.004)
            m.box((0,y-.534,z+.085),(2.776,.023,.025),'Old gilt',.004)
        warm(w.p,h,0,2.479,2.685,(.052,3.17,1.333),44,86)
    else:
        # Pale chiller banks. Dairy, cans, and drinks are distinct profiles.
        m.box((0,y-.131,2.396),(width,.274,.341),'Tube',.013)
        for j in range(5):
            x=(j-2)*1.382
            words(m,['DAIRY','DRINKS','FRESH FOOD','JUICE','TO GO'][j],x,y-.28,2.396,1.112,.116,IV)
            m.box((x,y-.145,1.171),(1.369,.241,2.032),'Dove',.009)
            for s in (-1,1):
                m.box((x+s*.664,y-.392,1.174),(.05,.31,2.045),'Steel',.006)
                m.box((x+s*.618,y-.425,1.189),(.021,.021,1.931),'Fluorescent bay')
            for k in range(5):
                z=.288+.374*k
                m.box((x,y-.418,z),(1.339,.416,.033),'Enamel',.003)
                m.box((x,y-.625,z-.009),(1.369,.019,.05),'Steel')
                for i in range(9):
                    u=x+(i-4)*.132
                    dye=['b4cce2','306497','c53225','58a276','efc154','359bb4','72963d','ebf0d6'][(i//3+j*2+k)%8]
                    if j in(0,2,4):
                        ht=.12 if j==2 else .239
                        m.box((u,y-.481,z+.019+ht*.5),(.121,.173,ht),'Vellum',.004)
                        with m.coat(dye):m.box((u,y-.57,z+.022+ht*.57),(.118,.005,ht*.579),'Enamel')
                        if j==0:m.band(u,y-.506,z+.261,.024,.022,'Tube',7)
                    else:
                        with m.coat(dye):
                            m.band(u,y-.509,z+.119,.045,.2,'Steel',10)
                        m.band(u,y-.509,z+.231,.045,.025,'Steel',10,.023)
                        m.band(u,y-.509,z+.258,.02,.036,'Steel',9)
                        m.band(u,y-.509,z+.277,.021,.017,'Tube',9)
                        m.band(u,y-.509,z+.133,.046,.044,'Ivory',10)
                    if i%3==0:m.box((u,y-.646,z-.005),(.077,.006,.035),PAPER)
                if k%2==0:m.box((x,y-.599,z-.038),(1.286,.029,.014),'Fluorescent bay')
            pane(m,x,y-.657,1.185,1.275,2.01)
            m.box((x+.452,y-.709,1.48),(.027,.096,.604),INK,.008)
        for u in [-1.44,1.44]:warm(w.p,h,u,2.663,2.584,(u,3.23,1.24),83,91,(.91,.94,1.))
        # Separate checkout islands from the ordinary shelves.
        for s in [-1,1]:
            u=s*2.499
            m.box((u,1.61,2.409),(1.812,.094,.377),'Tube',.012)
            words(m,'PAY HERE' if s>0 else 'FOOD TO GO',u,1.557,2.414,1.489,.129,IV)
            for c in [-1,1]:m.band(u+c*.599,1.61,2.728,.009,.34,'Steel',7)
    w.add(h,m,n)
def urn(m,x,y,z,shade):
    # Coffee urn with funnel, feet, two turned wooden handles and a tap.
    for s in [-1,1]:
        m.band(x+s*.096,y,z+.045,.017,.09,INK,7)
        thread(m,[(x+s*.123,y,z+.285),(x+s*.188,y,z+.32),(x+s*.188,y,z+.427),(x+s*.124,y,z+.439)],.014,INK,7)
    lathe(m,x,y,[(.13,z+.074),(.151,z+.09),(.135,z+.124),(.132,z+.468),(.154,z+.47),(.149,z+.491),(.055,z+.544),(.001,z+.55)],shade,24)
    for h,r in ((.115,.14),(.159,.136),(.468,.141),(.496,.132),(.563,.023)):
        m.band(x,y,z+h,r,.016,'Old gilt',22)
    m.tube((x,y-.127,z+.178),(x,y-.218,z+.178),.012,'Steel',8)
    m.band(x,y-.215,z+.168,.017,.076,BRASS,8)
    m.band(x,y-.199,z+.255,.014,.113,INK,8,.021)
    m.tube((x,y-.131,z+.354),(x,y-.147,z+.354),.049,PAPER,12)
def cafe(w,e):
    i=e.i;r=Random(i+3042);m=Surface();n=Module()
    h=e.h;w0=min(e.s.h.w-.389,9.091);W=w0*.5
    back=4.668
    key={1:'8a2632',2:'82cbd9',3:'25405a',4:'3a614d'}[i]
    wood=['','Teak','Ivory','Walnut','Old oak.001'][i]
    cap={1:'PRET  A  MANGER',2:"LOLA'S   CUPCAKES",3:'CAFFE  NERO',4:'TREATS'}[i]
    with m.coat(key):
        m.box((0,back,1.491),(w0,.148,2.878),'Civic cream',.009)
    n.box((0,back,1.316),(w0,.14,2.685),'Portland')
    n.box((0,3.56,.622),(min(w0-.117,8.567),.096,1.213),'Portland')
    m.box((0,back-.156,2.613),(w0,.267,.153),wood,.006)
    m.box((0,back-.302,2.534),(w0-.219,.047,.019),'Interior light')
    m.box((0,back-.29,1.17),(w0-.012,.536,.068),'Steel',.008)
    n.box((0,back-.29,.611),(w0-.012,.516,1.18),'Portland')
    # Shop-specific merchandising. Leave the old display windows and entry sequence untouched.
    if i==1:
        for j in range(3):
            x=(j-1)*1.617
            card(m,x,back-.136,1.91,1.451,1.044,[
            ['HOT DRINKS','FLAT WHITE','MOCHA','LATTE'],['LUNCH','BAGUETTES','SALADS','SOUP'],['BAKERY','CROISSANTS','COOKIES','BROWNIES']][j],r,'Teak','Chalkboard',IV)
        display(m,-1.094,3.146,1.079,'Pret',1.831,r)
        for j in range(5):mug(m,.571+j*.12,3.01,1.079,'Bordeaux',True)
        for s in [-1,1]:framed_print(m,s*3.31,back-.143,1.863,.899,1.133,'Teak',s+2)
    elif i==2:
        words(m,cap,0,back-.126,2.296,2.831,.177,'Ivory')
        for u in [-2.89,2.89]:
            with m.coat('fff3db'):plank(m,u,back-.125,1.903,1.017,.048,1.331,IV,.071)
            card(m,u,back-.192,1.901,.835,1.222,['FRESHLY BAKED','CAKES','BROWNIES','BOXES'],r,'Civic cream','Linen','Marine')
        for k in range(3):
            z=1.21+.293*k
            for j in range(14-2*k):
                x=(j-(13-2*k)*.5)*.291
                m.box((x,back-.329,z+.105),(.276,.266,.207),'Vellum',.009)
                with m.coat(['65c5d2','efb6c0','dbb379'][(j//3+k)%3]):
                    m.box((x,back-.33,z+.219),(.286,.273,.051),'Enamel',.005)
                    m.box((x,back-.468,z+.108),(.186,.005,.07),'Enamel')
        display(m,0.,3.138,1.079,"Lola's",2.328,r)
        for j in (-1,1):
            x=j*1.641
            m.band(x,3.03,1.195,.027,.235,'Steel')
            m.band(x,3.03,1.301,.217,.023,'Ivory',21)
            with basis(m,x,3.03,1.317):dessert(m,"Lola's",0,0,0,r)
    elif i==3:
        for i0 in range(25):
            x=.226*(i0-12);m.box((x,back-.12,1.874),(.211,.074,1.21),wood,.005,shade=.018*(i0%6))
        with m.coat(key):m.box((0,back-.176,1.901),(2.481,.084,.651),'Enamel',.013)
        rim(m,0,back-.236,1.901,2.436,.594,.019,.022,'Old gilt')
        words(m,cap,0,back-.259,1.913,2.119,.199,'Civic cream')
        for s in [-1,1]:
            card(m,s*2.048,back-.199,1.887,1.217,.957,['ESPRESSO','RISTRETTO','AMERICANO','CAPPUCCINO'] if s<0 else ['PANINI','TOASTIES','PASTRIES','TIRAMISU'],r,'Old gilt',CHALK,IV)
        for j in range(3):urn(m,(j-1)*.474,3.23,1.081,'Tarnished copper' if j==1 else 'Steel')
        for k in range(6):
            mug(m,-1.849+.142*k,3.034,1.079,'Cornflower')
            m.band(1.021+k*.153,3.119,1.208,.059,.258,'Royal blue',12)
            m.band(1.021+k*.153,3.119,1.327,.062,.031,'Old gilt',12)
    else:
        with m.coat('eee4cb'):
            for k in range(7):
                for j in range(-14,15):
                    m.box((j*.291+.073*(-1)**k,back-.1,1.289+.147*k),(.286,.044,.14),'Enamel',.003,shade=.013*((j+k)%4))
        for j in range(4):
            card(m,(j-1.5)*1.343,back-.172,2.007,1.233,1.006,[['BAGUETTES','CHICKEN','TUNA','HAM'],['SANDWICHES','SALAD','EGG','CHEESE'],['HOT','TOASTIES','PANINI','SOUP'],['DRINKS','TEA','COFFEE','JUICE']][j],r,'Old oak',CHALK,'Ivory')
        display(m,.272,3.149,1.081,'Pret',2.644,r)
        for x in (-1.841,1.947):
            for j in range(5):m.box((x,3.114,1.11+j*.047),(.342,.281,.042),'Rattan',.007)
    # Door sightline is deliberately clear up to the counter. Retain the old marble worktop.
    for a in [-1,1]:
        warm(w.p,h,a*1.11,3.647,2.67,(a*.963,back-.202,1.692),65,84,(1.,.864,.696)if i not in(2,4)else(1.,.946,.892))
    w.add(h,m,n)
def build(w):
    for i in range(6):
        e=w.E[i]
        if i in (0,5):printed(w,e)
        else:cafe(w,e)
        w.cameras.append(e.h.view(6510+i,(.27 if i%2 else -.25,1.31,e.level+1.57),(-.217,3.676,1.449),89))
