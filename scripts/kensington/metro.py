"""Passenger spaces for the playable-scale station study, in a local east-facing frame."""
from math import sin,cos,pi,tau,atan2,hypot

from forms import Model
from imperial import rod
from rail_layout import START, ANGLE, HALL, UPPER, DEEP, NORTH, PLATFORMS, world

COLORS = {
    'ceramic':'E7E3CA','cooltile':'D7DDD5','ticket':'213E63','platform':'555557',
    'wayout':'F6CB48','rivets':'324350','canopy':'294436','creamiron':'DACCAD',
    'yellowbrick':'B79763','track':'5B5149','ballast':'413F3D','railhead':'A19C93',
    'signal':'8FD2A1','noentry':'AA261F','royal':'32365B','seat':'913F31',
    'trainlight':'F6F1D6','clock':'F5E6D5','screen':'121618','tubeorange':'D88133'
}


def part(title):
    return Model('SK Rail • '+title,START,0,ANGLE)


def sign(m,x,y,z,w,h,text,*,angle=-pi/2,color='litwhite',back='railblue',size=.224):
    m.box(x,y,z,w,.12,h,back,angle)
    m.text(text,x+.068*sin(angle),y-.068*cos(angle),z,w-.13,size,color,angle)


def ceiling(m,a,b,y,z,width,qty):
    for k in range(qty):
        x=a+(k+.5)*(b-a)/qty
        m.box(x,y,z-.045,width,.267,.095,'steel')
        m.box(x,y,z-.112,width-.054,.154,.047,'trainlight')


def flight(m,x0,x1,y,top,base,n,width):
    # The player paths follow these exact tread elevations, including the last riser.
    d=(x1-x0)/n
    rise=(top-base)/n
    for i in range(n):
        x=x0+(i+.5)*d
        h=top-rise*(i+1)
        m.box(x,y,h-.198,d+.004,width,.396,'platform')
        m.box(x+d*.5-.034,y,h+.002,.063,width-.015,.006,'ceramic')
        for j in (-1,1):
            m.box(x,y+j*(width/2-.11),h+.003,d-.006,.061,.009,'wayout')
    for s in (-1,1):
        v=y+s*(width/2-.126)
        for z in (.56,.95):
            rod(m,(x0-.15,v,top+z),(x1+.056,v,base+z),.034,'stainless',12)
        for j in range(5):
            t=j/4
            h=top+(base-top)*t
            m.post(x0+(x1-x0)*t,v,h-.235,h+.96,.026,'steel')


def access(m,grade):
    for i,y in enumerate((0,NORTH)):
        top=grade(*world(0,y))+.071
        # Join to a level landing at the arcade. Two ramps of steps with an intermediate landing.
        m.box(4.022,y,top-.117,1.026,3.56,.233,'tilefloor')
        middle=(top+HALL)/2
        flight(m,4.53,8.27,y,top,middle,11,3.47)
        m.box(8.96,y,middle-.186,1.38,3.53,.372,'tilefloor')
        flight(m,9.65,13.39,y,middle,HALL,11,3.47)
        m.box(13.735,y,HALL-.144,.693,3.53,.288,'tilefloor')
        for s in (-1,1):
            v=y+s*1.794
            m.box(9.11,v,6.746,10.233,.138,8.092,'cooltile')
            for j in range(26):
                m.box(9.11,v-s*.071,3.031+.264*j,10.219,.012,.007,'bill')
            for j in range(41):
                m.box(4.15+.248*j,v-s*.071,6.5,.007,.011,7.3,'bill')
            rod(m,(4.15,v-s*.085,top+1.54),(13.995,v-s*.085,HALL+1.54),.085,'ticket')
        m.box(7.21,y,top+3.298,6.38,3.745,.151,'creamiron')
        m.box(12.28,y,8.537,3.873,3.718,.147,'creamiron')
        m.box(10.396,y,9.457,.145,3.66,1.943,'creamiron')
        ceiling(m,4.1,10.22,y,top+3.221,1.66,3)
        ceiling(m,10.58,14.1,y,8.461,1.66,2)
        sign(m,4.184,y,top+2.82,3.486,.513,'Ticket hall   >   Trains')
        sign(m,10.56,y,8.083,3.331,.52,'Way out',angle=pi/2,color='wayout',back='screen')
        m.text('Trains    /    Tickets',10.485,y,8.083,2.93,.237,'litwhite',-pi/2)
    # Street-level shell: keep the glazed arcade and both stairwells clear.
    m.box(20.046,-2.43,11.99,23.11,34.57,.389,'roof')
    m.box(20.18,14.486,9.265,23.35,.416,5.19,'umber')
    m.box(16.96,15.192,6.632,4.158,5.643,.348,'slab')
    m.box(20.18,-19.511,9.991,23.35,.374,4.122,'oxblood')
    m.box(31.791,-2.51,9.115,.34,34.29,5.595,'umber')
    for i in range(9):
        x=10.1+i*2.4
        m.box(x,14.754,9.424,1.3,.152,2.053,'night')
        m.box(x,14.79,8.39,1.554,.22,.093,'portland')
        m.box(x,14.82,9.424,.074,.112,2.012,'iron')


