"""South Kensington station. A street-level reconstruction of the two arcade portals.
Use the surveyed door centres to keep the old through route, even with skewed frontages.
"""
from math import atan2, pi, tau, sin, cos, hypot
from random import Random

from forms import Model
from imperial import rod

COLORS={'oxblood':'80272A','tilewine':'652020','claret':'953438','iron':'1C201F',
        'bronze':'CCAB63','underground':'0E2362','litwhite':'FFF1D2',
        'railblue':'192B51','cream':'E7D9BE','alabaster':'E8E2D4','charred':'272424',
        'bill':'8DA29E','vinyl':'B9D0C9','leather':'A6532C','plum':'492736',
        'news':'DFBB88','kaolin':'D9D4C4','tilefloor':'959287','shopstone':'AEA392',
        'setts':'666561','teagreen':'355348','marigold':'E5A934'}


def orb(m,x,y,z,r):
    m.lathe(x,y,[(z+r*sin(a*pi/16),max(.009,r*cos(a*pi/16))) for a in range(-8,9)],
            'litwhite',16)
    m.lathe(x,y,[(z+.73*r,r*.76),(z+.9*r,r*.8),(z+1.3*r,r*.22)],'iron',16)


def filigree(m,x,z,side,up,scale):
    def point(j):
        t=pi*j/9
        r=scale*(1-j/32)
        return x+side*r*cos(t),-.242,z+up*r*sin(t)
    for j in range(25):
        rod(m,point(j),point(j+1),.013,'iron',5)
    a,b,c=point(25)
    m.post(a,b,c-.024,c+.024,.029,'bronze')


def grille(m,x,centre):
    # Open ironwork with separate raised lettering. Narrow bays flank the station name.
    for z in (3.21,3.31,3.85,4.43,4.99):
        m.box(x,-.204,z,2.83,.084,.049,'iron')
    if centre:
        text=[('SOUTH',4.68,.42),('KENSINGTON',4.14,.54),('STATION',3.57,.44)]
    else:
        text=[('METROPOLITAN',4.74,.34),('A N D',4.42,.16),('DISTRICT',4.063,.394),('RAILWAYS',3.56,.397)]
    for word,z,size in text:
        m.text(word,x,-.274,z,2.53,size,'bronze')
    for s in (-1,1):
        m.box(x+1.37*s,-.192,4.172,.043,.096,1.91,'iron')
        filigree(m,x+.43*s,5.172,s,1,.185)
        filigree(m,x+1.084*s,5.067,s,1,.209)
        filigree(m,x+1.185*s,3.578,s,-1,.127)
        for j in range(8):
            t=j/8
            p=(x+1.245*s*t,-.235,5.445-.318*t*t)
            t=(j+1)/8
            q=(x+1.245*s*t,-.235,5.445-.318*t*t)
            rod(m,p,q,.023,'iron',6)


def roundel(xy,z,angle,projection):
    # Double-sided perpendicular projecting sign.
    m=Model('Station • projecting sign',xy,z,angle+pi/2)
    for i in range(48):
        a,b=tau*i/48,tau*(i+1)/48
        vs=[(projection+r*cos(t),v,7.26+r*sin(t)) for v in (-.125,.125)
            for r,t in ((.498,a),(.708,a),(.708,b),(.498,b))]
        m.add(vs,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(2,6,7,3)],'postbox')
    m.box(projection,0,7.26,1.749,.288,.329,'underground')
    m.text('UNDERGROUND',projection,-.157,7.26,1.61,.166,'litwhite')
    m.text('UNDERGROUND',projection,.157,7.26,1.61,.166,'litwhite',pi)
    m.post(projection,0,6.087,7.016,.067,'enamel')
    m.box(projection/2,0,6.22,-projection,.149,.14,'metal')
    return m


