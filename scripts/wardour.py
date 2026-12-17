"""Wardour Street W1. South-to-north west frontage, May 2026.
Survey widths, photographed shop divisions, individual upper elevations.
Merchandise, small fittings and the room layouts are interpretations.
"""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spring_gardens import *
import stockroom as st
from mixed_type import print_line,cast,layout
from street_fragments import add
from equipment import sphere
import numpy as np

REF=[192948515,170428037,23728009,23728049,95066285]
SITE='https://chinatown.co.uk/en/brands/'
BURG='Bordeaux';GILT='Old gilt';BRASS='Bell metal';DARK='Black bronze'
RED='Post red';TEA='Old oak';CORN='Cill white';BONE='Bone china'
STRAW='Civic cream';BLACK='Tarred iron'
DEPTH=7.47
PROFILE=10.42
def type0(m,s,x,y,z,w,h,mat='Vellum',font=1,kern=33,d=.022):
    size=cast(m,s,x,y,z,w,h,mat,font,kern,d)
    if not size[0]:raise ValueError(('Missing inscription',s,font))
    return size
def disc(m,x,y,z,r,material,th=.027,steps=36):
    m.tube((x,y,z),(x,y+th,z),r,material,steps)
def food(m,x,y,z,r=.131,kind=0):
    # Blue rim, porcelain bowl, noodle loops, spring onions, vegetables.
    s=r/.133
    with basis(m,x,y,z,scale=(s,s,s)):
        m.band(0,0,.006,.058,.012,BONE,18)
        m.band(0,0,.047,.052,.085,BONE,27,.133)
        m.band(0,0,.092,.133,.008,'Cobalt',24)
        m.band(0,0,.094,.126,.008,'Roast' if kind else 'Cafe gold',24)
        if kind==0:
            for i in range(5):
                with basis(m,.012*math.sin(i*5.),.016*math.cos(i*7.),.103+i*.002,i*.917):
                    nodes=[(.082*math.cos(u),.039*math.sin(u),.003*math.sin(u*4.))for u in np.linspace(0.,5.97,14)]
                    relief(m,nodes,.0031,'Vellum',5)
        for j in range(8):
            a=j*2.405
            sphere(m,.069*math.cos(a),.071*math.sin(a),.106+.012*(j%2),.017,.029,.009,('Roast','Clover','Porcelain','Cayenne')[j%4],6,3)
        for sx in (-1,1):m.tube((-.066,-.095+sx*.007,.114),(.189,-.050+sx*.007,.114),.0038,'Old oak',7)
def bbq(m,x,y,z,links=False):
    # Model the suspended roast display, individual hooks, glazing,
    # steel hanger and tray rather than a decal on the window.
    m.tube((x,y,z),(x,y-.008,z-.114),.0036,'Nickel',8)
    m.arc(x,y,z-.092,.033,.044,3.23,2*pi+.688,.004,'Nickel',15,6)
    if links:
        for t in (-.059,.056):
            for i in range(5):
                sphere(m,x+t+.01*math.cos(i*2.55),y,z-.152-i*.068,.061,.052,.063,'Cayenne'if i%3 else 'Roast',11,6)
        return
    with basis(m,x,y,z-.162,.43):
        for a,b,c,rx,ry,rz in [(0.,0.,-.212,.131,.089,.195),(.016,0.,-.056,.063,.041,.088),(-.021,0.,-.004,.044,.038,.057),(-.099,0.,-.351,.052,.047,.076),(.098,0.,-.351,.052,.047,.076)]:
            sphere(m,a,b,c,rx,ry,rz,'Roast',16,9)
        for s in (-1,1):
            m.tube((s*.07,.022,-.317),(s*.11,.0,-.452),.028,'Roast',10)
            m.tube((s*.081,-.021,-.124),(s*.107,-.047,-.305),.035,'Cayenne',10)
def carving(m,x,y,w):
    m.box((x,y,.536),(w,.597,1.056),'Ceramic',.017)
    m.box((x,y,.792),(w+.025,.633,.069),'Alloy',.009)
    m.box((x,y,.989),(w+.051,.731,.057),'Nickel',.007)
    for s in (-1,1):
        m.box((x+s*(w*.5-.031),y,1.552),(.038,.469,1.18),'Alloy',.004)
        m.box((x+s*(w*.5-.032),y,2.125),(.047,.55,.064),'Nickel',.004)
    m.box((x,y,2.167),(w+.02,.483,.092),'Alloy',.008)
    m.box((x,y,2.116),(w*.88,.194,.017),'Lamp globe',.003)
    m.tube((x-w*.5,y,2.016),(x+w*.5,y,2.016),.014,'Nickel',10)
    n=max(1,round(w/.309))
    for j in range(n):
        u=x+w*((j+.5)/n-.5)
        with basis(m,u,y-.018,0.,math.sin(j*2.94)*.395):bbq(m,0.,0.,2.034,j%3==1)
        m.box((u,y,1.035),(w/n-.026,.471,.034),'Steel',.008)
        for k in range(3):
            sphere(m,u+.038*(k-1),y+.095*(k-1),1.08,.067,.054,.038,'Roast',8,4)
    for j in range(2):
        for k in range(23):m.box((x,y-.311,.237+.245*j+k*.008),(w-.114,.017,.004),'Steel')
