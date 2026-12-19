"""Bayswater landmarks fitted to surveyed facades. Local -Y faces the street."""
from math import cos,sin,pi,tau

from forms import Model
from imperial import rod
from arcade import roundel
from thurloe import sash
from albert import rounded,rose

BAY=(-4643.18,824.34)
QUEENS=(-4601.98,621.31)
WHITE=(-4660.97,993.78)
BRICK='londonstock'
ANCHORS={'w684375166':BAY,'w107060419':QUEENS,'w41657430':WHITE,
         'w79107418':(-4711.584,1387.32),'w121375101':(-4903.35,831.61)}


def cornice(m,w,y,h,col='portland',x=0):
    for dz,d,r in ((-.239,.551,.068),(.023,.583,.19),(.161,.834,.119),(.264,.638,.071)):
        m.box(x,y,h+dz,w,d,r,col)
    for i in range(round(w/.396)):
        m.box(x-w*.5+.231+.396*i,y-.173,h-.108,.13,.311,.153,col)


def balustrade(m,x,y,z,w,n):
    for h in (0,.871):
        m.box(x,y,z+h,w,.333,.126,'ivory')
    for j in range(n+1):
        u=x-w/2+w*j/n
        m.box(u,y,z+.427,.282,.381,.948,'portland')
        m.box(u,y,z+.938,.379,.45,.097,'sand')
    for j in range(n):
        for i in range(6):
            u=x-w/2+w*(j+.174+.13*i)/n
            m.lathe(u,y,[(z+h,r) for h,r in ((.011,.12),(.128,.077),(.244,.109),(.57,.046),
                                               (.693,.08),(.77,.057),(.846,.11))],'ivory',7)


def bayswater(grade):
    z=grade(*BAY)
    m=Model('Bayswater • entrance',BAY,z,1.718)
    m.box(0,-.143,2.763,22.14,.361,7.153,BRICK)
    # Projected central pavilion over the existing station footprint.
    m.box(0,-.679,3.029,17.319,1.027,6.68,'ivory')
    m.box(0,-1.228,2.198,7.682,.149,4.752,'ink')
    for x in (-2.343,0,2.343):
        m.panel(x,-1.316,1.761,2.131,3.645,'float')
        m.box(x,-1.369,.426,2.183,.071,.912,'ticket')
        for s in (-1,1):
            m.box(x+1.061*s,-1.364,1.79,.091,.168,3.779,'iron')
            m.box(x+.641*s,-1.373,1.503,.146,.162,.714,'aluminium')
        m.box(x,-1.356,3.531,2.131,.074,.141,'iron')
    for side in (-1,1):
        x=side*3.712
        m.box(x,-1.358,2.031,.636,.782,4.982,'portland')
        m.box(x,-1.426,4.193,.782,.915,.324,'sand')
        for j in range(10):
            m.box(x,-1.756,.283+j*.381,.633,.023,.011,'stonepier')
        for u in (4.729,6.668,9.366):
            y=-1.212 if u<9 else -.364
            m.box(side*u,y,2.183,1.342,.151,1.921,'iron')
            m.box(side*u,y-.079,2.181,1.24,.034,1.803,'alabaster')
            m.box(side*u,y-.112,2.915,1.19,.021,.282,'underground')
            m.text('STATION INFO',side*u,y-.136,2.909,1.164,.117,'white')
            for j in range(9):
                m.box(side*u,y-.111,1.629+.121*j,.857+.077*sin(j),.017,.024,'steel')
        m.box(side*5.191,-1.619,3.573,.239,.798,.134,'iron')
        rounded(m,(side*5.191,-1.941,3.386),.166,.169,.173,'globe',10)
    cornice(m,18.16,-1.153,6.263)
    balustrade(m,0,-1.119,6.556,17.071,9)
    m.box(0,-1.223,4.776,17.347,.556,.61,'portland')
    for i in range(12):
        x=-7.92+i*1.32
        m.quad((x,-4.022,4.48),(x+1.32,-4.022,4.48),(x+1.32,-1.03,5.546),(x,-1.03,5.546),'float')
        rod(m,(x,-4.022,4.483),(x,-1.03,5.546),.054,'aluminium')
        rod(m,(x,-4.022,4.39),(x,-1.03,4.391),.05,'iron')
    m.box(0,-4.029,4.217,15.993,.227,.603,'steel')
    m.box(0,-4.162,4.221,15.657,.09,.479,'underground')
    for x in (-3.935,3.935):
        m.lathe(x,-3.895,[(-.606,.162),(.281,.165),(.318,.113),(3.943,.113),
                            (4.074,.166)],'alabaster',14)
        for j in range(3):
            m.post(x,-3.895,.14+j*.51,.396+j*.51,.118,'iron',14)
    m.text('BAYSWATER  STATION',0,-4.23,4.221,6.712,.411,'litwhite')
    yield m
    yield roundel((-4644.531,833.497),z-.947,1.718,-1.886)


