"""Street-level fittings on the Imperial approach in local metres."""
from math import sin, cos, pi, tau

from boulevard import spine,ANGLE
from forms import Model
from imperial import rod


def cycle(xy,z,angle,paint):
    m=Model('Bicycle • frame',xy,z,angle)
    def ring(x,h,r,rad,color,sides=28):
        p=(x+r,0,h)
        for i in range(1,sides+1):
            t=tau*i/sides
            q=(x+r*cos(t),0,h+r*sin(t))
            rod(m,p,q,rad,color,6)
            p=q
    for x in (-.55,.55):
        ring(x,.361,.335,.026,'rubber')
        ring(x,.361,.306,.012,'aluminium')
        for i in range(18):
            t=tau*i/18
            rod(m,(x,0,.361),(x+.31*cos(t),0,.361+.31*sin(t)),.0025,'stainless',4)
        rod(m,(x,-.075,.361),(x,.075,.361),.029,'steel')
    for a,b in [((-.15,.86),(-.04,.323)),((-.13,.802),(.392,.827)),
                ((-.04,.323),(.438,.705)),((.372,.955),(.432,.698))]:
        rod(m,(a[0],0,a[1]),(b[0],0,b[1]),.027,paint)
    for s in (-1,1):
        for a,b in [((-.12,.76),(-.55,.361)),((-.04,.323),(-.55,.361)),((.43,.709),(.55,.361))]:
            rod(m,(a[0],s*.024,a[1]),(b[0],s*.046,b[1]),.014,paint)
        x=.35-.08
        rod(m,(.372,0,.955),(x,s*.266,1.047),.016,'stainless')
        rod(m,(x,s*.266,1.047),(x-.096,s*.296,1.045),.019,'rubber')
        rod(m,(-.04,s*.05,.323),(-.04,s*.055,.323+.163*s),.017,'rail')
        m.box(-.04,s*.12,.323+.163*s,.077,.116,.028,'rubber')
    ring(-.04,.323,.103,.012,'steel',18)
    rod(m,(-.141,0,.829),(-.172,0,.98),.021,'stainless')
    m.box(-.19,0,.976,.23,.153,.064,'rubber')
    return m


def rack(xy,grade,angle):
    m=Model('Sheffield • cycle stand',xy,grade(*xy),angle)
    for s in (-1,1):
        m.post(.387*s,0,-.12,.685,.024,'stainless')
        m.post(.387*s,0,-.016,.041,.064,'steel')
        a=(.387*s,0,.685)
        for j in range(1,7):
            t=j*pi/12
            b=(s*(.276+.111*cos(t)),0,.685+.111*sin(t))
            rod(m,a,b,.024,'stainless')
            a=b
    rod(m,(-.276,0,.796),(.276,0,.796),.024,'stainless')
    return m


def bin_model(xy,grade,angle):
    m=Model('Litter bin',xy,grade(*xy),angle)
    m.lathe(0,0,[(-.12,.31),(.083,.31),(.113,.29),(.716,.29),(.752,.303),(.781,.302)],'rail',28)
    for z in (.134,.693,.772,1.017):
        m.post(0,0,z,z+.016,.307,'gold',32)
    for j in range(16):
        a=tau*j/16
        m.post(.29*cos(a),.29*sin(a),.114,.684,.011,'metal')
    for x in (-.25,.25):
        m.post(x,0,.77,1.03,.042,'metal')
    m.lathe(0,0,[(.978,.32),(1.026,.32),(1.071,.266),(1.107,.04)],'rail',28)
    m.box(0,-.293,.508,.34,.03,.153,'rail')
    m.text('LITTER',0,-.315,.512,.31,.071,'gold')
    return m


def street(grade):
    # Indicative positions for furniture, avoiding the existing camera tracks.
    for j in range(6):
        u,v=-13.9,-13.6-1.12*j
        yield rack(spine(u,v),grade,ANGLE)
        if j not in (2,4):
            xy=spine(u,v+.18)
            yield cycle(xy,grade(*xy)+.044,ANGLE+.047*(j-2),['skyblue','rail','rail','postbox','rail','metal'][j])
    for v in (-25.7,31.45,-68):
        xy=spine(-13.12,v)
        yield bin_model(xy,grade,ANGLE+pi/2)
    for j in range(4):
        xy=(-3914+.143*j*4.47,-727-.99*j*4.47)
        m=Model('Library • bench',xy,grade(*xy),1.71)
        for s in (-.77,.77):
            for v in (-.232,.232):
                m.box(s,v,.176,.078,.075,.637,'wood')
            m.box(s,.245,.705,.072,.075,.691,'wood')
            m.box(s,0,.651,.074,.59,.054,'wood')
        for i in range(18):
            m.box((i-8.5)*.102,.24,.751,.082,.054,.536,'oak')
        for i in range(6):
            m.box(0,-.216+.083*i,.481,1.845,.078,.048,'oak')
        m.box(0,.24,1.016,1.93,.083,.079,'wood')
        yield m
