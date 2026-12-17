import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""A summer serving hatch, Riverside Terrace. Width chosen to keep throughways
on all four sides. Art, menus and furniture for this model are drawn here."""
from embankdeck import *
from undercroft import shaft,till,drinks,drink
from moving import MotionPack
from attendants import scanned
SUMMER=RF.child('Summer open air bar',45.481,-9.397,.009)
NOTES=['https://southbank.london/eat-and-drink/riverside-terrace-cafe',REF[1],REF[2]]
DAWN='ffb827';PALM='008e72';PETAL='e26381';JUICE='d64a32'
def back(m):
    # Rear service gate, weather seals, side hatch and timber backboard.
    for d in (-1,1):
        m.box((d*3.971,-.013,.574),(.143,2.79,1.166),D,.014)
        m.box((d*3.979,.979,1.824),(.156,.724,1.631),D,.007)
        m.box((d*3.969,-.331,1.122),(.411,2.278,.084),Q,.009)
        for i in range(34):
            m.box((d*4.042,-1.283+i*.077,.581),(.04,.061,1.043),D,.002)
        with basis(m,d*4.089,.962,1.811,pi*.5*d):
            vertical(m,0.,0.,0.,.552,.055,1.214,PALM)
            for i in range(5):
                with m.coat(DAWN if i%2 else PETAL):
                    disk(m,.107*sin(i*1.89),-.033-i*.001,.304-i*.168,.111,.128,T,15)
    m.box((0.,1.259,1.27),(7.971,.208,2.551),D,.013)
    for i in range(83):
        x=(i-41)*.095
        m.box((x,1.132,1.332),(.089,.054,2.436),OAK,.003,shade=.221+.054*sin(3.142*i+.4))
        m.box((x,1.374,1.283),(.088,.034,2.516),D,.004,shade=.13)
    for x in [-3.267,-1.57,.0,1.57,3.267]:
        if x:
            m.box((x,.871,.592),(1.43,.529,1.041),S,.013)
            m.box((x,.859,1.134),(1.466,.654,.06),Q,.008)
            m.box((x,.576,.568),(1.264,.092,.879),D,.016)
            for z in [.286,.486,.69,.888]:
                m.box((x,.511,z),(1.172,.088,.026),A,.004)
                drinks(m,x,.483,z+.013,12,int(3*x+z*17))
            pane(m,x,.42,.601,1.277,.856,CLEAR)
            for d in [-1,1]:
                m.box((x+d*.614,.401,.622),(.029,.039,.853),Q,.006)
            for z in [1.217,1.619]:
                m.box((x,.899,z),(1.323,.312,.047),D,.009)
                drinks(m,x,.886,z+.026,14,int(7*x+z*47))
                m.box((x,.862,z+.309),(1.189,.046,.019),'Interior light')
            plaque(m,x,.938,2.182,1.314,.463,NIGHT,'COLD DRINKS' if x<0 else 'ON TAP','f2ede1',.197)
        else:
            vertical(m,0.,.936,1.757,1.091,.11,1.132,NIGHT,.016)
            sign(m,'SOUTHBANK',0.,.876,1.858,.958,.13,'f7e6b3',0)
            sign(m,'CENTRE',0.,.876,1.674,.722,.118,'f7e6b3',0)
    with basis(m,0.,1.403,1.261,pi):
        vertical(m,2.909,0.,-.101,1.085,.073,2.271,NIGHT,.012)
        m.box((2.578,-.061,-.186),(.04,.056,.274),Q,.008)
        for i in range(3):
            x=-2.891+i*1.531
            for t in [-1,1]:m.box((x+t*.738,-.008,.0),(.034,.029,2.43),A)
            for j in range(7):
                with m.coat([DAWN,PETAL,JUICE,PALM][(j+i)%4]):
                    with basis(m,x-.428+.145*j,-.031*j/7,-.214+.344*sin(i+j),.386,'y'):
                        m.band(0.,-.077,.0,.067,.664+.269*sin(i+j),T,10,.07)
        plaque(m,1.28,-.043,.008,1.981,.438,NIGHT,'RIVERSIDE','ecae33',.28)
def face(m):
    # Black perforated steel, folded sheet graphic panels, overhanging top.
    m.box((.0,-1.137,.552),(7.974,.52,1.067),D,.016)
    m.box((.0,-1.109,1.074),(8.253,.745,.071),S,.012)
    m.box((.0,-1.097,1.113),(8.274,.764,.022),Q,.007)
    m.box((.0,-1.422,.989),(7.989,.024,.055),'Interior light')
    for i in range(86):
        x=(i-42.5)*.0914
        m.box((x,-1.406,.547),(.071,.03,.824),D,.005)
    for i in range(5):
        x=(i-2)*1.544
        vertical(m,x,-1.442,.546,1.439,.048,.761,NIGHT,.011)
        if i in [0,2,4]:
            sign(m,['BEER','','RIVERSIDE','','SPRITZ'][i],x,-1.471,.58,1.184,.209,'f5ebc7',0)
            for j in range(3):
                vertical(m,x,-1.47,.284-.026*j,1.227,.012,.022,[PETAL,JUICE,DAWN][j],0.)
        else:
            for j in range(8):
                with m.coat([PETAL,JUICE,DAWN,PALM][(j+i)%4]):
                    disk(m,x-.488+.144*j,-1.476-.002*j,.566+.117*cos(j*1.617),.147,.159,T,16)
    for x in [-3.186,.0,3.186]:
        for j in range(-2,3):shaft(m,x+j*.129,1.123,-1.016)
        m.box((x,-1.272,1.134),(.735,.196,.015),D,.006)
        for j in range(21):m.box((x+(j-10)*.031,-1.264,1.143),(.009,.177,.007),Q)
    for x in [-1.912,1.912]:
        till(m,x,-1.143,1.125,.163)
        for i in range(3):drink(m,x-.412+.119*i,-1.182,1.124,.044,.141,('e7dabd','c46028','6d9d96')[i])
    # Double-depth overhang. A slim translucent sweep on the lower edge lifts
    # the timber ceiling. Black fascias protect stage lighting inside the roof.
    m.box((0.,0.,2.682),(9.816,4.086,.116),L,.028)
    m.box((0.,-.03,2.579),(9.48,3.896,.113),D,.019)
    for i in range(30):m.box((0.,-1.641+i*.112,2.514),(9.04,.104,.036),OAK,.006,shade=.177)
    for x in [-4.091,-2.776,-.852,.852,2.776,4.091]:
        for y in [-1.424,.856]:recess(m,x,y,2.468,.084)
    for sg in [-1,1]:
        for x in [-3.872,-.697,.697,3.872]:
            m.box((x,sg*1.208,1.757),(.061,.061,1.468),S,.008)
            m.tube((x,sg*1.208,2.172),(x,sg*1.687,2.526),.018,Q,7)
        with basis(m,0.,sg*1.986,2.38,pi if sg==1 else .0):
            vertical(m,0.,0.,0.,9.482,.103,.309,NIGHT,.008)
            for i,chip in enumerate([JUICE,DAWN,PETAL]):
                for side in [-1,1]:
                    vertical(m,side*3.352,-.064,.08-.08*i,2.712,.028,.057,chip)
            sign(m,'TERRACE   BAR',0.,-.061,.004,3.427,.181,'f9eed5',0)
def build(w):
    w.p.credit+=NOTES
    w.p.notes.append('Seasonal open-air drinks counter. Graphic pattern and service layout are independent artwork. No real menu price or hours implied.')
    m=Surface();c=Module()
    back(m);face(m)
    m.box((0.,.0,.044),(7.932,2.576,.086),'Old oak',.009)
    c.box((0.,0.,1.239),(8.11,2.874,2.496),D)
    w.add(SUMMER,m,c)
    for i,x in enumerate([-3.143,-1.734,.0,1.734,3.143]):
        warm(w.p,SUMMER,x,-1.361,2.442,(x,.413,1.396),142,68,(1.,.817,.606))
    # Staff are keyed separately to protect the seven prior servers.
    p=MotionPack('Counterstaff',NOTES)
    for j,(h,index,x,y,z,ang,phase) in enumerate([
            (RF,758,36.877,5.828,.012,.203,10),
            (RF,771,42.194,5.864,.012,-.182,3),
            (RF,765,46.68,5.78,.012,.234,12),
            (SUMMER,766,-1.508,-.285,.086,.216,4),
            (SUMMER,791,1.937,-.303,.086,-.131,7)]):
        title=h.name+' • Server '+str(j+1)
        g,points=scanned(index,phase)
        p.meshes[g]=pk.all_meshes[g];p.titles[g]=title;p.protos[title]=([g],points)
        p.place(title,h.child(title,x,y,z,ang-pi*.5),647+j,60)
    p.notes+=['Three indoor staff, two outside. Feet fixed to the two surveyed floor heights, existing upper body and gaze reactions, no fixed crowd.']
    p.write()
    for j,(h,eye,target,f)in enumerate([(SUMMER,(1.759,-4.775,1.664),(.89,-.376,1.464),77),(SUMMER,(-2.427,-2.736,1.659),(-1.346,.214,1.497),66),(SUMMER,(-7.082,1.828,1.651),(-1.381,1.369,1.397),78),(RF,(41.417,3.17,1.711),(42.079,5.678,1.517),74),(RF,(37.751,2.831,1.633),(36.668,5.433,1.438),69)]):
        for sky in [1,5] if j==0 else [1]:w.cameras.append(h.view(7910+j,eye,target,f,sky))
