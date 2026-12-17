"""Three dimensional dressing of the first visible room in a public business.
Only the exterior and observed fixtures are survey-led. Exact merchandise
positions, lamps and areas behind glass are representative at the stated date.
"""
from craft import *
from retail import bottle
def sphere(m,x,y,z,rx,ry,rz,mat,ring=9,lat=6):
    a=np.arange(ring)*2.*pi/ring
    rows=[];tri=[]
    for j,angle in enumerate(np.linspace(-pi*.487,pi*.487,lat)):
        rows.extend([[x+rx*cos(b)*cos(angle),y+ry*sin(b)*cos(angle),z+rz*sin(angle)]for b in a])
        if j:
            for k in range(ring):
                i=(j-1)*ring+k;l=(j-1)*ring+(k+1)%ring
                tri.extend([[i,l,i+ring],[l,l+ring,i+ring]])
    m.poly(np.asarray(rows),np.array(tri,'i'),mat)
def pendant(m,x,y,z,ceiling,r=.182,classic=True):
    m.band(x,y,ceiling-.043,.091,.064,'Bronze',14,.127)
    m.band(x,y,(ceiling+z)*.5,.009,ceiling-z,'Black bronze',9)
    m.band(x,y,z+r*.84,r*.3,r*.64,'Old gilt',13,r*.189)
    if classic:
        sphere(m,x,y,z,r,r,r*1.002,'Interior light',14,9)
        m.band(x,y,z-r*.986,.027,.048,'Bronze',9,.035)
        for a in np.arange(0,pi*2,.25*pi):
            with basis(m,x,y,z,a):m.arc(0,0,0,r*1.014,r*1.021,-pi/2,pi/2,.0042,'Old gilt',12,5)
    else:
        m.band(x,y,z,r,.118,'Waxed wood',18,r*.454)
        m.band(x,y,z-.062,r*.934,.014,'Lamp globe',18)
def room(m,w,h,d,role='pub',warm='Walnut',z0=.056,columns=True):
    if d<.19:return
    m.box((0,d-.052,h*.5),(w-.065,.073,h-.03),warm,.009,shade=.45)
    m.box((0,d*.5,z0-.044),(w-.061,d,.073),'Old oak.001' if role!='shop'else 'Dove',.006,shade=.193)
    m.box((0,d*.5,h-.077),(w-.051,d,.087),'Porcelain'if role!='pub'else 'Recess',shade=.2)
    for s in (-1,1):
        u=(w*.5-.056)*s
        m.box((u,d*.5,h*.5),(.063,d-.051,h),warm,.008,shade=.31)
        if columns and d>1.05:
            n=max(1,int(d/.856))
            for j in range(n):
                with basis(m,u-.053*s,(j+.5)*d/n,.0,-s*pi/2):
                    fielded(m,0,0,.62,d/n-.045,1.074,warm,'Old oak.001')
                    m.box((0,0,1.239),(d/n,.113,.087),'Bronze',.01)
    if columns and role!='shop':
        n=max(2,round(w/.883))
        for j in range(n):
            x=w*((j+.5)/n-.5)
            fielded(m,x,d-.108,h*.521,w/n-.051,h*.822,warm,'Recess dark')
    if d>1.1 and w>1.121:
        n=max(2,round(w/.174))
        for j in range(n):
            x=w*((j+.5)/n-.5)
            m.box((x,d*.5,z0-.007),(w/n-.003,d-.035,.025),'Waxed wood'if j%4==0 else 'Old oak.001',.002)
def table(m,x,y,z=.057,rad=.37,seats=2,mat='Walnut',dressed=False):
    m.band(x,y,z+.027,rad*.613,.044,'Black bronze',16,rad*.471)
    m.band(x,y,z+.362,.052,.708,'Tarred iron',12,.04)
    m.band(x,y,z+.689,.089,.064,'Bronze',14,.143)
    m.band(x,y,z+.731,rad,.057,mat,24)
    m.band(x,y,z+.762,rad,.013,'Old gilt',22)
    for j in range(seats):
        a=pi*2*j/seats
        with basis(m,x,y,z,a):
            # bent wood chair, rounded back, four feet
            q=rad+.183
            for s in (-1,1):
                for v in (-1,1):
                    m.tube((q+.186*s,v*.168,.0),(q+s*.139,v*.133,.447),.018,'Old oak.001',7)
                m.tube((q+.143,s*.144,.39),(q+.207,.154*s,.869),.016,'Old oak.001',8)
            m.band(q,0,.446,.197,.062,'Leather hide',14)
            with basis(m,q+.206,0,.821,pi/2):
                m.arc(0,0,0,.164,.091,.0,pi,.016,'Old oak.001',9)
                m.box((0,.002,-.066),(.309,.035,.127),'Old oak.001',.014)
            if dressed:
                m.band(rad*.475,0,.784,.116,.018,'Bone china',15,.127)
                m.band(rad*.475,0,.794,.106,.008,'Porcelain',15)
                m.box((rad*.525,.113,.799),(.161,.063,.032),'Vellum',.008)
                m.band(rad*.252,.145,.863,.032,.143,'Bone china',12,.04)
    m.band(x,y,z+.798,.056,.064,'Bronze',10,.037)
    m.band(x,y,z+.846,.032,.071,'Lantern red',12)
    m.band(x,y,z+.917,.049,.084,'Lamp globe',12)