def portal(xy,angle,z,north):
    m=Model('Thurloe • station' if north else 'Pelham • station',xy,z,angle)
    for x in (-4.68,-1.56,1.56,4.68):
        if abs(x)>4:
            m.box(x,.085,2.23,.823,.906,6.42,'cream')
            m.box(x,-.371,3.3,.707,.139,3.96,'alabaster')
            for s in (-1,1):
                m.box(x+s*.334,-.474,3.286,.057,.069,3.78,'ashlar')
        else:
            m.lathe(x,0,[(-.26,.276),(.164,.273),(.239,.251),(.291,.23),
                         (.34,.219),(5.17,.207),(5.196,.267),(5.262,.268),
                         (5.348,.317),(5.426,.317)],'cream',24)
        m.box(x,-.01,.024,.578,.602,.414,'iron')
        m.box(x,-.01,.24,.611,.634,.063,'steel')
        y=-.532 if abs(x)>4 else -.317
        m.box(x,y,1.694,.68,.132,1.084,'iron')
        m.box(x,y-.074,1.694,.611,.027,.983,'alabaster')
        m.box(x,y-.093,2.077,.575,.013,.111,'underground')
        m.box(x,y-.089,1.797,.594,.015,.048,'bill')
        for k in range(7):
            m.box(x-.033*(k%3),y-.099,1.287+k*.093,.5-.065*(k%3),.011,.022,'bill')
        rod(m,(x,y,2.141),(x,y-.35,2.42),.023,'iron')
        rod(m,(x,y-.35,2.42),(x,y-.42,2.218),.024,'iron')
        orb(m,x,y-.42,2.028,.158)
    for x in (-3.12,0,3.12):
        grille(m,x,x==0)
        for s in (-1,1):
            for j in range(4):
                m.box(x+s*(1.235+j*.041),.43,1.56,.02,.055,3.3,'iron')
        m.box(x,.41,3.21,2.89,.35,.13,'iron')
    m.box(0,.165,5.845,10.313,1.068,.881,'kaolin')
    m.box(0,.053,6.288,10.426,1.242,.17,'ashlar')
    for i in range(37):
        m.box((i-18)*.274,-.457,6.12,.124,.268,.15,'alabaster')
    for i in range(51):
        x=(i-25)*.2
        top=7.13-.69*max(0,(abs(x)-4.0))**.36
        m.box(x,.026,(top+6.31)/2,.201,.517,top-6.31,'slab')
    m.box(0,.036,7.147,8.17,.66,.132,'ashlar')
    if not north:
        m.box(0,-1.405,5.56,9.33,2.91,.124,'frit')
        m.box(0,-2.813,5.93,9.43,.23,.684,'aluminium')
        m.box(0,-2.94,5.94,9.133,.047,.493,'underground')
        for j in range(13):
            m.box((j-6)*.76,-1.418,5.45,.06,2.83,.116,'iron')
        for j in range(5):
            m.box((j-2)*2.172,-1.42,5.417,.122,2.86,.171,'metal')
        m.text('SOUTH KENSINGTON STATION',0,-2.989,5.945,6.39,.355,'litwhite')
    return m


def red_tiles(m,start,end,h):
    count=round((end-start)/.48)
    w=(end-start)/count
    for i in range(count):
        for j in range(round(h/.275)):
            x=start+w*(i+.5)
            m.box(x,-.128,.1375+j*.275,w-.007,.044,.266,
                  ('claret','oxblood','oxblood','tilewine')[(i*7+j)%4])


def oxblood(xy,z,angle):
    # Leslie Green frontage on the western sweep, continuing the parapet across three arches.
    m=Model('Station • oxblood faience',xy,z,angle)
    w=14.64
    m.box(0,.144,3.43,w,.53,8.14,'tilewine')
    red_tiles(m,-w/2,w/2,4.23)
    for j in range(3):
        x=4.63*(j-1)
        m.panel(x,-.29,2.13,3.994,4.5,'oxblood')
        for h in (.19,3.92,4.05):
            m.box(x,-.354,h,4.46,.216,.133,'tilewine')
        for s in (-1,1):
            m.box(x+s*2.23,-.295,2.031,.343,.478,4.74,'claret')
            for k in range(14):
                m.box(x+s*2.23,-.559,.127+.278*k,.331,.062,.266,'oxblood')
        if j==1:
            m.box(x,-.43,1.911,3.91,.188,4.13,'charred')
            for i in range(33):
                m.box(x+(i-16)*.117,-.548,1.91,.046,.08,4.1,'steel')
            for i in range(9):
                m.box(x,-.587,.21+.414*i,3.89,.079,.05,'iron')
        m.window(x,-.444,4.94,3.82,2.55,.158,'claret','gasket')
        for i in (-1,0,1):
            m.box(x+i*1.031,-.564,5.955,.064,.142,2.07,'steel')
        m.box(x,-.552,5.96,3.683,.149,.091,'steel')
    m.box(0,-.32,4.55,w,.373,.693,'alabaster')
    m.text('S O U T H     K E N S I N G T O N     S T A T I O N',0,-.524,4.55,w-.653,.414,'tilewine')
    for i in range(49):
        m.box((i-24)*.298,-.478,7.99,.118,.314,.191,'tilewine')
    for h,w0 in ((7.77,.71),(8.14,.83),(8.33,1.14)):
        m.box(0,-.185,h,w+.26,w0,.186,'oxblood')
    m.box(0,.14,7.78,w,.55,.92,'claret')
    return m