def queensway(grade):
    z=grade(*QUEENS)
    for front,w,xy,angle,gate in [(True,24.3,QUEENS,1.794,-2.68),
                                  (False,52.17,(-4625.007,604.428),.139,11.697)]:
        m=Model('Queensway • street entrance',xy,z,angle)
        m.box(0,-.079,2.166,w,.64,6.667,'ochre')
        if not front:
            m.box(-11.221,-.517,4.844,12.421,.551,.857,'bronze')
            m.text('HYDE PARK',-11.221,-.832,4.829,10.82,.639,'ticket')
        m.box(0,.071,13.287,w,.487,16.337,'band')
        for level in (5.475,9.726,17.88,21.501):
            cornice(m,w+.11,-.31,level,'stone')
        n=round(w/3.374)
        for j in range(n):
            x=w*((j+.5)/n-.5)
            if abs(gate-x)>5.602:
                m.box(x,-.398,2.114,w/n-.513,.232,4.596,'night')
                for k in (-1,0,1):
                    m.box(x+k*.756,-.556,2.155,.073,.136,4.37,'bronze')
            for k in range(4):
                h=7.631+k*3.861
                sash(m,x,h,1.592,2.421,'stone','mirror' if (j+k)%4 else 'night')
                if j%2:
                    m.box(x-1.404,-.173,h,.235,.347,3.75,'buff')
            if j%3==1:
                m.box(x,.761,22.582,1.231,1.194,2.799,'band')
                m.box(x,.761,24.009,1.478,1.372,.211,'buff')
        m.box(gate,-.675,2.217,10.429,.678,5.931,'ochre')
        for s in (-1,1):
            x=gate+s*2.331
            m.box(x,-1.071,1.911,3.987,.108,4.512,'ink')
            m.box(x,-1.147,3.85,3.779,.09,.109,'trainlight')
            for j in range(12):
                for slope in (-1,1):
                    off=x-1.84+j*.317
                    rod(m,(off,-1.198,.008),(off+.312*slope,-1.198,1.332),.021,'rail')
                    rod(m,(off+.312*slope,-1.198,1.332),(off,-1.198,2.656),.021,'rail')
                m.post(off,-1.203,2.652,4.018,.019,'iron')
        m.box(gate,-1.069,1.72,.855,.244,1.061,'blue')
        m.text('Entrance',gate,-1.207,1.791,.821,.135,'white')
        for i in range(12):
            x=gate-5.09+i*.847
            m.quad((x,-3.226,4.405),(x+.847,-3.226,4.405),(x+.847,-.422,4.735),(x,-.422,4.735),'float')
            rod(m,(x,-3.228,4.405),(x,-.422,4.735),.052,'iron')
        m.box(gate,-3.238,4.182,10.252,.22,.481,'iron')
        m.box(gate,-3.374,4.185,4.839,.076,.402,'underground')
        m.text('QUEENSWAY  STATION',gate,-3.434,4.189,4.67,.296,'litwhite')
        for x in (-4,-2,0,2,4):
            m.post(gate+x,-3.116,3.897,3.956,.149,'globe',14)
        yield m
    # Rounded south-east turret at the junction with Bayswater Road.
    m=Model('Queensway • corner turret',(-4601.734,611.257),z)
    m.lathe(0,0,[(4.9,3.39),(5.79,3.324),(20.12,3.116),(21.18,3.61),(21.84,3.19),
                 (24.77,3.162)],'band',32)
    for h in (5.374,9.637,17.96,21.15,24.83):
        m.lathe(0,0,[(h,3.417),(h+.187,3.713),(h+.334,3.61)],'stone',32)
    for i in range(12):
        t=tau*i/12
        for j,h in enumerate((7.643,11.754,15.684,19.634,23.101)):
            m.box(3.263*sin(t),-3.263*cos(t),h,1.327,.13,2.757,'pane',t)
            m.box(3.364*sin(t),-3.364*cos(t),h,.063,.05,2.789,'sash',t)
            m.box(3.355*sin(t),-3.355*cos(t),h,1.323,.056,.077,'sash',t)
    m.lathe(0,0,[(25.122+3.184*sin(i*pi/24),max(.04,3.233*cos(i*pi/24))) for i in range(13)],
            'aluminium',28)
    yield m
    yield roundel(QUEENS,z-1.711,1.794,-3.049)