def tart(m,x,y,z,s=1.,flavour=0):
    with basis(m,x,y,z,scale=(s,s,s)):
        if flavour==0:
            m.band(0,0,.017,.036,.033,'Cafe gold',15,.056)
            m.band(0,0,.033,.049,.011,'Corn',20)
            for j in range(9):
                a=2.4*j;r=.038*(.5+(.5*math.sin(j)))
                m.band(math.cos(a)*r,math.sin(a)*r,.039,.0036,.0013,'Roast',6)
        elif flavour==1:
            sphere(m,0.,0.,.043,.076,.069,.048,'Cafe gold',14,7)
            for u in range(3):
                for v in range(3):
                    m.box(((u-1)*.038,(v-1)*.034,.091-.009*(abs(u-1)+abs(v-1))),(.036,.031,.012),'Corn',.005)
        else:
            m.band(0.,0.,.026,.055,.052,'Roast',16,.06)
            m.band(0.,0.,.062,.061,.026,'Vellum',16,.054)
            m.band(0.,0.,.074,.055,.007,BONE,16)
            sphere(m,.0,.0,.096,.021,.019,.027,'Claret',8,5)
            sphere(m,-.014,.017,.083,.017,.012,.004,'Clover',8,4)
def cakecase(m,x,y,w,tiers=4):
    m.box((x,y,.351),(w,.669,.687),'Vellum',.017)
    m.box((x,y,.139),(w+.016,.712,.198),'Steel',.007)
    m.box((x,y,.593),(w+.026,.694,.061),'Cafe gold',.007)
    for j in range(tiers):
        z=.688+.274*j
        m.box((x,y,z),(w,.572,.021),'Alloy',.006)
        m.box((x,y-.275,z-.012),(w,.026,.037),BRASS,.004)
        m.box((x,y-.164,z+.221),(w-.087,.027,.017),'Lamp globe',.003)
        n=max(4,math.floor(w/.158))
        for k in range(n):
            for row in range(2):
                u=x+w*((k+.5)/n-.5)
                v=y+(row-.5)*.206
                tart(m,u,v,z+.013,.932,j%3)
        for u in (-1.,1.):
            m.box((x+u*w*.25,y-.234,z+.048),(.129,.011,.065),'Vellum',.003)
            for k in range(3):m.box((x+u*w*.25,y-.241,z+.06-k*.016),(.086-.008*k,.002,.007),'Old oak')
    for sg in (-1,1):
        for sy in(-1,1):m.box((x+sg*(w*.5-.016),y+sy*.305,.677+.134*tiers),(.035,.035,.273*tiers),'Nickel',.004)
    m.box((x,y,.688+.272*tiers),(w+.028,.671,.034),'Walnut',.008)
    glass(m,x,y-.303,.688+.135*tiers,w-.052,.268*tiers)
