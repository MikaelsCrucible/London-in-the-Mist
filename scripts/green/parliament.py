import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""The former green-awning neighbour of the Red Lion. The 2024 frontage is frosted."""
from kit import *
from film_taphouse import drip,carved
from film_courts import collision
from film_grade import terrain,attach,fit
STONE='Portland';WARM='Paine';PIER='Soane';MASON='Jones';WOOD='By the glass'
def column(m,x,w):
    m.box((x,.217,1.811),(w,.724,3.665),PIER,.008)
    m.box((x,-.044,.275),(w+.088,.413,.576),'Aberdeen granite',.012)
    for j in range(9):
        z=.692+j*.319
        m.box((x,-.172,z),(w+.032,.115,.297),WARM if j%3 else STONE,.013)
    for z,d,b in [(3.479,.082,.111),(3.529,.128,.036),(3.617,.192,.124),(3.725,.233,.053)]:
        m.box((x,-.16-d*.5,z),(w+d*.74,d+.03,b),MASON,.004)
    m.box((x,-.218,3.895),(w*.574,.234,.32),PIER,.006)
def glazed(m,x,w,seed):
    m.box((x,.11,.431),(w,.393,.923),'Aberdeen granite',.011)
    m.box((x,-.104,.845),(w+.024,.108,.066),STONE,.007)
    m.box((x,.117,2.165),(w,.081,2.624),'Frost',.006)
    for j in range(21):
        u=x+w*(j-10.)/21.
        m.box((u,.067,2.131),(.011,.018,2.441),'Light grey')
    for s in [-1,1]:
        m.box((x+s*(w-.104)*.5,.014,2.182),(.112,.159,2.685),OAK,.008)
    for z in [.936,3.391]:
        m.box((x,.0,z),(w,.149,.098),WOOD,.006)
    pane(m,x,.028,2.146,w-.178,2.412)
    for j in (-1,1):
        m.box((x+j*w*.248,-.012,2.183),(.046,.085,2.467),INK,.003)
    m.box((x,-.013,2.737),(w-.109,.086,.056),INK,.003)
    for j in [-1,1]:m.box((x+j*w*.247,-.022,3.029),(.027,.092,.582),IRON,.002)
    arc(m,x,-.056,2.739,.494*w,.514,.047,INK,27,.069,False)
    for j in [-1,1]:
        m.box((x+j*w*.37,-.026,3.066),(.016,.066,.593),INK)
    for u in [-.37,.37]:
        m.tube((x+w*u,-.079,.952),(x+w*u,-.091,.952),.016,BRASS,8)
def door(m,x,w,right):
    m.box((x,.272,1.824),(w,.174,3.346),OAK,.011)
    rim(m,x,.124,1.889,w+.084,3.209,.089,.145,WOOD)
    rim(m,x,.036,1.918,w+.171,3.232,.043,.067,PIER)
    for z,h in [(2.946,.693),(1.913,1.236)]:
        m.box((x,.161,z),(w-.207,.069,h),'Frost',.004)
        pane(m,x,.119,z,w-.226,h-.034)
        rim(m,x,.111,z,w-.178,h+.036,.032,.071,WOOD)
    m.box((x,.101,.831),(w-.187,.117,.854),WOOD,.007)
    rim(m,x,.031,.819,w-.302,.698,.037,.066,OAK)
    m.box((x,.012,.409),(w-.148,.038,.092),BRASS,.004)
    m.box((x,.013,1.135),(.343,.041,.084),BRASS,.007)
    m.box((x,-.011,1.137),(.282,.012,.016),JET,.003)
    s=1 if right else -1
    for z in [1.12,1.328]:m.tube((x+s*w*.4,.145,z),(x+s*w*.4,.0,z),.014,BRASS,9)
    m.band(x+s*w*.4,-.01,1.225,.019,.234,BRASS,10)
    if right:
        m.box((x,.089,1.718),(.416,.025,.403),PAPER,.006)
        m.box((x,.073,1.721),(.394,.013,.284),WINE)
        words(m,'NOTICE',x,.062,1.769,.263,.042,PAPER)
        for i in range(4):m.box((x,.059,1.701-i*.022),(.235-.028*(i%3),.01,.005),PAPER)
    for j in range(3):
        m.box((x,-.255+j*.195,.047+j*.102),(w+.211,.314,.116),WARM,.006)
        m.box((x,-.394+j*.195,.093+j*.102),(w+.209,.083,.024),STONE,.005)
def build():
    p=Package('ParliamentRow',['Google Street View 2024-07, A3212 by Derby Gate','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.502142%2C-0.125985&heading=93','Retains the source lease outline, no invented occupant.'])
    h=DERBY;m=Module();r=Random(503)
    m.box((0.,1.243,1.993),(10.728,1.758,4.09),WARM,.005)
    for u,w in [(-5.235,.373),(-1.714,.518),(0.,.563),(1.714,.519),(5.212,.372)]:column(m,u,w)
    for s in [-1,1]:
        glazed(m,s*3.483,3.131,r)
        door(m,s*.859,1.153,s==1)
    m.box((0,-.08,3.814),(10.895,.475,.481),PIER,.006)
    drip(m,0.,-.352,3.816,10.871,WARM,True,.821)
    for i in range(15):
        x=(i-7)*.71
        m.box((x,-.368,4.089),(.676,.043,.249),STONE,.003)
        if i%2==0:
            m.box((x,-.401,4.102),(.162,.024,.159),NAVY,.004)
            for s in (-1.,1.):
                m.box((x,-.421,4.105),(.148,.021,.022),IV,.002,rot=rotate(s*pi*.25,'y'))
    # Small stepped reveals and carved capitals pick up side light above the balcony.
    for j in range(6):
        x=(j-2.5)*10.939/6.
        if j in [1,4]:
            for s in [-1,1]:
                m.box((x+s*.353,-.34,7.444),(.857,.281,.126),MASON,.006,rot=rotate(s*.351,'y'))
        for z in [5.997,10.189,14.108]:
            for s in (-1,1):
                m.box((x+s*.671,-.163,z),(.071,.084,2.359),WARM,.007)
            m.box((x,-.154,z-1.254),(1.469,.312,.089),PIER,.007)
        for u in (-.434,.434):
            m.box((x+u,-.172,7.173),(.113,.144,.248),STONE,.012)
        arc(m,x,-.198,14.937,1.252,.482,.071,MASON,19,.171,False)
    # Stack of folded bistro tables stored beside the windows in the survey.
    for j in range(8):
        x=2.191+j*.143
        with basis(m,x,-.691,.012,ang=(j%3-.8)*.051):
            m.box((0.,0.,.561),(.045,.742,.961),'Waxed wood',.011,rot=rotate(.087,'y'))
            for ss in (-1,1):
                m.tube((.063,ss*.297,.012),(.071,ss*.25,1.103),.017,IRON,7)
                m.tube((.056,ss*.287,.018),(.067,-ss*.25,.964),.014,INK,7)
            m.box((.081,0,1.101),(.043,.564,.043),INK,.009)
    clip=Module();clip.box((0.,.239,1.687),(10.836,.307,3.375),INK)
    clip.box((2.674,-.698,.529),(1.16,.77,1.056),INK)
    b=fit(clip,h.p,h.a)
    p.block(dict(nav=True,p=b['p'],f=b['f'],id=np.full(len(b['f']),pk.groups['Walk'],dtype='u1')),np.zeros(3),0,h.name+' furniture','Walk',False)
    attach(p,m,h.p,h.a,h.name,'Blocks')
    p.notes+=['Twin raised thresholds, fanlights, concealed inner room and stone surround match the street evidence.']
    p.save()
if __name__=='__main__':build()
