import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Individually modelled end castings and woodwork for the riverside."""
from exterior import *
import slats
IRON='Wrought'
GILT='Gilt'
def filigree(m,x,y,z,w,h,c,camel=False):
    # Sculpt the end in its own frame. Negative X towards the water.
    sphere(m,x-.012,y,z+.024,w*.607,.053,h*.541,IRON,13,6)
    if not camel:
        for o in [-1,1]:
            # forepaws, haunches and tail.
            thread(m,[(x+.012,y+o*.027,z+.011),(x-.057,y+o*.032,z-.053),(x-.166,y+o*.031,z-.063)],[.025,.023,.017],IRON,7)
            sphere(m,x-.174,y+o*.032,z-.063,.026,.022,.017,IRON)
            sphere(m,x+.123,y+o*.036,z-.006,.061,.032,.063,IRON)
            for j in range(4):sphere(m,x-.193,y+.031*o+(j-1.5)*.008,z-.063,.008,.004,.006,GILT,5,4)
        thread(m,[(x+.124,y,z-.006),(x+.188,y,z+.03),(x+.146,y,z+.106),(x+.092,y,z+.058)],[.011,.013,.009,.008],IRON,7)
        # Fan-shaped cast wing feathers, gold rubbed leading edges.
        for side in [-1,1]:
            for j in range(6):
                t=j/5;u=x-.076+t*.163
                thread(m,[(x-.092,y+side*.043,z+.025),(u,y+side*.06,z+.046+.062*t),(x+.158+t*.045,y+side*.051,z+.195-.139*t)],[.021,.021,.0026],IRON,7)
                m.tube((u,y+side*.079,z+.046+.062*t),(x+.147+t*.045,y+side*.055,z+.189-.139*t),.0029,GILT,6,.0013)
        thread(m,[(x-.091,y,z+.01),(x-.117,y,z+.052),(x-.135,y,z+.098)],[.052,.043,.032],IRON,10)
        sphere(m,x-.142,y,z+.127,.051,.049,.062,IRON,13,9)
        sphere(m,x-.191,y,z+.125,.009,.017,.013,BRASS,7,5)
        for s in [-1,1]:
            m.tube((x-.184,y+s*.021,z+.139),(x-.186,y+s*.013,z+.135),.0032,GOLD,6)
            m.tube((x-.121,y+s*.042,z+.155),(x-.093,y+s*.062,z+.057),.017,IRON,8,.022)
            for j in range(6):m.tube((x-.149+.004*j,y+s*(.049+.002*j),z+.152-j*.012),(x-.099+.006*j,y+s*(.062+.002*j),z+.134-j*.012),.0029,GILT,5)
        thread(m,[(x-.128,y-.053,z+.119),(x-.131,y-.041,z+.171),(x-.14,y,z+.191),(x-.133,y+.041,z+.171),(x-.128,y+.053,z+.119)],.007,GILT,7)
    else:
        # Seated dromedary exception opposite Horse Guards Avenue.
        sphere(m,x+.036,y,z+.066,.091,.05,.079,IRON,12,7)
        thread(m,[(x-.105,y,z+.003),(x-.149,y,z+.02),(x-.182,y,z+.121),(x-.165,y,z+.176),(x-.191,y,z+.19),(x-.24,y,z+.175)],[.047,.039,.023,.025,.03,.021],IRON,9)
        for s in [-1,1]:
            thread(m,[(x-.069,y+s*.039,z+.03),(x-.118,y+s*.051,z-.043),(x-.031,y+s*.051,z-.078),(x-.121,y+s*.047,z-.071)],[.022,.016,.013,.011],IRON,8)
            thread(m,[(x+.122,y+s*.041,z+.011),(x+.158,y+s*.041,z-.043),(x+.011,y+s*.047,z-.062)],[.041,.025,.011],IRON,8)
            m.tube((x-.172,y+s*.014,z+.19),(x-.165,y+s*.029,z+.231),.009,IRON,6,.002)
            sphere(m,x-.196,y+s*.028,z+.2,.006,.004,.005,GOLD)
            thread(m,[(x-.243,y+s*.021,z+.178),(x-.133,y+s*.028,z+.046),(x-.011,y+s*.052,z+.093)],.0034,GOLD,5)
            m.box((x+.026,y+s*.056,z+.029),(.111,.008,.093),TEAK,.011)
            m.tube((x-.028,y+s*.061,z-.018),(x+.079,y+s*.061,z-.018),.006,GILT,6)
def chair(style):
    m=Surface()
    cast=style in ('sphinx','camel')
    r=Random(976+len(style))
    colour='Teak'if cast else 'Old oak'
    for j in range(6):
        y=-.217+j*.083
        z=.423+.022*(j/3-1)**2
        slats.oak(m,r,y,z,colour)
    for j in range(5):
        y=.218+j*.019;z=.549+.087*j
        slats.oak(m,r,y,z,colour,True)
    for s in [-1,1]:
        x=s*.852
        with basis(m,x,0,0,pi*.5):
            slats.casting(m,r,cast,s)
            m.box((0,0,.391),(.552,.078,.063),IRON,.011)
            if cast:
                for k in [-1,1]:
                    thread(m,[(k*.224,0,.013),(k*.172,0,.103),(k*.127,0,.224),(k*.146,0,.305),(k*.217,0,.408)],[.026,.027,.024,.039,.029],IRON,10)
                    m.box((k*.207,0,.026),(.118,.123,.047),IRON,.017)
                    loop(m,k*.103,0,.335,.096,.063,.018,IRON)
                    loop(m,k*.103,s*.009,.335,.079,.044,.0035,GILT)
                    m.tube((k*.115,0,.257),(k*.108,0,.082),.009,BRASS,7)
                loop(m,0,0,.204,.119,.101,.012,IRON)
                loop(m,0,0,.204,.087,.082,.005,GILT)
                m.box((0,0,.483),(.453,.119,.034),IRON,.008)
                filigree(m,-.021,0,.561,.27,.131,GILT,style=='camel')
                thread(m,[(-.244,0,.727),(-.177,0,.777),(.058,0,.767),(.215,0,.797),(.266,0,.861)],.019,IRON,9)
                for o in [-1,1]:
                    thread(m,[(-.193,o*.013,.764),(.056,o*.014,.754),(.216,o*.014,.786)],.004,GILT,6)
            else:
                thread(m,[(-.241,0,.021),(-.191,0,.094),(-.146,0,.331),(-.151,0,.39),(-.206,0,.603),(-.156,0,.682),(.091,0,.663),(.218,0,.563)],.027,IRON,10)
                thread(m,[(.231,0,.02),(.175,0,.088),(.102,0,.319),(.171,0,.402),(.201,0,.49)],.031,IRON,9)
                for k in [-1,1]:m.box((k*.219,0,.029),(.117,.093,.064),IRON,.012)
                m.box((-.017,0,.678),(.269,.068,.031),colour,.011)
            thread(m,[(.166,0,.384),(.21,0,.43),(.238,0,.576),(.286,0,.75),(.338,0,.953)],.026,IRON,9)
            for q in [-1,1]:
                m.band(q*.211,s*.033,.053,.009,.008,STEEL,6)
    if cast:
        m.box((0,.239,.813),(.282,.017,.059),BRASS,.005)
        m.box((0,.225,.813),(.237,.014,.011),INK)
    if style in ('reader','camel'):
        with basis(m,.337,-.048,.451,.165):
            for i in range(4):m.box((0,0,i*.003),(.327,.258,.003),PAPER,.001,rot=rotate(.053*i,'z'))
            for i in range(3):
                for j in range(11):
                    if j<5 and i==2:continue
                    m.box(((i-1)*.101+r.uniform(-.002,.002),j*.018-.093,.0125),(r.uniform(.071,.092),.006,.001),INK)
            m.box((.098,-.057,.0125),(.093,.087,.001),'Marine')
        mug(m,-.479,.084,.444,IV,True)
    return m
def barrel(mode):
    m=Surface();r=Random(123+len(mode))
    finish='Marine'if mode=='garden'else IRON
    lathe(m,0,0,[(.019,.007),(.279,.007),(.305,.029),(.309,.071),(.299,.084),(.283,.106),(.29,.124),(.274,.676),(.293,.693),(.293,.745),(.273,.764),(.247,.776),(.246,.691),(.026,.639)],finish,36,smooth=True)
    m.band(0,0,.671,.25,.041,JET,32)
    m.band(0,0,.899,.271,.053,JET,28,.285)
    lathe(m,0,0,[(.257,.895),(.304,.912),(.306,.937),(.286,.987),(.231,1.035),(.038,1.071),(.001,1.071)],finish,36,smooth=True)
    # Deep shadow under the hood, left open for the bag and folded edges.
    if mode!='garden':
        for z,r0 in [(.106,.296),(.688,.297),(.746,.297),(.911,.309)]:
            lathe(m,0,0,[(r0-.011,z-.011),(r0,z-.008),(r0,z+.006),(r0-.009,z+.013)],GILT,30)
    for j in range(24):
        with basis(m,0,0,0,j*tau/24):
            if j%6==3:
                m.box((0,-.238,.835),(.103,.062,.168),finish,.012)
                m.box((0,-.271,.824),(.041,.009,.029),JET,.002)
                m.tube((0,-.266,.847),(0,-.279,.847),.009,STEEL,9)
            if j%6 in (2,3,4):
                for u in [-.019,.019]:
                    m.tube((u,-.286,.14),(u,-.277,.642),.008,IRON,6)
            if j%6==0:
                m.box((0,-.28,.531),(.191,.014,.049),finish,.007)
                words(m,'LITTER',0,-.292,.532,.163,.029,IV if mode=='garden'else GILT,2)
                # Original human / bin pictogram. No downloaded graphics.
                for s in [-1,1]:
                    m.tube((.013+s*.019,-.296,.389),(.015+s*.031,-.296,.335),.006,IV,6)
                m.box((.021,-.294,.41),(.035,.016,.057),IV,.003)
                sphere(m,.019,-.297,.461,.016,.008,.016,IV,8,5)
                m.tube((.002,-.297,.424),(-.047,-.297,.407),.006,IV,6)
                for k in range(4):
                    m.tube((-.037-.013*k,-.291,.375),(-.044-.008*k,-.291,.33),.004,IV,6)
                m.box((-.058,-.294,.377),(.062,.008,.005),IV)
                m.box((-.058,-.294,.327),(.052,.008,.006),IV)
                m.box((-.054,-.294,.396),(.009,.009,.009),IV,rot=rotate(.61,'y'))
            if j%4==2:m.tube((0,-.258,.965),(0,-.299,.962),.006,STEEL,7)
            m.box((0,-.259,.762),(.069,.018,r.uniform(.022,.042)),JET,.003)
    if mode=='busy':
        for i in range(12):
            a=2.4*i
            sphere(m,.18*cos(a),.189*sin(a),r.uniform(.702,.753),r.uniform(.027,.062),.032,r.uniform(.022,.058),r.choice([PAPER,'Card'if 'Card'in pk.palette else IV,TEAK,BRASS]),7,4)
    return m
def pushbutton(m):
    with basis(m,0,.218,1.104,pi):
        m.box((0,-.008,0),(.167,.061,.291),'Signal',.018)
        m.box((0,-.046,0),(.151,.026,.258),JET,.007)
        words(m,'WAIT',0,-.061,.083,.095,.032,'Corn',2)
        m.box((0,-.062,.035),(.112,.005,.015),IV)
        for i in range(2):m.box((0,-.062,.010-i*.016),(.089,.004,.004),PAPER)
        for z,r0,col in [(-.062,.046,STEEL),(-.071,.041,INK),(-.077,.033,STEEL),(-.083,.022,IRON)]:
            m.tube((0,z,-.063),(0,z-.011,-.063),r0,col,16)
        for s in [-1,1]:
            for t in [-1,1]:m.tube((s*.064,-.061,t*.114),(s*.064,-.066,t*.114),.004,STEEL,7)
        m.band(0,-.006,-.168,.014,.043,INK,10,.019)
def signal(green):
    m=Surface()
    pushbutton(m)
    # Rear latches, tension bands and a carrying tray. Original lenses are
    # preserved. A second ring and inset LED texture break up each flat disc.
    for z in [.096,.288,.913,1.334,1.841,2.415,3.374]:
        m.band(0,0,z,.066,.033,IRON,13)
        m.band(0,0,z+.018,.065,.009,STEEL,13)
    for s in [-1,1]:
        for z in [2.369,2.728,3.032,3.392]:
            m.box((s*.183,.053,z),(.036,.084,.092),IRON,.006)
            m.tube((s*.182,.069,z),(s*.182,.111,z),.01,STEEL,7)
    for j in range(3):
        z=2.578+j*.315
        lit=(j==(0 if green else 2))
        loop(m,0,-.252,z,.108,.108,.008,INK,24,6)
        loop(m,0,-.256,z,.099,.099,.005,IRON,24,6)
        if lit:m.tube((0,-.253,z),(0,-.255,z),.095,'Off',24)
        for a in np.arange(-6,7):
            for b in np.arange(-6,7):
                if a*a+b*b>40:continue
                x=.014*a;u=.014*b
                if lit:
                    m.tube((x,-.252,z+u),(x,-.259,z+u),.006,'Go'if green else 'Stop red',6)
                elif (a+b)%2:m.tube((x,-.246,z+u),(x,-.253,z+u),.0035,'Gunmetal',5)
        # Black visor lip.
        thread(m,[(.126*cos(a),-.407,z+.128*sin(a))for a in np.linspace(-.159,pi+.159,16)],.004,IRON,6)
    for s in [-1,1]:
        for z in [1.829,2.058]:
            with basis(m,0,0,0,s*pi*.5):
                m.box((0,-.059,z),(.054,.005,.079),IV,.002)
                for i in range(4):m.box((0,-.064,z-.018+i*.011),(.039,.002,.003),JET)
    return m
def build():
    from exterior import pool
    from streets import Collection,position
    from groundbook import STREET
    from streetview import anchor
    from seatfit import FITSEATS,amend
    from streets import transform
    fix=read(FITSEATS)['result'];sites={}
    q=read(STREET)
    p=Collection('Streetware',['https://historicengland.org.uk/listing/the-list/list-entry/1357348','https://www.westminster.gov.uk/media/document/westminsters-streets-and-spaces-public-realm-guidance-spd-august-2025'])
    for variant in ['reader','oak','camel','sphinx']:p.add(variant,slats.finish(chair(variant),variant))
    for variant in ['busy','garden','waste']:p.add(variant,slats.dress(barrel(variant),'litter',over={'Marine':2}))
    for variant in [False,True]:p.add('Aspect '+str(variant),signal(variant))
    gone=[]
    for cat in ('13','14','26','27'):
        for j,z in enumerate(q[cat]):
            t=z['transform']
            h=anchor(z,'Riverside');x,y,z0=h.p
            if cat=='14':name=('camel'if abs(y-99.9)<3.9 else 'sphinx')if x<0 else ('reader' if j in (9,16,20,30,37)else 'oak')
            elif cat=='13':name='busy'if j%7==0 else ('garden' if x>0 else 'waste')
            else:name='Aspect '+str(cat=='26')
            if cat in ('13','14')and any(not permitted(position(t,pool(u))).all()for u in (z['mesh'],z['proxy'])if u):continue
            offer=t
            if cat in ('13','14'):
                dest=h.child(cat+'_'+str(j),*fix[cat+'_'+str(j)])
                sites[cat,j]=dest
                offer=transform(dest)
                assert p.fits(name,offer)
            if not p.fit_all([name],offer):continue
            if cat in ('13','14'):gone.append(dict(actor=z['actor'],mesh=z['mesh'],transform=t,reason='Riverside street furniture '+name))
    p.notes=['Grounded on surveyed pedestrian surfaces. Some seats and bins were displaced from rails, water and stairs. Bench end casting forms on the Westminster side informed by list entry 1357348. Shapes and nearest seat matching approximate. Keep original collision and signal phase.']
    p.write()
    instances.attach(p.name,gone)
    amend(p.name,sites)
if __name__=='__main__':build()
