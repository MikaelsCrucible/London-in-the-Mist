import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Two passenger vehicles on the original wheelbase. Numeric construction only.
Continuous wings over circular wells and separately modelled window seals."""
from coachline import *
from coachpanels import bumper
def outside(m,k,c):
    cab=k=='hackney'
    rear,front,r0,width=sizes[k]
    rad=r0+.047
    start=-2.296 if cab else -2.256;end=2.348 if cab else 2.295
    # waist and taper measured along the body; keep the bonnet camber over the wheels
    dims=[(start,.764,1.112),(start+.091,.921,1.127),(-1.85,.961,1.118),(-.297,.952,1.043),(.948,.947,1.027),(1.619,.974,.981),(2.081,.929,.916),(end,.752,.843)] if cab else [
       (start,.71,.881),(-2.104,.908,.948),(-1.821,.958,.994),(-1.361,.972,1.),(-.241,.933,.932),(.695,.928,.911),(1.283,.957,.91),(1.82,.934,.859),(2.143,.863,.813),(end,.692,.746)]
    dims=np.array(dims)
    form=PchipInterpolator(dims[:,0],dims[:,1:],axis=0)
    # Leave an actual opening for each tyre. A rolled lip, then separate return panels and a black well.
    xs=np.unique(np.around(np.r_[np.arange(start,end,.065),end,[u+rad*cos(a)for u in [rear,front]for a in np.linspace(-.028,pi+.028,43)]],6))
    fields=form(xs)
    for s in [-1,1]:
        rows=[]
        for x,(y,z) in zip(xs,fields):
            d=min(abs(x-rear),abs(x-front))
            arch=r0+sqrt(max(0.,rad*rad-d*d)) if d<rad else .175
            low=max(arch,.209+.043*abs(x/2.3)**3)
            top=z
            points=[]
            for t,l in [(0.,-.056),(.054,-.031),(.111,-.015),(.181,-.012),(.287,-.018),(.514,-.022),(.677,-.017),(.746,-.012),(.766,-.008),(.825,-.004),(.92,.0),(.957,-.009),(.982,-.016),(1.,-.045)]:
                fl=1.-np.clip((d-rad)/.162,0.,1.)
                y0=(1.-fl)*y+fl*sidewidth(k,x)
                points.append((x,s*(y0+l),low+(top-low)*t))
            rows.append(points)
        weave(m,rows,c,False,s<0)
        # Three-quarter character line. The shoulder follows a gentle arc at the nose and the boot.
        thread(m,[p[9] for p in rows],.0052,c,6)
        stitch=[p[-1] for p in rows]
        thread(m,stitch,.0118,NI if cab else TY,6)
        m.box((0,s*.899,.213),(2.105,.115,.094),TY,.019)
        m.box((0,s*.939,.256),(2.109,.034,.067),c,.009)
        if cab:m.box((0,s*.949,.213),(2.145,.055,.016),NI,.006)
        # Breaks between doors and a recessed handle on each panel.
        for d,x in enumerate([-.983,-.111 if cab else -.225,.91]):
            z=form(x)[1];y=s*float(form(x)[0])
            wire(m,[(x+.039,y-.029*s,.264),(x+.008,y-.008*s,.361),(x,y-.02*s,.6),(x-.021,y-.011*s,z-.087),(x-.038,y-.03*s,z-.013)],.0058,TY,6,4)
        for x in ([-.763,.047] if cab else [-.853,-.052]):
            y=s*float(form(x)[0]);z=float(form(x)[1])-.116
            sphere(m,x,y-.014*s,z,.102,.016,.032,RUB,11,6)
            m.box((x,y+.005*s,z+.002),(.169,.037,.033),NI if cab else c,.014)
            m.box((x+.071,y+.013*s,z+.003),(.022,.024,.034),NI,.006)
        if cab:
            # Wide door rub strip in three lengths, narrow highlight above.
            for x,w in [(-.591,.795),(.418,.967),(2.038,.241)]:
                m.box((x,s*.942,.497),(w,.043,.077),RUB,.012)
                m.box((x,s*.966,.511),(w,.009,.011),NI,.002)
        else:
            thread(m,[(x,s*(form(x)[0]-.009),.383+.033*(x*x))for x in np.linspace(-1.001,.987,28)],.0064,c,6)
    # Underbody and valances
    for l,h in [(start,rear-rad),(rear+rad,front-rad),(front+rad,end)]:
        m.box(((l+h)*.5,0,.379),(h-l,1.719,.328),c,.056)
    m.box((.018,0,.285),(4.167,1.479,.22),TY,.084)
    m.box((.061,0,.631),(3.987,1.413,.441),TY,.107)
    rails(m,k,c)
    # Deep painted deck, shallow engine and luggage covers.
    for l,h in [(start,-2.006 if cab else -1.81),(.985 if cab else 1.01,end)]:
        rows=[]
        for x in np.linspace(l,h,29):
            w,z=form(x)
            row=[]
            for t in np.linspace(-1.,1.,35):
                v=abs(t)
                e=1.-v**(3.7 if cab else 2.73)
                ridge=.014*np.exp(-((v-.723)/.084)**2)
                row.append((x,(w-.03)*t,z+e*(.049 if cab else .056)+ridge))
            rows.append(row)
        weave(m,rows,c,False,True)
        for j in (3,-4):thread(m,[p[j] for p in rows],.0051,RUB,6)
    return form
def roof(m,k,c,form):
    cab=k=='hackney'
    ztop=1.829 if cab else 1.487
    # End rails, glass rakes and the rolled rain gutter.
    rear=-1.874 if cab else -1.205
    front=.627 if cab else .393
    guides=[(rear-.126,.729,ztop-.103),(rear,.793,ztop-.031),(-1.07 if cab else -.871,.832 if cab else .761,ztop-.006),(-.384,.824 if cab else .755,ztop),(.178,.811 if cab else .743,ztop-.011),(front,.764 if cab else .722,ztop-.038),(front+.047,.75 if cab else .709,ztop-.076)]
    z=curve(guides,5);rows=[]
    for x,y,h in z:
        rows.append([(x,t*y,h-.073*t*t-.044*t**12)for t in np.linspace(-1.,1.,29)])
    weave(m,rows,c,False,True)
    inside=np.array(rows)[:-1:2,::2].copy();inside[:,:,2]-=.034
    weave(m,inside,HIDE,False)
    for s in [-1,1]:
        thread(m,[p[0 if s<0 else -1]for p in rows],.023,c,8)
        thread(m,[p[1 if s<0 else -2]for p in rows],.0094,RUB,6)
    for rearward in [False,True]:
        xbot=(-2.071 if cab else -1.884) if rearward else (1.047 if cab else 1.083)
        xtop=rear-.092 if rearward else front+.024
        zbot=float(form(xbot)[1])+.005
        wbot=float(form(xbot)[0])-.047
        wtop=(.73 if cab else .69) if not rearward else (.721 if cab else .717)
        sig=-1. if rearward else 1.
        def screen(t,u,d=0.):
            x=xtop*u+xbot*(1.-u)+sig*((.081-.037*u)*(1.-t*t)+.017*sin(pi*u)+d)
            y=t*(wtop*u+wbot*(1.-u))
            h=(ztop-.072-.111*t*t)*u+(zbot+.039*(1.-t*t))*(1.-u)
            return np.array([x,y,h])
        pts=[[screen(t,u)for t in np.linspace(-1.,1.,19)]for u in np.linspace(0.,1.,9)]
        weave(m,pts,GL,False,rearward)
        for e,i in [(1,-1),(-1,0)]:
            path=[q[i]for q in pts]
            thread(m,path,.058 if rearward else .042,c,11)
            thread(m,[screen(e*.944,u,.007)for u in np.linspace(.011,.969,14)],.0188,RUB,7)
        for i in [0,-1]:
            thread(m,pts[i],.0194,RUB,7)
            if i==-1:thread(m,[u+[0.,0.,.024]for u in pts[i]],.032,c,9)
        if not rearward:wipers(m,screen)
        else:
            for i in range(1,9):
                thread(m,[screen(t,.064+.081*i,.0021)for t in np.linspace(-.926,.926,15)],.0014,'Black bronze',4)
            m.box((xbot+.077,0.,zbot+.027),(.061,.513,.021),TAIL,.005)
    # The window sweep and quarter-light are individually curved around the door rings.
    for s in [-1,1]:
        b=-.151 if cab else -.28
        def side(u,v,d=0.):
            w,base=form(np.clip(u,-2.143,1.112));h=np.clip((v-base)/max(.2,ztop-.152-base),0.,1.)
            edge=w-.041-h*((.12 if cab else .149)+.037*u*u)+.017*sin(pi*h)
            return (u,s*(edge+d),v)
        if cab:
            panes=[[(-1.96,1.135),(-1.181,1.123),(-1.167,1.641),(-1.745,1.647),(-1.902,1.55)],
                [(-1.064,1.127),(-.181,1.081),(-.176,1.669),(-1.066,1.651)],
                [(-.079,1.084),(.748,1.061),(.802,1.179),(.534,1.656),(-.06,1.673)]]
        else:
            panes=[[(-1.662,1.042),(-1.18,1.011),(-1.075,1.316),(-1.251,1.274)],
                [(-1.089,1.013),(-.32,.961),(-.291,1.351),(-.907,1.342),(-1.039,1.321)],
                [(-.206,.959),(.938,.933),(.342,1.317),(-.173,1.348)]]
        xfront=1.047 if cab else 1.07
        # Belt fillers and wide B and C pillars cover the space between the actual panes.
        for poly in panes:
            pts=np.array(poly)
            # A real cut-through metal surround follows each glass contour without filling it.
            outer=sh.Polygon(poly).buffer(.059,quad_segs=3)
            gap=sh.Polygon(roundpath(poly,.039 if cab else .024))
            for tri in sh.get_parts(sh.constrained_delaunay_triangles(outer.difference(gap))):
                uv=list(tri.exterior.coords)[:3]
                m.poly([side(x,z,-.009) for x,z in uv],np.array([[0,1,2]]if s>0 else [[0,2,1]]),c if cab else TY)
            glasspatch(m,poly,side,s,.018,.038 if cab else .022,not cab)
        for x in [b,-1.125]:
            z0=form(x)[1];z1=ztop-.105
            wire(m,[side(x,z0,-.016),side(x+.016,(z0+z1)*.5,-.012),side(x+.024,z1,-.021)],.052,c if cab else RUB,8,3)
        for l,h in [(-2.065 if cab else -1.89,xfront)]:
            wire(m,[side(x,float(form(x)[1])+.017,.0) for x in np.linspace(l,h,22)],.0175,NI,7,2)
        columns=[]
        for x,z0,z1 in ([(-2.117,1.055,1.283),(-1.94,1.067,1.634),(-1.883,1.47,1.704),(-1.63,1.61,1.728)] if cab else [(-1.937,.943,1.014),(-1.713,.969,1.149),(-1.339,1.17,1.34),(-1.142,1.271,1.397),(-.88,1.314,1.404)]):
            columns.append([side(x,z0,-.012),side(x,z1,.008)])
        weave(m,columns,c,False,s<0)
        for x,t in [(front,.076)]:
            pts=[side(x+.113,ztop-.212,.011),side(x+.342,ztop-.346,.0),side(xfront,float(form(xfront)[1]),-.012)]
            wire(m,pts,.031 if cab else .036,c,7,3)
        mirror(m,.819 if cab else .779,s*.889,1.102 if cab else .976,s,c)
        if cab:
            wire(m,[side(.587,1.066,.009),side(.512,1.454,.01),side(.478,1.667,.009)],.013,RUB)
    # Rear roof aerial and the smaller marker at the base of the screen.
    if not cab:
        sphere(m,-.811,0.,ztop-.006,.109,.037,.022,c,14,6)
        m.tube((-.799,0.,ztop),(-.894,0.,ztop+.073),.021,c,7,.005)
    else:
        m.box((.161,0.,1.864),(.166,.414,.144),RUB,.038)
        m.box((.216,0.,1.872),(.083,.366,.114),TURN,.018)
        m.tube((-.99,.016,ztop),(-1.178,.017,2.019),.009,RUB,7,.003)

def cabin(m,k,c):
    cab=k=='hackney'
    m.box((-.311,0,.432),(2.923,1.684,.332),RUB,.034)
    m.box((-.228,0,.528),(2.573,1.606,.064),TY,.024)
    for s in (-1,1):
        seat(m,.299,.449*s,.637 if cab else .49,.487,HIDE,.663 if cab else .561)
        seat(m,-1.064 if cab else -.809,.44*s,.69 if cab else .557,.562,HIDE,.626 if cab else .543)
        m.box((-.351,s*.829,.742),(2.534,.086,.417),RUB,.042)
    m.box((.84,0.,.865 if cab else .793),(.394,1.733,.268),RUB,.042)
    m.box((.144,0,.623),(.944,.27,.178),TY,.016)
    cockpit(m,.594,-.452,1.057 if cab else .935,.174)
    if cab:
        # Partition with a sliding cashier panel
        m.box((-.122,0,.738),(.072,1.634,.745),RUB,.015)
        m.box((-.121,.01,1.431),(.019,1.467,.591),GL,.004)
        for y in [-.643,-.114,.217,.617]:m.band(-.128,y,1.406,.016,.699,TY,8)
        m.box((-.133,-.402,1.218),(.029,.378,.186),TY,.01)
    # Small windshield mirror and foot pedals.
    m.box((.389,0.,1.595 if cab else 1.292),(.054,.234,.077),TY,.018)
    m.box((.356,0.,1.595 if cab else 1.292),(.012,.208,.066),NI,.006)
def nose(m,k,c):
    cab=k=='hackney';end=2.348 if cab else 2.295
    with endface(m,end,1):
        # Pressed fender corners, return around the bumper and wheel arch.
        z=.546 if cab else .508
        bumper(m,c,cab)
        if cab:
            # Tall trapezoidal recessed radiator grille. Two stages of dark recessed fins.
            m.box((0,.069,.633),(.935,.213,.621),c,.074)
            m.box((0,-.029,.632),(.841,.051,.556),RUB,.037)
            for h in [0,1]:
                a=.473-.036*h
                v=roundpath([(-a+.064,-.275),(a-.064,-.275),(a,.274),(-a,.274)],.045)
                seal(m,v,-.054,.634,.026 if not h else .009,NI if not h else GR)
            for x in np.linspace(-.382,.382,19):
                m.box((x,-.058,.634),(.012,.022,.519-.023*abs(x)),NI,.003)
            for z in np.arange(.393,.904,.051):
                m.box((0.,-.051,z),(.781,.021,.009),TY,.003)
            for s in [-1,1]:
                x=s*.666
                # Deep headlight barrels, two rings, glass front and smaller projector.
                with basis(m,x,.019,.711,.285*s):
                    sleeve(m,0.,0.,0.,[(.021,.171),(-.029,.151),(-.061,.141),(-.073,.124)],c,28)
                    sleeve(m,0,0,0,[(-.068,.126),(-.079,.117),(-.079,.108),(-.059,.104)],NI,29)
                    m.tube((0.,-.017,0.),(0.,-.052,0.),.112,RUB,24)
                    for x0 in [-.038,.039]:
                        sphere(m,x0,-.051,.013,.042,.021,.046,LED,11,6)
                    loop(m,0,-.066,0,.097,.097,.008,LED,27,5)
                    sphere(m,0.,-.061,0.,.11,.042,.109,GL,19,9)
                m.box((s*.675,-.008,.48),(.184,.071,.065),TURN,.018)
                m.box((s*.611,.001,.333),(.293,.053,.101),TY,.019)
                for z in [.307,.337,.367]:m.box((s*.617,-.029,z),(.224,.024,.011),GR,.003)
            m.box((0,-.003,.267),(1.654,.129,.109),RUB,.034)
            plate(m,0,-.075,.36,False)
            m.box((0,-.016,.939),(.23,.041,.019),NI,.005)
            sphere(m,0,-.041,.933,.036,.018,.028,NI,12,6)
        else:
            # Rolled leading edge, thin grille, lower diffusing grille and corner blisters
            m.box((0.,-.009,.654),(1.156,.073,.183),RUB,.046)
            for z in [.589,.638,.682,.718]:m.box((0.,-.043,z),(1.061,.024,.011),GR,.004)
            m.box((0,-.02,.35),(.943,.087,.228),TY,.037)
            for x in np.linspace(-.428,.428,20):
                m.box((x,-.063,.34),(.007,.017,.147),GR,.002)
            for s in (-1,1):
                with basis(m,s*.684,-.001,.694,s*.293):
                    m.box((0,0,0),(.437,.136,.144),RUB,.044,rot=rotate(-.113*s,'y'))
                    for j in range(3):
                        x=s*(j-.979)*.096
                        m.tube((x,-.064,0.),(x,-.077,.0),.045,NI,14,.037)
                        m.tube((x,-.077,.0),(x,-.082,.0),.027,LED,13,.018)
                    wire(m,[(-s*.192,-.078,.016),(-s*.154,-.079,-.041),(s*.11,-.08,-.03),(s*.179,-.077,.041)],.0087,LED,6)
                    m.box((.179*s,-.073,.023),(.029,.014,.041),TURN,.005)
                    m.box((0,-.073,.001),(.374,.022,.129),GL,.01,rot=rotate(-.083*s,'y'))
                m.box((s*.683,-.015,.361),(.271,.076,.133),RUB,.029,rot=rotate(s*.234,'z'))
                for z in [.328,.373,.413]:
                    m.box((s*.667,-.051,z),(.246,.024,.013),GR,.004,rot=rotate(s*.234,'z'))
            m.box((0,0,.236),(1.659,.137,.078),c,.026)
            plate(m,0,-.028,.462,False)
            sphere(m,0,-.066,.669,.037,.008,.034,NI,10,5)
def tail(m,k,c):
    cab=k=='hackney';end=-2.296 if cab else -2.256
    with endface(m,end,-1):
        bumper(m,c,cab,True)
        for s in (-1,1):
            if cab:
                x=.737*s
                m.box((x,-.027,.806),(.186,.08,.458),RUB,.042)
                for z in [.664,.918]:
                    m.tube((x,-.072,z),(x,-.086,z),.066,TAIL,18)
                    loop(m,x,-.084,z,.068,.068,.005,NI)
                m.box((x,-.064,.793),(.139,.034,.063),TURN,.011)
            else:
                with basis(m,.667*s,-.046,.793,.23*s):
                    m.box((0.,0.,.0),(.469,.081,.127),RUB,.037)
                    m.box((0.,-.041,.0),(.416,.031,.093),TAIL,.014)
                    for j in [0,1]:
                        wire(m,[(-.161*s,-.062,.028-.024*j),(-.118*s,-.062,-.008-.018*j),(.164*s,-.062,-.006-.025*j)],.006,'Red',6)
                m.box((.716*s,-.019,.389),(.209,.041,.027),TAIL,.009)
            m.tube((s*.569,.149,.196),(s*.569,-.047,.196),.045,NI,12)
            m.tube((s*.569,-.047,.196),(s*.569,-.054,.196),.038,DARK,12)
        if cab:
            m.box((0.,.114,1.161),(1.641,.269,.159),c,.034)
            for s in [-1,1]:
                m.box((s*.806,.146,1.38),(.153,.336,.59),c,.048,rot=rotate(.291*s,'z'))
            m.box((0.,.095,1.631),(1.624,.27,.143),c,.043)
        z=.693 if cab else .462
        plate(m,0,-.023 if cab else -.017,z,True)
        m.box((0,-.039,z+.111),(.428,.051,.026),NI,.01)
        m.box((0,-.011,.255),(1.669,.133,.114),RUB,.04)
        m.box((0,-.057,.286),(1.611,.048,.019),NI,.006)
def motor(kind,col,withwheels=False):
    m=Surface()
    form=outside(m,kind,col)
    cabin(m,kind,col);nose(m,kind,col);tail(m,kind,col)
    roof(m,kind,col,form)
    if withwheels:
        for x in sizes[kind][:2]:
            with basis(m,x,0.,sizes[kind][2]):wheelset(m,kind)
    return m
if __name__=='__main__':
    for k,c in [('car','Cobalt'),('hackney',BLACK)]:
        m=motor(k,c,True);b=m.block()
        print(k,len(b['p']),len(b['f']),np.unique(b['id']))