def roomset(m,w,door_at,role,side=1,deep=DEPTH):
    warm='Civic cream'if role in ('bread','tpt')else 'Walnut' if role in ('seasons','town')else 'Old oak.001'
    with basis(m,w*.5):
        room(m,w,3.027,deep,'shop' if role in ('bread','tpt','take') else 'bistro',warm,.07,False)
    center=w*.5
    # Keep the aisle continuous on the inward swing of the leaf.
    for j in range(3):
        v=1.389+j*1.985
        for u in np.linspace(.776,w-.776,max(2,round(w/2.236))):
            pendant(m,u,v,2.332,2.894,.146 if role in ('town','seasons')else .117,role in ('town','seasons','bbq'))
    if role=='bread':
        cakecase(m,w-.889,.651,1.345)
        with basis(m,w-.534,2.49,0.,-pi*.5):
            cakecase(m,0.,0.,2.06,3)
        for j in range(4):
            v=.727+j*.412
            m.box((center,deep-.341,v),(w-.229,.461,.039),'Old oak',.006)
            for k in range(11):
                tart(m,.253+(w-.506)*k/10,deep-.426,v+.022,1.241,(j+1)%3)
        with basis(m,center,deep-1.962,.067):st.counter(m,'bakery')
        return
    if role in ('seasons','tpt'):
        carving(m,.891 if role=='tpt' else w-1.148,.631,1.293 if role=='tpt'else 1.717)
    if role=='take':
        with basis(m,center,2.039,.055,scale=(max(1.,w/2.387),1.,1.)):st.counter(m,'salon')
        for j in range(4):
            u=.523+(w-1.046)*(j+.5)/4
            m.box((u,4.284,1.968),((w-1.084)/4,.049,.747),DARK,.019)
            m.box((u,4.243,1.968),((w-1.274)/4,.016,.691),'Backlit',.005)
            for t in range(5):m.box((u,4.228,1.774+t*.086),((w-2.266)/4,.019,.028),'Old oak')
        return
    if role=='bbq':
        # The extractor tubes are a recognisable part of the Korean grill.
        for k in range(3):
            for sx in (-1,1):
                xx=center+sx*(w*.5-1.152);v=1.328+k*1.735
                m.band(xx,v,2.215,.087,1.483,'Copper' if 'Copper'in pk.palette else 'Tarnished copper',18)
                m.band(xx,v,1.54,.216,.253,BRASS,21,.089)
                m.band(xx,v,1.412,.221,.044,'Nickel',22,.202)
    with basis(m,center,deep-1.247,.063):st.counter(m,'bar'if role=='town'else 'dining')
    if role in ('town','bbq','seasons','beer'):
        drinkwall(m,center,deep-.277,min(4.252,w-.62),1.123,3,1)
    for sg in (-1,1):
        if w<4.484 and sg!=side:continue
        u=(1.092 if sg<0 else w-1.092)
        for j in range(3):
            v=1.328+j*1.735
            if j==0 and ((role=='tpt'and sg<0) or (role=='seasons'and sg>0)):continue
            if v<1.85 and abs(u-door_at)<1.144:continue
            with basis(m,u,v,.071,pi/2):
                st.bistro(m,'wok')
                food(m,-.152,.165,.774,.114,j%2)
                m.band(0.,.252,.859,.03,.174,'Claret glass',11,.018)
                m.band(.024,.182,.805,.037,.06,BONE)
        for j in range(3):
            with basis(m,.18 if sg<0 else w-.18,1.814+j*1.917,1.779,(1 if sg<0 else -1)*pi*.5):
                if role in ('town','seasons','tpt'):
                    m.box((0.,.0,0.),(.695,.043,.844),DARK,.012)
                    m.box((0.,-.026,0.),(.603,.033,.765),'Vellum',.009)
                    type0(m,('叉燒','燒鵝','雲吞麵')[j],0.,-.054,.283,.49,.096,'Post red',8)
                    for k in range(6):
                        m.box((0.,-.047,.142-.074*k),(.446-.037*(k%3),.005,.021),'Old oak')
                else:st.framed(m,0.,0.,0.,.817,.913,j%3)
def sashrun(m,w,top,n,rows,stone,style='brick',corner=False,first=3.818):
    # Variable heights and window positions follow the individual holdings,
    # including the projecting bay at Four Seasons.
    mid=w*.5
    soffit=top-.725
    m.box((mid,-.038,(first+top)*.5),(w,.17,top-first),stone,.009)
    m.box((mid,PROFILE-.034,(7.813+16.313)*.5),(w,.102,16.313-7.813),'Brick',.003)
    m.box((mid,PROFILE*.5,top-.179),(w,PROFILE,.132),'Roof lead',.011)
    m.box((mid,.075,top-.201),(w,.373,.269),'Roof lead',.018)
    for s in(-1,1):
        u=mid+s*(mid-.046)
        m.box((u,PROFILE*.5,8.854),(.091,PROFILE,2.181),stone,.015)
        m.box((u,PROFILE*.5,(top+9.618)*.5),(.092,PROFILE,top-9.618),stone,.015)
        m.box((u,PROFILE*.5,top+.086),(.157,PROFILE,.071),'Stone',.012)
        if corner:
            count=max(1,round((soffit-first)/.313))
            for k in range(count):
                m.box((mid+s*(mid-.098),-.161,first+.1+k*.313),(.208 if k%2 else .323,.14,.29),'Dressed',.012)
        if s==1:
            # Cast-iron soil pipes have two-piece offsets at cornices.
            m.tube((u,-.212,first+.032),(u,-.212,top-.117),.044,BLACK,12)
            for z in np.arange(first+.412,top-.38,1.412):m.band(u,-.212,z,.058,.074,BLACK,12)
    step=(soffit-first)/rows
    for j in range(rows):
        y0=first+j*step
        h=step*(.677 if j==0 else .612)
        z=y0+step*.508
        if style=='oriel'and j<2:
            u=w*.456;wide=w*.679
            m.box((u,-.238,z),(wide,.485,step+.01),'Civic cream',.017)
            gridwindow(m,u,-.662,z,wide-.357,h,'Cill white','Stone sash','transom',4,2,.22,.066,sill=.095,head=False)
            if j==0:
                for k in range(6):
                    v=u+wide*((k+.5)/6-.5)
                    m.arc(v,-.517,z+h*.697,wide/12,.163,0.,pi,.022,'Stone sash',11,6)
            if j==1:pediment(m,u,-.543,z+h*.5+.183,wide+.214,.485,'Stone sash',.434)
            u=w-.817
            gridwindow(m,u,-.263,z,.71,h*.97,'Stone sash','Brick red','sash',2,3,bar=.041,head=False)
        else:
            for k in range(n):
                u=w*((k+.5)/n-.5)
                u+=mid-u*.13
                dw=min(1.427,(w/n)*(.539 if n>1 else .556))
                if style=='rouge' and j==0:dw=w*.609
                pale=style in ('stucco','plaster','cream')
                paint='Cill white' if pale or style!='rouge' else DARK
                surround='Dressed'if pale else stone
                gridwindow(m,u,-.272,z,dw,h,paint,surround,'sash',2 if dw<1.415 else 3,4 if style in('brick','plaster')else 2,.192,.031,sill=.089,head=style=='stucco')
                if style in ('brick','rouge'):
                    lintel_arch(m,u,-.216,z+h*.5+.078,dw+.196,.081 if style=='brick'else .197,'Brick red',.191,.0,.157,11)
                    if style=='rouge':
                        m.box((u,-.311,z+h*.5+.252),(.197,.093,.249),'Portland',.008)
                if style=='stucco':
                    volute(m,u,-.296,z+h*.5+.192,.081,'Portland')
        if j>0 and style in('plaster','stucco','oriel'):mould(m,0,w,-.093,y0,stone,.552,'Dressed')
    mould(m,0,w,-.117,top-.342,stone,.88,'Stone sash')
    if style=='oriel':dentil(m,.129,w-.129,-.257,top-.506,'Dressed')
    # Slate coping, lead flashings and the observed party chimney.
    m.box((mid,-.115,top-.064),(w+.059,.441,.119),'Stone sash',.017)
    for k in range(3):
        m.box((mid,2.931+k*2.315,top-.067),(w-.091,.04,.105),'Slate',.009)
    if style in ('brick','rouge'):
        u=w-.278;v=4.936;z=top+.473
        m.box((u,v,z),(.469,2.233,1.672),'Brick',.012)
        m.box((u,v,z+.828),(.576,2.334,.107),'Portland',.018)
        for j in range(4):
            y=v+(j-1.5)*.548
            m.band(u,y,z+1.141,.167,.533,'Cayenne',15,.121)
            m.band(u,y,z+1.376,.144,.076,'Brick red',16)
