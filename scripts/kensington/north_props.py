"""Optional street props for Queensway. Parked vehicles are separate, static meshes."""
from math import cos,sin,pi,tau,atan2
from forms import Model
from imperial import rod
from albert import rounded


def tyre(m,x,y,s):
    z=.346
    for r,t,c in ((.336,.136,'rubber'),(.217,.141,'stainless'),(.164,.144,'charcoal')):
        rod(m,(x,y-t,z),(x,y+t,z),r,c,22)
    for i in range(10):
        a=tau*i/10
        rod(m,(x,y+s*.147,z),(x+.193*cos(a),y+s*.147,z+.193*sin(a)),.016,'aluminium',6)
    rod(m,(x,y,z),(x,y+s*.167,z),.047,'stainless',14)
    for i in range(14):
        a=i*pi/14
        b=(i+1)*pi/14
        rod(m,(x+.37*cos(a),y+s*.108,z+.37*sin(a)),(x+.37*cos(b),y+s*.108,z+.37*sin(b)),
            .036,'rubber',6)


def cab(xy,angle,grade,paint,taxi):
    def floor(x):
        return grade(xy[0]+x*cos(angle),xy[1]+x*sin(angle))
    m=Model('Queensway • parked vehicle',xy,floor(0)+.039,angle)
    # Cross-sections along the long axis. Leave the windows on their own material.
    def shell(rows):
        rings=[]
        for x,w,bottom,top in rows:
            rings.append([(x,w*u,bottom+(top-bottom)*v) for u,v in
                          ((-.823,0),(.823,0),(.951,.073),(1,.324),(.992,.86),
                           (.901,1),(-.901,1),(-.992,.86),(-1,.324),(-.951,.073))])
        for a,b in zip(rings,rings[1:]):
            for j in range(len(a)):
                k=(j+1)%len(a)
                m.quad(a[j],a[k],b[k],b[j],paint)
        for side,r in enumerate((rings[0],rings[-1])):
            m.add(r,[tuple(range(10)) if side else tuple(reversed(range(10)))],paint)
    shell([(-2.341,.734,.36,.974),(-2.173,.888,.237,1.079),(-1.49,.921,.221,1.114),
           (1.123,.928,.221,1.032),(2.077,.904,.238,.964),(2.294,.793,.318,.889)])
    h=1.841 if taxi else 1.479
    front=.971 if taxi else .776
    back=-1.869 if taxi else -1.364
    shell([(back-.158,.642,h-.105,h-.074),(back,.762,h-.099,h+.013),
           (-.77,.777,h-.092,h+.06),(front-.218,.762,h-.089,h+.019),(front,.68,h-.099,h-.058)])
    m.quad((1.49,-.811,1.01),(1.49,.811,1.01),(front,.706,h-.067),(front,-.706,h-.067),'night')
    m.quad((-2.134,-.801,1.052),(-2.134,.801,1.052),(back,.724,h-.073),(back,-.724,h-.073),'night')
    for s in (-1,1):
        tyre(m,1.536,s*.857,s)
        tyre(m,-1.522,s*.857,s)
        m.box(0,s*.917,.288,2.282,.082,.127,'metal')
        m.box(0,s*.928,.83,4.186,.024,.029,'stainless')
        m.box(.101,s*.931,.666,.026,.026,.714,'gasket')
        for u in (-.96,.256):
            m.box(u,s*.947,.926,.216,.034,.039,'stainless')
        roof=[back-.017,back+.493,-.21,front]
        belt=[-2.162,back+.417,-.19,1.507]
        for i in range(3):
            m.quad((belt[i],.878*s,1.021),(belt[i+1],.878*s,1.021),
                   (roof[i+1],.744*s,h-.062),(roof[i],.744*s,h-.062),'pane')
        for a,b in zip(belt,roof):
            rod(m,(a,.873*s,1.021),(b,.744*s,h-.048),.074,paint,8)
        rod(m,(-2.142,.873*s,1.056),(1.543,.873*s,1.012),.036,'aluminium')
        rod(m,(1.131,.844*s,1.02),(1.166,1.044*s,1.17),.041,'gasket')
        rounded(m,(1.179,1.089*s,1.181),.087,.133,.083,paint)
        m.box(-2.356,s*.619,.752,.069,.224,.318,'postbox')
        m.box(-2.368,s*.613,.701,.079,.221,.061,'marigold')
        rod(m,(2.272,s*.623,.714),(2.331,s*.623,.714),.157,'stainless',14)
        rod(m,(2.314,s*.623,.714),(2.357,s*.623,.714),.123,'opal',14)
        m.box(s*2.301,0,.391,.179,1.764,.097,'metal')
    m.box(2.312,0,.726,.086,.833,.448,'gasket')
    for i in range(13):
        m.box(2.369,(i-6)*.061,.717,.018,.014,.403,'aluminium')
    m.box(-2.384,0,.628,.037,.465,.107,'wayout')
    m.box(2.404,0,.39,.027,.46,.108,'alabaster')
    if taxi:
        m.box(.631,0,h+.099,.176,.456,.157,'marigold')
        m.text('TAXI',.727,0,h+.1,.421,.113,'iron',pi/2)
    slope=(floor(1.536)-floor(-1.522))/3.058
    m.v=[(x,y,z+x*slope) for x,y,z in m.v]
    return m


def kiosk(xy,grade):
    m=Model('Bayswater • telephone box',xy,grade(*xy)+.139,1.718)
    m.box(0,0,.053,1.014,1.014,.168,'iron')
    for x in (-.439,.439):
        for y in (-.439,.439):
            m.box(x,y,1.151,.111,.111,2.186,'postbox')
    for i in range(4):
        t=i*pi/2
        def bar(x,y,z,w,d,h,c):
            m.box(x*cos(t)-y*sin(t),x*sin(t)+y*cos(t),z,w,d,h,c,t)
        bar(0,-.438,1.083,.786,.061,1.876,'night')
        for j in range(9):
            bar(0,-.484,.301+j*.196,.791,.053,.042,'postbox')
        for s in (-1,1):
            bar(s*.179,-.497,1.077,.041,.037,1.615,'postbox')
        bar(0,-.45,2.026,.878,.094,.291,'postbox')
        bar(0,-.501,2.047,.77,.019,.14,'litwhite')
        m.text('TELEPHONE',.519*sin(t),-.519*cos(t),2.047,.759,.087,'iron',t)
    m.lathe(0,0,[(2.212,.736),(2.294,.723),(2.378,.427),(2.417,.054)],'postbox',4,pi/4)
    return m


def props(grade,curve,point):
    for j,y in enumerate((655,701,715,759,766,773,846,852,900,1022,1032,1041,1092,1114)):
        side=-1 if j in (1,2,9,10,11) else 1
        x,v=point(curve,y,side*2.258)
        dx=point(curve,y+1,0)[0]-point(curve,y-1,0)[0]
        t=atan2(2,dx)+(pi if side>0 else 0)
        paint=['ink','charcoal','aluminium','metal','enamel','oxblood'][j%6]
        yield cab((x,v),t,grade,paint,paint in ('ink','metal'))
    yield kiosk((-4641.941,831.957),grade)