def whiteleys(grade):
    # The 2022 DSM samples construction works within w41657430. Retain the original
    # datum in the survey. Model a continuous historic screen just behind the street line.
    z=grade(*WHITE)
    a=1.774
    for name,angle,width,direction in [('Queensway screen',a,166,1),('south return',.143,47.6,-1)]:
        m=Model('Whiteleys • '+name,WHITE,z,angle)
        x0=direction*7.45
        centre=x0+direction*width/2
        m.box(centre,6.432,10.419,width,12.897,26.133,'stonepier')
        m.box(centre,4.613,23.888,width,9.31,1.286,'rooflead')
        m.box(centre,-.083,11.51,width,.18,23.177,'night')
        for h in (.462,6.838,8.273,21.322,22.98):
            cornice(m,width,-.514,h,'ivory',centre)
        n=round(width/5.358)
        w=width/n
        for i in range(n):
            u=x0+direction*(i+.5)*w
            if i%3==0:
                m.box(u,-.248,4.097,w,.129,4.026,'tint')
            for j in range(5):
                x=u+(j-2)*w/5
                m.box(x,-.358,10.801,.104,.16,21.518,'ironwork')
                if j%2:
                    m.box(x,-.377,4.07,.126,.122,5.957,'bronze')
            for h in (4.694,11.487,14.199,15.638,19.236):
                m.box(u,-.292,h,w,.38,.159,'iron')
            m.box(u,-.353,14.966,w,.461,1.161,'porphyry')
            m.box(u,-.53,7.595,w,.506,1.173,'portland')
            for x in (u-w/2,u+w/2):
                m.box(x,-.74,2.998,.703,1.297,8.727,'ivory')
            x=u-direction*w*.5
            m.lathe(x,-.87,[(8.34,.736),(8.9,.694),(9.213,.531),(20.108,.457),
                             (20.518,.583),(20.817,.754),(21.08,.779)],'portland',16)
            for s in (-1,1):
                m.post(x+s*.536,-.937,20.36,20.76,.204,'stonepier',8)
            if i%5==1:
                m.box(u,-.352,18.303,3.152,.104,4.789,'mirror')
            if i%2==1:
                m.box(u,-.934,3.641,3.924,.247,4.887,'float')
                m.box(u,-1.022,1.29,3.999,.21,1.487,'ironwork')
        if direction==1:
            # Projecting centrepiece and roof lantern.
            u=83
            m.box(u,-1.018,14.186,17.427,1.071,12.843,'ivory')
            for i in (-1,0,1):
                m.window(u+5.04*i,-1.572,8.94,4.298,10.931,.228,'pearl','night')
                for j in (-1,0,1):
                    m.box(u+i*5.04+j,-1.654,13.807,.111,.124,9.977,'iron')
            m.box(u,-1.279,7.594,18.011,1.141,1.606,'portland')
            m.text('T H E   W H I T E L E Y',u,-1.879,7.654,15.118,.744,'bronze')
            for x in (u-7.884,u+7.884):
                m.box(x,-1.74,14.133,1.202,.794,13.463,'stonepier')
                m.box(x,-1.267,22.391,1.724,2.378,3.468,'portland')
            cornice(m,18.232,-1.444,21.166,'portland',u)
            m.box(u,3.5,24.008,12.613,9.578,3.921,'ivory')
            m.lathe(u,3.27,[(25.87,5.772),(27.712,4.152),(30.11,3.997),(34.347,.858)],'rooflead',8)
            m.lathe(u,3.27,[(34.339,.788),(35.311,.492),(37.518,.071)],'bronze',12)
        yield m
    m=Model('Whiteleys • corner cupola',WHITE,z,a)
    x,y=7.052,5.086
    m.post(x,y,-1.723,22.941,6.059,'night',32)
    for h,r,c in ((.413,6.612,'sand'),(6.881,6.97,'portland'),(8.216,6.955,'ivory'),
                  (14.933,6.157,'porphyry'),(21.134,7.181,'portland'),(22.369,7.402,'ivory'),
                  (23.149,7.032,'stonepier'),(28.57,5.841,'portland')):
        m.lathe(x,y,[(h-.451,r*.965),(h-.25,r),(h-.192,r*.983),(h,r*1.031),
                     (h+.157,r)],c,40)
    for i in range(16):
        t=tau*i/16
        u,v=x+6.298*cos(t),y+6.298*sin(t)
        m.post(u,v,-.454,6.778,.412,'portland',16)
        m.lathe(u,v,[(8.22,.607),(8.571,.577),(8.893,.468),(20.146,.397),
                     (20.233,.479),(20.441,.499),(20.88,.681)],'ivory',16)
        if i%2==0:
            u,v=x+5.16*cos(t),y+5.16*sin(t)
            m.post(u,v,23.127,28.691,.364,'portland',12)
            rounded(m,(u,v,29.117),.298,.298,.473,'stonepier')
        for j in range(2):
            q=t+j*pi/16
            m.post(x+6.113*cos(q),y+6.113*sin(q),.238,21.026,.061,'ironwork',7)
    m.post(x,y,23.071,28.641,4.982,'pane',16)
    m.lathe(x,y,[(28.868+4.543*sin(i*pi/24),max(.04,5.293*cos(i*pi/24))) for i in range(13)],
            'rooflead',32)
    for i in range(12):
        def p(j):
            t=tau*i/12
            return x+5.317*cos(t)*cos(j*pi/24),y+5.317*sin(t)*cos(j*pi/24),28.878+4.566*sin(j*pi/24)
        for k in range(12):
            rod(m,p(k),p(k+1),.067,'stonepier')
    m.post(x,y,32.66,37.221,.061,'bronze')
    yield m


