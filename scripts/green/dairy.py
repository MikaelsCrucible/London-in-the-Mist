import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Small riverside ice-cream stand seen end-on opposite SEA LIFE in June 2026.
Fascia and ice-cream illustration drawn as original relief, unbranded.
"""
from handwork import *
from loft import Surface,weave,thread,lathe,loop
from passages import plank
FROST='Enamel';STEEL='Nickel';BASE='Dull lead'
def swirl(m,x,y,z,r,h,paint):
    path=[];rad=[]
    for a in np.linspace(0.,1.,69):
        v=a*tau*3.81
        w=r*(1-a)**.77
        path.append((x+w*cos(v)+r*.22*a**7,y+w*sin(v),z+h*(a+.13*a**7)))
        rad.append(r*.526*(1-a**9)+.0007)
    with m.coat(paint):thread(m,path,rad,'Ivory',9)
def cone(m,x,y,z,r):
    h=r*3.55
    with m.coat('cf9554'):
        lathe(m,x,y,[(.09*r,z),(.946*r,z+h*.87),(1.18*r,z+h*.89),(1.22*r,z+h*.98),(1.16*r,z+h)],'Rattan',17)
    for s in [-1,1]:
        for j in range(7):
            u=j*tau/7
            a=np.array([.14,.38,.62,.85])
            thread(m,[(x+r*(.1+t)*cos(u+s*t*1.71),y+r*(.1+t)*sin(u+s*t*1.71),z+h*t)for t in a],.029*r,'Corn',4)
    swirl(m,x,y,z+h,r*.822,h*.741,'fff1cf')
def freeze_case(m,n,x,y,w):
    m.box((x,y,.431),(w,.729,.856),FROST,.026)
    n.box((x,y,.541),(w,.706,1.083),'Portland')
    m.box((x,y,.844),(w+.027,.748,.053),STEEL,.009)
    m.box((x,y-.371,.511),(w-.033,.016,.411),'Mint',.007)
    m.box((x,y-.365,.172),(w-.061,.034,.221),'Dove',.006)
    for i in range(9):m.box((x,y-.39,.096+i*.019),(w*.636,.003,.006),BASE)
    words(m,'GELATO',x,y-.395,.56,w*.657,.142,FROST)
    for s in [-1,1]:
        m.box((x+s*(w*.5-.023),y,1.06),(.047,.72,.396),STEEL,.008)
        m.box((x,y+s*.34,1.244),(w,.043,.041),STEEL,.009)
    pane(m,x,y-.369,1.055,w-.037,.381)
    with basis(m,x,y,1.26,ang=pi/2,axis='x'):
        pane(m,0,0,0,w-.03,.67)
    colors=('ffdacc','f4efdc','a2af72','f0b56a','713e29','f5e7af','eed3d6','ab5345')
    for a in range(2):
        for b in range(4):
            u=x+(b-1.5)*(w-.15)/4;v=y+(a-.5)*.303
            m.box((u,v,.891),((w-.18)/4,.29,.109),STEEL,.012)
            with m.coat(colors[b+a*4]):
                for j in range(3):
                    m.box((u+(j-1)*(w-.314)/12,v,.95+j%2*.009),((w-.22)/12,.25,.065),'Bone china',.022)
            m.box((u,v-.113,1.013),(.084,.007,.051),'Vellum',.001)
def endpanel(m,sign):
    with basis(m,3.772*sign,1.649,0.,sign*pi/2):
        m.box((0,0,1.442),(3.444,.111,2.883),BASE,.009)
        for side in [-1,1]:
            m.box((side*1.673,-.081,1.415),(.052,.056,2.81),STEEL,.006)
        for j in range(7):
            with m.coat('95a3ab'):
                m.box((1.264,-.079,.222+.393*j),(.72,.032,.382),'Steel',.003)
        with m.coat('bace47'):
            m.box((-.408,-.083,1.428),(2.579,.057,2.712),FROST,.006)
        with m.coat('f5fbef'):
            m.box((-.4,-.12,1.517),(2.382,.066,1.473),'Dressed',.008)
        for j in range(3):
            u=-1.16+.764*j
            m.box((u,-.163,1.54),(.706,.047,1.31),'Window',.005)
            rim(m,u,-.197,1.54,.741,1.379,.036,.069,'Enamel')
            for k in range(4):
                m.box((u-.293+k*.183,-.196,1.29),(.145,.025,.16),'Verde')
            pane(m,u,-.213,1.544,.694,1.314)
        m.box((-.39,-.218,.823),(2.474,.351,.062),STEEL,.011)
        m.box((-.39,-.221,.785),(2.43,.336,.03),FROST,.005)
        loop(m,-.664,-.136,2.537,.211,.211,.014,'Ivory')
        words(m,'ICES',-.66,-.138,2.525,.329,.094,'Ivory')
        for j in range(3):
            with m.coat(['ec8c30','c84c51','549477'][j]):
                m.tube((-.45+j*.32,-.114,.183),(-.45+j*.32,-.131,.183),.286-j*.029,'Ivory',23)
        cone(m,-.7,-.174,.057,.128)
        m.box((0,-.15,.038),(3.459,.076,.091),BASE)
def build(w):
    e=w.E[13];h=e.h;m=Surface();n=Module()
    assert w.isolate(h,[-3.856,-.99,.139],[3.856,3.11,3.6],'Replace speculative souvenirs with June 2026 ice stand',
        remove={'01ed52','663d9f','a29f3c','2de2b0','2a4111','a2f9be','a72f54'},tiers={'Terraces','Street'})>=5
    # Aluminium shell with a shallow barrel roof, folded drip caps and exposed fixings.
    for k in range(3):
        v=np.linspace(-.589,3.55,27)
        z=3.573-.069*(v-.32)**2
        if k==0:
            weave(m,[[(-4.021,y,b),(4.021,y,b)] for y,b in zip(v,z)],'Steel',False)
        if k==1:
            weave(m,[[(-4.021,y,b-.138),(4.021,y,b-.138)] for y,b in zip(v,z)],'Dove',False,True)
        if k==2:
            for u in (-4.021,4.021):
                weave(m,[[(u,y,b-.157),(u,y,b)] for y,b in zip(v,z)],'Dull lead',False,u<0)
                thread(m,[(u,y,b) for y,b in zip(v,z)],.026,'Nickel',7)
            for u in np.linspace(-3.806,3.806,12):
                thread(m,[(u,y,b+.011)for y,b in zip(v,z)],.012,'Dull lead',5)
    for j in [-1,1]:endpanel(m,j)
    # Overhang. The footprint, threshold and operable original portal remain in place.
    with m.coat('aeca51'):
        m.box((0,-.341,2.947),(7.636,.123,.66),'Enamel',.023)
    for z in (2.5,2.607,3.304,3.423):m.box((0,-.435,z),(7.859,.358,.063),STEEL,.006)
    m.box((0,-.568,3.391),(8.075,.098,.141),BASE,.008)
    words(m,'ICE  CREAM',0,-.431,2.986,2.757,.278,FROST)
    words(m,'C O N E S     /     T U B S',0,-.433,2.747,1.827,.078,'English green')
    for s in [-1.,1.]:
        for u in (1.81,3.497):
            for z in [2.688,3.22]:
                m.tube((s*u,-.415,z),(s*u,-.429,z),.015,'Steel',8)
        x=s*2.352
        m.box((x,-.353,.606),(2.237,.03,.885),'Dove')
        for z in [.191,1.091,2.423]:
            m.box((x,-.402,z),(2.267,.085,.052),STEEL,.006)
        for k in (-1,0,1):
            q=x+k*.735
            with m.coat('afc453'):
                m.box((q,-.431,.634),(.73,.064,.844),'Enamel',.006)
            rim(m,q,-.428,1.767,.726,1.297,.038,.063,FROST)
            pane(m,q,-.463,1.767,.685,1.246)
        m.box((x,-.493,1.066),(2.314,.403,.051),'Steel',.009)
        words(m,'GELATO' if s<0 else 'SORBET',x,-.47,.67,1.477,.153,IV)
        for u in [.855,1.197,3.558,3.71]:
            m.box((s*u,-.374,1.289),(.094,.172,2.489),STEEL,.011)
        m.box((s*1.026,-.386,1.312),(.275,.066,2.444),'Mint',.002)
        m.box((x,-.328,2.51),(2.128,.083,.037),'Interior light')
        cone(m,x-.804*s,-.533,1.116,.069)
        cone(m,x-.514*s,-.518,1.116,.057)
        freeze_case(m,n,x,.841,1.847)
        for j in range(3):m.box((x,-.385,.115+j*.01),(2.299,.108,.038),BASE)
        card(m,x,2.213,1.813,1.357,.886,['FROZEN','VANILLA','STRAWBERRY','PISTACHIO'] if s<0 else ['SORBET','LEMON','RASPBERRY','MANGO'],Random(int(s)+8),STEEL,'Marine',IV)
    # Narrow aisle between vitrines, cups and a working ledge at the back of the shop.
    m.box((0,2.581,.515),(6.93,.597,.911),'Mint',.015)
    m.box((0,2.541,.998),(7.127,.699,.063),STEEL,.014)
    m.box((0,2.689,1.855),(7.11,.034,1.637),'Enamel',.004)
    for j in range(8):
        x=(j-3.5)*.236
        for k in range(5+j%4):m.band(x,2.414,1.093+k*.026,.052,.107,'Civic cream' if j%2 else 'Ceramic',12,.072)
    words(m,'ICE  CREAM',0,2.653,1.893,1.551,.205,'Mint')
    for j in (-1,0,1):
        m.box((j*2.39,1.557,2.532),(1.628,.106,.054),'Interior light',.006)
    w.add(h,m,n)
    w.cameras +=[h.view(6504,(1.789,-5.2,1.662),(.124,0,1.818),79),h.view(6505,(7.541,-1.61,1.633),(2.171,.486,1.514),79),h.view(6506,(-.28,.603,1.643),(1.33,2.112,1.105),89)]
    w.p.notes.append('Public kiosk on the river side is ice cream in the Jun 2026 panorama. Operator and internal arrangement unknown. Walk-in layout is an intentional adaptation.')
