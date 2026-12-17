import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Hungerford bridge seen from the Queen's Walk, public south bank only.
Keep the track bed, existing top chord, passenger routes and rail transit data.
The visible iron is divided at the nodes of the inherited riveted truss."""
from ornament import *
from kit import words
J=Facing('Hungerford • southern spans',(-107.8,305.52,0.),-.43465)
LEFT,RIGHT=9.058,36.590
WIDTH=RIGHT-LEFT
MID=(LEFT+RIGHT)*.5
R='Rail';F='Quay • blackened steel';S='Steel band';O='Tarred iron';L='Dull lead';B='Black bronze'
RANGE=[(163.,295.,58),(295.,353.,26)]
def button(m,x,y,z,side=1,r=.035,finish=L):
    # Dished domed rivet. The taper reads as a highlight without a silver dot at mid distance.
    m.tube((x,y,z),(x,y+side*r*.66,z),r,finish,7,r*.536)
def web(m,x,y,u,extra,seed):
    # Outside looks towards negative Y in this frame, u is 1 on the south face
    # and -1 on the north face. Panel overlaps the original bottom chord.
    g=Random(seed)
    with basis(m,x,y,0.,0. if u>0 else pi):
        with m.coat(g.choice(['393f44','424850','3c464d','43494d'])):
            pierce(m,[(-.489,9.89),(.489,9.89),(.476,9.544),(.26,9.151),(.248,9.018),(-.247,9.018),(-.259,9.151),(-.476,9.544)],-.337,.1,R)
            m.box((0.,-.298,9.004),(.548,.177,.051),R,.008)
            if not extra:
                pierce(m,[(-.34,9.84),(-.389,10.524),(0,10.119),(.389,10.524),(.34,9.84)],-.192,.076,R)
        for z,n in [(9.109,3),(9.278,4),(9.536,5),(9.723,5)]:
            for v in range(n):
                button(m,(v+.5-n*.5)*.151,-.332,z,-1,.036,S if g.random()<.68 else F)
        if not extra:
            for s in (-1,1):
                for t in range(3):button(m,s*(.079+t*.089),-.19,9.994+t*.125,-1,.031,L)
        # A fine rust lip interrupting the dull paint on selected plate edges.
        if g.random()<.62:
            with m.coat(g.choice(['674836','6d4f3a','705748'])):
                m.box((g.uniform(-.1,.1),-.341,9.042),(g.uniform(.09,.243),.008,.011),B)
        # Stiffeners are exposed below the chord and carry the transverse I section.
        for s in [-1,1]:
            m.box((.211*s,.083,9.351),(.029,.729,.696),F)
            m.box((.204*s,.415,9.322),(.083,.034,.669),L)
        m.box((0.,.298,9.036),(.457,1.015,.073),R,.007)
def floorbeam(m,x,slot,hasPost,seed):
    g=Random(seed)
    rl=g.choice([R,F,R,'Black bronze'])
    with basis(m,x,MID,0.):
        m.box((0.,0.,9.499),(.066,WIDTH,.815),rl)
        for z,w in [(9.809,.426),(9.053,.472)]:
            m.box((0.,0.,z),(w,WIDTH,.102),R,.008,shade=.04)
        m.box((0.,0.,8.985),(.358,WIDTH-.673,.035),F)
        for n in range(1,12):
            y=(n-6)*(WIDTH/12.)
            for s in (-1.,1.):
                m.box((.112*s,y,9.443),(.163,.048,.667),L)
                m.box((.193*s,y,9.442),(.051,.16,.669),R)
            # Riveted splice straps below paired posts.
            if n in (3,9) or (hasPost and n==6):
                m.box((0.,y,8.955),(.419,.665,.042),L,.005)
                for dx in [-.134,.134]:
                    for t in [-.245,-.097,.097,.245]:
                        m.band(dx,y+t,8.921,.029,.035,F,6)
        if slot%3==1:
            for side in (-1,1):
                y=side*g.uniform(3.,10.)
                with m.coat('714f3e'):
                    m.box((.198*side,y,9.006),(.033,.831,.012),B)
    for y,sign in [(LEFT,1),(RIGHT,-1)]:web(m,x,y,sign,hasPost,seed+sign)
def service(m,a,b):
    for k in range(1,12):
        y=LEFT+k*(WIDTH/12.)
        m.box(((a+b)*.5,y,9.685),(b-a,.092,.398),F)
        m.box(((a+b)*.5,y,9.501),(b-a,.221,.056),R)
        if k in (3,6,9):
            for j in range(3):
                m.tube((a,y-.132+.098*j,8.687),(b,y-.132+.098*j,8.687),.038,[O,L,O][j],9)
            for x in np.arange(a+.4,b,.24+2.):
                m.box((x,y-.03,8.619),(.055,.459,.043),L)
                for s in (-1,1):
                    m.box((x,y-.03+.197*s,8.836),(.045,.038,.448),R)
        elif k%2:
            for x in np.arange(a,b-2.003,2.243):
                m.tube((x,y-.794,9.455),(x+2.006,y+.811,9.444),.037,R,6)
                m.tube((x,y+.794,9.374),(x+2.006,y-.811,9.354),.037,L,6)
    for y in [LEFT+1.16,RIGHT-1.19]:
        m.tube((a,y,8.831),(b,y,8.831),.08,F,12)
        for x in np.arange(a+.392,b,2.226):
            m.tube((x-.061,y,8.831),(x+.061,y,8.831),.112,L,12)
            m.box((x,y,8.984),(.088,.12,.194),F)
def signal(m,x,y):
    with basis(m,x,y,8.557):
        for s in (-1,1):
            m.box((s*.527,0,.27),(.047,.182,.534),L,.004)
            m.box((s*.527,0,.446),(.133,.219,.065),F)
        m.box((0.,0.,.036),(1.549,.257,.107),F,.012)
        m.box((0.,0.,-.013),(1.486,.198,.068),S,.008)
        m.box((0.,0.,-.061),(1.388,.137,.054),'Lamp bay',.009)
        for i in [-5,-2,2,5]:
            m.box((i*.123,0.,-.071),(.017,.235,.082),L)
def collar(m,x,y,index):
    # Drum joint covers on the existing battered 16-sided iron cylinders.
    with basis(m,x,y):
        for z in [5.14,7.66,9.05]:
            for v in (-.149,.149):m.band(0.,0.,z+v,2.361,.046,L,32)
            for j in range(32):
                a=(j+index*.5)*pi/16
                cs,sn=cos(a),sin(a)
                m.tube((cs*2.288,sn*2.288,z),(cs*2.372,sn*2.372,z),.043,F,6)
            for j in [6,14,22,30]:
                with basis(m,ang=j*pi/16):
                    m.box((2.277,0.,z),(.211,.252,.392),R,.016)
                    for y0 in [-.061,.061]:
                        for v in [-.113,.113]:
                            m.tube((2.377,y0,z+v),(2.409,y0,z+v),.024,L,6)
        # Narrow rolled splines following the pier taper.
        for j in range(16):
            a=j*pi/8.
            with basis(m,ang=a):
                for l,u in [(5.277,7.515),(7.771,8.944)]:
                    radius=lambda z: 2.469-(z+3.485)/13.03*.595
                    m.tube((radius(l)-.004,0.,l),(radius(u)-.004,0.,u),.032,R,7)
        for j in [2,10]:
            with basis(m,ang=j*pi/8.+.51):
                m.tube((2.234,0.,4.87),(2.234,0.,8.455),.084,F,14)
                m.tube((2.234,0.,8.455),(2.156,0.,8.702),.087,R,12)
                m.tube((2.156,0.,8.702),(1.827,0.,9.083),.084,F,12)
                for z in [5.419,6.97,7.295,8.223]:
                    m.band(2.234,0.,z,.108,.081,L,12)
                    m.box((2.099,0.,z),(.346,.095,.048),S)
                m.band(2.234,0.,6.314,.139,.118,B,12)
                m.band(2.234,0.,6.391,.148,.036,R,12)
def stanchion(m,x):
    for s in [-1,1]:
        y=LEFT if s<0 else RIGHT
        with basis(m,x,y,0.,0. if s<0 else pi):
            for z in [9.16,9.866,10.985,11.719,14.459,15.219]:
                m.box((0,0,z),(2.517,1.646,.08),L,.007)
            for z in [10.381,13.083]:
                h=1.122 if z<11. else 2.531
                m.box((0,-.667,z),(1.763,.042,h),R,shade=.09)
                for v in [-.908,-.735,.735,.908]:
                    m.box((v,-.736,z),(.11,.231,h+.076),L,.006)
                    for b in np.arange(-h*.5+.113,h*.5,.216):button(m,v,-.849,z+b,-1,.049,F)
                for v in [-.352,.352]:
                    m.box((v,-.709,z),(.032,.078,h),F)
                for v in [-1,1]:
                    m.box((0,-.721,z+v*(h*.5-.018)),(1.477,.112,.091),L)
            m.box((0,-.798,15.359),(2.799,.341,.157),F,.014)
            for v in [-1,1]:
                m.box((v*.932,0,8.962),(.284,1.761,.368),F,.008)
        collar(m,x,y-2.62*s,s)
    for s in [-1,1]:
        m.box((x+1.951*s,MID,9.798),(.108,WIDTH+1.399,.093),L)
        m.box((x+1.937*s,MID,9.083),(.11,WIDTH+1.36,.067),L)
def build(w):
    w.p.credit.extend(['https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.505424%2C-0.1184567&heading=27&pitch=10',
        'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5056719%2C-0.1182524&heading=27&pitch=10'])
    w.p.notes.append('Riveted seats and flanged cross girders on Queen’s Walk. Structure based on existing survey and July 2014 street views. Plate holes, fasteners, cable trays and pier maintenance hardware interpreted.')
    for a,b,n in RANGE:
        chunk=Surface()
        for i,x in enumerate(np.linspace(a,b,n+1)[:-1]):
            if x<291.8 or abs(x-336.96)<1.573:continue
            floorbeam(chunk,x,i,i%3==0,i+391)
        w.add(J,chunk)
    m=Surface()
    for a,b in [(291.339,335.479),(338.655,353.279)]: service(m,a,b)
    for x in [289.62,336.96]: stanchion(m,x)
    for x in [306.15,314.89,323.826,330.488]:
        for y in [13.72,22.825,32.017]:signal(m,x,y)
    w.add(J,m)
    for j,(eye,at,deg)in enumerate([((315.,-7.,6.778),(318.,14.,8.871),74),((317.,7.,6.774),(318.,14.,9.269),83),((314.2,19.,6.771),(314.6,41.,7.9),82),((329.,13.11,6.778),(335.,11.24,7.184),70),((317.,42.,6.771),(325.,28.,9.626),80),((313.,1.,13.528),(321.,9.,11.566),66),((308.,16.,6.677),(293.,12.88,7.147),68)]):
        for sky in [1,3,5] if j in (0,2)else [1]:
            w.cameras.append(J.view(7500+j,eye,at,deg,sky))