def porchester(grade):
    xy=ANCHORS['w79107418']
    m=Model('Porchester • hall and library',xy,grade(*xy),2.154)
    m.box(0,-.258,6.728,45.021,.81,16.356,'ivory')
    for h in (4.896,5.12,13.412,14.677):
        cornice(m,45.437,-.82,h)
    for i in range(23):
        m.box(0,-.683,.141+i*.578,45.051,.154,.014,'stonepier')
    for j in range(9):
        x=(j-4)*4.96
        if j!=4:
            m.panel(x,-.864,2.022,3.651,3.73,'night')
            for k in range(5):
                m.box(x+(k-2)*.833,-.914,1.98,.08,.086,3.974,'iron')
            m.box(x,-.951,3.288,3.683,.092,.091,'iron')
        m.window(x,-.847,6.12,1.92,4.283,.211,'stonepier','night')
        m.box(x,-.981,7.55,.082,.128,2.88,'iron')
        for k in range(20):
            def point(i,r):
                return (x+r*cos(tau*i/20),-.931,11.851+r*sin(tau*i/20))
            m.quad(point(k,.719),point(k,1.017),point(k+1,1.017),point(k+1,.719),'portland')
            m.add([(point(k,.729)),point(k+1,.729),(x,-.923,11.851)],[(0,1,2)],'night')
        for s in (-1,1):
            m.box(x+s*2.283,-.966,9.617,.433,.462,8.732,'portland')
    m.box(0,-1.123,6.512,5.917,.934,13.119,'ivory')
    m.window(0,-1.658,-.431,4.361,10.492,.439,'portland','ink')
    m.box(0,-1.913,5.25,4.829,.551,.741,'ivory')
    m.text('PORCHESTER HALL',0,-2.209,5.221,4.48,.376,'iron')
    m.text('LIBRARY',-10,-.826,4.396,5.418,.531,'iron')
    m.post(0,-.723,14.64,21.24,.048,'sash')
    yield m


