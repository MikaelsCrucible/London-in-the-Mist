import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Northumberland Avenue / the curved Playhouse front, station stair and oak shelter.
Survey headings. Dates are observation dates, never assumed live trading data."""
from exterior import *
PARCH='Dressed';STONE='Portland';PAR='Paine';CHAMP='Old gilt';DARK='Black bronze'
R=13.793;CY=12.913
A0=radians(-54.25);A1=radians(19.494)
def bend(m,z,r,w,h,col,t0=A0,t1=A1,n=40,shade=0):
    for k in range(n):
        dt=(t1-t0)/n;t=t0+dt*(k+.5)
        with basis(m,r*sin(t),CY-r*cos(t),z,t):
            m.box((0,0,0),(2*(r+w*.5)*np.tan(dt*.5)+.003,w,h),col,min(.006,h*.054),shade=shade)
def opera(p,gone):
    strip(gone,[4728,4729,4730,4731],'Playhouse sweep')
    h=frame(4729);m=Surface();clip=Module();r=Random(1898)
    for b,t,color in [(-.402,.43,'Granite'),(.43,5.873,STONE),(5.873,13.967,'Bath'),(13.967,22.647,PARCH),(22.647,25.712,'Stone')]:
        bend(m,(b+t)*.5,R-.562,1.137,t-b,color,n=48,shade=.061)
    # Sculpted Portland render with returning corbel bands
    for z,g in [(.53,.47),(4.919,.72),(5.601,.85),(6.028,1.),(13.376,1.65),(14.31,1.11),(21.986,1.69),(22.628,1.95),(25.214,1.374)]:
        for u,d,b in [(-.188,.091,.138),(-.1,.206,.078),(-.042,.196,.066),(.05,.283,.099),(.129,.33,.068)]:
            bend(m,z+u*g,R+.48*d*g,d*g,b*g,PARCH,n=32,shade=.152 if u<-.03 else .016)
    for b,n in [(13.075,68),(21.67,71)]:
        for a in split((A0+A1)*.5,n,A1-A0):
            with basis(m,(R+.263)*sin(a),CY-(R+.263)*cos(a),b,a):m.box((0,0,0),(.121,.222,.239),PARCH,.011)
    dt=(A1-A0)/7
    for i in range(8):
        a=A0+i*dt
        with basis(m,R*sin(a),CY-R*cos(a),0,a):
            if i not in (3,4):
                carved(m,0,-.124,-.134,.417,.302,5.067,PARCH)
            # Stylised Ionic corbels and theatre masks
            for z in (12.43,20.648):
                with basis(m,0,-.2,z):
                    m.box((0,0,.263),(.399,.344,.317),PARCH,.034)
                    for s in [-1,1]:
                        thread(m,[(s*.369,-.184,.287),(s*.321,-.213,.092),(s*.212,-.229,-.127),(s*.087,-.23,-.242)],.055,PARCH,9)
                        loop(m,s*.367,-.208,.187,.117,.116,.057,PARCH,15,7)
                        sphere(m,s*.361,-.199,.189,.056,.084,.061,STONE)
                    sphere(m,0,-.209,-.075,.127,.162,.207,PARCH,12,7)
                    sphere(m,0,-.324,-.06,.029,.078,.067,PARCH)
                    for s in [-1,1]:m.band(.161*s,-.092,-.329,.049,.369,PARCH,8,.086)
            m.box((0,-.063,17.582),(.349,.225,6.104),PARCH,.009)
            for s in (-1,1):m.box((.159*s,-.174,17.671),(.062,.131,5.912),PARCH,.011)
            m.box((0,-.142,23.475),(.424,.52,1.32),PARCH,.015)
            drip(m,0,-.237,24.014,.576,PARCH,scale=.627)
    for i in range(7):
        a=A0+dt*(i+.5)
        with basis(m,R*sin(a),CY-R*cos(a),0,a):
            baluster(m,0,-.291,22.942,2.613,1.075,PARCH,8)
            m.box((0,.028,24.71),(2.363,.208,.712),'Slate',.005)
            # Recessed upper sashes with mullions in pools of thin reflected light.
            relief(m,0,-.037,15.231,1.46,4.406,r,2,PARCH,n=2,blinds=i in (1,4,5))
            drip(m,0,-.184,19.987,1.932,PARCH,True,.722)
            m.box((0,-.246,15.225),(1.853,.438,.148),PARCH,.008)
            relief(m,0,-.041,6.499,1.397,3.714,r,1,PARCH,tri=True,n=1)
            loop(m,0,-.24,11.982,.471,.481,.088,PARCH,28,8)
            loop(m,0,-.32,11.982,.375,.375,.027,PARCH,22,6)
            m.tube((0,-.028,11.982),(0,-.199,11.982),.411,'Stone',26)
            m.box((0,-.289,6.516),(1.828,.405,.178),PARCH,.019)
            if i==5:
                # A simple graphic on a dark blind, modelled locally
                m.box((0,-.297,8.247),(1.245,.012,3.097),JET)
                for s in (-1,1):thread(m,[(-.497,-.324,8.663),(0,-.324,8.661+s*.206),(.497,-.324,8.663)],.037,IV)
                loop(m,0,-.312,8.667,.139,.139,.046,IV)
            if i in (2,3,4):
                paneldoor(m,0,-.087,.139,2.074,3.512,'Black label',DARK)
                for u in (-.518,.518):
                    for v in [1.952,2.626]:
                        m.tube((u,-.176,v),(u,-.219,v),.122,CHAMP,24)
                        m.tube((u,-.22,v),(u,-.236,v),.099,'Plate • shop',24)
                m.box((0,-.141,3.957),(2.593,.316,.548),JET,.015)
                words(m,['THE','KIT KAT','CLUB'][i-2],0,-.311,3.935,1.362 if i!=3 else 2.01,.231,CHAMP,2)
            elif i in (1,5):
                m.box((0,-.065,1.595),(1.795,.111,2.829),PARCH,.019)
                paneldoor(m,0,-.146,.139,1.576,2.796,DARK,DARK,True)
                fan(m,0,-.16,3.057,1.773,.81,PARCH,PARCH,n=1)
                words(m,'BOX OFFICE' if i==5 else 'STAGE DOOR',0,-.266,3.34,1.023,.122,PAPER)
                for s in (-1,1):
                    m.box((s*1.069,-.204,1.766),(.309,.081,1.197),JET,.006)
                    words(m,'THEATRE',s*1.07,-.252,2.153,.273,.036,IV)
                    for row in range(5):m.box((s*1.069,-.253,1.973-row*.103),(.173,.008,.009),IV)
            else:
                m.box((0,-.091,1.87),(1.79,.203,2.895),'Stone',.019)
                rim(m,0,-.215,1.948,1.564,2.636,.123,.136,PARCH)
                m.box((0,-.292,1.892),(1.327,.142,2.342),JET,.007)
                words(m,'CABARET',0,-.377,2.397,1.117,.211,CHAMP,2)
                for j in [-1,1]:
                    thread(m,[(j*.489,-.374,.917),(j*.187,-.379,1.516),(j*.536,-.379,2.161)],.048,'Red cloth')
            m.box((0,-.069,.037),(2.608,.549,.144),'Granite',.007)
        with basis(clip,R*sin(a),CY-R*cos(a),0,a):
            clip.box((0,.366,1.286),(2.612,1.121,3.08),JET)
    t0=A0+dt*1.814;t1=A1-dt*1.814
    # Fine incandescent edge of the cantilever over the curved entrance
    for dz,d,w,b,c in [(0,1.047,2.419,.142,'Ivory'),(.114,1.038,2.44,.096,'Black bronze'),(-.061,2.212,.125,.114,CHAMP),(.187,2.207,.145,.063,CHAMP)]:
        bend(m,4.599+dz,R+d,w,b,c,t0,t1,32)
    for i,t in enumerate(np.linspace(t0,t1,57)):
        with basis(m,(R+2.23)*sin(t),CY-(R+2.23)*cos(t),4.638,t):
            sphere(m,0,-.072,-.048,.049,.057,.051,'Lamp globe',9,6)
            if not i%8:
                m.tube((0,0,.101),(0,2.213,1.563),.019,CHAMP,7)
                m.box((0,1.052,-.109),(.033,2.257,.074),CHAMP)
    for a in (t0+.116,t1-.116):
        x=(R+1.2)*sin(a);y=CY-(R+1.2)*cos(a)
        warm(p,h,x,y,4.31,(x-sin(a),y+cos(a),1.946),95,76)
    # Inner face next to the Charing Cross access and return
    for ix in (4730,4731):
        q=frame(ix)
        v=Surface()
        v.box((0,-.072,12.987),(q.w+.044,.227,26.32),PARCH,.011)
        for iz in (4.94,6.021,13.414,14.298,22.48,25.2):cornice(v,0,-.185,iz,q.w,PARCH,iz in [13.414,22.48],.88)
        for tx in split(0,3 if ix==4730 else 1,q.w):
            for z in [6.525,15.226]:relief(v,tx,-.182,z,1.388,3.77,r,2,PARCH,tri=z<9,n=2)
        q.add(p,v,'Blocks')
    h.add(p,m,'Blocks')
    collision(p,clip,h.p,h.a,h.name)
    return h
def stair(p,gone):
    ids=[3605,3606,3607,3608,3609,3610]
    strip(gone,ids,'Embankment Place stair')
    h=frame(3608)
    m=Surface()
    for i in ids:
        q=frame(i)
        with basis(m,*h.local(q.p),ang=q.a-h.a):
            m.box((0,-.02,5.35),(q.w+.055,.17,11.36),'Stone',.011,shade=.082)
            for c in range(1,21):
                m.box((0,-.114,c*.521),(q.w,.04,.015),'Granite')
            if i in (3605,3609,3610):
                cornice(m,0,-.113,5.018,q.w,'Dressed',False,1.293)
                for j in range(3):m.box((0,-.124,j*1.284+.701),(q.w,.043,.63),'Black bronze')
                for u in split(0,3,q.w):
                    m.box((u,-.125,7.94),(.781,.078,2.433),'Dressed')
                    rim(m,u,-.184,7.96,.858,2.544,.073,.133,PARCH)
    m.box((0,-.267,2.052),(4.125,.259,4.377),JET)
    fan(m,0,-.385,4.213,4.073,1.876,'Stone','Black bronze',JET,1)
    for x in np.linspace(-1.832,1.832,7):
        high=np.sqrt(1-(x/2.04)**2)*1.86
        m.box((x,-.445,4.209+high*.5),(.061,.209,high),DARK)
    m.box((0,-.492,3.652),(4.351,.246,.611),'Tube',.014)
    words(m,'Charing Cross Station',0,-.624,3.697,3.014,.217,IV)
    for u in np.linspace(-1.962,1.962,25):
        m.band(u,-.511,2.038,.019,2.266,DARK,7)
    for b in [1.057,2.423,3.067]:
        m.box((0,-.517,b),(4.16,.055,.051),DARK,.007)
    for s in [-1,1]:
        carved(m,s*2.291,-.279,-.16,.406,.44,4.489,'Stone')
    for i in range(6):
        m.box((0,-.566-.3*i,.496-.099*i),(3.978,.344,1.104-.204*i),'Granite',.014)
        m.box((0,-.716-.3*i,1.056-.201*i),(3.966,.079,.032),'Limestone grey',.004)
    for u in (-2.031,2.031):
        for j in range(4):
            m.band(u,-.597-.512*j,1.34-.299*j,.032,.976,'Nickel',9)
        for b in (1.29,1.869):
            m.tube((u,-.489,b),(u,-2.421,b-1.086),.032,'Nickel',9)
    # Elliptical landing and its slim frame
    for z,hg,r,col in [(6.461,.364,3.265,'Paine'),(6.686,.084,3.355,'Nickel'),(7.977,.08,3.286,'Nickel'),(10.666,.337,3.44,'Paine'),(10.881,.119,3.455,'Nickel')]:
        with basis(m,-.54,.575,z,scale=(1,.62,1)):
            if z==7.977:
                pts=[(r*cos(t),r*sin(t),0)for t in np.linspace(-pi,0,37)]
                thread(m,pts,.057,col,9)
            else:m.band(0,0,0,r,hg,col,46)
    for a,b in zip(np.linspace(-pi,0,13)[:-1],np.linspace(-pi,0,13)[1:]):
        x,y=3.228*cos(a)-.54,.575+1.972*sin(a)
        u,v=3.228*cos(b)-.54,.575+1.972*sin(b)
        m.band(x,y,7.375,.046,1.266,'Nickel',9)
        for z1,z2 in [(6.819,7.85),(7.85,6.819)]:m.tube((x,y,z1),(u,v,z2),.023,'Nickel',7)
    h.add(p,m,'Blocks')
    clip=Module();clip.box((0,-1.126,.19),(4.079,2.244,1.683),JET)
    collision(p,clip,h.p,h.a,h.name)
    return h
CAB='English green';RAIL='West End door green';BRIGHT='Terrace green'
def garland(m,u,y,z,w):
    with basis(m,u,y,z,scale=(w,1.,1.)):
        m.box((0,.023,0),(.933,.052,.379),DARK,.006)
        for s in [-1,1]:
            thread(m,[(s*.11,-.032,-.094),(s*.194,-.041,-.129),(s*.329,-.025,-.109),(s*.393,-.037,.026),(s*.419,-.033,.161)],.021,BRIGHT,7)
            for i in range(4):sphere(m,s*(.221+.046*i),-.042,-.114+.048*i,.043,.017,.021,CAB,7,4)
        words(m,'CSM',0,-.064,.057,.616,.141,BRIGHT,2)
def shelter(p,gone):
    h=frame(3559);m=Surface()
    strip(gone,[3559,3560,3561,3562],'Northumberland Avenue cab shelter',STYLE+('Fascia','Gooseneck','Apron /','DisplayLight'))
    # Keep the original galley visible through the public opening
    for f in [0,1,2,3]:
        w=5.304 if f%2==0 else 3.749
        n=7 if f%2==0 else 3
        a=pi*.5*f
        with basis(m,0.,1.635,0.,a):
            with basis(m,0.,-1.879 if f%2==0 else -2.652,0):
                m.box((0.,-.003,.144),(w+.085,.391,.327),'Black bronze',.016)
                for b in [.369,1.211,2.496,3.119,3.29]:
                    m.box((0,-.056,b),(w+.121,.171,.116),RAIL,.009)
                for u in np.linspace(-w*.5,w*.5,n+1):
                    m.box((u,-.048,1.843),(.103,.176,3.061),CAB,.009)
                    m.box((u,-.096,2.979),(.131,.169,.131),BRIGHT,.008)
                for j,u in enumerate(split(0,n,w)):
                    width=w/n-.058
                    slat(m,u,-.022,.399,width,.796,CAB,.054,.052)
                    slat(m,u,-.022,2.561,width,.501,CAB,.036,.052)
                    if (f%2==0 and j%2==0) or (f%2==1 and j!=1):garland(m,u,-.079,2.784,width*.974)
                    if f==2 and j==3:
                        paneldoor(m,u,-.16,.22,width,2.326,RAIL,BRIGHT,True,False)
                        m.box((u,-.355,.167),(width+.261,.427,.277),CAB,.029)
                    elif (f%2==0 and j%2==1) or (f%2==1 and j==1):
                        rim(m,u,-.067,1.874,width+.053,1.361,.078,.152,CAB)
                        if f==3:
                            m.box((u,.049,1.846),(width,.054,1.26),'Black label')
                            m.box((u,-.166,1.246),(width+.164,.579,.079),TEAK,.01)
                            for k in [-1,1]:
                                m.band(u+.388*k,-.145,1.369,.054,.161,PAPER,12)
                                m.band(u+.388*k,-.145,1.425,.056,.042,'Red cloth',12)
                            words(m,'TEA     COFFEE',u,-.014,2.241,width*.802,.084,IV)
                            continue
                        if f!=0:m.panel(u,-.051,1.864,width-.07,1.21,'Window',1646+j)
                        pane(m,u,-.102,1.854,width-.07,1.209)
                        for side in [-1,1]:m.box((u,-.116,1.907+side*.209),(width-.083,.053,.041),CAB)
                        m.box((u,-.113,1.877),(.033,.041,1.261),CAB,.006)
                    else:
                        slat(m,u,-.065,1.189,width,1.325,CAB,.054,.072)
                m.box((0,-.076,3.291),(w+.426,.386,.146),RAIL,.011)
                for u in np.arange(-w*.5+.089,w*.5,.229):
                    m.box((u,-.102,3.212),(.065,.434,.116),CAB,.009,rotate(.186,'x'))
                for u in ([0] if f%2 else [-1.466,1.466]):
                    triangle(m,u,-.231,3.393,1.08,.629,CAB,.121,.063)
                    loop(m,u,-.291,3.616,.154,.151,.024,BRIGHT,16)
                    sphere(m,u,-.219,4.134,.044,.046,.074,CHAMP)
    # Half hips, raised birdsmouth ridge and an open louvred lantern
    with basis(m,0,1.635,3.346):
        for s in (-1,1):
            points=[(-2.908,s*2.142,0),(2.908,s*2.142,0),(2.019,0,.801),(-2.019,0,.801)]
            f=np.array([[0,1,2],[0,2,3]],'i')
            m.poly(points,f if s<0 else f[:,::-1],CAB)
            m.poly([(2.908*s,-2.142,0),(2.908*s,2.142,0),(2.019*s,0,.801)],np.array([[0,1,2]if s>0 else[2,1,0]],'i'),CAB)
            for u in np.linspace(-2.874,2.874,27):
                m.tube((u,s*2.135,.019),(u*.695,0,.817),.012,RAIL,6)
            m.box((0,2.146*s,0),(5.856,.099,.126),RAIL,.004)
            m.tube((2.908*s,-2.142,0),(2.908*s,2.142,0),.067,RAIL,8)
            for side in [-1,1]:
                m.tube((s*2.908,side*2.142,.0),(s*2.019,0,.814),.045,RAIL,9)
        m.tube((-2.074,0,.807),(2.074,0,.807),.057,RAIL,9)
        for u in (0.,-1.112,1.112):
            d=.799 if not u else .421
            b=1.46 if not u else 1.202
            m.box((u,0,.826),(d,d,.691),DARK)
            for j in range(8 if not u else 6):
                m.box((u,.0,.713+j*.087),(d+.047,d+.047,.048),CAB,.008)
            for x in [-1,1]:
                for y in [-1,1]:m.box((u+x*d*.493,y*d*.493,(b+.577)*.5),(.043,.043,b-.577),RAIL,.004)
            m.box((u,0,b),(d+.127,d+.127,.103),RAIL,.008)
            v=[(u+x*(d+.145)*.5,y*(d+.145)*.5,b)for x,y in[(-1,-1),(1,-1),(1,1),(-1,1)]]+[(u,0,b+.36)]
            m.poly(v,np.array([[k,(k+1)%4,4]for k in range(4)],'i'),BRIGHT)
            m.band(u,0,b+.404,.036,.131,CHAMP,8,.022)
            sphere(m,u,0,b+.508,.047,.047,.069,CHAMP)
    h.add(p,m,'Blocks')
    # OSM node is 1.757 m from the offset original generated tree position.
    n=3079333098
    from registry import REG
    xy=next(xy for key,t,*xy in read(REG)['nodes']if key==n)
    records=[]
    for a,c,t,v,ll in placed(h,[2.898,1.616,-.171],[2.997,1.706,.131]):
        if a['tier']!='Foliage' or 'Platanus' not in ll[0]:continue
        dst=[round(xy[1]*100,3),round(xy[0]*100,3),*t[2:]]
        records.append(dict(actor=a['label'],mesh=c['mesh'],transform=t,destination=dst,tree=n,reason='Northumberland Avenue plane'))
    assert len(records)==2
    gone+=records
    return h
def run():
    p=Package('Playhouse',['https://historicengland.org.uk/listing/the-list/list-entry/1462592','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5067601%2C-0.1230974&heading=307','June 2026 Street View public elevation and July 2024 canopy. No imagery or facade textures copied.'])
    gone=[];th=opera(p,gone);st=stair(p,gone);cb=shelter(p,gone)
    p.notes=['Curved seven-bay stucco front, crew door and box office, circular stair, oak-panelled cab shelter. Original surveyed roof masses retained under the visible finish.']
    shots=[]
    for h,eye,to in [(th,(-3,-28.7,1.66),(-3,0,10.45)),(th,(-2.87,-9.61,1.64),(-2.86,0,3.72)),(th,(10.268,-17.724,1.638),(1.77,0,6.77)),(th,(1.376,-5.89,1.62),(.293,-.55,1.924)),(st,(3.21,-10.75,1.61),(-1,0,4.611)),(cb,(-4.6,-7.521,1.664),(0,0,2.044)),(cb,(-7.11,2.674,1.644),(0,2.6,1.806)),(cb,(4.181,8.676,1.62),(0,3.4,1.671))]:
        shots.append(h.view(3480+len(shots),eye,to,77.))
    csv_view(shots+[list([4,v[1]+10,*v[2:]])for v in shots[:4]],'AvenueView')
    keep(p,gone)
if __name__=='__main__':run()
