import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""The raised walk above the lower lane. Local X goes towards Hungerford.
Dimensions from site massing. Surface details and planting from June 2026 views.
Only the green extent is rebuilt. The east transition stairs are a gameplay link."""
from exterior import *
from dining import drinks,roundplate,parasol
TOP=3.248
L=-18.86
SIDE=-8.631
FLOOR='Light grey'
SIL='Nickel'
BONE='Dressed'
SIGN='Red cloth'
SALT='Civic cream'
MUTED='Light grey'
def rail(m,c,x,y,dx,dy,drop=0,wide=1.09):
    a=atan2(dy,dx)
    l=sqrt(dx*dx+dy*dy)
    with basis(m,x,y,0,a):
        for k in range(max(1,round(l/1.336))+1):
            u=k*l/max(1,round(l/1.336))
            z=drop*u/l
            m.tube((u,0,z-.12),(u,0,z+wide),.034,INK,9)
            m.band(u,0,z+.021,.068,.039,INK,9)
        for i in range(6):
            z=wide-.171*i
            m.tube((0,0,z),(l,0,z+drop),.027 if i==0 else .0095,SIL if i==0 else INK,10 if i==0 else 6)
    with basis(c,x,y,0,a):
        c.box((l*.5,0,wide*.451+drop*.5),(sqrt(l*l+drop*drop),.087,wide*1.002),JET,rot=rotate(-atan2(drop,l),'y'))
def paving(m):
    # Pavement in slender pavers with a chain of coloured chevrons along the walk.
    # Separate inlay geometry avoids a geographic material spilling onto the floor below.
    r=Random(15061)
    base=L+.18
    for j in range(47):
        y=SIDE+.08+(j+.5)*.181
        for i in range(79):
            x=base+.269+i*.523+(j%2)*.261
            if -8.08<y<-5.51 and x<19.:continue
            with m.coat(r.choice(['a7a7a5','aaa9a7','b4b0ac','a7aaa9','b7b8b6'])):
                m.box((x,y,.003),(.521,.178,.015),BONE,0)
    quad=np.array(((0,1,2),(0,2,3)),'i')
    def rh(p,col):
        with m.coat(col):m.poly(p,quad,BONE)
    for j in range(3):
        x1=L+.146+12.495*j
        x2=x1+12.485
        col=['4669c9','d36f9a','2aa995'][j]
        rh([(x1,-8.19,.014),(x2,-8.19,.014),(x2,-5.42,.014),(x1,-5.42,.014)],'d4aa42')
        for i in range(19):
            x=x1+.09+i*.648
            for k in range(10):
                y=-8.153+.271*k
                g=.152*(k%2)
                xr=min(x2-.02,x+.648+g)
                t=min(x2-.02,x+.80-g)
                rh([(x+g,y,.018),(xr,y,.018),(t,y+.27,.018),(x+.152-g,y+.27,.018)],'fbf6e2'if i%2==1 else col)
        rh([(x1,-8.19,.02),(x1+.63,-8.19,.02),(x1+.63,-5.42,.02),(x1,-5.42,.02)],'d9654b')
def level(p,h):
    m=Surface();c=Module()
    xR=lambda y:14.583+.138*y
    for b in (m,c):
        pt=[(L,SIDE),(xR(SIDE)+.096,SIDE),(xR(.038)+.096,.038),(L,.038)]
        # Match the edge of the adjoining slab. Same support height, small physical overlap.
        pts=[(x,y,z)for z in (-.412,-.002 if b is m else 0.)for x,y in pt]
        idx=[[4,5,6],[4,6,7],[0,2,1],[0,3,2]]
        for a in range(4):
            v=(a+1)%4;idx.extend([[a,v,v+4],[a,v+4,a+4]])
        b.poly(pts,np.array(idx,'i'),FLOOR)
        b.box(((L-22.24)*.5,-2.865,-.207),(22.24+L+.01,5.757,.412),FLOOR)
    paving(m)
    # Six columns stand against the building line. Keep the lane and existing path open.
    for x in [-21.7,-16.1,-9.05,-2.21,4.96,11.62]:
        for y in ([-.53]if x<-18 else [-.53,-8.072]):
            if x==4.96 and y< -3:continue
            m.band(x,y,-1.839,.163,2.938,'Light grey',16)
            m.band(x,y,-.593,.321,.37,'Gunmetal',18,.352)
            m.band(x,y,-3.09,.219,.32,'Gunmetal',17)
            c.band(x,y,-1.851,.161,2.958,JET,9)
        if x>-18:
            m.box((x,-4.031,-.552),(.264,8.544,.319),MUTED,.008)
            c.box((x,-4.031,-.552),(.264,8.544,.319),JET)
            m.box((x,-4.433,-.724),(.164,2.45,.039),'Interior light')
            warm(p,h,x,-4.471,-.803,(x,-4.471,-3.192),73,68,(1.,.916,.791))
    for y in [-1.27,-7.77]:
        m.tube((L,y,-.51),(13.55,y,-.51),.099,STEEL,12)
    rail(m,c,L,SIDE,32.297,0.)
    for i in range(18):
        x=L+.413+i*1.78
        m.box((x,SIDE,.873),(.093,.096,.163),INK,.006)
        m.box((x,SIDE+.053,.873),(.067,.008,.121),'Canopy light',.003)
    for x in [-20.4,-8.5,4.,12.3]:
        for y in [-8.059]:
            if x>L:
                m.box((x,y,-.522),(2.622,.139,.049),'Interior light')
                warm(p,h,x,y,-.639,(x,y+.582,-3.143),89,71,(1.,.93,.82))
    rail(m,c,-22.187,-.029,0.,-5.67)
    rail(m,c,-22.187,-5.71,3.316,0.)
    rail(m,c,L,SIDE,0.,.385)
    dx=.318
    lo=-8.223;hi=-5.721
    for j in range(20):
        x=L-(j+.5)*dx;z=-(j+1)*TOP/20
        m.box((x,(lo+hi)*.5,z-.166),(dx+.008,hi-lo,.332),FLOOR,.006)
        m.box((x-dx*.5+.032,(lo+hi)*.5,z+.001),(.042,hi-lo-.038,.009),IV)
        if j%4==1:
            for u in (lo+.109,hi-.109):
                m.box((x-dx*.5-.006,u,z-.064),(.017,.171,.035),'Interior light',.003)
            warm(p,h,x-.36,lo+.071,z+.299,(x-.69,lo+.822,z-.312),26,67,(1.,.855,.649))
        c.box((x,(lo+hi)*.5,z-.166),(dx+.002,hi-lo,.332),JET)
    for y in [lo,hi]:
        rail(m,c,L,y,-dx*20,0.,-TOP)
        m.tube((L,y,-.35),(L-20*dx,y,-TOP-.35),.126,MUTED,12)
    # Visible transverse edge and tactile studs on the landing.
    for x in [L+.36,L-20*dx-.346]:
        z=.019 if x>L else -TOP+.016
        for n in range(27):
            for k in range(4):m.band(x+k*.069,lo+.159+n*.082,z,.019,.009,BRASS,6)
    h.add(p,m,'Blocks')
    collision(p,c,h.p,h.a,h.name+' walk')
def podium(p,h):
    m=Surface()
    # Deep plate glass and pale outriggers, separate from the ground-floor service level.
    for a,b in [(-21.857,1.133),(1.133,22.405)]:
        w=b-a; x0=(a+b)*.5
        for z,f,d,mat in [(.045,.095,1.272,FLOOR),(3.426,.22,1.65,MUTED),(3.603,.069,1.784,SIL),(3.749,.216,1.447,BONE),(7.044,.289,1.16,MUTED),(10.306,.234,1.052,BONE)]:
            m.box((x0,-d*.505,z),(w,d,f),mat,.01)
        m.box((x0,-.057,1.736),(w,.086,3.173),TEAK)
        for i,x in enumerate(split(x0,10,w)):
            m.panel(x,-.111,1.784,w/10-.026,3.099,'Window',1552+((i*7+int(w))%171))
            m.panel(x,-.251,5.41,w/10-.032,3.192,'Window',1642+((i*131+int(x0))%162))
            pane(m,x,-1.231,5.441,w/10-.012,3.081,'Canopy panes')
            m.box((x,-.926,3.999),(w/10-.01,.172,.308),MUTED)
            m.panel(x,-.131,8.699,w/10-.013,3.217,'Window',1588+((i*43+int(x0))%176))
            for q in [x-w/20,x+w/20]:
                m.box((q,-1.189,5.387),(.021,.083,2.997),STEEL)
                m.box((q,-.621,8.702),(.055,.597,3.354),MUTED)
            for z in [7.348,7.653,7.957,8.261,8.565,8.869,9.173,9.477,9.781,10.085]:
                m.box((x,-.657,z),(w/10-.064,.406,.047),SIL,rot=rotate(.19,'x'))
        for i in range(6):
            x=a+w*i/5.
            m.box((x,-1.023,5.527),(.356,.518,3.992),BONE,.01)
            m.box((x,-1.562,4.339),(.289,.727,.124),BONE,.011)
            m.box((x,-1.437,6.895),(.335,.761,.169),BONE,.011)
            m.tube((x,-1.737,4.405),(x,-1.737,7.531),.023,SIL,8)
            m.box((x,-1.778,7.544),(.458,.163,.239),SIL,.02,rot=rotate(-.228,'x'))
            m.box((x,-1.719,7.438),(.377,.106,.055),'Canopy light')
            if i<5:
                for dx in (.022,w/5-.022):
                    m.tube((x+dx,-1.461,6.832),(x+w/10,-1.461,4.024),.071,MUTED,8)
        for j in range(4):
            m.box((x0,-1.46-j*.195,6.55),(w,.117,.05),MUTED,.005)
    for x in [-21.85,1.133,22.311]:
        m.box((x,-.711,1.682),(.191,1.524,3.344),BONE,.012)
    for x in [-20.37,-15.93,-7.153,-2.585,2.831,7.018,11.873,20.76,21.858]:
        m.box((x,-1.271,1.688),(.397,.422,3.462),MUTED,.016)
        m.box((x,-1.297,.144),(.422,.452,.294),SIL,.01)
    h.add(p,m,'Blocks')
def glazing(m,c,lo,hi,at,red):
    def row(a,b):
        for x in split((a+b)*.5,round((b-a)/1.68),b-a):
            w=(b-a)/round((b-a)/1.68)
            pane(m,x,-1.294,1.68,w-.011,3.233)
            m.box((x-w/2,-1.282,1.682),(.022,.069,3.319),STEEL)
            for k in [0,1]:m.box((x,-1.306,.725+.681*k),(w,.009,.006),MUTED)
            for z in [.085,3.261]:m.box((x,-1.29,z),(w,.08,.081),STEEL,.005)
        c.box(((a+b)*.5,-.686,1.641),(b-a,1.222,3.391),JET)
    row(lo,at-1.168);row(at+1.168,hi)
    for s in [-1,1]:
        x=at+s*1.037
        m.box((x,-1.239,1.681),(.32,.688,3.29),MUTED,.019)
        m.box((x,-1.24,.181),(.334,.705,.322),SIL,.008)
        u=at+s*.438
        pane(m,u,-1.072,1.351,.858,2.583)
        rim(m,u,-1.071,1.352,.869,2.611,.021,.058,SIL)
        m.box((u,-1.085,.105),(.856,.054,.134),SIL)
        x=at+s*.091
        m.tube((x,-1.159,.71),(x,-1.159,1.501),.014,STEEL,10)
        for z in [.76,1.45]:m.tube((x,-1.158,z),(x,-1.077,z),.013,STEEL,10)
        for k in range(2):m.band(u+.104*k,-1.09,1.346,.026,.081,IV,8)
    m.box((at,-1.289,2.759),(2.85,.987,.077),MUTED,.013)
    pane(m,at,-1.276,3.029,1.985,.452)
    m.box((at,-1.451,.081),(1.79,1.039,.037),INK,.005)
    c.box((at,-.551,1.562),(2.425,1.09,3.33),JET)
    if red:
        words(m,'COMPTOIR',at,-1.184,2.066,1.284,.183,'Interior light',2)
        words(m,'LIBANAIS',at,-1.184,1.896,.722,.087,'Interior light',2)
    else:
        with m.coat('39d9d6'):
            words(m,'Las',at+1.806,-1.515,3.138,.518,.169,BONE,1)
            words(m,'IGUANAS',at+2.603,-1.515,2.892,2.191,.29,BONE,2)
def armchair(m,x,y,a,red):
    # Wrapped tubular chair and wood arms vs the neighbouring thin orange metal chairs.
    with basis(m,x,y,.019,a):
        for s in [-1,1]:
            thread(m,[(s*.229,-.22,.006),(s*.174,-.154,.412),(s*.185,.15,.423),(s*.206,.25,.006)],.014,INK if red else SIL,6)
        with m.coat('afd2be'if red else 'e89039'):
            m.band(0,0,.45,.204,.053,BONE,16)
            for k in range(5):
                m.box((0,.176,.562+.051*k),(.295,.026,.047),BONE,.005)
            for s in (-1,1):
                thread(m,[(s*.208,-.19,.409),(s*.219,-.185,.617),(s*.199,-.154,.649),(s*.181,.164,.671),(s*.161,.19,.789)],.012,BONE,7)
            t=np.linspace(-.71,pi+.71,19)
            if red:
                for a in t:
                    m.tube((.186*cos(a),.164*sin(a),.461),(.208*cos(a),.193*sin(a),.779-.092*(1-sin(a))),.008,BONE,6)
        if red:
            thread(m,[(.214*cos(a),.199*sin(a),.785-.092*(1-sin(a)))for a in t],.017,OAK,8)
        else:
            for s in (-1,1):
                for i in range(3):m.tube((s*.194,.182,.46),((s*.168-i*.087*s),.194,.78),.007,TEAK,5)
def setting(m,c,x,y,r,red,interior=False):
    h=.782 if not interior else .81
    m.band(x,y,h-.044,.214,.039,STEEL,18)
    with m.coat('ecdfce' if red else '4eb8c3'):
        m.box((x,y,h-.016),(.698,.696,.045),BONE,.009)
    m.band(x,y,.413,.039,.718,INK,9)
    m.band(x,y,.041,.223,.065,INK,13,.18)
    m.band(x-.066,y+.01,h+.076,.037,.138,IV,9,.052)
    for i in range(5):
        u=x-.066+r.uniform(-.09,.09);v=y+r.uniform(-.073,.093); z=h+r.uniform(.195,.313)
        m.tube((x-.066,y,h+.094),(u,v,z),.0034,PEAT,5)
        sphere(m,u,v,z,.025,.019,.023,r.choice(['Tea rose','Lemon',PAPER]),7,4)
    if r.random()<.88:
        mug(m,x+.148,y-.098,h+.009,r.choice([IV,SALT,'Olive']))
        m.box((x-.083,y+.287,h+.018),(.177,.121,.011),PAPER,.003,rot=rotate(r.uniform(-.194,.3),'z'))
    for s in [-1,1]:
        armchair(m,x+.569*s,y+r.uniform(-.084,.084),-s*pi/2+r.uniform(-.232,.276),red)
    if not interior:c.box((x,y,.44),(1.48,.649,.842),JET)
def boxes(m,c,x,y,w,r,lebanon):
    if lebanon:
        m.box((x,y,.353),(w,.307,.67),IV,.009)
        for j in range(12):
            for s in [-1,1]:
                m.tube((x+((j+.5)/12-.5)*(w-.184)-s*.076,y-.189,.102),(x+((j+.5)/12-.5)*(w-.184)+s*.076,y-.189,.635),.0085,IV,5)
        ledge(m,x,y,.496,w,r,SALT)
        for k in range(6):
            pots(m,x+((k+.5)/6.-.5)*(w-.217),y,.659,r,TEAK,r.uniform(.49,.871),True)
        for i in range(8):
            u=x+w*(i/8-.5);v=x+w*((i+1)/8-.5)
            zy=.778-.178*sin(pi*i/8);zb=.778-.178*sin(pi*(i+1)/8)
            m.tube((u,y-.193,zy),(v,y-.193,zb),.0045,INK,5)
            if i%2:sphere(m,u,y-.193,zy-.026,.019,.019,.035,'Lamp globe',6,4)
    else:
        ledge(m,x,y+.17,.431,w,r,INK)
        for u in (x-w*.5,x+w*.5):m.box((u,y, .783),(.033,.053,1.534),INK,.003)
        for z in [.069,.758,1.512]:m.box((x,y,z),(w,.055,.034),INK,.002)
        pane(m,x,y,.753+(.758/2),w-.018,.729,'Balcony glass')
        for k in range(5):pots(m,x+((k+.5)/5-.5)*w,y+.202,.584,r,INK,r.uniform(.523,.858),True)
        for i in range(14):
            with m.coat(['d65860','eb924b','3bb7ad','ffdc71','cb3248','51a2bc','ecdcc6'][i%7]):
                m.box((x+((i+.5)/14-.5)*w,y,.405),(w/14,.047,.678),BONE,.002)
    c.box((x,y,.525),(w,.295,1.04),JET)
def room(p,h,r,red):
    m=Surface();c=Module()
    if red:
        lo,hi,entry=-21.714,1.135,-11.43
        seating=[-17.211,-14.611,-8.795,-6.182,-3.628,-1.038]
    else:
        lo,hi,entry=1.135,22.298,15.77
        seating=[2.325,4.215,6.086,7.963,9.843,11.727,13.592,20.214]
    glazing(m,c,lo,hi,entry,red)
    if red:
        for j,x in enumerate([-19.436,-18.021,-16.534,-15.113,-13.735,-9.349,-7.882,-6.487,-4.986,-3.609,-2.042,-.432]):
            if j%3==0:
                drinks(m,x,-.492,1.187,r,OAK)
                m.box((x,-.785,.547),(1.102,.071,.688),'Olive',.006)
            else:
                m.box((x,-.417,.419),(1.356,.367,.664),TEAK,.016)
                m.box((x,-.539,.743),(1.35,.387,.104),'Red cloth',.019)
                m.box((x,-.755,.857),(.839,.549,.052),BONE,.005)
                mug(m,x-.217,-.737,.888,PAPER)
                roundplate(m,x+.114,-.839,.889,r,j%3)
            for k in range(3):
                u=x+.424*(k-1);z=r.uniform(2.189,2.779)
                pendant(m,u,-.771,3.311,z,k%2,BRASS,r.uniform(.11,.154))
                for o in range(9):
                    a=o*tau/9;m.band(u+.087*cos(a),-.771+.087*sin(a),z-.026,.009,.215,TEAK,5)
        for x in [-17.981,-11.359,-5.542,-.264]:
            warm(p,h,x,-.931,2.951,(x+.346,-.278,.843),191,71)
    else:
        for j,x in enumerate([3.098,6.696,10.294,13.225,18.586,21.154]):
            w=[3.119,3.26,3.261,2.258,2.816,1.91][j]
            if j in (1,4) :
                drinks(m,x,-.397,w,r,TEAK)
            else:
                m.box((x,-.624,.606),(w,.544,.867),TEAK,.009)
                for u in split(x,4,w):
                    pots(m,u,-.555,1.112,r,TEAK,r.uniform(.66,1.347),True)
                    mug(m,u,-.953,1.121,IV)
                if j==0 or j==2:
                    m.box((x,-.319,1.912),(w*.81,.053,.784),INK,.014)
                    words(m,'COCKTAILS' if j==2 else 'TACOS',x,-.353,1.997,w*.59,.145,PAPER,2)
                    for s in [-1,1]:
                        for k in range(3):m.box((x+w*s*.165,-.348,1.86-.063*k),(r.uniform(.16,.239)*w,.022,.011),IV)
            m.box((x,-.897,1.086),(w+.12,.532,.061),OAK,.009)
            for k,u in enumerate(split(x,round(w/.188),w)):
                for l in range(5):
                    with m.coat(r.choice(['293959','d65647','efbc53','449488','382e3f','f7eecf'])):
                        m.box((u,-1.051,.178+.188*l),(w/round(w/.188)-.003,.032,.185),BONE)
                if k%3==0:glass(m,u,-.868,1.118,r.choice([BRASS,TEAK,'Olive',GOLD]))
            m.box((x,-.786,2.636),(w,.085,.028),'Interior light')
            if j%2==0:warm(p,h,x+.311,-1.073,2.94,(x-.39,-.539,1.348),213,67)
        for x in split(11.554,13,20.51):
            pendant(m,x,-.893,3.318,r.uniform(2.445,2.839),1,INK,.11)
    with basis(m,entry,-.325,0):
        m.box((0,.053,1.348),(1.826,.091,2.612),TEAK)
        m.panel(0,-.009,1.424,1.753,2.415,'Window',1551 if red else 1709)
        m.box((0,-.336,2.217),(1.622,.459,.064),'Interior light',.004)
        words(m,'WELCOME',0,-.093,1.85,.713,.086,IV)
    warm(p,h,entry,-1.242,2.581,(entry,-.387,.861),186,72)
    for i,x in enumerate(seating):
        if red:
            for y in [-2.285,-3.906]:setting(m,c,x,y,r,red)
            parasol(m,x,-3.079,2.494,3.171,SIGN,'FLAVOURS OF LEBANON',PAPER)
            boxes(m,c,x,-4.762,2.446,r,True)
        else:
            for y in [-2.285,-3.602]:setting(m,c,x,y,r,red)
            boxes(m,c,x,-4.35,1.861,r,False)
    if not red:
        for x in (20.217,):
            parasol(m,x,-2.993,2.965,3.231,'Marine','LAS IGUANAS',PAPER)
    x=entry+(1.317 if red else 1.168)
    y=-3.829 if red else -4.158
    with basis(m,x,y,.025,-.169):
        if red:board(m,0,0,'COMPTOIR',['MEZZE','FALAFEL','TAGINES','BAKLAVA'],r,BRASS,PAPER,INK,.79)
        else:board(m,0,0,'HAPPY HOURS',['MOJITO','MARGARITA','MOCKTAILS'],r,OAK,PAPER,'Marine',.837)
    c.box((x,y,.675),(.809,.49,1.297),JET)
    if red:
        for x in (-17.211,-11.43,-6.17,-1.03):
            warm(p,h,x,-3.075,2.773,(x+.19,-2.35,.739),63,68)
    h.add(p,m)
    collision(p,c,h.p,h.a,h.name+' seating')
def run():
    p=Package('Festival',['https://www.southbankcentre.co.uk/food-and-drink/las-iguanas/','https://www.southbankcentre.co.uk/food-and-drink/comptoir-libanais/','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5056673%2C-0.1176247&heading=206','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5055495%2C-0.1172957&heading=205'])
    h=frame(1343).child('Festival Terrace',0,0,TOP)
    gone=[]
    for a,c,t,v,tags in placed(h,[-21.88,-.029,.011],[22.451,.054,11.]):
        if not any(k.startswith('Fenestration')for k in tags):continue
        if any(not permitted(position(t,pool(u))).all() for u in (c['mesh'],c.get('proxy')) if u):continue
        gone.append(dict(actor=a['label'],mesh=c['mesh'],transform=t,reason='Festival Terrace upper floor'))
    level(p,h)
    podium(p,h)
    for red in [False,True]:room(p,h.child('Comptoir Libanais' if red else 'Las Iguanas'),Random(216+int(red)),red)
    shots=[h.view(i+3630,u[:3],u[3:],82.)for i,u in enumerate([
         (14.638,-6.922,1.693,14.969,-.687,2.01),(-11.667,-5.416,1.646,-11.439,-1.,1.791),
         (14.619,-6.956,1.677,-9.,-3.253,1.316),(-11.692,-5.605,1.643,-8.032,-2.387,1.516),
         (25.211,-4.617,1.639,15.762,-3.7,2.505),(-16.843,-6.632,1.684,5.4,-4.51,2.174),
         (-26.447,-6.979,-1.621,-16.732,-7.274,.381),(5.822,-4.596,-1.575,-9.731,-4.116,-1.58),
         (-2.074,-6.516,1.698,4.817,-2.12,1.612),(-12.617,-7.217,1.699,-11.439,-.831,2.74),
         (14.922,-3.113,1.632,13.241,-.116,1.56),(17.114,-4.487,1.634,17.787,-.211,2.169),
         (10.473,-7.693,1.688,4.212,-.751,4.438)])]
    csv_view(shots,'MandelaView')
    p.notes=['Raised, walkable extension to existing Festival Terrace slab with playable stair at the green cut. The access stair at the edge of this build is a connector, not a verified real street location. Check dates June 2026. Custom original chevron inlay, colours and fittings informed by frontage photos. Interior works behind closed threshold only. No extracted map imagery.']
    keep(p,gone)
if __name__=='__main__':run()