def vending(m,x,y,z):
    m.box(x,y,z+1.13,.71,1.122,2.252,'ticket')
    m.box(x-.38,y,z+1.06,.104,.992,1.944,'aluminium')
    m.box(x-.452,y,z+1.432,.064,.712,.497,'screen')
    m.box(x-.49,y,z+1.432,.023,.624,.394,'bill')
    for i in range(5):
        m.box(x-.507,y+.064,z+1.576-i*.069,.022,.395,.032,'ticket')
    for v in (-.376,.25):
        m.box(x-.46,y+v,z+.85,.092,.195,.108,'gasket')
    m.box(x-.467,y,z+.49,.08,.689,.172,'iron')
    sign(m,x-.42,y,z+2.097,1.053,.243,'Tickets',size=.153)


def booking(m):
    z=HALL
    m.box(22.927,-3.496,z-.235,17.953,30.95,.47,'tilefloor')
    # Over the arcade end of the hall the ceiling stops short of both stair returns.
    m.box(23.456,-3.49,z+3.278,17.041,31.106,.248,'ceramic')
    m.box(14.54,12.04,z+1.481,1.04,.295,3.446,'ceramic')
    m.box(25.369,12.04,z+1.481,13.164,.295,3.446,'ceramic')
    # Short museum passage terminates at a signed future connection.
    m.box(16.947,14.83,z-.205,3.83,5.87,.41,'tilefloor')
    m.box(16.947,14.83,z+2.85,3.83,5.87,.17,'creamiron')
    m.box(16.947,17.7,z+1.45,3.83,.144,2.94,'ticket')
    for y0,y1 in [(-18.98,-1.79),(1.79,6.31),(9.89,12.12)]:
        m.box(14.012,(y0+y1)/2,z+1.62,.186,y1-y0,3.6,'cooltile')
    for x in (15.016,18.868):
        m.box(x,14.83,z+1.403,.139,5.88,2.896,'ceramic')
    sign(m,16.927,11.78,z+2.591,3.41,.482,'Museums subway',angle=0)
    sign(m,16.933,17.56,z+1.665,3.338,.486,'Passage closed',angle=0)
    m.box(23,-19.042,z+1.536,18.127,.2,3.588,'cooltile')
    # East edge opens onto the island stairs and the deep escalator.
    for y0,y1 in [(-18.98,-18.72),(-14.58,-1.756),(1.756,12)]:
        m.box(31.031,(y0+y1)/2,z+1.485,.179,y1-y0,3.517,'cooltile')
        for h in (.183,1.94):
            m.box(30.934,(y0+y1)/2,z+h,.028,y1-y0,.102,'ticket')
        for i in range(12):
            m.box(30.938,(y0+y1)/2,z+.255*i,.014,y1-y0,.007,'riser')
        for i in range(int((y1-y0)/.261)):
            m.box(30.938,y0+.261*i,z+1.49,.014,.007,3.21,'riser')
        for v in (y0,y1):
            m.box(31.395,v,z+1.485,.908,.086,3.517,'cooltile')
    for v,title,base in [(-10.2,'Piccadilly','royal'),(-5.812,'Museums','plum'),
                         (5.33,'Way out','screen'),(9.123,'District & Circle','canopy')]:
        sign(m,30.85,v,z+1.322,2.4,.719,title,back=base)
    for i in range(5):
        vending(m,19.394,11.166-i*1.288,z)
    for i in range(10):
        y=-3.593+i*1.193
        m.box(20.656,y,z+.466,1.846,.328,.932,'aluminium')
        m.box(20.651,y,z+.979,1.921,.349,.12,'ticket')
        m.box(19.748,y,z+.594,.086,.281,.416,'gasket')
        m.box(19.693,y,z+.6,.023,.165,.077,'signal')
        for side in (-1,1):
            for j in range(7):
                m.box(20.112+.163*j,y+side*.168,z+.297,.036,.017,.188,'steel')
        m.box(20.11,y,z+1.046,.422,.292,.027,'gasket')
        m.box(21.38,y,z+.497,.136,.355,.927,'steel')
        m.box(21.182,y,z+1.086,.337,.29,.094,'gasket')
        m.box(21.182,y,z+1.134,.243,.216,.018,'signal' if 1<i<8 else 'noentry')
        m.post(20.064,y,z+1.041,z+1.067,.112,'wayout',16)
        if i not in (2,3,4,5,6,7):
            for s in (-1,1):
                m.box(20.48,y+.316*s,z+.519,.084,.319,.499,'oxblood')
    for start,end in [(-18.97,-3.61),(7.16,11.97)]:
        m.box(20.683,(start+end)/2,z+.536,.161,end-start,1.12,'float')
        m.box(20.683,(start+end)/2,z+1.115,.137,end-start,.071,'rail')
    for x in (17.04,23.861,29.011):
        for y in (-9.54,5.8):
            m.box(x,y,z+1.655,.474,.54,3.423,'ceramic')
            m.box(x,y,z+.251,.526,.578,.513,'ticket')
            m.box(x,y,z+1.931,.526,.573,.072,'ticket')
    for y in (-15,-10,-5.5,-1,3.51,8.62):
        ceiling(m,15,31.2,y,z+3.154,2.317,4)
    sign(m,20.64,1.621,z+2.615,6.664,.58,'District   Circle   Piccadilly    >   Trains',size=.25)
    sign(m,20.792,1.621,z+2.614,6.67,.58,'Way out    /    Museums',angle=pi/2,color='wayout',back='screen')
    sign(m,24.12,.12,z+2.567,3.824,.56,'1   2     District & Circle')
    sign(m,26.941,-6.1,z+2.633,4.142,.577,'3   4     Piccadilly',angle=pi)
    for y in (-3.61,7.166):
        m.post(20.66,y,z,z+3.158,.062,'iron')
    for x in (15.621,26.18):
        m.box(x,-.71,z+.013,4.74,.225,.023,'wayout')
    for j in range(17):
        m.box(30.871,-12.138+j*.541,z+.047,.17,.277,.042,'gasket')