def decanter(m,x,y,z,d,h,side,tone,label,top,collar=True):
    r=d*.5
    with basis(m,x,y,z,side):
        # The foot, shoulder, foil and recessed rim have different radii.
        m.band(0,0,.013,r*.9,.026,tone,11,r)
        m.band(0,0,h*.314+.01,r,h*.628,tone,11)
        m.band(0,0,h*.684,r,h*.142,tone,11,r*.417)
        m.band(0,0,h*.86,r*.409,h*.235,tone,10)
        m.band(0,0,h*.993,r*.467,h*.038,top,10)
        if collar:m.band(0,0,h*.896,r*.436,h*.151,top,10)
        m.band(0,0,h*.32,r*1.009,h*.28,label,11)
        m.band(0,0,h*.429,r*1.026,h*.018,top,11)
        m.box((0,-r,h*.323),(r*.911,.004,h*.028),tone)
        m.box((0,-r,h*.273),(r*.633,.004,h*.021),top)
def drinkwall(m,x,y,w,low=.964,rows=3,kind=0):
    # contiguous runs, following shelf stock. Keep space for tumblers,
    # crown mouldings and brackets. The stock layout is representative.
    options=[('English green','Vellum','Bordeaux'),('Black bronze','Civic cream','Gilt'),('Oxblood','Porcelain','Black'),('Sherry','Black label','Old gilt'),('Claret','Garnet','Ceramic'),('Royal blue','Vellum','Nickel'),('Old oak','Claret','Cafe gold'),('Bar tiles','Ivory','Burgundy')]
    n=max(2,round(w/.129))
    bank=int(abs(round(x*7.32)))+kind*3
    for j in range(rows):
        z=low+.429*j
        m.box((x,y,z),(w,.254,.048),'Old oak',.008)
        m.box((x,y-.128,z+.031),(w,.025,.036),'Old gilt',.004)
        j0=(bank+3*j)%7
        for k in range(n):
            a=x+w*((k+.5)/n-.5);v=z+.027
            batch=int((k+j0)/2.83)
            dist=k+j*5+j0
            amt=(batch*3+j*7+bank)%9
            if (dist+3*j)%17==8 or (k==1 and j%3==1):continue
            b=y+sin(dist*7.263)*.061
            if j==0 and 7<dist%15<12:
                for level in (0.,.132) if k%2 else (0.,):
                    m.band(a,b,v+level+.065,.034,.129,'Nickel',11,.046)
                    m.band(a,b,v+level+.113,.046,.006,'Pearl white',11)
                continue
            tone,label,top=options[(batch*3+j*j+kind+j0)%len(options)]
            decanter(m,a,b,v,.068+.0047*(amt%6),.222+.016*amt,.683*sin(1.57*dist),tone,label,top,amt%3!=1)
        for s in(-1,1):
            a=x+s*(w*.5-.029)
            m.box((a,y,z+.212),(.053,.237,.426),'Old oak',.007)
            m.box((a,y-.132,z+.211),(.021,.018,.423),'Bronze',.006)
        m.box((x,y-.08,z+.049),(w,.009,.01),'Old gilt',.003)
        if j<rows-1:m.box((x,y+.084,z+.389),(w-.056,.033,.022),'Interior light',.003)