def shop(m,x,w,name,palette,index,*,sill=0,awning=False):
    """Recessed displays behind a thin street pane, shelving, fascia and a side door."""
    rng=Random(index+7439)
    c=palette
    h=sill
    left=x-w/2
    edge=min(w*.315,1.25)
    a,b=left+.107,left+w-.107
    win=(a+b+edge)/2
    span=b-a-edge
    m.box(x,-.124,h+1.52,w-.045,.254,3.655,c)
    m.box(x,-.49,h+3.327,w,.854,.569,c)
    for z in (3.016,3.638):
        m.box(x,-.53,h+z,w,.963,.072,'iron')
    m.box(x,-.517,h+3.71,w+.04,1.061,.088,'alabaster')
    m.box(x,-.916,h+3.091,w-.131,.032,.016,'bronze')
    if name:
        m.text(name.upper(),x,-.944,h+3.348,w*.905,.362,'litwhite')
    m.panel(win,-.265,h+1.666,span,2.616,'charred')
    m.panel(win,-.831,h+1.676,span,2.606,'float')
    m.box(win,-.565,h+.133,span,.603,.677,c)
    m.box(win,-.61,h+.46,span,.631,.083,'bronze')
    m.box(win,-.563,h+2.941,span,.523,.139,'wood')
    m.box(win,-.759,h+2.888,span*.94,.074,.04,'tube')
    m.box(a+edge*.5,-.591,h+1.37,edge,.16,2.844,c)
    m.panel(a+edge*.5,-.685,h+1.536,edge-.161,2.128,'night')
    m.post(a+.171,-.754,h+.78,h+1.48,.029,'bronze')
    for u in [a,a+edge,b]:
        m.box(u,-.612,h+1.411,.117,.633,3.26,c)
        m.box(u,-.896,h+2.806,.206,.128,.139,'bronze')
        m.box(u,-.92,h+.235,.186,.105,.57,'iron')
    for i in range(1,max(2,round(span/1.66))):
        u=win+span*(i/max(2,round(span/1.66))-.5)
        m.box(u,-.872,h+1.683,.044,.064,2.467,c)
    m.box(win,-.86,h+2.41,span,.108,.074,c)
    # Book spines and parcels on shallow display shelves.
    for j in range(4):
        y=h+.596+.423*j
        m.box(win,-.498,y,span-.071,.451,.047,'wood')
        count=round(span/(.095 if 'book' in name.lower() else .233))
        for i in range(count):
            if index%2 and rng.random()<.233:
                continue
            d=rng.uniform(.145,.331)
            col=rng.choice(['leather','news','marigold','teagreen','slate','alabaster','plum','postbox'])
            u=win+span*((i+.5)/count-.5)
            m.box(u,-.5,y+.025+d/2,.87*span/count,.194,d,col)
            m.box(u,-.604,y+d*.76,.58*span/count,.018,.032,'kaolin')
    if awning:
        for i in range(10):
            start=left+.09+(w-.18)*i/10
            end=start+(w-.18)/10
            col='cream' if i%2 and index%3==1 else c
            m.quad((start,-1.94,h+2.46),(end,-1.94,h+2.46),
                   (end,-.796,h+2.974),(start,-.796,h+2.974),col)
            m.box((start+end)/2,-1.931,h+2.403,end-start,.062,.116,col)
        for side in (a,b):
            rod(m,(side,-.91,h+1.85),(side,-1.91,h+2.49),.018,'iron')