def frontage(m,w,wood,sign,door_at,wd=1.092,ground=3.722,stall=.33,panes=2,finish='Nickel',glazed=True,screen=True):
    # All door leaves are physical surfaces. Deep reveals on both jambs.
    h=2.718
    glassbar=door_at-wd*.5;right=door_at+wd*.5
    slab(m,.0,w,-.096,h,ground,sign,.255)
    for u in (.077,w-.077):
        jamb(m,u,-.076,0.,.148,ground,.324,wood,wood,0)
    for u in (glassbar-.049,right+.049):
        m.box((u,.024,h*.5),(.098,.379,h),wood,.011)
        m.box((u,-.163,h*.5),(.071,.045,h-.081),finish,.006)
    for lo,hi in ((.144,glassbar-.071),(right+.071,w-.144)):
        if hi-lo<.053:continue
        if hi-lo<.344:slab(m,lo,hi,-.05,0,h,wood)
        else:bay(m,(lo+hi)*.5,-.022,.016,hi-lo,h-.033,wood,stall,max(1,round((hi-lo)/(1.091 if panes>1 else 1.92))),panes,.322 if panes>1 else 0.,False,finish,.052)
    m.box((door_at,.106,2.369),(wd+.021,.251,.085),wood,.009)
    glass(m,door_at,.128,2.544,wd-.049,.305)
    if screen:
        door(m,door_at,.121,.028,wd,2.292,wood,finish,1 if glazed else 0,1,1,1 if door_at<w*.5 else -1,.222 if glazed else 0.,False,True)
    m.box((door_at,-.031,.035),(wd+.19,.604,.092),'Scott granite',.015)
    m.box((door_at,-.218,.088),(wd+.059,.096,.017),finish,.004)
    for z in (ground-.108,ground-.035):m.box((w*.5,-.172,z),(w,.263,.063),wood,.008)
    for u in (.261,w-.257):
        m.box((u,-.249,2.714),(.087,.132,.067),wood,.009)
        m.band(u,-.26,2.628,.031,.111,'Lamp globe',10)
    m.box((w*.5,.081,-.122),(w-.021,.176,.269),'Stone',.007)
def boxes(m,w,bottom=.099,rail=True):
    for k in range(4):
        h=bottom+k*.067
        m.box((w*.5,-.111,h),(w-.289,.019,.053),'Scott granite',.004)
        if rail:m.box((w*.5,-.124,h-.023),(w-.273,.006,.007),'Alloy')