def surface_link(m):
    # A bridge carries the passenger concourse only as far as the top of the island stair.
    # Cut the booking floor to meet it outboard of the gate line.
    flight(m,31.87,40.19,0,HALL,UPPER,23,3.48)
    for s in (-1,1):
        m.box(36.02,s*1.826,1.63,8.424,.165,3.974,'creamiron')
        rod(m,(31.73,s*1.803,HALL+.97),(40.22,s*1.803,UPPER+.97),.052,'ticket')
    sign(m,31.586,0,HALL+2.645,3.244,.423,'1  West     /     East  2',size=.184)
    m.box(35.677,0,6.691,8.32,3.997,.163,'creamiron')


def clock(m,x,y,z,side):
    rod(m,(x-.094,y,z),(x+.094,y,z),.448,'iron',36)
    rod(m,(x+side*.095,y,z),(x+side*.12,y,z),.408,'clock',36)
    for j in range(12):
        t=j*pi/6
        rod(m,(x+.126*side,y+.333*sin(t),z+.333*cos(t)),
              (x+.126*side,y+.392*sin(t),z+.392*cos(t)),.014,'iron',5)
    for t,r in ((-.72,.204),(2.844,.304)):
        rod(m,(x+.137*side,y,z),(x+.137*side,y+r*sin(t),z+r*cos(t)),.017,'iron',6)
    m.post(x,y,z+.424,z+.78,.039,'canopy')