def public_bar(m,x,y,w,h,tiled=False,handpulls=3):
    m.box((x,y, .553),(w,.671,1.012),'Walnut',.033)
    m.box((x,y,1.073),(w+.102,.811,.082),'Old oak.001',.019)
    m.box((x,y-.391,1.061),(w+.106,.074,.075),'Old gilt',.013)
    if tiled:
        k=max(3,round(w/.156));d=w/k
        for j in range(6):
            for v in range(k):
                a=x+(v+.5-.5*k)*d
                m.box((a,y-.354,.155+j*.153),(d-.006,.067,.148),'Bar tiles' if j not in (1,5)else 'Old gilt',.0075)
                if j==1 or (v%4==0 and j==3):
                    m.box((a,y-.393,.155+j*.153),(.078,.022,.078),'Opal' if j==1 else 'Old gilt',.006,rotate(pi*.25))
    else:
        n=max(1,round(w/.557))
        for j in range(n):fielded(m,x+w*((.5+j)/n-.5),y-.354,.522,w/n-.068,.883,'Walnut')
    m.tube((x-w*.49,y-.489,.255),(x+w*.49,y-.489,.255),.019,'Old gilt',10)
    for j in range(handpulls):
        a=x+.236*(j+.5-handpulls*.5)
        m.band(a,y-.122,1.173,.066,.123,'Old gilt',10,.047)
        m.tube((a,y-.122,1.221),(a,y-.213,1.567),.022,'Bronze',8)
        m.tube((a,y-.17,1.453),(a,y-.225,1.671),.044,'Leather hide',10,r1=.035)
        m.tube((a,y-.217,1.323),(a,y-.239,1.323),.084,'Old gilt',12)
        m.tube((a,y-.24,1.323),(a,y-.247,1.323),.071,['Oxblood','Porcelain','Black bronze','English green'][j%4],12)
def dome(m,x,y,z,r):
    # Stained glass clerestory above the serving bar.
    for j in range(16):
        a,b=(j*pi/8,(j+1)*pi/8)
        edges=[]
        for q in np.linspace(.0,1.35,5):
            rr=r*cos(q);v=z+.64*r*sin(q)
            edges.append([(x+rr*cos(t),y+rr*sin(t),v)for t in (a,b)])
        for k in range(4):
            m.poly(edges[k]+edges[k+1][::-1],TRI[:,::-1],['Opal','Interior light','Sill chalk','Lamp globe'][(j+k)%4])
            m.tube(edges[k][0],edges[k+1][0],.013,'Old gilt',7)
        m.tube(edges[0][0],edges[0][1],.042,'Old gilt',8)
        m.tube(edges[3][0],edges[3][1],.023,'Old gilt',7)
    m.band(x,y,z+r*.632,r*.231,.065,'Interior light',18)
def bouquet(m,x,y,z,w,tone='Ivory',style=1):
    # Botanically varied sprays are limited to photographed boxes.
    n=max(2,round(w/.23))
    m.box((x,y,z-.074),(w,.239,.167),'Tarred iron',.017)
    m.box((x,y-.019,z-.019),(w+.024,.26,.044),'Old oak',.009)
    for j in range(n):
        xx=x+w*((j+.5)/n-.5)
        for k in range(12):
            a=(k+.35*j)*2.399964
            d=(.107+.064*(k%3))
            rise=(.157+.043*((j+k)%5))*(1.21 if j%4==0 else .877)
            tip=[xx+d*cos(a),y+d*sin(a),z+rise*(.873 if k%4 else -.247)]
            start=[xx+.037*cos(a),y+.018*sin(a),z-.022]
            bend=(np.array(tip)+start)*.5+[0,0,rise*.245]
            p=.033 if (j%3) else .022
            across=np.array([-p*sin(a),p*cos(a),.0])
            for side in (1,-1):
                m.poly([start,bend+across*side,bend+[0,0,.017],tip,bend-across*side],np.array([(0,1,2),(0,2,4),(1,3,2),(2,3,4)]),['Sedge','Hedge','Sprig','Sedge'][(k+j+(side>0))%4])
        for k in range(5):
            a=k*2.367+j;v=z+.091+.042*((k+j)%3)
            c=xx+.086*cos(a);d=y-.105+.073*sin(a)
            if k%2==1:v-=.136;d-=.058
            for h in range(5):
                b=h*pi*.4+.187*j
                pts=[[c,d,v],[c+.028*cos(b-.72),d-.005,v+.028*sin(b-.72)],[c+.049*cos(b),d-.02,v+.049*sin(b)],[c+.028*cos(b+.72),d-.008,v+.028*sin(b+.72)]]
                m.poly(pts,TRI,tone if not (k==2 and style==2)else 'Poppy')
            m.tube((c,d,v),(c,d-.028,v),.01,'Old gilt',6)