def lantern(m,x,y,z,s=.23,colour=RED,printname=''):
    with basis(m,x,y,z,scale=(s,s,s)):
        sphere(m,0,0,0,.941,.919,1.274,colour,22,10)
        m.band(.0,.0,1.206,.419,.102,BRASS,17)
        m.band(.0,.0,-1.206,.426,.126,'Cafe gold',17)
        for k in range(9):
            z0=-.96+.24*k
            radius=.942*math.sqrt(1.-(z0/1.274)**2)
            m.band(0,0,z0,radius,.014,'Burgundy',19)
        for k in range(6):
            a=pi*k/3
            m.tube((.26*math.cos(a),.26*math.sin(a),-1.151),(.164*math.cos(a),.164*math.sin(a),-1.75),.018,'Corn',6)
        if printname:type0(m,printname,0.,-.944,.0,.865,.875,'Old gilt',8,21,.014)
def old_town(w):
    m=Module();cx=w*.5;u=3.942
    roomset(m,w,u,'town',-1)
    # Recessed oak leaves and navy pilasters. Sign centred on the two
    # display bays. Raised vertical Chinese lettering on the right stile.
    wood='Old Town purple'
    frontage(m,w,wood,wood,u,1.046,3.927,.402,1,GILT)
    shield(m,cx,-.251,3.325,w-.071,1.065,wood,DARK,wood,.065)
    type0(m,'Old',cx-.651,-.302,3.506,1.293,.446,'Vellum',2,46,.036)
    type0(m,'Town',cx-.633,-.303,3.145,1.346,.291,'Vellum',2,17,.036)
    type0(m,'97',cx+.701,-.309,3.355,.998,.635,GILT,0,44,.041)
    for x0 in (.125,w-.121):
        jamb(m,x0,-.196,.0,.249,3.917,.396,wood,wood,1)
        pediment(m,x0,-.256,3.881,.42,.187,wood,.354)
    cloth(m,cx,-.232,2.921,w-.134, .815,.265,'Old Town canvas','Vellum',False)
    type0(m,'Old Town 97',cx,-1.074,2.54,1.611,.139,'Vellum',2)
    for j,s in enumerate('97'):
        type0(m,s,w-.146,-.439,1.671-j*.277,.206,.219,GILT,8,16,.021)
    for k in range(3):banner_lamp(m,.584+(w-1.168)*k/2,-.26,3.889,arm=.354)
    disc(m,w-.246,-.661,2.783,.258,'Old Town canvas',.188)
    type0(m,'97',w-.246,-.675,2.78,.237,.201,'Vellum',2,16,.016)
    sashrun(m,w,13.344,1,3,'Brick red','rouge',False,3.831)
    return m
def menu_dishes(m,x,y,z,w,count):
    # Street-level picture strip, built from solids and enamel rounds.
    m.box((x,y,z),(w,.022,.384),'Tangerine',.007)
    for j in range(count):
        u=x+w*((j+.5)/count-.5)
        disc(m,u,y-.021,z+.02,.147,BONE,.009,17)
        with basis(m,u,y-.043,z+.027,pi/2,'x',(.852,.852,.247)):
            food(m,0,0,0,.111,j%3)
        m.box((u,y-.022,z-.149),(.166,.019,.021),'Vellum',.004)
def cafe_tpt(w):
    m=Module();cx=w*.5;u=w-.693
    roomset(m,w,u,'tpt',-1)
    frontage(m,w,'TPT orange','Dressed',u,1.038,3.761,.394,1,'Nickel')
    m.box((w-.146,-.212,1.923),(.291,.183,3.551),'Coat black',.012)
    slab(m,.086,w-.329,-.231,2.691,3.716,'Porcelain',.088)
    type0(m,'café',cx-.645,-.339,3.27,1.014, .411,'TPT orange',6,2,.057)
    type0(m,'TPT',cx+.543,-.352,3.276,1.013, .416,'TPT orange',1,32,.059)
    type0(m,'Chinese street food',cx+.533,-.314,2.914,1.464,.135,'Cayenne',7,13)
    for k,c in enumerate('大排檔'):type0(m,c,.395,-.316,3.423-k*.241,.201,.22,'Cayenne',8)
    a=u-.598
    menu_dishes(m,(a+.103)*.5,-.131,.681,a-.105,5)
    for i in range(6):
        m.box((a*.5+.069,-.111,.105+i*.035),(a-.221,.035,.019),'Alloy',.003)
    for k in range(2):
        m.box((.458,.044,1.034+.239*k),(.381,.011,.188),'Vellum'if k else 'Corn',.006)
        m.box((.436,.027,1.013+.239*k),(.177,.004,.026),DARK)
    m.box((u,.064,1.351),(.359,.011,.201),'Corn',.008)
    type0(m,'OPEN',u,.053,1.341,.202,.072,DARK,1)
    for site in (.147,w-.137):volute(m,site,-.316,3.28,.124,'Stone sash')
    mould(m,.0,w,-.118,3.778,'Dressed',.881)
    sashrun(m,w,15.579,2,3,'Dressed','stucco',False,3.731)
    # Small street plate visible at upper left on the white stucco.
    m.box((.594,-.268,4.923),(1.147,.091,.588),'Porcelain',.022)
    m.frame(.594,-.324,4.923,1.123,.559,.019,.023,BLACK,.004)
    type0(m,'WARDOUR',.596,-.346,5.039,.949,.129,DARK,1,36,.011)
    type0(m,'STREET',.491,-.35,4.886,.725,.131,DARK,1,42,.011)
    type0(m,'W1',.976,-.356,4.886,.2,.097,'Post red',1,33,.011)
    type0(m,'CITY OF WESTMINSTER',.594,-.352,4.738,.959,.046,'Post red',1,53,.008)
    return m