def rails(m,start,end,y,z):
    m.box((start+end)/2,y,z-1.544,end-start,3.498,.548,'ballast')
    for j in range(round((end-start)/.692)):
        x=start+.66+j*.692
        m.box(x,y,z-1.211,.237,2.533,.164,'track')
        for side in (-1,1):
            m.box(x,y+side*.718,z-1.109,.168,.294,.068,'iron')
    for offset in (-.718,.718):
        for w,dz,color in [(.132,-1.072,'iron'),(.061,-1.019,'railhead'),(.083,-.966,'stainless')]:
            m.box((start+end)/2,y+offset,z+dz,end-start,w,.056,color)


def platform_edge(m,start,end,y,z,s):
    width=end-start
    x=(start+end)*.5
    m.box(x,y-s*.55,z-.012,width,1.091,.043,'slab')
    m.box(x,y-s*.082,z+.016,width,.122,.018,'alabaster')
    m.box(x,y-s*.672,z+.019,width,.113,.019,'wayout')
    for i in range(5):
        m.box(x,y-s*(.181+i*.083),z+.015,width,.026,.018,'steel')
    # Tactile modules run parallel to the stopping edge.
    for j in range(int(width/.394)):
        m.box(start+(j+.5)*.394,y-s*.893,z+.019,.368,.296,.022,'ashlar')


def bench(m,x,y,z,side):
    for dx in (-1,1):
        m.box(x+dx,y,z+.216,.054,.461,.482,'steel')
    for i in range(4):
        m.box(x,y+side*(.21-.12*i),z+.474,2.512,.109,.047,'wood')
    for h in (.671,.814,.957):
        m.box(x,y+.226*side,z+h,2.508,.076,.121,'seat')
    for dx in (-1.201,-.416,.416,1.201):
        m.box(x+dx,y,z+.581,.05,.53,.242,'rail')


def board(m,x,y,z,title,side):
    # Inward-facing enamel station-name panel, separate from the animated train clearance.
    angle=0 if side==1 else pi
    m.box(x,y,z,3.522,.109,1.934,'alabaster')
    for j in range(36):
        a,b=tau*j/36,tau*(j+1)/36
        def p(t,r):
            return x+r*cos(t),y-side*.074,z+r*sin(t)
        m.quad(p(a,.584),p(a,.809),p(b,.809),p(b,.584),'postbox')
    sign(m,x,y-side*.143,z,2.763,.365,title,back='underground',angle=angle,size=.218)


