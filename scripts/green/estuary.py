import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Surveyed County Hall pavilions. The SEA LIFE frontage replaces an unbroken
black half-circle. The foyer and printed motifs are original scene artwork."""
from ornament import *
from quaywalk import pavilion
BRONZE='Black bronze'
ASH='Portland'
SILL='Limestone grey'
BLUE='Paifang blue'
DUSK='Marine'
CHAMP='Tarnished copper'

def fan(t,width,base,rise):
    return (width*t,base+rise*(1.-t*t))

def stones(m,half,base,rise,edge,front,key,trim):
    # Voussoirs taper radially, leaving a fine mortar shadow between the limestone blocks.
    for j in range(11):
        a=-1+(2*j+.026)/11;b=-1+(2*j+1.974)/11
        inner=[fan(t,half,base,rise) for t in (a,b)]
        outer=[fan(t,half+edge*.85,base+edge,rise*.99)for t in (b,a)]
        if j==5:
            outer=[(x*1.45,z+.444)for x,z in outer]
            inner=[(x,z-.058)for x,z in inner]
        with m.coat(['ccc5b7','c5beae','c3bfaf','c6c3b9','c0b9ae','d1caba'][min(j,10-j)]):
            pierce(m,inner+outer,front-(.041 if j==5 else .006*(j%3)),.38,ASH)
    for s in [-1.,1.]:
        x=(half+.5*edge)*s
        for j in range(7):
            z=base/7*(j+.5)
            mat=SILL if j<2 else ASH
            m.box((x,front+.162,z),(edge-.002,.337,base/7-.009),mat,.006,shade=.01*(j%3))
        for z,w,depth in [(base-.02,.024,.051),(base-.064,.076,.103),(.291,.093,.076)]:
            m.box((x,front+.05,z),(edge+w,.176+depth,w+.029),trim,.005)
    path=[(-half,front+.017,0.)]+[(*fan(t,half,base,rise)[:1],front+.017,fan(t,half,base,rise)[1])for t in np.linspace(-1,1,31)]+[(half,front+.017,0.)]
    thread(m,path,.028,trim,7)

def inputcut(w,i):
    h=pavilion(i)
    # Keep a real recess bounded by the original stone body. Its existing collision
    # wall remains behind the closed glazing and does not project over the walk.
    uid=['036eab','dd8b52','4f2f6d','819672'][i]
    if i<2:
        k=w.isolate(h,[-3.8,-1.119,4.586],[3.8,-.677,5.134],'Relocate previous lettering '+str(i),clip={'67f603'if i==0 else '0333ce'},tiers={'Detail'})
        assert k==1,(i,k)
    k=w.isolate(h,[-2.948,-.843,-.035],[2.948,.115,4.282],'Recessed bay '+str(i),clip={uid},tiers={'Monument'})
    assert k==1,(i,k)
    if i in (0,3):
        half=2.226 if i==0 else 2.107
        w.isolate(h,[-half,.104,.095],[half,2.573,2.964],'Glazed vestibule '+str(i),clip={uid},tiers={'Monument'})
    return h

def arch(m,half,base,rise,threshold,material,door,liquid=False,skin='Portland',front=-.538):
    # Dark stone backing, gasket, shadow gap and bronze casements. At this depth the
    # glazing sits in front of the original backing. Each door is intentionally closed.
    if liquid:m.box((0,-.141,2.121),(5.899,.109,4.346),skin,.006)
    for j in range(7):
        z=(j+.5)*4.211/7
        for s in [-1,1]:
            m.box((s*(half+2.953)*.5,-.341,z),(2.953-half,.255,4.211/7-.012),SILL if liquid and j<2 else skin,.007,shade=.014*(j%4))
    for k in range(2):
        m.box((0,-.338,base+rise+.179+k*.311),(5.893,.258,.306),skin,.007)
    top=base+rise
    edge=half+.063
    cap=base-.036
    if liquid:m.box((0,-.32,(cap+threshold)*.5),(2*edge,.222,cap-threshold+.14),material,.003)
    arc=[fan(t,edge,base,rise+.024)for t in np.linspace(-1.,1.,32)]
    arc=[(-edge,base-.127),(edge,base-.127)]+arc[::-1]
    pierce(m,arc,-.423,.126,material)
    stones(m,half,base,rise,.363,front,None,'Carving')
    # Fill the small triangular spandrels under the string course.
    for s in [-1.,1.]:
        v=[fan(t,half,base,rise)for t in np.linspace(.0,1.,16)]
        v=[(s*x,z+.05)for x,z in v]
        pierce(m,v+[(s*half,top+.526),(0.,top+.526)],-.472,.154,skin)
    for j in range(5):
        t=j*.5-1
        x=t*half
        length=fan(t,half,base,rise)[1]-threshold
        m.box((x,-.462,threshold+length*.5),(.044,.053,length+.02),door,.005)
    m.box((0,-.491,cap),(2*half,.071,.072),door,.006)
    for j in range(4):
        x=(j-1.5)*half*.5
        if liquid:
            aquatic(m,x,-.436,(base+threshold)*.5,half*.5-.02,base-threshold-.09,601+j)
        pane(m,x,-.482,(base+threshold)*.5,half*.5-.023,base-threshold-.063,'Plate • shop')
        for u in [-1,1]:
            for j2 in range(3):
                m.box((x+.148*u+j2*.079,-.491,threshold+1.145),(.023,.003,.022),'Civic cream')
    for s in [-1.,1.]:
        u=s*.126
        for z in [.816,1.369]:
            m.tube((u,-.476,threshold+z),(u,-.577,threshold+z),.017,door,9)
        m.band(u,-.581,threshold+1.101,.018,.774,door,11)
    m.box((0,-.489,threshold+.061),(half*2,.062,.124),door,.008)
    m.box((0,-.545,threshold+.01),(2*half+.154,.292,.022),'Nickel',.004)

def banner(m,x,y,h,k):
    with basis(m,x,y,.032,ang=.09 if x<0 else -.09):
        m.box((0,0,h*.5),(.764,.744,h),DUSK,.031)
        m.box((0,0,.081),(.82,.799,.149),BLUE,.012)
        m.box((0,0,h+.006),(.796,.769,.035),BRONZE,.009)
        for j in range(4):
            with basis(m,0,0,0,ang=pi*.5*j):
                aquatic(m,0,-.386,h*.522,.743,h*.924,73+k*9+j,'SEA LIFE')
                m.box((0,-.403,h*.57),(.665,.008,.413),BLUE,.002)
                words(m,'OCEAN'if k==0 else 'EXPLORE',0,-.414,h*.595,.572,.088,IV)
                words(m,'WONDERS'if k==0 else 'UNDERWATER',0,-.414,h*.556,.562,.066,IV)
                m.box((0,-.413,.382),(.651,.009,.166),BLUE,.008)
                words(m,'SOUTH BANK',0,-.42,.38,.566,.048,IV)
                for s in [-1.,1.]:
                    for z in [.227,h-.106]:
                        m.tube((.344*s,-.391,z),(.344*s,-.407,z),.009,'Nickel',7)
def build(w):
    h=inputcut(w,1);m=Surface();n=Module()
    arch(m,1.995,3.095,.417,.876,DUSK,BRONZE,True)
    paving(m,n,6.851,.876,-1.456,6,.302,SILL,'Black bronze')
    n.box((0,-.286,1.681),(4.279,.386,3.361),'Portland')
    m.box((0,-.888,.412),(6.854,1.15,.927),ASH,.007)
    n.box((0,-.888,.412),(6.852,1.154,.925),'Portland')
    with m.coat('151d43'):
        m.box((0,-.927,3.156),(4.247,.969,.389),DUSK,.027)
        pierce(m,[(-2.086,3.212),(2.086,3.212)]+[fan(t,2.09,3.246,.329)for t in np.linspace(1,-1,20)],-1.397,.91,DUSK)
    # An arched, deep blue, three-part transom and pressed-metal lettering.
    m.box((0,-1.428,3.273),(1.489,.069,.462),BLUE,.012)
    words(m,'SEA LIFE',0,-1.481,3.327,1.343,.224,IV)
    words(m,'LONDON  AQUARIUM',0,-1.483,3.148,1.246,.067,'Civic cream')
    for s in (-1.,1.):
        m.box((s*1.417,-1.416,3.155),(1.292,.045,.314),BLUE,.011)
        words(m,'Ticket Holders'if s<0 else 'Buy Tickets',s*1.421,-1.451,3.194,1.059,.092,IV)
        words(m,'ENTRANCE'if s<0 else 'THIS  WAY',s*1.415,-1.45,3.096,1.057,.045,IV)
        m.box((s*1.53,-1.194,2.953),(.921,.031,.024),'Interior light')
        # Horizontal block courses are broad at the base, then recessed.
        for j in range(6):
            z=.361+j*.689
            m.box((s*4.359,-.529,z),(3.931,.193,.661),SILL if j<2 else ASH,.006,shade=.021*((j+2)%3))
            m.box((s*4.359,-.646,z+.31),(3.942,.099,.073),ASH,.005)
            for x in [3.261,4.737,5.991]:
                m.box((s*(x-.31*(j%2)),-.633,z),(.005,.007,.559),'Reveals')
        hippocampus(m,s*3.589,-1.038,2.223,1)
        banner(m,s*4.62,-1.499,2.888,0 if s<0 else 1)
        n.box((s*4.62,-1.499,1.456),(.784,.781,2.891),'Portland')
        handrail(m,s*3.377,.876,-1.456,6,.302)
        handrail(m,s*.165,.876,-1.456,6,.302)
        for j in range(4):
            x=s*(2.421+.051*j)
            m.box((x,-.693,3.247),(.038,.038,.288),ASH,.003)
        with basis(m,s*2.738,-.786,1.946):
            rim(m,0,0,0,.617,.9,.031,.033,'Steel')
            aquatic(m,0,-.03,0,.575,.843,88,'SEA LIFE')
        warm(w.p,h,s*1.15,-1.317,2.89,(s*1.119,-.556,1.348),37,61,(.54,.74,1.))
    w.add(h,m,n)
    w.cameras +=[h.view(6520,(1.28,-5.046,1.678),(0,-.426,2.49),86),h.view(6521,(-4.34,-4.41,1.668),(-3.59,-.873,2.979),41)]
    w.p.notes.append('SEA LIFE now occupies the second river pavilion instead of the one by the bridge. Dressed limestone, sculpted seahorses and split blue lintel based on June 2026 Queen’s Walk views. Text and print artwork redrawn. Entrance is an exterior set.')