def dinner_sign(m,x,y,z,w,h):
    m.box((x,y,z),(w,.044,h),'Bordeaux',.013)
    for j,t in enumerate('文興酒家'):
        u=x+(j-1.5)*w*.214
        disc(m,u,y-.036,z+h*.099,.114*w,'Cafe gold',.019)
        type0(m,t,u,y-.071,z+h*.091,.188*w,h*.44,'Black',8,51,.029)
    type0(m,'CHINESE RESTAURANT',x,y-.064,z-h*.337,w*.858,h*.135,'Vellum',1,64,.029)
def sideentry(m,u,timber,number=None):
    m.box((u,-.205,1.388),(1.033,.224,2.814),'Recess dark',.019)
    door(m,u,-.336,.034,.894,2.367,timber,'Bronze',0)
    for s in (-1.,1.):m.box((u+s*.482,-.346,1.399),(.069,.135,2.781),timber,.011)
    glass(m,u,-.336,2.569,.941,.303)
    m.frame(u,-.365,2.564,.969,.341,.037,.083,'Cill white',.006)
    if number:type0(m,number,u,-.442,2.569,.397,.146,'Vellum',1,43,.019)
    m.box((u,-.344,.038),(1.014,.368,.083),'Scott granite',.011)
def seasons(w):
    m=Module();cx=w*.5;u=1.96
    roomset(m,w,u,'seasons',1)
    frontage(m,w,'Burgundy','Walnut',u,1.194,3.974,.398,2,'Alloy')
    sideentry(m,.552,'Burgundy','21A')
    # Glazed stair entry on the right return.
    u2=w-.659
    # Leave the glazed display behind this narrow, separately measured stair.
    m.box((u2,-.068,1.382),(1.073,.167,2.738),'Recess dark',.018)
    door(m,u2,-.18,.035,1.034,2.441,'Black bronze','Nickel',0)
    type0(m,'23',u2,-.249,2.552,.254,.157,GILT,1,52,.017)
    for j in range(4):
        x=cx+(j-1.5)*1.389
        m.box((x,-.429,2.667),(.763,.268,.069),DARK,.017,rotate(.154,'x'))
        m.box((x,-.45,2.623),(.681,.185,.014),'Lamp globe',.005)
        for s in (-1,1):m.tube((x+s*.242,-.182,2.759),(x+s*.242,-.349,2.698),.012,'Steel',8)
    slab(m,.168,w-.178,-.275,2.936,3.929,'Old oak.001',.176)
    dinner_sign(m,cx,-.381,3.423,2.768,.981)
    for k,s in enumerate(('Four','Seasons')):
        type0(m,s,1.274+(w-2.548)*k,-.413,3.496,1.798,.414,'Cafe gold',7,42,.039)
    type0(m,'Wardour Street Branch',w-1.25,-.403,3.085,1.693,.103,'Vellum',3,38,.022)
    for x in (.136,w-.137):
        jamb(m,x,-.181,0.,.214,3.904,.408,'Portland','Dressed',1)
        volute(m,x,-.376,3.112,.121,'Dressed')
    cloth(m,cx,-.232,2.883,w-.381,.54,.133,'Burgundy','Oxblood')
    for sg in (-1,1):
        m.box((cx+sg*2.656,-.792,2.631),(1.451,.03,.218),DARK,.008)
    type0(m,'23',.592,-.831,2.634,.291,.162,'Vellum')
    for s in (-1,1):
        with basis(m,w-.23,-.959,2.933,s*pi/2):
            dinner_sign(m,0.,-.063,0.,1.205,.643)
    m.tube((w-.23,-.132,3.313),(w-.23,-1.612,3.313),.054,'Alloy',11)
    m.box((w-.227,-.954,3.235),(.194,1.306,.061),'Lamp globe',.014)
    for k in range(3):
        m.box((cx+(k-1)*1.718,-.433,3.937),(1.704,.086,.055),'Lamp globe',.008)
    for i in range(2):
        x=1.033+.618*i
        lantern(m,x,.412,2.184,.169,RED,'福')
    sashrun(m,w,16.478,3,3,'Brick red','oriel',True,3.927)
    return m