def district(m):
    z=UPPER
    # Upper island, central staircase and open-air railway cutting.
    m.box(75.71,0,z-.854,86.58,10.44,1.708,'platform')
    m.box(77.22,0,z-1.87,92.14,20.66,.29,'ballast')
    for s in (-1,1):
        rails(m,21,137,s*7.06,z)
        platform_edge(m,32.42,119,s*5.22,z,s)
        m.box(77.31,s*10.24,2.17,92.62,.382,8.76,'yellowbrick')
        m.box(77.31,s*9.97,6.3,92.62,.595,.27,'ashlar')
        m.box(77.31,s*9.98,3.26,92.62,.612,.19,'creamiron')
        for i in range(20):
            x=33.87+i*4.51
            for base,top,r in [(-1,1.05,1.839),(3.42,4.66,1.362)]:
                # Masonry archivolts and imposts on the two retaining walls.
                for side in (-1,1):
                    u=x+side*(r+.095)
                    m.box(u,s*9.833,(top+base)/2,.236,.58,top-base,'yellowbrick')
                    m.box(u,s*9.787,top,.317,.613,.165,'creamiron')
                m.arch(x,s*9.832+.186,top,r,.195,'yellowbrick',.47,16)
                m.box(x,s*9.788,top+r+.061,.263,.614,.346,'slab')
            if i%4==1:
                board(m,x,s*9.429,1.83,'SOUTH KENSINGTON',s)
        for end in (31.44,123.1):
            m.box(end,5.99*s,4.389,.51,8.112,2.61,'umber')
            # The west portal is underneath the ticket hall, with its soffit below the floor.
            if end>100:
                m.box(end+5,s*7.06,4.72,10.214,4.673,3.387,'umber')
            m.box(end,s*9.28,.784,.51,.91,5.66,'umber')
            m.box(end+(5 if end>100 else -5),s*7.06,2.934,10.1,4.574,.28,'iron')
            m.box(end+(5 if end>100 else -5),s*9.16,.11,10.1,.316,5.658,'iron')
            m.box(end+(5 if end>100 else -5),s*4.91,.11,10.1,.316,5.658,'iron')
        for i in range(13):
            x=41.4+6.02*i
            m.lathe(x,s*1.821,[(z,.218),(z+.15,.233),(z+.24,.178),(z+1.02,.171),
                                (z+1.123,.194),(z+1.21,.137),(z+3.88,.132),(z+4.1,.25)],'canopy',14)
            m.post(x,s*1.821,z,z+1.03,.184,'ticket',16)
            m.post(x,s*1.821,z+1.03,z+1.115,.201,'bronze',16)
            m.post(x,s*1.821,z+3.62,z+3.79,.164,'bronze',16)
            rod(m,(x,s*1.821,z+2.95),(x,s*4.57,z+3.93),.052,'canopy')
            rod(m,(x,s*1.821,z+2.95),(x,s*.26,z+4.53),.052,'canopy')
            if i%4==2:
                clock(m,x,s*2.241,z+3.188,-1)
                sign(m,x+1.743,s*3.222,z+2.944,2.55,.491,
                     '1   Westbound' if s<0 else '2   Eastbound',size=.206)
            elif i%3==1:
                bench(m,x-2.391,s*.63,z,-s)
        m.box(77.55,s*4.79,z+3.975,79.6,.209,.493,'creamiron')
        m.box(77.55,s*1.83,z+4.092,79.6,.238,.338,'ticket')
        for i in range(56):
            x=37.83+1.419*i
            def p(t,x0):
                return x0,t*s,z+4.723-t*.126
            m.quad(p(0,x),p(0,x+1.42),p(4.93,x+1.42),p(4.93,x),'float')
            rod(m,p(0,x),p(4.93,x),.047,'creamiron')
            if i%2==0:
                m.box(x+.691,s*4.61,z+3.716,1.76,.117,.083,'trainlight')
        for x in (44.55,79,106):
            sign(m,x,s*3.41,z+2.814,2.71,.453,
                 'District   /   Circle',angle=pi/2,size=.189)
    m.box(77.53,0,z+4.719,79.71,.272,.13,'canopy')
    m.box(118.51,0,z+.533,.087,10.183,1.076,'iron')
    # A small public departure board with direction only, never claims real service times.
    for i in range(2):
        sign(m,57.36,(-1 if i else 1)*3.119,z+2.77,2.81,.46,
             '1    Wimbledon' if i else '2    Victoria',back='screen',color='marigold',size=.202)


