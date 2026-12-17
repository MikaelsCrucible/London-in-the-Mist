import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Blue corrugated catering van beside the Jubilee Gardens path.
Street View records a mobile trader. Treat the exact parking spot as approximate."""
from tyres import *
from dining import board,glass,drinks,sideboard
BODY='Bridge blue'
BLUE='7fbfd1'
BONE='Dressed'
def body(m):
    m.box((0,0,.378),(4.269,1.486,.186),INK,.019)
    with m.coat(BLUE):
        # Avoid the wheel wells. The Citroen-type panel van has a very short front overhang.
        for x,w in [(-2.095,.356),(-.066,2.125),(1.922,.462)]:
            m.box((x,0,.571),(w,1.91,.466),BODY,.02)
        m.box((-.126,0,1.004),(4.289,1.91,.471),BODY,.039)
        m.box((1.267,0,1.321),(1.326,1.84,.253),BODY,.016)
        m.box((2.063,0,1.031),(.418,1.42,.883),BODY,.041)
        for x,w in [(-2.113,.306),(.601,.504)]:
            m.box((x,0,1.755),(w,1.929,1.329),BODY,.017)
        m.box((-.071,0,2.252),(4.396,1.918,.284),BODY,.043)
        m.box((-.734,.928,1.699),(2.682,.053,1.291),BODY,.009)
        m.box((.844,.211,1.765),(.081,1.445,1.169),BODY,.008)
        for s in [-1,1]:
            with basis(m,0,0,0,pi if s==1 else 0):
                for x in [-1.536,-2.122,.476,.828,1.874]:
                    u=-x*s
                    m.box((u,-.949,1.746),(.081,.068,1.029),BODY,.007) if s==1 or x!=-1.536 else None
                for x in [-1.516,1.369]:
                    arch(m,-x*s,-.996,.349,.357,.074,BODY,.104,.138)
                for j in range(10):
                    for x,w in [(-2.088,.335),(-.21,1.712),(1.973,.274)]:
                        m.box((-x*s,-.959,.467+j*.061),(w,.041,.036),BODY,.008)
                for j in range(3):
                    m.box((.142*s,-.961,2.242+j*.047),(4.181,.036,.022),BODY,.006)
                m.box((-1.349*s,-.947,1.444),(.964,.053,.081),BODY,.008)
                m.box((-1.338*s,-.939,2.081),(1.023,.051,.12),BODY,.009)
        # Rounded crown with longitudinal ribs.
        rows=[]
        for x,z in [(-2.311,-.112),(-2.242,-.029),(-2.064,.0),(.51,.0),(1.826,-.051),(1.98,-.125)]:
            rows.append([(x,.986*cos(u),2.293+.241*sin(u)+z)for u in np.linspace(.0,pi,19)])
        weave(m,rows,BODY,False)
        for k in [3,5,7,9,11,13,15]:thread(m,[row[k]for row in rows],.012,BODY,7)
        for x in [-2.245,1.951]:m.box((x,0,2.281),(.037,1.91,.241),BODY,.015)
    for x in [-1.516,1.369]:
        m.tube((x,-.885,.344),(x,.885,.344),.066,INK,8)
        for s in (-1,1):
            with basis(m,x,.897*s,.346,pi if s==1 else 0):wheel(m,0,0,0,.343,True,False,10)
    # Pressed steel pinstripes, inset fish device, rivets and amber indicators.
    for s in [-1,1]:
        with basis(m,1.313,s*.958,1.045,pi if s==1 else 0):
            for z in [-.179,.164]:
                m.box((0,-.006,z),(.901,.016,.011),PAPER,.003)
                for d in [-1,1]:m.tube((.411*d,-.003,z),(.411*d,-.019,z),.007,STEEL,8)
            loop(m,0,-.018,-.008,.266,.13,.008,IV)
            with m.coat('215175'):
                sphere(m,0,-.021,-.008,.248,.009,.119,BONE,19,10)
            sphere(m,.023,-.035,.012,.115,.008,.042,IV,16,8)
            for d in [-1,1]:
                m.tube((-.076,-.036,.011),(-.143,-.036,.011+d*.046),.014,IV,7,.008)
            sphere(m,.078,-.042,.025,.009,.006,.009,INK,8,6)
            words(m,'FISH',0,-.042,-.069,.183,.036,PAPER,2)
        m.box((2.166,s*.786,.898),(.071,.166,.097),STEEL,.019)
        m.box((2.196,s*.786,.898),(.036,.142,.08),'Corn',.013)
    for y in (-.49,.49):
        m.box((1.152,y,1.269),(.547,.541,.114),TEAK,.026)
        m.box((.951,y,1.628),(.101,.512,.635),TEAK,.031,rot=rotate(-.099,'y'))
    with basis(m,1.613,-.433,1.541,.346,'x'):
        loop(m,0,0,0,.171,.171,.015,INK)
    for s in (-1,1):
        with basis(m,1.326,s*.941,1.779,pi if s==1 else 0):
            m.box((0,.021,-.459),(.927,.042,.124),INK,.014)
            pane(m,0,0,0,.875,.559,'Canopy panes')
            rim(m,0,0,0,1.013,.664,.044,.038,INK)
            m.box((.039,0,0),(.019,.019,.616),STEEL)
            m.box((.308*s,-.04,-.507),(.143,.039,.027),STEEL,.008)
        for z in [1.429,1.736]:
            m.tube((1.77,.952*s,z),(1.823,1.128*s,1.743),.012,INK,7)
        m.box((1.823,1.121*s,1.791),(.059,.166,.218),INK,.026,rot=rotate(s*.153,'z'))
        m.box((1.785,1.12*s,1.794),(.014,.133,.173),STEEL,.004,rot=rotate(s*.153,'z'))
    with basis(m,1.914,0,0,pi/2):
        with basis(m,0,-.008,1.786,.093,'x'):
            for s in [-1,1]:
                pane(m,.443*s,0,0,.84,.687,'Canopy panes')
                rim(m,.443*s,0,0,.871,.699,.035,.051,INK)
                m.tube((.47*s,-.036,-.324),(.654*s,-.039,-.174),.009,INK,6)
                m.box((.473*s,-.05,-.151),(.527,.014,.017),INK,.003,rot=rotate(-.063*s,'y'))
        m.box((0,-.365,1.016),(.981,.074,.752),INK,.017)
        rim(m,0,-.402,1.012,1.017,.772,.034,.039,STEEL)
        for z in np.linspace(.711,1.313,16):m.box((0,-.405,z),(.944,.028,.014),STEEL,.004)
        for s in [-1,1]:
            m.tube((s*.717,-.068,.956),(s*.717,-.389,.956),.119,STEEL,16,.146)
            m.tube((s*.717,-.389,.956),(s*.717,-.401,.956),.113,IV,16)
            m.tube((s*.717,-.398,.956),(s*.717,-.412,.956),.074,'Headlight',16)
            for z in (1.057,1.171):
                m.tube((0,-.432,z),(.247*s,-.432,z-.126),.021,IV,7)
        m.box((0,-.424,.493),(1.868,.137,.141),IV,.024)
        m.box((0,-.498,.491),(.627,.024,.138),INK,.009)
        words(m,'LONDON',0,-.513,.493,.412,.064,PAPER)
    for s in (-1,1):
        m.box((-2.268,.457*s,1.414),(.068,.858,1.747),IV,.013)
        m.box((-2.314,.457*s,1.785),(.043,.557,.506),JET,.015)
        m.box((-2.321,.771*s,.793),(.062,.085,.213),'Tail light',.013)
        m.box((-2.348,.504*s,.53),(.132,.867,.097),STEEL,.019)
def orders(p,h,m,c,r):
    m.box((-.821,-1.118,1.184),(2.689,.584,.061),OAK,.012)
    m.box((-.821,-1.399,1.182),(2.688,.063,.044),IV,.009)
    for s in [-1,1]:
        x=-.807+1.186*s
        m.tube((x,-.933,.961),(x,-1.358,1.172),.014,STEEL,7)
        m.tube((x,-.93,1.67),(x,-2.104,2.367),.019,STEEL,9)
        m.tube((x,-.928,2.083),(x,-2.037,2.283),.012,INK,8)
    m.box((-.831,-1.599,2.274),(2.824,1.371,.066),IV,.014,rot=rotate(-.197,'x'))
    with m.coat(BLUE):
        for j in range(27):
            m.box((-.829+.101*(j-13),-1.598,2.315),(.047,1.36,.028),BODY,.008,rot=rotate(-.197,'x'))
    m.box((-.831,-2.238,2.276),(2.857,.082,.289),'Marine',.017)
    words(m,'FISH & CHIPS',-.82,-2.287,2.274,2.218,.182,PAPER,2)
    m.box((-.822,-2.137,2.117),(2.691,.044,.019),'Interior light')
    m.box((-.814,.394,1.212),(2.258,.482,.305),STEEL,.018)
    for i in range(4):
        x=-1.631+i*.544
        m.box((x,.374,1.394),(.481,.433,.034),INK,.009)
        for k in range(21):
            m.box((x+r.uniform(-.156,.156),.371+r.uniform(-.151,.147),1.431+r.uniform(-.011,.011)),(.106,.021,.021),r.choice(['Corn','Rattan','Lemon']),.004,rot=rotate(r.uniform(-.83,.941),'z'))
        m.box((x,.073,1.17),(.198,.043,.032),'Canopy light',.004)
    for x in [-1.42,-.179]:
        pendant(m,x,-.561,2.138,1.971,1,STEEL,.094)
        warm(p,h,x,-1.217,2.161,(x,-.368,1.233),77,61)
    for i in range(6):
        x=-1.32+i*.086
        m.band(x,-1.193,1.292,.031,.162,'Cayenne'if i%2 else 'Corn',10)
        m.band(x,-1.193,1.403,.024,.061,PAPER,8,.009)
    for i in range(14):
        m.box((-.021,-1.194,1.225+i*.011),(.272,.182,.014),PAPER,.003)
    m.box((-.458,-1.054,1.324),(.201,.141,.241),INK,.024,rot=rotate(-.213,'x'))
    m.box((-.456,-1.141,1.345),(.156,.021,.135),'Dark glass',.006,rot=rotate(-.213,'x'))
    card(m,-1.758,-1.127,1.659,.472,.764,['MENU','COD','HADDOCK','CHIPS','PEAS'],r,OAK,CHALK,PAPER)
    with basis(m,1.397,-1.724,.006,.116):
        board(m,.0,.0,'FISH & CHIPS',['COD AND CHIPS','HADDOCK','MUSHY PEAS','CURRY SAUCE','COLD DRINKS'],r,IV,IV,NAVY,.787)
    with basis(m,-1.967,-1.679,.007,-.197):
        m.band(0,0,.486,.264,.911,'Marine',25,.297)
        for z in [.107,.185,.823,.901]:m.band(0,0,z,.301,.026,STEEL,27)
        m.band(0,0,.957,.341,.036,OAK,26)
        pots(m,0,0,.975,r,IV,.712,True)
    c.box((0,0,1.211),(4.453,1.954,2.419),JET)
    c.box((-.82,-1.189,.741),(2.72,.517,.94),JET)
    c.box((1.395,-1.709,.684),(.791,.441,1.382),JET)
    c.band(-1.967,-1.68,.49,.322,.95,JET,12)
def main():
    h=frame(1660).child('Queen’s Walk mobile caterer',4.772,-4.34,.008,.128)
    p=Package('Chippy',['https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5048116%2C-0.1188685&heading=108','June 2026, stylised lettering and seasonal placement.'])
    m=Surface();c=Module();body(m);orders(p,h,m,c,Random(9362));h.add(p,m)
    collision(p,c,h.p,h.a,h.name)
    p.save()
    csv_view([h.view(3750+i,u[:3],u[3:],78.)for i,u in enumerate([(2.249,-5.754,1.631,-.08,-.446,1.272),(-1.699,-4.752,1.646,-.924,-1.701,1.529),(4.539,-2.202,1.273,1.333,.0,1.211),(-3.165,-8.889,1.67,.033,.121,1.298),(-1.006,-3.116,1.465,-.671,-.961,1.499)])],'ChipsView')
if __name__=='__main__':main()
