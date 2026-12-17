import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""PS Tattershall Castle. Fixed to its original surveyed berths.
No collisions are moved closer to the centre of either ramp than the new handrail."""
from kit import *
from film_courts import collision
from dining import table_ware
from visitors import reader
WINTER='Verde';YELLOW='Lemon';SEA='Post blue'
def garden_arch(m,y,b,r,entry=False):
    # Elliptical powder-coated bow with a continuous thin under-rail.
    rr=1.453 if entry else 1.19
    a=3.439 if entry else 2.872
    prev=None
    for j in range(25):
        t=(j-12)*rr/12
        q=np.array([t,y,b+a+.317*(1-(t/rr)**2)])
        if prev is not None:
            m.tube(prev,q,.064 if entry else .037,WINTER if entry else IV,9)
            m.tube(prev-[0.,0.,.092],q-[0.,0.,.092],.016,'Spruce',7)
        if j%3==1:
            m.band(q[0],y,q[2]-.139,.022,.107,INK,7)
            sphere(m,q[0],y,q[2]-.224,.046,.046,.067,'Deck light',8,5)
        for k in range(2 if entry else 1):
            x=q[0]+r.uniform(-.047,.049)
            spray(m,x,y+.076,q[2]+.014,r,r.choice((-1,1)),r.uniform(.034,.243),'' if r.random()<.911 else 'Civic cream')
        prev=q
    for s in [-1,1]:
        m.tube((s*1.221,y,b+1.081),(s*rr,y,b+a),.052,IV,10)
        m.tube((s*1.221,y,b+2.024),(s*.914,y,b+a+.139),.031,IV,8)
def banner(m,x,y,z,c,name,w=2.596):
    # Bowed top, individual fillets and raised lettering.
    m.box((x,y,z),(w,.118,.561),c,.019)
    for j in range(20):
        dx=(j-9.5)*w/20
        ht=.221*(1.-abs(dx)/(w*.5))
        m.box((x+dx,y,z+.276+ht*.5),(w/20+.0013,.114,ht+.013),c,.002)
    for s in (-1,1):
        m.box((x+s*w*.245,y-.069,z+.392),(w*.509,.038,.034),GOLD,.003,rot=rotate(s*atan2(.214,w*.5),'y'))
    m.box((x,y-.071,z-.262),(w,.033,.033),GOLD,.003)
    words(m,name,x,y-.088,z-.029,w*.937,.163,'Old gilt',2)
    for j,h in enumerate([.041,.067,.039]):m.box((x+(j-1)*.068,y-.079,z+.22),(.049,.026,h+.044),GOLD,.003)
    m.box((x,y-.079,z+.153),(.246,.022,.029),GOLD,.002)
def landing(p,h,l,d,r,which):
    m=Module();slope=d/l
    # The deck datum falls by 322 mm. All rails, skirting and planting follow this line.
    for j in range(6):
        y=(j+.5)*l/6.;z=slope*y
        for s in (-1,1):
            with basis(m,s*1.09,y,z,ang=atan2(d,l),axis='x'):
                m.box((0,0,.568),(.045,l/6.-.045,.791),SEA if j%3!=1 else 'Linen',.009)
                for u in [-1,1]:
                    m.box((0,u*(l/12-.058),.562),(.086,.047,.817),STEEL,.005)
                for b in [.193,.966]:
                    m.box((0,0,b),(.09,l/6.-.024,.057),STEEL,.004)
                with basis(m,-s*.041,0,.589,-s*pi/2):
                    words(m,('ON  DECK','THE  THAMES','CASTLE')[j%3],0,0,0,1.73,.151,GOLD if j%3!=1 else INK)
                if j<3 or j==5:
                    with basis(m,0,0,1.06,s*pi/2):
                        ledge(m,.0,-.012,.067,2.779,r,INK,('Lemon','Pearl white','Civic cream','Tea rose'))
                for k in [-1,1]:
                    m.tube((0.,k*1.44,.166),(0.,k*1.44,1.104),.022,STEEL,8)
            m.tube((s*.961,y-l/12,z-slope*l/12+1.027),(s*.961,y+l/12,z+slope*l/12+1.027),.029,STEEL,9)
    if which==0:
        for y in [0.,3.62,7.23,10.94,14.57,18.22,21.57]:garden_arch(m,y,y*slope,r,y==0)
    else:
        garden_arch(m,-.232,.0,r,True)
        for u in [-.697,.697]:
            for j in range(12):
                y=l*(j+.5)/12
                m.band(u,y,2.76+slope*y,.019,.263,STEEL,7)
                sphere(m,u,y,2.569+slope*y,.057,.057,.088,'Deck light',9,6)
    banner(m,0,-.219,2.872,SEA,'TATTERSHALL CASTLE')
    for j in range(6):spray(m,r.uniform(-1.213,1.213),-.2,3.318,r,r.choice([-1,1]),.157,'')
    for u in [-1.,1.]:
        for v in [.197,.726,1.246,1.738,2.398,2.634]:
            m.band(u*1.248,0,v,.107,.028,BRASS,11)
        m.tube((u*1.231,.14,2.344),(u*1.231,.367,2.134),.032,STEEL,8)
        sphere(m,u*1.231,.365,2.141,.073,.073,.112,'Deck light',8,5)
    with basis(m,-.99,1.492,.07,-pi/2):
        card(m,-.46,0,1.88,.827,.893,['ON DECK','LUNCH','SUPPER','SUNDAY'],r,INK,IV,SEA)
        card(m,.46,0,1.88,.827,.893,['DRINKS','WINES','ALES','COFFEE'],r,INK,IV,SEA)
        for x in [-.794,.794]:m.band(x,.028,1.729,.021,1.441,INK,7)
    for x in [-1,1]:
        m.box((x*.781,-.199,.007),(.49,.397,.029),'Dull lead',.003)
        for j in range(5):m.box((x*.781,-.316+j*.057,.027),(.439,.024,.009),IV)
    h.add(p,m)
    clip=Module()
    for u in (-1.,1.):
        clip.box((u*1.074,l*.5,.582+d*.5),(.196,l,1.274),INK,rot=rotate(atan2(d,l),'x'))
    collision(p,clip,h.p,h.a,h.name+' lined handrail')
    warm(p,h,-.569,.231,2.572,(-.354,1.77,.21),99,58)
    warm(p,h,.418,-.801,3.272,(.077,-.226,2.882),42,69)
from loft import Surface,thread,loop,lathe,weave
def seats(m,x,y):
    # Wrap the steel pedestal in a fluted collar, stitched marine upholstery,
    # softly rolled back pad with brass grab rails. Preserve the old sitting pose.
    for spin in (0,pi):
        with basis(m,x-.83*cos(spin),y,0,spin):
            lathe(m,-.011,0,[(.171,.013),(.171,.026),(.121,.051),(.114,.07),(.111,.326),(.12,.341),(.192,.383),(.19,.402)],'Nickel',16)
            for side in (-1,1):
                thread(m,[(.12,side*.25,.451),(.114,side*.264,.578),(.089,side*.265,.644),(.05,side*.266,.674),(-.202,side*.263,.702),(-.267,side*.254,.686)],.014,'Nickel',8)
                m.box((-.068,.267*side,.695),(.27,.055,.032),'Old oak',.015,rotate(.094,'y'))
            m.box((0,0,.473),(.559,.53,.145),'Red moquette',.045)
            # Arched backrest, taper and projecting rounded wings
            ring=[]
            def q(t):return np.sign(t)*abs(t)**.43
            for z,w,d in [(.418,.226,.044),(.469,.283,.074),(.58,.284,.081),(.752,.286,.085),(.877,.279,.081),(.902,.265,.076),(.922,.247,.055),(.929,.188,.028),(.933,.005,.003)]:
                ring.append([(-.191-.306*(z-.488)+q(cos(a))*d+.026*sin(a)**2,w*q(sin(a)),z)for a in np.arange(24)*tau/24])
            weave(m,ring,'Red moquette')
            thread(m,[(-.321+.046*sin(a)**2+.079*q(cos(a)),.272*q(sin(a)),.889)for a in np.arange(20)*tau/20],.0046,'Star bronzes',5,True)
            for j in range(5):
                u=(j-2)*.082
                sphere(m,-.347+.018*(j-2)**2*.25,u,.731,.011,.011,.011,'Star bronzes',7,4)
    lathe(m,x,y,[(.199,.011),(.206,.031),(.081,.056),(.072,.136),(.065,.157),(.065,.592),(.083,.701),(.265,.784),(.279,.801)],'Black bronze',17)
    lathe(m,x,y,[(.496,.806),(.504,.812),(.504,.827),(.495,.838)],'Star bronzes',34)
    lathe(m,x,y,[(.495,.871),(.502,.876),(.501,.887),(.495,.894)],'Teak',34)
def deck(p,r):
    h=CASTLE.child('Castle deck',z=3.614)
    m=Surface()
    for side in [-1,1]:
        with basis(m,-.961,2.609*side,.0,pi if side>0 else 0.):
            for j in range(11):
                u=(j-5)*1.457
                m.box((u,-.026,.568),(1.347,.083,.434),'By the glass',.009)
                rim(m,u,-.076,.558,1.29,.399,.023,.031,BRASS)
                if j%2:
                    m.box((u,-.09,.562),(1.114,.039,.089),OAK,.003)
                    for a in [-1,1]:
                        m.tube((u+a*.511,-.106,.56),(u+a*.511,-.126,.56),.018,STEEL,9)
                for z in [1.984,2.073]:
                    m.box((u,.313,z),(1.359,.183,.016),BRASS,.002)
                if j%2==0:
                    pendant(m,u,.504,2.118,1.894,1,BRASS,.127)
                if j in (1,5,9):
                    card(m,u,.108,1.557,.677,.699,['WINES','HOUSE','WHITE','RED']if j!=5 else ['FOOD','PIE','FISH','SALAD'],r,OAK,INK,PAPER)
                if j in (2,6,8):
                    reader(m,u+.338,-.17,.861)
                    booklet(m,u-.46,-.096,.86,.201,'MENU')
                if j in (3,4,7):
                    for dx in [-.161,.0,.161]:
                        x=u+dx
                        m.band(x,.267,1.058,.026,.571,BRASS,10)
                        m.band(x,.267,1.342,.039,.084,'Old gilt',11)
                        m.tube((x,.267,1.298),(x,.176,1.298),.029,BRASS,9)
                        m.tube((x,.179,1.298),(x,.143,1.247),.014,STEEL,7)
                        m.tube((x,.22,1.365),(x,.19,1.464),.022,OAK,9)
                        m.tube((x,.198,1.429),(x,.131,1.429),.062,BRASS,16)
                        m.tube((x,.13,1.429),(x,.125,1.429),.052,SEA if dx else 'Claret',13)
                        words(m,'ALE',x,.121,1.423,.078,.031,IV)
                if j in (0,10):pots(m,u+.153,-.128,.863,r,'Rattan',.699,True)
            for i in range(3):
                u=-5.066+5.097*i
                m.box((u,.149,2.159),(2.22,.067,.187),SEA,.006)
                words(m,('ALES','ON  DECK','GALLEY')[i],u,.108,2.159,1.013,.094,IV)
        for x in [-7.012,-2.391,3.783]:
            warm(p,h,x,side*1.761,2.31,(x+.117,side*.431,1.153),127,69)
    for j,(left,right,w,ht) in enumerate([(-25.731,-16.217,3.321,2.738),(12.829,19.668,3.817,2.889),(-14.766,-8.814,3.362,2.871),(7.613,12.321,4.361,2.989)]):
        for x in np.linspace(left+1.438,right-1.726,3 if right-left>7.72 else 2):
            for s in [-1,1]:
                y=s*1.954
                seats(m,x,y)
                with basis(m,x,y,.897,ang=(r.random()-.5)*.163):
                    for sg in [-1,1]:
                        table_ware(m,sg*.266,.0,0,r,1)
                        m.box((sg*.251,-.201,.012),(.163,.104,.024),'Linen',.006)
                        m.band(sg*.141,.262,.081,.043,.161,'Roast'if sg==1 else 'Sherry',13,.055)
                        m.band(sg*.141,.262,.166,.053,.013,PAPER,13)
                    booklet(m,-.011,-.31,0.,.161,'ON DECK')
        for s in [-1,1]:
            m.box(((left+right)*.5,w*s,ht-.042),(right-left+.026,.047,.181),SEA if j>=2 else IV,.006)
            for step in range(4):
                a=left+(right-left)*step/4.;b=left+(right-left)*(step+1)/4.
                m.tube((a,w*s,ht-.154),(b,w*s,ht-.154),.013,GOLD,7)
            x0=(left+right)*.5
            m.band(x0,w*s,.671,.07,.099,BRASS,11)
            m.band(x0,w*s,2.061,.07,.119,BRASS,11)
            if s<0:
                warm(p,h,x0,s*2.483,ht-.248,(x0+.073,-1.944,.921),83,64)
    for j in [0,1]:
        # Raised nameboards on the sides of the wheelhouse.
        with basis(m,4.272,(-1 if not j else 1)*2.992,2.672,pi*j):
            m.box((0,.0,0),(3.771,.111,.393),NAVY,.006)
            rim(m,0,-.063,0,3.717,.357,.019,.031,GOLD)
            words(m,'TATTERSHALL CASTLE',0,-.091,0,3.24,.188,IV,2)
    h.add(p,m)
def run():
    p=Package('Castle',['https://www.nationalhistoricships.org.uk/register/72/tattershall-castle','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.504497%2C-0.122922&heading=98','Street View June 2026. Historic ship is a fixed venue, not the excursion boat.'])
    r=Random(1934);views=[]
    for j,(h,l,d) in enumerate(ramps()):
        landing(p,h,l,d,r,j)
        for x,y in [(.382,-5.234),(-.109,2.71),(.016,6.339),(.207,l-3.158)]:
            views.append(h.view(3280+len(views),(x,y,1.632+d*y/l),(0,y+5.78,1.826+d*(y+5.78)/l),76.))
    deck(p,r)
    for x,y,tx,ty in [(-2.,-5.3,-2.,-1.9),(2.,-4.67,2.99,-1.3),(-13.61,-4.19,-11.,-1.95),(16.,-.217,17.,1.91),(-7.94,-5.236,6.,-3.7)]:
        views.append(CASTLE.view(3280+len(views),(x,y,5.222),(tx,ty,4.889),79.))
    csv_view(views+[list([4,v[1]+20,*v[2:]])for v in views],'DeckViews')
    p.notes=['Two retained sloping gangways, public deck bars, passenger tables and bow access.']
    p.save()
if __name__=='__main__':run()