def incline(m):
    # Two static tread runs. Leave a generous clear height beneath the sloping shell.
    y=-16.65
    start,end=31.91,67.41
    count=121
    step=(end-start)/count
    drop=(HALL-DEEP)/count
    def height(x):
        return HALL-(x-start)/(end-start)*(HALL-DEEP)
    for side in (-1,1):
        offset=y+side*.94
        for j in range(count):
            x=start+(j+.5)*step
            z=HALL-drop*(j+1)
            m.box(x,offset,z-.195,step+.002,1.49,.39,'steel')
            m.box(x+.5*step-.012,offset,z+.004,.024,1.461,.011,'wayout')
            for i in range(10):
                m.box(x,offset+(i-4.5)*.139,z+.003,step-.018,.009,.008,'rail')
        for s in (-1,1):
            v=offset+s*.778
            m.quad((start,v,HALL-.461),(end,v,DEEP-.461),
                   (end,v,DEEP+.912),(start,v,HALL+.912),'stainless')
            rod(m,(start,v,HALL+.912),(end,v,DEEP+.912),.069,'rubber',12)
            # Handrail returns run down into the newels, with a metal infill at both landings.
            for u,d,h in ((start,-1,HALL),(end,1,DEEP)):
                def rounded(t):
                    return (u+d*(.23+.332*sin(t)),v,h+.58+.332*cos(t))
                rod(m,(u,v,h+.912),rounded(0),.069,'rubber',12)
                m.box(u+d*.115,v,h+.466,.232,.081,.898,'stainless')
                for i in range(14):
                    a,b=rounded(i*pi/14),rounded((i+1)*pi/14)
                    rod(m,a,b,.069,'rubber',10)
                    m.add([a,b,(u+d*.23,v,h+.58)],[(0,1,2)],'stainless')
                rod(m,rounded(pi),(u,v,h+.19),.068,'rubber',10)
        for delta in (.162,1.718):
            v=y+side*delta
            w=y+side*(.007 if delta<1 else 1.989)
            m.quad((start,v,HALL+.83),(end,v,DEEP+.83),
                   (end,w,DEEP+.83),(start,w,HALL+.83),'steel')
        for j in range(30):
            x=start+j*(end-start)/30
            q=x+(end-start)/30
            v=y+side*1.984
            m.quad((x,v,height(x)-.6),(q,v,height(q)-.6),
                   (q,v,height(q)+3.43),(x,v,height(x)+3.43),'ceramic')
            rod(m,(x,v,height(x)+1.606),(q,v,height(q)+1.606),.065,'royal')
            rod(m,(x,v,height(x)+3.126),(x,y,height(x)+3.358),.064,'royal')
            if j%2==0:
                rod(m,(x,y+.565*side,height(x)+3.146),(q,y+.565*side,height(q)+3.146),
                    .046,'trainlight')
    m.quad((start,y-2.1,HALL+3.42),(start,y+2.1,HALL+3.42),
           (end,y+2.1,DEEP+3.42),(end,y-2.1,DEEP+3.42),'cooltile')
    m.box(34.884,y,7.77,7.03,5.371,.25,'umber')
    # Close the roof of the low ancillary wing above the sloping tunnel.
    m.box(44,-15.942,8.07,28,9.052,.286,'roof')
    m.box(44,-20.39,3.91,28,.337,8.54,'umber')
    m.box(58,-15.942,3.91,.341,9.052,8.54,'umber')
    m.box(44,-11.421,3.91,28,.31,8.54,'umber')
    for i in range(12):
        m.box(31.391+i*2.237,-20.613,6.741,1.53,.147,1.102,'night')
    sign(m,31.453,y,HALL+2.572,3.469,.479,'3    Piccadilly    4',size=.232)
    sign(m,67.89,y,DEEP+2.593,3.23,.451,'3   >      Platforms      <   4',size=.191)


def deep_link(m):
    z=DEEP
    # Lower landing and cross passage between the parallel deep-level halls.
    m.box(70.72,-16.65,z-.37,6.64,4.21,.74,'tilefloor')
    m.box(71.17,-17,z-.238,4.67,7.44,.473,'tilefloor')
    m.box(70.71,-16.65,z+3.035,6.66,4.21,.171,'ceramic')
    m.box(71.17,-17,z+3.033,4.67,7.44,.171,'ceramic')
    m.box(73.531,-17,z+1.436,.151,7.34,3.174,'cooltile')
    for v in (-18.72,-14.58):
        m.box(68.04,v,z+1.46,1.516,.125,3.15,'ceramic')
    for y in (-19.704,-13.992):
        m.box(68.753,y,z+1.429,.16,2.314,3.19,'cooltile')
    sign(m,73.383,-16.65,z+1.804,3.787,.813,'3   West   /   East   4')
    sign(m,70.993,-19.98,z+2.582,3.586,.447,'3   Westbound',angle=pi)
    sign(m,70.993,-14.02,z+2.582,3.586,.447,'4   Eastbound',angle=0)
    for v in (-21,-17,-13):
        ceiling(m,68.951,73.17,v,z+2.914,1.88,1)