def arcade(data,grade):
    (x,y),(a,b)=[f['xy'] for f in data['doors']]
    z=grade(x,y)
    length=hypot(a-x,b-y)
    angle=atan2(y-b,x-a)+pi/2
    def world(u,v):
        return x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle)
    for i,(px,py) in enumerate(((x,y),(a,b))):
        theta=angle+.285 if not i else angle+pi-.276
        height=grade(px,py)
        yield portal((px,py),theta,height,not i)
        yield roundel((px,py),height,theta,-1.94 if i else -.571)
        for s in (-1,1):
            dx=s*7.12
            child=Model('Station • neighbouring shops',(px+dx*cos(theta),py+dx*sin(theta)),height,theta)
            child.box(0,.32,2.61,4.13,.772,6.91,'tilewine' if s>0 else 'iron')
            name=('Fix Local' if s>0 else "Ben’s Cookies") if i else ('Viandas' if s>0 else 'Coffee')
            shop(child,0,4.03,name,'oxblood' if s==1 else 'postbox',3,awning=s<0)
            if s==1 and i:
                red_tiles(child,-2.06,2.06,6.03)
                child.box(0,-.247,4.34,4.2,.39,.54,'alabaster')
                child.box(0,-.207,5.995,4.24,.71,.181,'claret')
            yield child
    yield oxblood((-3639.13,-1195.99),grade(-3639.13,-1195.99),-.14)
    m=Model('Arcade • iron and glass',(x,y),z,angle)
    # A skewed entrance line at each end meets the straight covered passage.
    def lo(u):
        return .293*u
    def hi(u):
        return length-.283*u
    for s,count,names in [(-1,6,['Finlays','','','','','']),
                           (1,7,['Cards Galore','','News','','','','Blank Street Coffee'])]:
        u=4.97*s
        start,stop=lo(u)+.27,hi(u)-.27
        d=(stop-start)/count
        # Leave both public stairs open on the eastern side of the through passage.
        spans=[(start+j*d,start+(j+1)*d) for j in range(count)]
        if s==-1:
            limits=[(start,10.02,2),(14.36,18.12,1),(22.43,stop,3)]
            spans=[(a+(b-a)*k/n,a+(b-a)*(k+1)/n) for a,b,n in limits for k in range(n)]
        for j,(lo_v,hi_v) in enumerate(spans):
            d=hi_v-lo_v
            v=(lo_v+hi_v)*.5
            p=world(u,v)
            # The DTM dips into the railway cutting east of the pedestrian centreline.
            f=Model('Arcade • display',p,grade(*world(0,v)),angle-s*pi/2)
            shop(f,0,d-.048,names[j],['teagreen','railblue','plum','iron'][j%4],j)
            for t in (-1,1):
                f.box(t*(d/2-.079),-.51,1.879,.145,1.036,4.59,'cream')
                f.box(t*(d/2-.079),-.677,3.74,.195,1.12,.117,'bronze')
            f.box(0,.52,2.82,d,1.17,6.64,'kaolin')
            f.box(0,-.52,4.425,d,1.11,.845,'alabaster')
            yield f
        inside,outside=4.96*s,9.16*s
        for h in (5.24,5.53):
            m.quad((inside,lo(inside),h),(outside,lo(outside),h),
                   (outside,hi(outside),h),(inside,hi(inside),h),'iron')
        edges=[(lo(outside),hi(outside))] if s>0 else [(lo(outside),10),(14.4,18),(22.56,hi(outside))]
        for a0,b0 in edges:
            m.quad((outside,a0,-.8),(outside,b0,-.8),
                   (outside,b0,5.57),(outside,a0,5.57),'brick')
    # Perspective of curved glass panels, longitudinal glazing bars and paired arch ribs.
    for j in range(24):
        t,r=pi*j/24,pi*(j+1)/24
        a0,h0=4.197*cos(t),4.72+1.341*sin(t)
        a1,h1=4.197*cos(r),4.72+1.341*sin(r)
        m.quad((a0,lo(a0),h0),(a0,hi(a0),h0),(a1,hi(a1),h1),(a1,lo(a1),h1),'float')
        m.box(a0,(lo(a0)+hi(a0))/2,h0,.066,hi(a0)-lo(a0),.073,'iron')
        for k in range(12):
            def point(u,h):
                return u,lo(u)+(hi(u)-lo(u))*k/11,h
            rod(m,point(a0,h0),point(a1,h1),.069,'iron')
    for k in range(1,11):
        v=length*k/11
        rod(m,(-4.23,v,4.699),(4.23,v,4.699),.039,'iron')
        rod(m,(0,v,4.25),(0,v,6.01),.033,'iron')
        orb(m,0,v,4.087,.216)
        for s in (-1,1):
            rod(m,(s*3.98,v,4.691),(s*1.08,v,5.93),.031,'iron')
    for i in range(34):
        v=length*i/34
        q=length*(i+1)/34
        def point(u,t):
            px,py=world(0,t)
            return u,t,grade(px,py)-z+.071
        m.quad(point(-4.21,v),point(4.21,v),point(4.21,q),point(-4.21,q),'tilefloor')
    yield m
    # The curved west wall is part of the same OSM outline. Follow each measured segment.
    west=[]
    for px,py in data['arcade']['coordinates'][0][:-1]:
        u=(px-x)*cos(angle)+(py-y)*sin(angle)
        v=-(px-x)*sin(angle)+(py-y)*cos(angle)
        if u>9:
            west.append((u,v))
    outline=[(9.16,lo(9.16)),*sorted(west,key=lambda p:p[1]),(9.16,hi(9.16))]
    cap=Model('Station • crescent',(x,y),z,angle)
    for j,((u,v),(r,t)) in enumerate(zip(outline,outline[1:])):
        pts=list(dict.fromkeys([(9.16,v,5.55),(u,v,5.55),(r,t,5.55),(9.16,t,5.55)]))
        cap.add(pts,[tuple(range(len(pts)))],'slate')
        cap.quad((u,v,-1),(r,t,-1),(r,t,5.55),(u,v,5.55),'cream')
        p=world((u+r)*.5,(v+t)*.5)
        f=Model('Arcade • western parade',p,grade(*p),angle+atan2(t-v,r-u))
        w=hypot(r-u,t-v)
        if w>2:
            shop(f,0,w-.06,'','teagreen' if j%2 else 'railblue',j,awning=bool(j%3))
            yield f
    yield cap