def sophia(grade):
    xy=ANCHORS['w121375101']
    z=grade(*xy)
    m=Model('Moscow Road • St Sophia',xy,z,.334)
    m.lathe(0,0,[(15.86,9.173),(17.646,9.173),(18.097,8.53),(20.426,8.41),(20.62,8.944)],'buff',24)
    m.lathe(0,0,[(20.598+6.376*sin(i*pi/24),max(.041,8.871*cos(i*pi/24))) for i in range(13)],'rooflead',40)
    m.post(0,0,26.943,28.914,.088,'bronze')
    m.box(0,0,28.421,1.061,.117,.127,'bronze')
    for i in range(12):
        a=tau*i/12
        m.post(8.462*cos(a),8.462*sin(a),17.792,20.662,.147,'band')
    yield m
    # Lower aisles follow the stepped transept footprint. Return the bands into the reveals.
    m=Model('St Sophia • side chapels',xy,z,.334)
    for side,outer,inner,shoulder in ((1,14.34,9.035,6.156),(-1,-12.911,-7.735,-4.553)):
        for a,b,face in ((outer,inner,-5.998),(inner,shoulder,-12.575)):
            width=abs(b-a)
            centre=(a+b)/2
            m.box(centre,face+.316,8.352,width,.744,18.18,'buff')
            for i in range(15):
                m.box(centre,face-.096,i*1.049+.239,width,.155,.221,'band')
            m.window(centre,face-.213,2.121,width*.61,8.737,.269,'terra','night')
            for h in (1.373,11.26,16.861,17.29):
                m.box(centre,face-.083,h,width+.072,.421,.159,'stone')
        for x,y,length in ((shoulder,-14.525,4.415),(inner,-9.121,6.721),(outer,-2.163,7.931)):
            m.box(x+side*.093,y,8.223,.412,length,18.455,'buff')
            for i in range(16):
                m.box(x+side*.324,y,i*1.049+.239,.121,length,.221,'band')
    yield m
    for i in range(4):
        m=Model('St Sophia • patterned masonry',xy,z,.334+i*pi/2)
        y=(-16.91,-14.922,-16.651,-14.071)[i]
        if i==0:
            m.xy=(xy[0]+.804*cos(.334),xy[1]+.804*sin(.334))
        w=10.681 if i%2==0 else 16.427
        m.box(0,y+2.061,8.097,w,4.148,18.701,'buff')
        for j in range(16):
            m.box(0,y-.072,.221+j*1.047,w,.131,.271,'band')
        m.add([(-w/2,y-.127,17.443),(w/2,y-.127,17.443),(0,y-.127,20.318)],[(0,1,2)],'terra')
        for s in (-1,1):
            rod(m,(s*w*.5,y-.136,17.384),(0,y-.136,20.356),.171,'rooflead')
            m.window(s*w*.322,y-.169,1.131,1.179,8.211,.261,'band','pane')
        m.window(0,y-.153,-.713,3.61,6.844,.429,'terra','oak')
        m.arch(0,y-.291,11.043,w*.412,.469,'band',.433,36)
        for j in range(32):
            def p(s,r):
                return r*cos(tau*s/32),y-.351,12.212+r*sin(tau*s/32)
            m.add([p(j,2.673),p(j+1,2.673),(0,y-.319,12.212)],[(0,1,2)],'night')
            m.quad(p(j,2.671),p(j,3.019),p(j+1,3.019),p(j+1,2.671),'portland')
        rose(m,0,y-.429,12.212,2.662,'pearl',12)
        yield m


def landmarks(grade):
    for fn in (bayswater,queensway,whiteleys,porchester,sophia):
        yield from fn(grade)