def tube_seats(m,x,y,z,side):
    # Curved pressed-metal seat pans on bearers. Yellow ends mark the limits of the row.
    profile=[(.278,.38),(.29,.431),(.232,.455),(-.108,.437),(-.17,.49),
             (-.204,.68),(-.236,.819),(-.263,.857),(-.285,.827)]
    for t in (-.88,.88):
        m.box(x+t,y,z+.205,.064,.11,.414,'rail')
        m.box(x+t,y,z+.383,.054,.48,.066,'rail')
    m.box(x,y,z+.366,2.57,.073,.061,'steel')
    for i in range(5):
        u=x+(i-2)*.527
        for (v,h),(q,k) in zip(profile,profile[1:]):
            m.quad((u-.251,y+side*v,z+h),(u+.251,y+side*v,z+h),
                   (u+.251,y+side*q,z+k),(u-.251,y+side*q,z+k),'rivets')
        for j in range(8):
            v=u-.202+.058*j
            rod(m,(v,y-side*.171,z+.508),(v,y-side*.233,z+.818),.0049,'gasket',4)
    for i in range(6):
        u=x+(i-2.5)*.527
        c='wayout' if i in (0,5) else 'metal'
        for (v,h),(q,k) in [((.234,.386),(.249,.624)),((.249,.624),(-.158,.648)),
                             ((-.158,.648),(-.239,.818))]:
            rod(m,(u,y+side*v,z+h),(u,y+side*q,z+k),.018,c)


def station_wall(m,low,high,inner,z,side):
    width=high-low
    mid=(low+high)/2
    angle=pi if side>0 else 0
    m.box(mid,inner,z+.774,width,.193,2.193,'ceramic')
    for h in (1.456,1.819):
        m.box(mid,inner+side*.109,z+h,width,.063,.049,'royal')
    m.box(mid,inner+side*.128,z+1.647,width,.058,.313,'alabaster')
    m.box(mid,inner+side*.118,z+.071,width,.06,.141,'rail')
    for j in range(1,8):
        m.box(mid,inner+side*.099,z+.184*j,width,.012,.006,'riser')
    for j in range(int(width/.229)):
        m.box(low+.229*j,inner+side*.099,z+.74,.005,.014,1.442,'riser')
    for j in range(int(width/8)):
        x=low+3.994+j*8
        m.text('SOUTH KENSINGTON',x,inner+side*.162,z+1.644,2.23,.172,'ticket',angle)
        sign(m,x+2.134,inner+side*.152,z+1.647,.934,.201,'Way out',
             angle=angle,back='screen',color='wayout',size=.132)
        for k in (-3.431,-2.99,2.99,3.431):
            for s in (-1,1):
                rod(m,(x+k-.166,inner+side*.11,z+.846+s*.137),
                    (x+k+.166,inner+side*.11,z+.846-s*.137),.014,'royal',5)
        if j%2:
            tube_seats(m,x,inner+side*.464,z,side)
            v=inner+side*.127
            for i in range(36):
                def p(k,r):
                    return x+r*cos(k*tau/36),v,z+1.013+r*sin(k*tau/36)
                m.quad(p(i,.326),p(i,.427),p(i+1,.427),p(i+1,.326),'postbox')
            sign(m,x,v+side*.034,z+1.018,1.44,.19,'SOUTH KENSINGTON',
                 angle=angle,back='underground',size=.108)
        else:
            # Simplified line strip, avoiding the use of any official diagram.
            v=inner+side*.154
            m.box(x,v,z+.936,2.56,.089,.68,'steel')
            m.box(x,v+side*.057,z+.936,2.488,.038,.617,'enamel')
            m.box(x,v+side*.088,z+.927,2.21,.012,.036,'royal')
            for i in range(11):
                u=x-1.06+i*.212
                rod(m,(u,v+side*.083,z+.917),(u,v+side*.107,z+.917),
                    .047 if i==5 else .031,'postbox' if i==5 else 'royal',10)
            m.text('PICCADILLY LINE',x,v+side*.098,z+1.121,1.54,.128,'ticket',angle)