def bakery(w):
    m=Module();cx=w*.5;u=.778
    roomset(m,w,u,'bread')
    frontage(m,w,STRAW,'Civic cream',u,.997,3.674,.236,1,'Burgundy')
    m.box((cx,-.198,3.21),(w-.037,.118,.947),STRAW,.018)
    t='Bread lettering'
    disc(m,.52,-.331,3.277,.282,t,.079)
    for j in range(5):
        a=2*pi*j/5
        disc(m,.52+.074*math.cos(a),-.354,3.277+.087*math.sin(a),.034,'Vellum',.026,12)
    type0(m,'CHINATOWN',1.807,-.324,3.412,1.706,.225,t,1,15,.038)
    type0(m,'BAKERY',1.506,-.327,3.126,1.127,.221,t,1,25,.038)
    cloth(m,cx,-.206,2.839,w-.099, .698,.255,'Bread canopy',STRAW,False)
    type0(m,'唐人餅家',.608,-.948,2.487,.728,.141,'Vellum',8,18)
    type0(m,'CHINATOWN BAKERY',1.977,-.944,2.496,1.708,.141,'Vellum',1,14)
    for k in (-1,1):
        disc(m,cx+k*(cx-.29),-.068,2.335,.153,DARK,.064)
        for i in range(5):m.box((cx+k*(cx-.29),-.087,2.252+.042*i),(.212,.023,.016),'Steel',.004)
    sashrun(m,w,12.445,2,3,'Brick','brick',False,3.628)
    # Slender traditional pole on the adjacent party pier, visible in the
    # 2026 photograph. Slats physically follow the cylindrical glass.
    x=.098;y=-.28;z=4.228
    m.band(x,y,z,.091,.54,'Porcelain',20)
    for j,mat in enumerate(('Cayenne','Cobalt')):
        path=[(x+.092*math.cos(a),y+.092*math.sin(a),z-.223+(a-j*pi)*.443/(pi*4.))for a in np.linspace(j*pi,(4+j)*pi,51)]
        relief(m,path,.019,mat,6)
    for k in (-1,1):
        m.band(x,y,z+k*.262,.114,.092,'Alloy',21)
        m.tube((x,y+.04,z+k*.26),(x,.0,z+k*.26),.023,DARK,9)
    return m
def noodle(w):
    m=Module();u=4.737;c=w*.5
    roomset(m,w,u,'beer')
    frontage(m,w,'Burgundy',STRAW,u,1.121,3.71,.326,2,STRAW)
    m.box((c,-.196,3.196),(w-.052,.114,.962),STRAW,.011)
    type0(m,'NOODLE',c-1.006,-.302,3.223,1.383,.335,'Bordeaux',3,64,.029)
    type0(m,'AND',c-.114,-.303,3.259,.278,.133,'Bordeaux',3,31,.029)
    type0(m,'BEER',c+.762,-.302,3.223,1.159,.335,'Bordeaux',3,69,.029)
    for i in (-1.,1.):
        m.box((c-.114,-.293,3.227+i*.095),(.258,.024,.014),'Burgundy',.004)
    for j in range(4):
        x=.311+(w-1.371)*j/3
        banner_lamp(m,x,-.218,3.844,'Burgundy',.236)
    mould(m,.0,w,-.183,3.781,'Civic cream',.816)
    # Continuous four upper lights and a narrow panelled secondary entry.
    m.box((w-.476,-.117,1.339),(.816,.251,2.714),'Bordeaux',.009)
    door(m,w-.473,-.238,.041,.758,2.371,'Burgundy','Brass'if 'Brass'in pk.palette else 'Old gilt',0)
    cloth(m,c,-.204,2.877,w-.195,.192,.051,'Civic cream','Dressed')
    sashrun(m,w,12.941,3,3,'Civic cream','plaster',False,3.769)
    return m
def pocha(w):
    m=Module();c=w*.5;u=5.745
    roomset(m,w,u,'bbq')
    frontage(m,w,BURG,'Pocha red',u,.922,3.815,.309,1,'Black')
    # An arcade with the small Rupert Court plaque sits directly over the
    # left of the business. The observation concerns the upper recess.
    type0(m,'POCHAWA GRILL',c,-.272,3.457,3.68, .337,'Pocha green',1,22,.048)
    type0(m,'포차와 그릴',c,-.287,3.086,1.561,.216,'Cobalt',9,18,.047)
    cloth(m,c,-.238,2.792,w-.255,.776,.235,'Black bronze','Claret',False)
    type0(m,'POCHAWA GRILL',c,-1.046,2.437,2.321,.109,'Burgundy',1)
    for k in range(7):
        x=.484+k*(w-.968)/6.
        plant(m,x,-.161,3.831,.542,.156,'Black',False,False)
        m.box((x,-.229,3.891),((w-.287)/7,.441,.213),'Black',.013)
    sashrun(m,w,12.851,3,3,'Civic cream','plaster',False,3.789)
    u0=1.23
    # Upper arcade is set forward over the restaurant. Retain daylight
    # shading on the arch soffit, painted street plate and two stone stops.
    m.box((u0,-.457,5.453),(2.621,.154,3.152),'Reveals',.014)
    sweep(m,u0,-.626,5.689,1.922,7.251,'Dressed','Stone sash',1.,1,fan=False)
    for side in (-1,1):
        m.box((u0+side*1.074,-.631,4.733),(.221,.315,1.919),'Stone sash',.013)
        m.box((u0+side*1.074,-.739,5.647),(.322,.311,.159),'Dressed',.009)
    m.box((u0,-.586,5.136),(1.391,.086,.54),'Vellum',.011)
    for j,s in enumerate(('RUPERT','COURT W1')):type0(m,s,u0,-.661,5.263-.16*j,.975,.145,'Burgundy'if j else DARK,1,42,.012)
    type0(m,'CITY OF WESTMINSTER',u0,-.661,4.946,1.164,.046,'Post red',1,32,.012)
    return m
