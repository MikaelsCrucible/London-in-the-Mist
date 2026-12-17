"""Street-facing stock for the second commercial pass. Attached to actual display bays.
Stock selection and illustration are interpretations, retaining the fixed names.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_shopbook import *
from film_fixtures import FOOD,MODERN
from film_pastry import bun
from film_survey import certified
from film_prints import Print
from math import atan
BROWN='Walnut';CORK='Rattan';TEAK='Teak';FELT='Spruce';NAVY='Marine';LEMON='Lemon';CHINA='Bone china';GREY='Dull lead';BLACK='Black bronze';SEPIA='Corn'
FOODS={34:'BUBBLE TEA',35:'NOODLES',39:'CAKES',45:'COOKIES',56:'JAPANESE',62:'CANTONESE',63:'ROASTS',65:'SUSHI',67:'PATISSERIE',71:'BAKERY',75:'DIM SUM',79:'BAKERY',81:'DIM SUM',84:'NOODLES',87:'MENU',105:'DELI',106:'COFFEE',113:'DIM SUM',115:'NOODLES',122:'KOREAN'}
def mug(m,x,y,z,dye,paper=False):
    m.band(x,y,z+.056,.039,.112,CHINA if not paper else CORK,12,.047)
    m.band(x,y,z+.065,.045,.051,dye,14,.046)
    m.band(x,y,z+.109,.048,.009,CHINA,14)
    if paper:
        m.band(x,y,z+.116,.05,.011,CHINA,14,.048)
        m.band(x,y,z+.123,.043,.01,CHINA,14,.037)
    else:
        m.band(x,y,z+.114,.043,.003,CHINA,14)
        a=(x+.041,y,z+.092)
        for q in np.linspace(.22,pi,7):
            b=(x+.04+.032*sin(q),y,z+.061+.031*cos(q))
            m.tube(a,b,.007,dye,6);a=b
        m.band(x,y,z+.116,.041,.003,'Roast',12)
def tagged(m,x,y,z,text,ink=INK,paper=PAPER,w=.243):
    m.box((x,y+.029,z+.007),(w+.022,.085,.013),ink,.002)
    with basis(m,x,y,z+.077,ang=-.067,axis='x'):
        trim_card(m,0.,0.,0.,w,.114,ink,[text],GOLD,paper)
def lid(m,x,y,z,diam,ma=TEAK):
    m.band(x,y,z+.012,diam,.023,ma,21)
    m.band(x,y,z+.031,diam*.843,.018,'Corn',21)
    m.band(x,y,z+.043,diam*.191,.019,ma,10)
def bamboo(m,x,y,z,r):
    for h in range(r.randint(1,2)):
        m.band(x,y,z+.039,.102,.078,CORK,21,.106)
        for dz in [.008,.069]:
            m.band(x,y,z+dz,.106,.009,SEPIA,23)
        for j in [-2,-1,0,1,2]:
            m.box((x+.034*j,y-.101+.006*j*j,z+.041),(.004,.003,.033),'Oak')
        z+=.078
    m.band(x,y,z+.005,.091,.013,'Linen',18)
    for j in range(5):
        x0=x+.047*cos(tau*j/5);y0=y+.047*sin(tau*j/5)
        sphere(m,x0,y0,z+.026,.031,.029,.024,r.choice([CHINA,'Rattan','Porcelain']),9,5)
        for i in range(4):
            v=i*pi*.5
            m.tube((x0,y0,z+.051),(x0+.027*cos(v),y0+.024*sin(v),z+.033),.0038,PAPER,5,.006)
def glass(m,x,y,z,col):
    m.band(x,y,z+.062,.029,.124,col,10,.033)
    m.band(x,y,z+.133,.033,.021,col,10,.013)
    m.band(x,y,z+.168,.012,.057,col,9,.011)
    m.band(x,y,z+.2,.014,.021,GOLD,10)
    m.band(x,y,z+.062,.033,.065,PAPER,12)
    m.box((x,y-.033,z+.062),(.038,.008,.037),col,.003)
def parcel(m,x,y,z,d,c):
    m.box((x,y,z+d*.421),(d,d*.82,d*.842),c,.004)
    m.box((x,y,z+d*.816),(d+.012,d*.853,.027),PAPER,.002)
    m.box((x,y,z+.462*d),(.028,.88*d,.882*d),GOLD,.003)
    for s in [-1,1]:
        m.tube((x,y,z+d*.915),(x+s*.026,y,z+d*.954),.009,WINE,6,.006)
def booklet(m,x,y,z,w,title,trim=GOLD,dye=INK):
    with basis(m,x,y,z,ang=-.081,axis='x'):
        m.box((0.,.017,.187),(w+.027,.021,.391),dye,.003)
        m.box((0.,0.,.188),(w,.005,.37),PAPER)
        print_line(m,title,0.,-.008,.321,w-.034,.035,dye,1)
        m.box((0.,-.007,.284),(w-.051,.005,.004),trim)
        for j in range(3):
            m.box((0.,-.006,.247-.082*j),(.092,.004,.013),dye)
            for k in range(3):
                for s in (-1,1):m.box((s*w*.216,-.006,.229-.082*j-.013*k),(w*(.36-.041*k),.005,.004),dye)
    m.box((x,y+.037,z+.011),(w+.055,.132,.022),trim,.006)
    m.tube((x,y+.042,z+.195),(x,y+.093,z+.013),.009,trim,6)
def endwindow(m,n,x,y,z,r):
    with basis(m,x,y,z):
        m.box((0.,0.,.039),(.632,.279,.087),r.choice([TEAK,FELT,NAVY,BLACK]),.01)
        m.box((0.,-.143,.043),(.613,.007,.014),GOLD)
        m.box((0.,.006,.093),(.612,.263,.026),PAPER,.004)
        if n in (35,37,38,54,56,57,61,62,63,64,65,66,75,76,77,78,79,81,84,86,87,107,112,113,115,118,122,123):
            # Glazed tabletop presentation. Bamboo, stoneware or a tray of rolls.
            if n in(56,65):
                for j in range(5):
                    xx=-.223+.084*j
                    m.band(xx,-.03,.139,.034,.06,INK,12)
                    m.band(xx,-.03,.166,.029,.01,CHINA,12)
                    m.band(xx,-.03,.173,.018,.007,'Seville'if j%2 else 'Clover',10)
            elif n in (35,84,115):
                m.band(-.11,0.,.157,.064,.103,'Red tiles',21,.112)
                m.band(-.11,0.,.21,.114,.012,CHINA,22)
                m.band(-.11,0.,.218,.105,.006,'Roast',19)
                for a in np.linspace(-1.,1.,6):m.tube((-.111+a*.05,.031,.229),(-.119+a*.053,-.041,.23),.004,CORK,5)
                for i in [-1,1]:m.tube((-.089+i*.011,-.031,.214),(-.187+i*.018,.063,.419),.004,TEAK,5,.007)
            else:
                bamboo(m,-.167,.002,.109,r)
                for i in range(2):
                    m.band(.023,-.029,.119+i*.027,.043,.022,CHINA,14,.058)
                    m.band(.023,-.029,.132+i*.027,.049,.007,'Roast',13)
            booklet(m,.18,-.064,.112,.167,FOODS.get(n,'MENU'),GOLD,WINE if n%3 else BLACK)
        elif n in (34,36,39,45,55,67,71,91,93,96,106,121):
            for j in range(3):
                xx=-.203+.15*j
                if n==34:
                    mug(m,xx,.007,.107,['Verdigris',WINE,NAVY][j],True)
                    m.tube((xx,0.,.227),(xx-.016,.002,.31),.0085,INK,7)
                elif n==45:
                    for k in range(2+j%2):
                        m.band(xx,.021,.128+.022*k,.061,.024,'Corn',14,.056)
                        for b in range(7):m.band(xx+r.uniform(-.032,.032),r.uniform(-.011,.053),.14+.022*k,.005,.003,'Roast',7)
                else:
                    with basis(m,xx,.012,.107,scale=(.889,.889,.963)):
                        bun(m,r.choice(['tart','pandan','pine']),r)
            tagged(m,.193,-.091,.107,FOODS.get(n,'BAKERY'),w=.178)
        else:
            booklet(m,-.154,-.019,.109,.21,FOODS.get(n,'MENU'),GOLD,BLACK)
            glass(m,.081,-.016,.108,FELT);glass(m,.152,.024,.109,WINE)
            m.band(.214,-.062,.148,.038,.081,'Linen',14,.032)
            m.band(.214,-.062,.19,.029,.01,'Lamp globe',12)
def specimen(m,x,y,z,r,kind):
    with basis(m,x,y,z):
        if kind in ('phone','device','office','lobby','foyer','saleroom'):
            m.box((0.,0.,.013),(.632,.22,.026),BLACK,.003)
            for i in [-1,0,1]:
                xx=i*.177
                m.box((xx,.004,.045),(.145,.14,.045),STEEL,.004)
                if kind in ('phone','device'):
                    with basis(m,xx,-.031,.146,ang=-.219,axis='x'):
                        m.box((0,.0,.0),(.101,.014,.177),BLACK,.006)
                        m.box((0,-.008,.0),(.089,.008,.157),[NAVY,'Verdigris','Bordeaux'][i+1],.002)
                        for k in range(3):
                            for j in range(2):m.box(((j-.5)*.029,-.014,.034-.023*k),(.018,.003,.015),PAPER,.001)
                else:
                    for k in range(r.randint(2,5)):
                        m.box((xx,-.01,.079+k*.024),(.116,.123,.024),r.choice([CORK,BROWN,FELT]),.003,rot=rotate(r.uniform(-.082,.082),'z'))
        elif kind in ('grocer','deli','retail'):
            m.box((0,0,.023),(.611,.269,.046),TEAK,.004)
            for j in range(3):
                m.box((0.,-.136,.031+j*.04),(.624,.016,.027),CORK,.003)
                for s in (-1,1):m.box((s*.301,.0,.031+j*.04),(.016,.253,.027),CORK,.003)
            for j in range(7):
                ma=r.choice(['Claret','Clover','Seville','Cayenne'])
                for k in range(3):
                    xx=(j-3)*.081+r.uniform(-.007,.007)
                    y0=(k-1)*.083
                    sphere(m,xx,y0,.112,.041,.043,.046,ma,8,5)
                    m.tube((xx,y0,.152),(xx+.004,y0,.168),.003,LEAF,4)
        elif kind in ('gift','gallery'):
            m.box((0.,.0,.089),(.59,.247,.178),r.choice([NAVY,WINE,BLACK]),.009)
            m.box((0.,.0,.184),(.626,.27,.018),GOLD,.003)
            print_line(m,'LONDON',0.,-.132,.091,.38,.051,PAPER,1)
            for j in range(4):
                xx=(j-1.5)*.142
                if r.random()<.55:mug(m,xx,.014,.194,r.choice([WINE,NAVY,FELT]))
                else:parcel(m,xx,.012,.192,.117,r.choice([WINE,NAVY,INK,'Verdigris']))
            for j in range(2):
                with basis(m,-.129+j*.258,.078,.462,ang=-.098,axis='x',scale=(.352,.81,.366)):
                    Print(m,r.randrange(8),r).show(r.choice(['skyline','sail','abstract']),'LONDON')
        elif kind in ('pub','wine','bar'):
            m.box((0.,0.,.009),(.596,.19,.024),TEAK,.007)
            for j in range(5):
                c=r.choice(['Black bronze',FELT,WINE,BLACK])
                with basis(m,(j-2)*.112,.014,.021,scale=(1.15,1.15,r.uniform(1.,1.49))):glass(m,0.,0.,0.,c)
        else:
            m.box((0.,0.,.036),(.601,.241,.072),BLACK,.006)
            for j in range(3):
                dx=(j-1)*.176
                parcel(m,dx,.021,.067,r.uniform(.112,.162),r.choice([CORK,FELT,WINE,NAVY]))
            m.box((0.,-.121,.047),(.548,.009,.009),GOLD,.001)
def ledge(m,x,y,z,style):
    m.box((x,y,z-.026),(.736,.342,.052),style,.006)
    m.box((x,y-.173,z-.023),(.746,.014,.013),GOLD,.002)
    for s in (-1,1):
        u=x+s*.279
        m.box((u,y-.087,z-.19),(.053,.046,.291),style,.006)
        m.tube((u,y-.089,z-.281),(u,y+.118,z-.042),.014,style,7)
        m.box((u,y-.109,z-.247),(.074,.033,.131),style,.004)
    if z>.391:
        span=z-.151
        for side in (-1,1):
            m.band(x+.3*side,y-.031,span*.5+.072,.018,span,style,8)
            m.band(x+.3*side,y-.031,.102,.059,.087,style,10,.028)
        m.box((x,y-.028,.087),(.674,.183,.036),style,.007)
def valance(m,x,w,z,kind,r):
    h=r.uniform(.249,.418)
    dye=r.choice([FELT,WINE,'Bordeaux','Marine',INK,'Teal'])
    m.tube((x-.5*w,.164,z),(x+.5*w,.164,z),.017,TEAK,9)
    n=round(w/.328);s=w/n
    for i in range(n):
        pos=x+w*((i+.5)/n-.5)
        bottom=z-h+r.uniform(-.009,.009)
        m.box((pos,.16,z-.5*h),(s-.012,.024,h),dye,.004)
        m.box((pos,.147,bottom+.036),(s-.019,.01,.009),CHINA)
        m.box((pos,.147,bottom+.061),(s-.019,.01,.004),CHINA)
        for dx in (-1,1):m.box((pos+s*.228*dx,.157,z),(.034,.046,.075),dye,.004)
        if i%2==1:
            m.tube((pos,.137,z-.127),(pos,.148,z-.127),.052,PAPER,16)
            m.box((pos,.134,z-.127),(.047,.009,.047),dye,.003,rot=rotate(pi*.25,'y'))
def salon(m,x,y,z,r):
    for v in [-.143,0,.143]:
        dye=r.choice([BLACK,FELT,NAVY,'Teal','Bordeaux'])
        m.band(x+v,y,z+.094,.043,.187,dye,12)
        m.band(x+v,y,z+.091,.044,.064,PAPER,12)
        m.band(x+v,y,z+.192,.044,.027,dye,12,.018)
        m.band(x+v,y,z+.212,.021,.031,STEEL,9)
        m.box((x+v,y-.021,z+.236),(.022,.066,.012),STEEL,.004)
def corner(h,m,a,k,r):
    x=a[1];w=a[4]*(1.717 if k[2]==1 else 2.26);t=a[6]
    if h.kind in ('wok','ramen','sushi','noodles')and (h.i%3 or h.i in (56,65,84,115)):
        valance(m,x,w*.858,2.491*t,h.kind,r)
    elif h.kind in ('pub','wine','bar'):
        mat=GOLD
        for level in [.648,2.082]:
            m.box((x,-.173,level*t),(w*.89,.026,.019),mat,.003)
        for s in (-1,1):
            u=x+s*w*.342
            m.box((u,-.177,2.082*t),(.103,.019,.103),mat,.007,rot=rotate(pi*.25,'y'))
            m.box((u,-.189,2.082*t),(.072,.01,.072),WINE,.005,rot=rotate(pi*.25,'y'))
    elif h.kind in ('shoes','tailor','jewels','clothes','gallery'):
        for s in (-1,1):
            for j in range(5):
                m.box((x+s*(w*.421-j*.039),.21-j*.009,1.449*t),(.041,.092,2.159*t),r.choice(['Dove','Vellum','Linen']),.012)
    y=.256
    z=max(.825,min(1.087,.851*t))
    ledge(m,x,y,z,BLACK if h.kind in MODERN else r.choice([INK,TEAK,'Walnut']))
    if h.kind in ('pub','wine','bar'):specimen(m,x,y,z,r,h.kind)
    elif h.kind in FOOD:endwindow(m,h.i,x,y,z,r)
    elif h.kind=='salon':salon(m,x,y,z,r)
    else:specimen(m,x,y,z,r,h.kind)
def build():
    p=Package('Show',certified([192812693,158718077,150084244,133198312,133118568]))
    n=Counter();rest=[];sites=[]
    for h in outlets():
        seq=list(h.parts('DisplayLight'))
        selected=sorted(seq,key=lambda a:(not h.include(a[0][1],.29),min(a[0][1],h.w-a[0][1])))
        ok=False
        for a,k in selected:
            x=a[1]
            if not .431<x<h.w-.431 or any(abs(x-v[0])<(.589+(.82 if v[2][2]else .506)*v[1][4])for v in h.door):continue
            m=Module();corner(h,m,a,k,h.r)
            if h.accept(p,m,'display'):
                n[h.kind]+=1;sites.append([h.i,round(float(x),4),h.kind]);ok=True;break
        if not ok:rest.append(h.i)
    print('Furnished',len(sites),'no bay or outside',rest)
    p.notes.append(dict(stock=sites,exceptions=rest,parts=dict(n),scope='Where the existing display returns give enough clearance. Merchandise is representative, not a live product list.'))
    p.save()
if __name__=='__main__':build()