def basket(m,x,y,z,w,tone='Ivory'):
    m.band(x,y,z-.104,w*.289,.247,'Old oak.001',12,w*.496)
    m.band(x,y,z+.031,w*.513,.043,'Black bronze',13)
    for a in (0,pi*.71,pi*1.37):m.tube((x,y,z+.577),(x+w*.48*cos(a),y+w*.48*sin(a),z+.028),.007,'Black bronze',7)
    m.tube((x,y,z+.568),(x,y+.394,z+.627),.019,'Tarred iron',9)
    bouquet(m,x,y,z+.094,w*.803,tone,2)
def cloth(m,x,y,z,w,depth,fall,mat='Bordeaux',edge='Old gilt',scallop=True):
    length=math.hypot(depth,fall)
    m.box((x,y-depth*.5,z-fall*.5),(w,length,.026),mat,.006,rotate(math.atan2(fall,depth),'x'))
    y0=y-depth;z0=z-fall
    m.tube((x-w*.5,y0,z0),(x+w*.5,y0,z0),.026,mat,12)
    m.box((x,y0,z0-.112),(w,.027,.237),mat,.006)
    if scallop:
        n=max(3,round(w/.288));per=w/n
        for j in range(n):
            u=x+(j+.5-n*.5)*per
            pts=[(u+cos(b)*per*.5,z0-.218+sin(b)*.07)for b in np.linspace(pi,2*pi,12)]
            profile_poly(m,pts,y0-.012,.026,mat)
            m.arc(u,y0-.014,z0-.216,per*.5,.067,pi,2*pi,.008,edge,11,5)
    else:m.box((x,y0-.013,z0-.173),(w,.012,.014),edge)
    n=max(2,round(w/.53))
    for j in range(n+1):
        u=x+w*(j/n-.5)
        m.tube((u,y,z+.011),(u,y0,z0+.011),.0076,mat,6)
    for a in (-1,1):
        u=x+(w*.5-.091)*a
        m.tube((u,y+.017,z-fall-.14),(u,y-depth*.48,z0-.016),.022,'Bronze',8)
        m.tube((u,y-depth*.48,z0-.016),(u,y0,z0-.017),.026,'Nickel',8)
        m.tube((u,y+.005,z-.051),(u,y0,z0-.033),.018,'Black bronze',8)
        m.box((u,y,z-.032),(.119,.141,.135),'Bronze',.014)
def board(m,x,y,z,span,height,mat='Black',rim='Tarred iron',tilt=.257,legend='',size=.067):
    q=height*cos(tilt)
    for side in (-1,1):
        with basis(m,x,y+side*height*.5*sin(tilt),z+q*.5,0 if side==-1 else pi):
            with basis(m,ang=-tilt,axis='x'):
                shield(m,0,0,.032,span,height-.127,mat,rim,rim,.043)
                if legend:
                    from bill_of_fare import notice
                    notice(m,0,-.021,.032,span-.132,height-.256,'concerto' if 'Concerto'in legend else 'shades')
                for s in (-1,1):m.box((s*(span*.5-.028),.033,0),(.047,.055,height),rim,.006)
    m.tube((x-span*.487,y,z+q),(x+span*.487,y,z+q),.024,rim,10)
    for s in(-1,1):m.tube((x+s*span*.472,y-.19,z+.344),(x+s*span*.472,y+.19,z+.344),.007,'Bronze',7)
def cardspindle(m,x,y,z,ratio=1.,arms=4):
    with basis(m,x,y,z,scale=(ratio,ratio,ratio)):
        m.band(0,0,.91,.015,1.77,'Bronze',10)
        m.band(0,0,.067,.189,.033,'Black bronze',13,.136)
        for j in range(arms):
            with basis(m,ang=pi*2*j/arms):
                m.box((0,-.087,1.016),(.209,.021,1.217),'Black bronze',.008)
                for k in range(8):
                    v=.478+.151*k
                    m.box((0,-.109,v),(.172,.034,.139),'Ivory',.005,rotate(-.104,'x'))
                    m.box((0,-.131,v+.004),(.155,.023,.12),['London blue','Civic cream','Recess','Post red'][(j+k)%4],.002,rotate(-.104,'x'))
                    m.box((0,-.15,v-.024),(.156,.019,.048),['Red tiles','London blue','Post red','Ivory'][(j+k)%4])
                    for q,t in enumerate([.076,.061,.042,.068,.095,.073]):m.box(((q-2.5)*.019,-.161,v-.011+t*.5),(.014,.006,t*.63),'Dressed')
                    m.tube((-.101,-.169,v-.021),(.101,-.169,v-.021),.006,'Nickel',5)
                m.box((0,-.129,1.721),(.238,.042,.167),'Ivory',.014)
                cast(m,'LONDON',0,-.158,1.736,.215,.042,'Bordeaux',1,36,.011)