def tube(m,number):
    _,direction,z,edge,track,start,end,_=PLATFORMS[number]
    side=-1 if number=='3' else 1
    inner=edge-side*3.6
    centre=edge-side*.23
    m.box((start+end)/2,(edge+inner)/2,z-.775,end-start,3.6,1.55,'platform')
    platform_edge(m,start,end,edge,z,side)
    rails(m,start-14,end+14,track,z)
    # Lighting raceway, hangers, cable looms and return ducts along the platform.
    for i in range(4):
        v=inner+side*(.35+.084*i)
        rod(m,(start,v,z+2.34),(end,v,z+2.34),.03,'rail',8)
    for j in range(40):
        x=start+1.276+2.566*j
        m.box(x,inner+side*.527,z+2.276,.054,.468,.07,'steel')
        for k in (-1,1):
            m.post(x,edge+side*(.105*k)-side*.417,z+3.87,z+4.094,.014,'iron')
    # Shallow vertical walls give way to a continuous curved soffit above 1.46 m.
    for low,high in [(start,68.76),(73.54,end)]:
        station_wall(m,low,high,inner,z,side)
    m.box(71.16,inner,z+3.531,5.1,.137,1.46,'ceramic')
    m.box((start+end)/2,edge+side*3.199,z+.157,end-start,.147,4.24,'royal')
    def curve(t,x):
        return x,centre+side*3.451*cos(t),z+1.646+2.437*sin(t)
    for i in range(32):
        a,b=i*pi/32,(i+1)*pi/32
        for low,high in ([(start,68.76),(73.54,end)] if i>=26 else [(start,end)]):
            p=curve(a,low)
            q=curve(b,low)
            m.quad(p,curve(a,high),curve(b,high),q,'ceramic' if i not in (4,27) else 'royal')
            if i%4==0:
                rod(m,p,curve(a,high),.018,'bill',5)
    for lower,upper in ((start,68.76),(73.54,end)):
        for j in range(int((upper-lower)/3.7)):
            x=lower+j*3.7
            for k in range(18):
                rod(m,curve(k*pi/18,x),curve((k+1)*pi/18,x),.062,'royal',6)
            m.box(x,inner+side*.104,z+.713,.142,.117,1.522,'royal')
    for j in range(20):
        x=start+2.51+5.13*j
        m.box(x,edge-side*.417,z+3.936,4.98,.281,.115,'steel')
        m.box(x,edge-side*.417,z+3.851,4.861,.169,.064,'trainlight')
        v=edge+side*3.061
        if j%4==1:
            board(m,x,v,z+1.11,'SOUTH KENSINGTON',side)
        else:
            # Original graphic panels instead of photographs or commercial adverts.
            c=['teagreen','ticket','plum','oxblood'][j%4]
            m.box(x,v,z+1.161,4.463,.089,2.04,'creamiron')
            m.box(x,v-side*.057,z+1.161,4.33,.039,1.921,c)
            m.text(['SOUTH  KENSINGTON','THE  MUSEUMS','EXHIBITION  ROAD','HYDE  PARK'][j%4],
                   x,v-side*.097,z+1.398,3.861,.348,'alabaster',0 if side>0 else pi)
            for i in range(12):
                m.box(x-1.902+i*.34,v-side*.099,z+.747,.314,.034,.111+.251*sin(i*.53)**2,'bronze')
    for x in (45,64,78,101,123):
        sign(m,x,edge-side*1.91,z+2.865,2.361,.472,number+'  '+direction,size=.201)
        sign(m,x+.122,edge-side*1.91,z+2.865,2.361,.472,'Way out',angle=pi/2,
             color='wayout',back='screen',size=.212)
        for s in (-1,1):
            m.post(x,edge-side*1.91+s*.71,z+3.08,z+3.91,.026,'iron')
    for x,s in ((start,-1),(end,1)):
        m.box(x,edge-side*1.74,z+1.418,.22,3.773,5.545,'royal')
        m.box(x+7*s,track,z+2.699,14.07,3.92,.133,'gasket')
        for ds in (-1,1):
            m.box(x+7*s,track+ds*1.882,z+.73,14.08,.206,4.343,'gasket')


def backdrops(m):
    # Removable light stops outside the track stubs. Hide this group for through-running.
    for key,(_,_,z,_,track,start,end,_) in PLATFORMS.items():
        deep=key in ('3','4')
        for u in ((start-13.91,end+13.91) if deep else (21.51,133.07)):
            m.box(u,track,z+.374,.084,3.91 if deep else 4.24,4.697,'gasket')


def models(grade):
    for title,fn in [('Public stairs',access),('Ticket hall',booking),('Island steps',surface_link),
                     ('District and Circle',district),('Escalators',incline),('Lower concourse',deep_link),
                     ('Piccadilly 3',tube),('Piccadilly 4',tube),('Temporary light stops',backdrops)]:
        m=part(title)
        if fn==access:
            fn(m,grade)
        elif fn==tube:
            fn(m,title[-1])
        else:
            fn(m)
        yield m
