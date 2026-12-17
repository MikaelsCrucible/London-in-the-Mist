import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""2026 river cart. Bespoke ice, relief coconut and fruit panels, counter,
dished wheels and canopy. Only the trading name comes from the real listing."""
from showman import *
PINK='db477d';PAPAYA='ec758e';BERRY='9b134b'
SUGAR='fff1c4';BASIL='245d4c';HONEY='ffc351';MELON='fa6241';POOL='9fd9c8'
W=2.124;B=1.011
def popsicle(m,x,y,z,height,angle,col,second,v=0):
    with basis(m,x,y,z,angle,'y',scale=(height,height,height)):
        m.box((0.,.034,-.41),(.081,.044,.336),OAK,.016)
        with m.coat(col):
            m.box((.0,.0,.069),(.402,.102,.755),T,.046)
            m.tube((0.,.046,.422),(0.,-.053,.422),.195,T,22)
        for sg in [-1,1]:
            with basis(m,0.,0.,0.,pi if sg>0 else .0):
                with m.coat(second):
                    disk(m,-.062,-.056,.264,.111,.102,T,16)
                    disk(m,.069,-.057,-.044,.092,.084,T,15)
                with m.coat(SUGAR):
                    thread(m,[(-.14,-.062,.336),(-.14,-.062,.431),(-.111,-.062,.493),(-.066,-.062,.539)],.009,T,6)
                for i in range(8):
                    u=.122*cos(9*i+v);q=.09+.305*sin(11*i+v)
                    with m.coat(HONEY if i%2 else SUGAR):
                        disk(m,u,-.061,q,.014,.019,T,6)
def fruit(m,x,y,z,s,t,angle):
    with basis(m,x,y,z,angle,'y',scale=(s,s,s)):
        if t==0:
            with m.coat(HONEY):
                for k in range(8):
                    with basis(m,0.,0.,0.,k*tau/8,'y'):
                        disk(m,.293,-.002,0.,.196,.094,T,10)
            with m.coat(BERRY):disk(m,0.,-.009,0.,.176,.176,T,12)
        elif t==1:
            with m.coat(MELON):disk(m,.0,-.006,0.,.359,.332,T,14)
            with m.coat(BASIL):
                with basis(m,0.,0.,.329,-.46,'y'):disk(m,.09,-.008,0.,.211,.08,T,13)
            with m.coat(SUGAR):disk(m,-.147,-.013,.088,.038,.072,T,10)
        else:
            with m.coat(POOL):
                for i in range(7):
                    with basis(m,0.,0.,0.,i*tau/7,'y'):
                        disk(m,.241,-.002,0.,.17,.087,T,9)
            with m.coat(MELON):disk(m,0.,-.008,0.,.133,.133,T,12)
def rounded(m,x,b,colour):
    # Small arch above each end. The blade returns under a painted press line.
    with basis(m,x,.0,0.,pi/2 if x>0 else -pi/2):
        path=[(-b,.48),(b,.48),(b,2.162)]
        path+=[(b-.424+.424*cos(t),2.162+.424*sin(t))for t in np.linspace(.14,pi/2,9)]
        path+=[(-b+.424-.424*cos(t),2.162+.424*sin(t))for t in np.linspace(pi/2,.0,9)]
        with m.coat(colour):pierce(m,path,0.,.051,T)
        thread(m,[(u,-.039,v)for u,v in path],.022,Q,7,True)
        for i in range(6):
            x0=-b+.12+i*.346
            fruit(m,x0,-.029,.857+.126*cos(i*1.113),.287,i%3,i*.624)
        if x<0:
            vertical(m,.041,-.037,1.494,1.25,.021,.591,BERRY,.008)
            for k in range(7):
                m.box((.04,-.051,1.266+.076*k),(1.148,.054,.038),Q,.007,rot=rotate(.341,'x'))
            popsicle(m,0.,-.036,2.114,.451,.24,HONEY,MELON)
        else:
            vertical(m,0.,-.04,1.698,1.136,.03,1.279,SUGAR,.012)
            sign(m,'PALETAS',.0,-.067,2.104,.903,.163,BERRY,0)
            for k,col in enumerate([BERRY,POOL,MELON]):popsicle(m,.276*(k-1),-.086,1.65,.511,(k-1)*.17,col,HONEY,k)
            sign(m,'FRESH FRUIT',0.,-.067,1.212,.881,.118,BASIL,0)
        for v in [-1,1]:
            for z in [.623,2.074]:bolt(m,.914*v,-.039,z,.019)
def shell(m):
    r=.424
    arc=[(-B,2.162)]+[(-B+r-r*cos(t),2.162+r*sin(t))for t in np.linspace(.15,pi/2,9)]
    arc+=[(B-r+r*cos(t),2.162+r*sin(t))for t in np.linspace(pi/2,.0,10)]
    # Rounded transverse roof with a rolled white rim.
    rows=[[(u,y,z)for y,z in arc]for u in [-W,-W+.192,-.36,.39,W-.193,W]]
    with m.coat(PAPAYA):
        weave(m,rows,T,closed=False,flip=True)
        weave(m,[[(x,y,z-.046)for x,y,z in row]for row in rows],T,closed=False)
    for x in [-W,W]:rounded(m,x,B,PINK)
    for x in [-W+.084,W-.084]:
        thread(m,[(x,y,z+.006)for y,z in arc],.027,L)
    for s in [-1,1]:
        y=s*B
        vertical(m,0.,y,.898,2*W,.072,.497,PINK,.023)
        m.box((.0,y,.658),(2*W+.045,.084,.038),Q,.008)
        vertical(m,0.,y,2.199,2*W,.074,.106,PAPAYA)
        for u in [-1,1]:
            x=u*(W-.231)
            vertical(m,x,y,1.621,.461,.089,1.116,PINK)
            for k in [-.194,.194]:m.box((x+k,y+.051*s,1.647),(.023,.031,1.084),Q,.004)
            for k in range(13):bolt(m,x+u*.161,y+.061*s,1.123+.088*k,.009)
        if s==1:
            with basis(m,.0,y,.0,pi):
                vertical(m,0.,0.,1.621,3.474,.08,1.106,PAPAYA)
                sign(m,'PALETAS',.0,-.051,1.716,2.78,.403,SUGAR,0)
                sign(m,'MEXICAN   ICE   LOLLIES',.0,-.053,1.318,2.779,.105,BERRY,0)
                for u in [-1,1]:
                    x=u*1.882
                    for i,z in enumerate([1.347,1.844]):fruit(m,x,-.067,z,.39,i,1.14*u)
    awning(m,-1.726,1.726,-B-.019,-B-.848,2.213,PAPAYA,BERRY)
    # Scalloped stitched edge below the rain strip and side-mounted struts.
    for i in range(19):
        x=(i-9)*.181
        p=[(x+.09*cos(a),2.193-.089*sin(a))for a in np.linspace(.0,pi,9)]
        p+=[(x-.09,2.279),(x+.09,2.279)]
        with m.coat(PINK if i%2 else PAPAYA):pierce(m,p,-B-.875,.028,T)
        thread(m,[(u,-B-.896,z)for u,z in p[:-2]],.007,L,6)
    wetbar(m,1.824,-B-.038,1.243)
    for i in range(13):
        x=(i-6)*.322
        fruit(m,x,-B-.044,.872+.021*sin(i*.697),.276,i%3,.487*i)
    # Two edge menus and a folded fritted acrylic screen over the freezer.
    for x in [-1.902,1.902]:
        vertical(m,x,-B-.058,1.668,.337,.043,.787,SUGAR,.005)
        sign(m,'LOLLIES',x,-B-.082,1.971,.303,.048,BERRY,0)
        for i,flavour in enumerate(['MANGO','BERRY','COCONUT','LEMON','MILK']):
            sign(m,flavour,x,-B-.083,1.866-i*.117,.238,.031,BASIL,0)
            vertical(m,x,-B-.083,1.824-i*.117,.261,.005,.004,PAPAYA,.0)
    for x in [-1.346,1.346]:
        m.box((x,.0,2.672),(.053,.082,.373),Q,.006)
        m.tube((x,-.403,2.576),(x,.0,2.917),.017,Q,7)
        m.tube((x,.381,2.576),(x,.0,2.972),.017,Q,7)
    with basis(m,.0,-.038,3.092):
        vertical(m,0.,.0,.0,3.483,.077,.739,BERRY,.032)
        for j in [0,1]:
            with basis(m,.0,.0,.0,pi*j):
                sign(m,'ICE LOLLIES',.0,-.044,.017,2.238,.319,SUGAR,0)
                for u in [-1,1]:
                    popsicle(m,1.454*u,-.083,.163,.921,u*.356,HONEY if u==1 else MELON,PINK)
                vertical(m,.0,-.043,-.247,2.252,.009,.017,PAPAYA)
def hatch(m):
    m.box((.0,-.682,.837),(3.562,.669,.652),Q,.023)
    m.box((.0,-.714,1.178),(3.652,.663,.074),L,.017)
    vertical(m,.0,.912,1.467,3.531,.117,1.418,SUGAR,.009)
    for i in range(9):
        x=(i-4)*.371
        popsicle(m,x,.772,1.577,.443,.06*(i-4),[POOL,PINK,HONEY,BASIL,MELON][i%5],SUGAR,i)
        vertical(m,x,.844,1.268,.162,.012,.03,BERRY,.003)
    vertical(m,.0,.782,2.009,2.241,.076,.281,PINK,.006)
    sign(m,'PALETAS',0.,.738,2.019,1.833,.19,SUGAR,0)
    with basis(m,.0,.0,0.):
        till(m,1.304,-.743,1.221,-.168)
        drinks(m,-1.347,-.722,1.243,6,25)
    for i,x in enumerate([-.933,-.35,.254,.848]):
        m.box((x,-.713,1.237),(.522,.434,.061),D,.009)
        m.box((x,-.784,1.277),(.071,.251,.044),Q,.009)
    for x in [-1.076,.0,1.076]:
        m.tube((x,-1.164,1.249),(x,-1.126,1.494),.013,S,7)
        m.band(x,-1.163,1.249,.031,.034,Q,9)
    with basis(m,0.,-1.144,1.371,-.151,'x'):
        pane(m,0.,0.,.0,2.168,.241,CLEAR)
    m.box((.0,-1.119,1.494),(2.188,.017,.017),Q,.003)
    bandlight(m,.0,-.604,2.329,3.071)
def build(w):
    w.p.credit+=SITES
    w.p.notes.append('Paletas. The bright pink mobile trailer and pole sign are based on the June street view and Southbank Centre gallery. Art, flavours and stall fittings are original, illustrative details.')
    m=Surface();c=Module()
    underbody(m,c,W,B,.309);shell(m);hatch(m)
    w.add(POPS,m,c)
    for x in [-.77,.77]:warm(w.p,POPS,x,-.727,2.361,(x,.273,1.363),86,78,(1.,.903,.765))
    for j,(eye,aim,f)in enumerate([((-3.271,-5.804,1.685),(.04,-.573,1.76),67),((.971,-2.976,1.66),(-.18,-.343,1.913),78),((2.342,-2.013,1.476),(.885,-.866,1.341),78),((2.741,-3.413,.921),(.145,-.906,.708),69),((-.271,-4.871,1.676),(-.12,-.371,1.715),72)]):
        for sky in [1,5]if j==0 else [1]:w.cameras.append(POPS.view(8000+j,eye,aim,f,sky))