def sweatshirt(m,x,y,z,w,shade='Bordeaux'):
    with basis(m,x,y,z,scale=(w,w,w)):
        a=[(-.51,.44),(-.18,.597),(0.,.519),(.18,.597),(.51,.44),(.59,.151),(.36,.042),(.286,.18),(.302,-.56),(-.302,-.56),(-.286,.18),(-.36,.042),(-.59,.151)]
        profile_poly(m,a,0.,.047,shade)
        m.arc(0,-.013,.575,.166,.117,pi,pi*2,.016,'Ivory',12,6)
        m.box((0,-.016,.044),(.446,.025,.261),'Jack blue',.007)
        for a in (-.529,.529):m.box((0,-.031,.044),(.465,.006,.032),'Ivory',.002,rotate(a))
        for i,c in enumerate(['Ivory','Jack red']):
            m.box((0,-.041-.006*i,.045),(.437,.012,.095-i*.035),c)
            m.box((0,-.044-.006*i,.045),(.09-.033*i,.012,.254),c)
        cast(m,'LONDON',0,-.054,-.194,.473,.103,'Ivory',1,41,.014)
def busmodel(m,x,y,z,sz=1.):
    with basis(m,x,y,z,scale=(sz,sz,sz)):
        m.box((0,0,.082),(.228,.081,.122),'Post red',.011)
        for j in range(5):
            for k in range(2):m.box(((j-2)*.042,-.041,.064+.052*k),(.035,.007,.036),'Navy moquette',.002)
        for j in (-1,1):m.tube((j*.072,-.033,.025),(j*.072,-.046,.025),.024,'Black',11)
def shopwall(m,x,y,w,z=.317,level=4,kind=0):
    for k in range(level):
        t=z+.424*k
        m.box((x,y,t),(w,.267,.042),'Waxed wood',.007)
        m.box((x,y-.136,t),(.986*w,.025,.019),'Old gilt',.003)
        count=max(1,round(w/.151))
        if (k+kind)%3==1:
            count=max(1,round(w/.266))
            for j in range(count):busmodel(m,x+w*((j+.5)/count-.5),y-.049,t+.026,1.)
            continue
        for j in range(count):
            u=x+w*((j+.5)/count-.5)
            shade=['Jack blue','Ivory','Post red','Royal blue','Gilt','London blue'][(j+k+kind)%6]
            if (k+kind)%3==0:
                m.band(u,y,t+.102,.053,.151,shade,12,.061)
                m.arc(u+.055,y,t+.098,.035,.051,-pi/2,pi/2,.008,shade,9,5)
                m.band(u,y,t+.177,.057,.009,'Ivory',9)
            else:
                m.box((u,y,t+.156),(.122,.144,.241),shade,.007)
                m.box((u,y-.072,t+.202),(.076,.021,.031),'Opal',.003)
                m.box((u,y-.072,t+.082),(.091,.021,.061),'Bordeaux',.003)
def souvenirs(m,w,deep=4.32):
    room(m,w-.07,3.227,deep,'shop','Old oak.001',columns=False)
    for j in range(4):
        a=w*((j+.5)/4-.5)
        shopwall(m,a,deep-.311,w/4-.083,.395,5,j)
        sweatshirt(m,a,deep-.305,2.613,.718,['Royal blue','Bordeaux','London blue','Black'][j])
    for s in (-1,1):
        for j in range(3):
            with basis(m,s*(w*.5-.266),1.1+(deep-1.5)*j/3,0,-s*pi*.5):
                shopwall(m,0,0,(deep-1.697)/3,.432,4,j)
        for k in range(5):
            m.box((s*w*.263,.436+k*(deep-.85)*.223,3.004),(.298,.153,.086),'Interior light',.013)
        m.box((s*w*.276,.833,.324),(w*.203,.916,.571),'Walnut',.019)
        m.box((s*w*.276,.833,.61),(w*.213,.949,.044),'Old gilt',.007)
        shopwall(m,s*w*.276,.588,w*.209,.653,3,1 if s==1 else 0)
        for j in range(3):sweatshirt(m,s*w*.298,.994+.067*j,2.261,.69,['Post red','Jack blue','Black'][j])
        cardspindle(m,s*(w*.5-.41),.277,.073,1.031)