def bunsik(w):
    m=Module();c=w*.5;u=3.198
    roomset(m,w,u,'take')
    frontage(m,w,'Bunsik lemon','Bunsik lemon',u,1.104,3.839,.392,2,'Corn')
    m.box((c,-.186,3.339),(w-.061,.187,1.053),'Bunsik lemon',.011)
    sideentry(m,.627,'Bunsik lemon')
    for j,s in enumerate(('Bunsik','분식')):
        type0(m,s,c,-.331,3.549-j*.454,2.687-j*.987,.367,'Bunsik letters',7 if not j else 9,21,.04)
    for k in range(2):
        m.band(.337+(w-.674)*k,-.357,3.548,.081,.062,'Lamp globe',16)
    sashrun(m,w,12.935,2,3,'Civic cream','plaster',False,3.781)
    return m
def street(w):
    def place(t):
        key,number,name,fn,h,top,category,us,desc,sites,finish=t
        row=w.unit[key]
        width=row['e']-row['s']
        lights=[(width*.5,2.516,-1.156,293,5.42),(width*.5,2.465,-4.391,463,5.95),(width*.513,2.762,-6.431,301,4.609)]
        if width>4.349:lights.extend([(width*.169,2.373,-1.458,195,4.42),(width*.834,2.411,-1.317,232,4.48)])
        if fn in (seasons,bakery,cafe_tpt):
            lights.append((width*.5,3.371,.452,56,3.35))
        label=name+' | '+str(number)+' Wardour Street'
        return add(w,key,fn,'Wardour Street',label,REF,desc,sites,h,DEPTH,top,category,us,
                   lights,reach=.284,roof=PROFILE,col=finish)
    sc=[
    ('n13550924146',19,'Old Town 97',old_town,3.018,13.344,'wok',[3.942],
      'Blue cloth, two-level serif name, brick upper floors, round blade. Omit illegible door text.',
      ['https://www.theinfatuation.com/london/reviews/old-town-97'],'navy'),
    ('w993781421',21,'大排檔 café TPT',cafe_tpt,2.84,15.579,'wok',[2.914],
      'Orange right door and raised letters, suspended roast window behind the menu strip. Westminster enamel street plate.',
      [SITE+'cafe-tpt/'],'orange'),
    ('n13550924147',23,'文興酒家 Four Seasons',seasons,2.96,16.478,'wok',[1.96,.552,6.685],
      'Oriel, weathered brick and white quoins, twin circular character panels, hanging illuminated sign. 21A entrance, restaurant entrance and right stair.',
      [SITE+'four-seasons/'],'mahogany'),
    ('w993781422',25,'唐人餅家 Chinatown Bakery',bakery,2.847,12.445,'bakery',[.778],
      'Narrow frontage, stacked raised wordmark, orange valance and illuminated counter. Poles on party wall. Pastry contents interpreted.',
      [SITE+'chinatown-bakery/'],'cream'),
    ('n13550924149',27,'Noodle and Beer',noodle,2.894,12.941,'ramen',[4.737],
      'Ivory fascia, maroon-frame glazing, 2026 finish supersedes the earlier green pre-opening frontage.',
      ['https://www.noodleandbeer.co.uk/'],'cream and burgundy'),
    ('n13550924150',29,'Pochawa Grill',pocha,2.902,12.851,'wok',[5.745],
      'Green letters, Korean lettering, black hood and planting, recessed Rupert Court plaque behind the arch.',
      [SITE+'pochawa-grill/'],'vermilion'),
    ('n13550924148',31,'Bunsik',bunsik,2.879,12.935,'fast_food',[3.198,.627],
      'Blue Korean and English lettering on bright yellow, divided fanlights and street-facing counter.',
      ['https://www.bunsik.co.uk/locations/chinatown'],'yellow')]
    for row in sc:
        item=place(row)
        if row[1]==29:
            # The adjacent unit edge controls this party line.
            assert abs(item['end']-64.886)<.03
