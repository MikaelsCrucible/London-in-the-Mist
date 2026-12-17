"""The east parade on Whitehall. Individual measured shopfronts.
Coordinates below are from footprint and dividing-wall survey in metres.
Secondary dimensions/ornament and floor layout are estimates based on dated
public views. Cabinet contents are representative, not a business inventory.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from equipment import *
NH='https://historicengland.org.uk/listing/the-list/list-entry/'
def surface(m,l,r,z,h,mat,y=-.054,depth=.163):
    slab(m,l,r,y,z,h,mat,depth,.004)
def stone_foil(m,x,y,z,r,mat,points=4):
    m.arc(x,y,z,r,r,0,pi*2,.023,mat,34,7)
    for j in range(points):
        a=j*pi*2/points
        u=x+r*cos(a)*.475;v=z+r*sin(a)*.475
        m.arc(u,y-.011,v,r*.332,r*.332,a-2.35,a+2.35,.021,mat,14,6)
        m.tube((x,y,z),(x+r*.807*cos(a+pi/points),y,z+r*.807*sin(a+pi/points)),.014,mat,7)
    m.tube((x,y,z),(x,y-.064,z),r*.167,mat,12,r*.096)
def volute(m,x,y,z,rad,material='Lime'):
    for s in (-1,1):
        p=[]
        for k in range(26):
            r=rad*(1.-k*.0317);a=k*.342
            p.append((x+s*(rad*1.32+r*cos(a)),y-.009*k/25,z+r*sin(a)))
        relief(m,p,rad*.138,material,8)
        m.tube((x+s*rad*1.32,y+.145,z),(x+s*rad*1.32,y+.006,z),rad*.967,material,17,rad*.841)
    m.box((x,y+.074,z),(rad*3.246,.201,rad*1.216),material,.018)
    m.box((x,y+.091,z+rad*1.056),(rad*4.74,.295,rad*.367),material,.013)
def bay3(m,x,z,w,h,d,material,colour='Cill white',paint='Stone sash',single=True):
    # Canted three-light sash with an actual return on each cheek.
    s=.266*w;mid=w-2*s;run=math.hypot(s,d)
    m.box((x,-.123-d*.43,z),(mid,.22+.86*d,h),material,.02)
    gridwindow(m,x,-.274-d,z,mid-.123,h-.238,colour,material,'sash',1 if single else 2,2,.181,.043,head=False)
    for a in (-1,1):
        with basis(m,x+a*(mid+s)*.5,-.17-d*.50,z,a*math.atan2(d,s)):
            m.box((0,.119,0),(run,.225,h),material,.012)
            gridwindow(m,0,-.135,0,run-.152,h-.238,colour,material,'sash',1,2,.215,.043,head=False)
    for s0 in (-1,1):
        m.box((x,-.135-d*.47,z+s0*(h*.5+.097)),(w+.066,.355+d,.215),paint,.018)
        mould(m,x-w*.508,x+w*.508,-d-.24,z+s0*(h*.5+.121),material,.45)
def pendant_sign(m,x,y,z,w,h,paint,tone,legend,face=2,secondary='',crest=False):
    m.box((x,y,z),(.113,.088,.772),'Tarred iron',.016)
    m.tube((x,y,z+.187),(x,y-w-.279,z+.187),.021,'Tarred iron',10)
    m.tube((x,y,z-.222),(x,y-.521,z+.187),.016,'Tarred iron',9)
    with basis(m,x,y-w*.5-.195,z,pi/2):
        for u in (-w*.405,w*.405):m.band(u,0,.081,.008,.213,'Bronze',8)
        m.box((0,0,-h*.5),(w,.071,h),paint,.013)
        for a in (0,pi):
            with basis(m,ang=a):
                m.frame(0,-.038,-h*.5,w-.005,h-.005,.031,.031,'Tarred iron',.007)
                m.frame(0,-.051,-h*.5,w-.084,h-.084,.009,.023,'Old gilt',.002)
                cast(m,legend,0,-.069,-h*(.761 if crest else .521),w*.841,h*.138,tone,face,24,.016)
                if secondary:cast(m,secondary,0,-.071,-h*.171,w*.836,h*.097,tone,0,29,.016)
                if crest:
                    stone_foil(m,0,-.061,-h*.431,min(w*.211,h*.149),'Old gilt',5)
def colour_lights(m,x,y,z,w,h,cols,rows,dark=False):
    # Diamond highlights and glazing cames, behind the larger fixed transoms.
    glass(m,x,y+.03,z,w,h)
    m.frame(x,y,z,w+.018,h+.04,.062,.117,'Walnut'if dark else 'Old oak',.009)
    grille(m,x,y-.018,z,w,h,cols,rows,'Walnut'if dark else 'Old oak',.053,False,.093)
    grille(m,x,y+.014,z,w,h,cols*3,rows*3,'Bronze',.01)
    for j in range(cols):
        m.box((x+w*((j+.5)/cols-.5),y+.004,z+h*.291),(.052,.012,.052),'Old gilt',.004,rotate(pi/4))
from bill_of_fare import page as menu_frame
def silver_cross(w):
    m=Module()
    # OSM 547522392 has four consecutive frontage segments, whose real
    # joints remain despite the single simplified Blender prism.
    a,b,c=np.array([4.146,8.119,11.646])*w/15.504
    color='Bar tiles';ep='Tarred iron';gilt='Old gilt'
    with basis(m,w*.5):
        room(m,w-.142,4.151,4.786,'pub','Walnut')
    for k,(x0,x1,n) in enumerate([(0,a,25),(c,w,33)]):
        mid=(x0+x1)*.5;wide=x1-x0
        height=5.485 if not k else 5.391
        di=1.587 if not k else 1.692
        # Inset double entrance flanked by hot-house display panes.
        for sign in (-1,1):
            u=mid+sign*(di*.5+.031)
            jamb(m,u,-.181,0,.13,2.693,.188,ep)
            l=mid+di*.5+.091 if sign>0 else x0+.211
            r=x1-.211 if sign>0 else mid-di*.5-.091
            bay(m,(l+r)*.5,-.192,.012,r-l,2.518,color,.671,2,4,metal='Bronze')
            menu_frame(m,(l+r)*.5,-.277,1.852,min(r-l-.025,.613),.652,0,'silver' if k and sign>0 else 'cask')
            m.box((u,-.136,1.426),(.139,.228,.554),color,.011)
            m.box((u,.194,1.269),(.097,.587,2.539),'Old oak',.009)
        door(m,mid,.224,.052,di,2.468,'Walnut','Old gilt',1,2,3,1,.782,True)
        m.box((mid,.017,.028),(di+.148,.686,.063),'Scott granite',.014)
        shield(m,mid,-.212,2.859,di+.171,.589,'Black',ep,ep)
        cast(m,'Nº '+str(n),mid,-.267,2.862,di*.814,.319,'Ivory',5,89,.021)
        for scale in (-1,1):
            dx=(wide-di-.544)*.494
            xx=mid+scale*(di*.5+.121+dx*.5)
            colour_lights(m,xx,-.171,2.855,dx,.538,2,1)
        colour_lights(m,mid,-.178,3.691,wide-.36,1.077,3 if k else 4,1)
        for v in (2.547,3.139,4.242):
            m.box((mid,-.206,v),(wide-.096,.173,.097),ep,.012)
            m.box((mid,-.255,v+.066),(wide-.105,.089,.016),'Bronze',.004)
        shield(m,mid,-.237,4.735,wide-.168,.953,ep if k else color,ep,'Bronze',.057)
        cast(m,'SILVER CROSS',mid,-.309,4.711,wide*.737,.372,'Opal' if k else 'Dressed',5,45,.032)
        mould(m,x0+.057,x1-.057,-.129,5.261,ep,.877)
        for j in (-1,0,1):banner_lamp(m,mid+j*wide*.283,-.319,5.113,'Tarred iron')
        for sign in (-1,1):
            u=mid+sign*(wide*.5-.126)
            jamb(m,u,-.196,0,.213,5.297,.307,ep,ep,1)
            for z in [4.419,5.084]:
                m.box((u,-.408,z),(.253,.215,.258),ep,.015,rotate(.7854))
                m.tube((u,-.427,z-.257),(u,-.455,z-.257),.068,'Black bronze',11,.051)
            lamp(m,u,-.412,2.902,1)
            if k and sign<0:menu_frame(m,u,-.481,2.265,.29,.547,1)
        bouquet(m,mid,-.287,5.455,wide*.798,'Ivory')
    for j,(l,r)in enumerate(((a,b),(b,c))):
        count=4
        for k in range(count):
            pitch=(r-l-.076)/count;u=l+.038+pitch*(k+.5)
            bay(m,u,-.173,.017,pitch,3.136,color,.741,2,3,.562,False,'Old gilt')
        jamb(m,l+.047,-.134,0,.112,3.22,.202,color)
        for k in (0,2,4):
            u=l+.043+(r-l-.086)*k/count
            m.box((u,-.235,1.529),(.082,.124,3.034),ep,.009)
        centre=(l+r)*.5
        basket(m,centre,-.661,2.367,.527,'Old gilt')
        lamp(m,centre-.82,-.206,2.823,1)
        table(m,centre-.598,.974,.061,.396,2,'Old oak')
        table(m,centre+.94,.924,.061,.374,2,'Walnut')
        pendant(m,centre,.682,2.436,3.97,.134)
        pendant(m,centre+1.327,1.321,2.354,3.95,.123)
    u=(a+c)*.5
    shield(m,u,-.239,3.641,c-a,.987,color,ep,ep,.041)
    mould(m,a,c,-.116,4.155,ep,.61)
    cast(m,'SILVER CROSS',u,-.309,3.681,4.971,.414,'Ivory',5,61,.026)
    for j in (-1,0,1):banner_lamp(m,u+j*1.81,-.322,4.043)
    menu_frame(m,b,-.313,1.736,.351,1.264)
    bouquet(m,u,-.29,4.341,c-a-.233,'Ivory')
    pendant_sign(m,a-.417,-.373,4.592,.86,1.431,'Porcelain',ep,'SILVER CROSS',5,'GREENE KING',True)
    for j in (0,w):basket(m,j+(.226 if j==0 else -.226),-.663,2.557,.512,'Ivory')
    # Occupied, panelled room, counter, tap handles and glasses. Reconstruct
    # through-window depth, not the unobserved full interior plan.
    public_bar(m,w*.461,3.04,w*.549,3.8,False,6)
    for u0 in np.linspace(1.41,w-1.41,5):
        drinkwall(m,u0,4.424,2.471,1.1,3)
        pendant(m,u0,3.101,2.739,4.04,.171)
    # Stepped slate mansard. Copper edge flashing, vertical drips, four
    # dormer boxes, ridge seam and separate red-brick gable shoulder.
    for l,r,bt,top,run,dist in ((0.,a,14.522,19.457,2.491,8.986),(a,b,15.374,19.632,1.967,8.866),(b,c,16.213,19.488,1.738,8.875),(c,w-.153,15.763,17.129,2.113,9.101)):
        dx=r-l;cx=(l+r)*.5
        # profile in yz, extruded towards the right
        with basis(m,l,0,0,pi*.5):
            profile_poly(m,[(.021,bt-.214),(run,top),(dist,top),(dist,13.438),(.021,13.439)],-dx,dx,'Roof lead')
        m.tube((l,run,top+.035),(r,run,top+.035),.054,'Dull lead',10)
        for u in np.linspace(l+.07,r-.07,max(3,int(dx/.409))):
            m.tube((u,-.037,bt-.134),(u,run-.038,top+.055),.017,'Dull lead',8)
        for s0 in np.arange(.23,1.,.078):
            yy=run*s0-.005
            m.tube((l,yy,bt-.214+(top-bt+.214)*s0+.015),(r,yy,bt-.214+(top-bt+.214)*s0+.015),.009,'Slate',6)
    # 25. Portland stone, paired Ionic pilasters, canted bay, broken pediment.
    x=a*.5;stone='Ashlar';key='Lime'
    surface(m,.0,a,5.18,14.64,stone)
    for sg in (-1,1):
        xx=x+sg*(a*.5-.346)
        jamb(m,xx,-.186,5.41,.512,6.475,.269,stone,key,2)
        volute(m,xx,-.481,11.762,.134,stone)
    bay3(m,x,7.196,2.099,2.813,.266,stone,'Cill white',stone)
    gridwindow(m,x,-.283,10.342,1.364,2.246,'Stone sash',stone,'sash',1,2)
    mould(m,.022,a-.021,-.131,12.182,stone,1.236)
    surface(m,x-1.013,x+1.013,12.252,14.565,'Ashlar',-.219,.211)
    gridwindow(m,x,-.351,13.473,1.39,1.692,'Cill white',key,'sash',1,2)
    for sign in (-1,1):
        pts=[]
        for i0 in np.linspace(.0,.952,14):
            pts.append((x+sign*(a*.495-i0),-.503,12.28+.66*i0-.162*i0*i0))
        relief(m,pts,.106,stone,11)
    pediment(m,x,-.342,14.521,2.469,.589,stone,.241)
    for left,right,top in [(0,a,16.488),(b,c,17.846)]:
        xx=(left+right)*.5
        m.box((xx,.991,top),(right-left-.54,2.457,2.307),'Roof lead',.021)
        gridwindow(m,xx,-.349,top,right-left-1.025,1.782,'Cill white','Roof lead','sash',2,2)
        m.box((xx,.914,top+1.202),(right-left-.42,2.87,.133),'Dull lead',.013)
    # 27. Stock brick, a tall pair of first-floor sashes and a shallow arch.
    u=.5*(a+b)
    surface(m,a,b,4.13,12.307,'Stock')
    surface(m,a,b,12.307,15.427,'Lime')
    for z0 in (9.848,15.385):mould(m,a,b,-.103,z0,'Portland',.902)
    for sg in (-1,1):
        gridwindow(m,u+sg*.449,-.276,5.886,.655,2.862,'Cill white','Dressed','sash',1,2)
    pediment(m,u,-.289,7.466,1.998,.31,'Portland')
    for top,hh in [(8.873,1.672),(11.231,1.812),(13.856,1.923)]:
        gridwindow(m,u,-.253,top,1.397,hh,'Cill white','Portland','sash',2,2,head=top<9.322)
    lintel_arch(m,u,-.272,12.103,1.51,.296,'Portland',.175)
    m.box((u,.446,16.118),(1.597,1.233,1.649),'Roof lead',.015)
    gridwindow(m,u,-.232,16.263,1.441,1.151,'Cill white','Roof lead','fixed',3,1,head=False)
    lintel_arch(m,u,-.248,16.864,1.496,.263,'Dull lead',.147)
    # 29. Two storeys of pale canted stone oriels, above these flat triples.
    u=(b+c)*.5;surface(m,b,c,4.125,16.394,'Portland')
    for sg in (-1,1):
        uu=u+sg*((c-b)*.5-.147)
        m.band(uu,-.146,10.443,.124,11.84,'Lime',14)
        for z in (4.835,7.334,10.548,13.498,16.07):
            m.band(uu,-.146,z,.183,.117,'Stone sash',12,.146)
    for z0 in (5.917,8.958):bay3(m,u,z0,(c-b)*.743,2.41,.489,'Portland')
    for z0 in (11.923,14.837):
        for j in (-1,0,1):gridwindow(m,u+j*.912,-.29,z0,.684,2.18,'Cill white','Portland','sash',1,2,.205,.042,sill=.075,head=False)
    for z0 in [4.47,7.353,10.417,13.471,16.279]:mould(m,b,c,-.273 if z0>10.8 else -.635,z0,'Portland',.666,'Stone sash')
    for j in range(13):m.box((b+.211+(c-b-.422)*j/12,-.329,16.032),(.127,.229,.258),'Lime',.014)
    # 33. Deep red terracotta. Three groups of four lights and roundels.
    u=(c+w)*.5;dx=w-c
    surface(m,c,w,5.222,15.86,'Brick red')
    paint='Oxblood'
    for zz in (6.935,10.242,13.541):
        gridwindow(m,u,-.294,zz,dx-.829,2.183,paint,'Brick red','transom',4,2,.211,.073,sill=.11,head=False)
        mould(m,c,w,-.146,zz-1.23,paint,.653)
        m.box((u,-.151,zz+1.328),(dx-.613,.137,.218),'Brick red',.014)
    for sg in (-1,1):
        jamb(m,u+sg*(dx*.5-.147),-.189,5.33,.269,10.366,.24,'Brick red',paint,0)
        for z0 in (5.96,8.66,9.215,12.03,12.514,15.679):m.box((u+sg*(dx*.5-.148),-.241,z0),(.349,.272,.107),paint,.013)
    mould(m,c,w,-.185,15.822,'Oxblood',.953)
    for j in range(4):stone_foil(m,u+(j-1.5)*dx*.191,-.298,15.207,.327,'Old oak.001')
    surface(m,u-1.021,u+1.021,15.667,17.868,'Brick red',-.18,.336)
    for sign in (-1,1):
        gridwindow(m,u+.439*sign,-.407,16.822,.647,1.631,'Cill white','Oxblood','fixed',1,1,head=False)
        stone_foil(m,u+(dx*.5-.384)*sign,-.294,16.29,.325,paint)
    pediment(m,u,-.393,17.846,2.329,1.332,'Brick red',.631)
    stone_foil(m,u,-.499,18.315,.47,'Old oak.001',4)
    return m
def lantern(m,x,y,z):
    # Two projecting tapered square Victorian lanterns on scrolled braces.
    with basis(m,x,y,z):
        m.box((0,-.083,.347),(.067,.152,.62),'Tarred iron',.007)
        m.tube((0,-.143,.621),(0,-.767,.607),.023,'Tarred iron',10)
        with basis(m,ang=pi/2):
            m.arc(-.378,0,.399,.219,.21,.36,pi*2+.02,.013,'Tarred iron',21)
            m.arc(-.715,0,.36,.135,.233,-.341,pi*1.634,.015,'Tarred iron',19)
        m.band(0,-.784,.261,.017,.684,'Bronze',10)
        m.band(0,-.784,.019,.047,.117,'Old gilt',13,.101)
        m.band(0,-.784,-.083,.286,.106,'Old gilt',4,.132)
        m.band(0,-.784,-.328,.074,.434,'Lamp globe',4,.275)
        for a in np.arange(4)*pi*.5:
            m.tube((.071*cos(a),-.784+.071*sin(a),-.544),(.285*cos(a),-.784+.285*sin(a),-.121),.017,'Old gilt',8)
        m.band(0,-.784,-.121,.305,.043,'Old gilt',4)
        m.band(0,-.784,-.531,.094,.044,'Old gilt',4)
        m.band(0,-.784,-.588,.038,.089,'Old gilt',9,.051)
def shade_crest(m,x,y,z,r):
    for j in range(9):
        a=(j-4)*.284
        with basis(m,x,y,z,-a,'y'):
            for dx in (-1,1):
                m.arc(dx*.079*r,0,.588*r,.097*r,.41*r,-.81,pi*1.454,.009,'Old gilt',11,6)
    m.band(x,y,z,.129*r,.137*r,'Old gilt',9)
def old_shades(w):
    m=Module();cx=w*.5
    # The return at far right is visibly numbered 39. It is a separate
    # paneled door, not a third window and not a second pub.
    a=1.449;b=3.444
    wood='Walnut';bronze='Bronze'
    with basis(m,cx+.093):
        room(m,w-.27,3.932,5.83,'pub',wood)
    # The recessed lobby, glazed side screen, mosaic threshold and a
    # second door are seen in the 2021 and 2022 sources.
    lx,rx=.197,a-.047
    m.box(((lx+rx)*.5,.389,.026),(rx-lx+ .032,1.24,.099),'Stone',.009)
    for j in range(12):
        for k in range(11):
            pw=(rx-lx-.04)/11
            m.box((lx+.019+pw*(k+.5),-.182+.101*j,.083),(pw-.005,.095,.013),'Dressed' if (j+k)%2 else 'Bronze',.003)
    for side in (lx,rx):
        m.box((side,.431,1.149),(.078,1.235,2.261),wood,.012)
        with basis(m,side+(.05 if side==lx else -.05),.403,.078,(-1 if side==rx else 1)*pi*.5):
            bay(m,0,.0,0,1.141,2.157,wood,.826,2,2)
    door(m,(lx+rx)*.5,.941,.088,rx-lx,2.235,wood,'Old gilt',1,2,3,1,.743)
    m.box(((lx+rx)*.5,.428,2.351),(rx-lx,1.201,.107),wood,.009)
    lintel_arch(m,(lx+rx)*.5,-.212,2.274,rx-lx,.153,wood,.211,size=.081)
    # Narrow timber panels on number 39.
    u=(w-.182+b)*.5;ww=w-.182-b
    m.box((u,-.023,1.206),(ww,.111,2.44),'Old oak.001',.012)
    for j in range(4):
        for k in range(4):
            pw=(ww-.135)/4;h=.562
            fielded(m,u+pw*(j-1.5),-.108,.34+.567*k,pw-.017,h-.027,wood,'Old oak.001')
    m.frame(u,-.094,1.236,ww,2.454,.086,.103,wood,.01)
    pull(m,b+.127,-.166,1.131,'Black bronze',.444)
    shield(m,u+.261,-.142,2.072,.241,.115,'Black','Walnut','Old gilt',.019)
    cast(m,'39',u+.261,-.196,2.072,.191,.086,'Ivory',0,94,.012)
    m.box((u+.374,-.133,1.055),(.141,.019,.298),'Black',.004)
    m.box((u+.374,-.159,1.098),(.053,.014,.086),'Bronze',.004)
    lintel_arch(m,u,-.206,2.266,ww-.074,.155,wood,.204,size=.096)
    # Central publican's plate, separate brass sill, glazed logo, two
    # leaded upper rows, and the black stall-riser with gilt lining.
    mid=(a+b)*.5;ww=b-a
    shield(m,mid,-.147,.474,ww+.019,.946,'Black',wood,'Old gilt',.056)
    for j,(q,t,h,ff) in enumerate(((.804,'The Old Shades',.103,4),(.652,'PURVEYORS OF REAL ALE',.088,2),(.509,'FINE WINES AND EXQUISITE SPIRITS',.093,2),(.314,'Food Served until late',.112,6))):
        cast(m,t,mid,-.192,q,ww-.192,h,'Dressed',ff,19,.008)
    for z in (.168,.855):
        m.box((mid,-.195,z),(ww-.236,.009,.01),'Old gilt',.003)
    m.box((mid,-.246,.996),(ww+.129,.258,.154),'Old gilt',.011)
    m.box((mid,-.399,1.034),(ww+.14,.062,.029),'New gilt',.005)
    glass(m,mid,-.071,1.754,ww,1.349)
    cast(m,'The Old Shades',mid,-.094,2.009,ww*.828,.248,'Opal',4,14,.009)
    shade_crest(m,mid,-.092,1.516,.329)
    for x in (a,b):
        jamb(m,x,-.133,0.,.106,2.522,.205,wood,bronze,0)
        for v in (.982,2.185,2.319):
            m.band(x,-.245,v,.083,.056,'Bronze',9,.062)
    colour_lights(m,cx,-.109,3.181,w-.376,1.422,9,2,True)
    m.box((cx,-.113,2.437),(w-.329,.271,.114),wood,.012)
    m.box((cx,-.099,3.925),(w-.213,.188,.115),wood,.015)
    for s in (-1,1):
        x=cx+s*(cx-.103)
        jamb(m,x,-.153,0,.175,3.947,.301,'Scott granite','Scott granite')
        volute(m,x,-.33,3.659,.064,'Lime')
        lantern(m,x-s*.153,-.186,3.642)
        for dx in (-1,1):
            m.box((x+.059*dx,-.323,1.743),(.026,.023,2.642),'Black bronze',.006)
    m.box((cx,-.08,4.217),(w,.332,.607),'Portland',.017)
    shield(m,cx,-.267,4.203,w*.75,.495,'Black','PPC dark','Old gilt',.05)
    cast(m,'The Old Shades',cx,-.324,4.197,w*.611,.315,'Opal',4,31,.023)
    mould(m,0,w,-.13,4.539,'Portland',.779)
    pendant_sign(m,w-.201,-.154,5.883,.826,1.122,'Black','Gilt','The Old Shades',4)
    with basis(m,w-.201,-.774,5.043,pi/2):
        for a0 in (0,pi):
            with basis(m,ang=a0):shade_crest(m,0,-.071,.123,.394)
    with basis(m,w-.999,-.897,.008,-.206):
        board(m,0,0,0,.713,1.117,'Black','PPC dark',.26,'The Old Shades',.079)
    pendant(m,mid-.531,.442,2.283,3.863,.132)
    pendant(m,mid+.71,1.031,2.261,3.85,.143)
    table(m,mid,1.434,.058,.382,2,'Old oak')
    public_bar(m,mid+.437,3.796,2.625,3.814,True,6)
    drinkwall(m,mid+.337,5.445,2.96,.983,4,2)
    dome(m,mid+.21,3.714,3.122,1.026)
    for j in (0,1):pendant(m,mid-.926+j*1.991,2.788,2.443,3.771,.116)
    # Compare the cap to the adjoining parapet at no. 35. The original
    # lidar median of the whole rear plot underestimates these three floors.
    crown_start=len(m.p)
    # Narrow Dutch gable. Four stone lights per storey, grouped in pairs.
    stone='Portland';shadow='Lime'
    surface(m,.0,w,4.48,11.443,stone,-.079,.229)
    for x in (.466,cx,w-.466):
        m.box((x,-.185,7.591),(.128,.161,6.078),shadow,.013)
        m.band(x,-.283,7.641,.043,6.08,'Stone sash',9)
    for sg in (-1,1):
        x=cx+sg*.854
        gridwindow(m,x,-.307,5.571,1.283,1.46,'Dressed',stone,'transom',2,2,.25,.064,leads=True,sill=.09,head=False)
        lintel_arch(m,x,-.329,6.291,1.383,.199,stone,.115,size=.119)
        gridwindow(m,x,-.318,7.612,1.241,1.479,'Dressed',stone,'transom',2,2,.188,.067,leads=True,sill=.09,head=False)
        for t0 in (-1,1):
            u=x+.344*t0
            gridwindow(m,u,-.336,9.875,.552,1.317,'Cill white',stone,'fixed',1,1,.223,.034,leads=True,sill=.083,head=False)
            lintel_arch(m,u,-.36,10.481,.568,.138,stone,.178,size=.083)
        stone_foil(m,x,-.306,8.868,.306,shadow,5)
        # Ogee overlight and corbelled flared hood.
        for sign in (-1,1):
            line=[(x+sign*.742*v,-.397,6.817-.412*math.sin(v*pi*.5)**.58)for v in np.linspace(0.,1.,15)]
            relief(m,line,.043,shadow)
            relief(m,[(u,-.416,z+3.934+.163*math.cos(vv*.292))for vv,(u,y,z)in enumerate(line)],.065,stone)
        m.tube((x,-.191,10.757),(x,-.55,10.928),.092,'Lime',9,r1=.137)
    for sign in (-1,1):
        x=cx+sign*1.818
        m.arc(x,-.268,10.528,.426,.381,-2.570,2.309,.054,'Lime',24,7)
        m.band(x,-.189,10.722,.044,2.12,'Dull lead',8,.029)
    mould(m,.429,w-.429,-.13,6.737,'Stone',.412)
    # Curved, pierced-looking parapet and the carved central finial.
    pts=[(cx-2.051,10.682)]
    for side in (-1,1):
        q=[(cx+side*(.359+1.695*(1-v)**2),10.677+2.542*v) for v in np.linspace(0,1,20)]
        relief(m,[(u,-.294,z)for u,z in q],.071,stone,10)
        pts.extend(q[1:] if side<0 else q[::-1])
    profile_poly(m,pts,-.198,.332,stone)
    m.box((cx,-.129,13.459),(.747,.356,.593),stone,.018)
    stone_foil(m,cx,-.321,13.452,.233,'Lime',4)
    mould(m,cx-.42,cx+.42,-.176,13.772,stone,.611)
    for j in range(4):stone_foil(m,cx,-.222,11.609+j*.381,.202-.017*j,'Lime',4)
    for side in (-1,1):
        stone_foil(m,cx+side*.504,-.239,11.381,.225,shadow,5)
        stone_foil(m,cx+side*.389,-.239,11.767,.161,shadow,5)
    m.box((cx,-.289,8.136),(.053,.081,7.199),'Stone sash',.012)
    m.box((cx,3.223,10.384),(w-.273,6.445,1.346),'Dressed',.013)
    m.box((cx,3.381,11.075),(w-.142,6.755,.167),'Roof lead',.02)
    for pts in m.p[crown_start:]:
        pts[:,2]=4.465+(pts[:,2]-4.465)*1.268
    return m
def gift35(w):
    m=Module();cx=w*.5;wood='Old oak.001'
    with basis(m,cx):
        souvenirs(m,w)
    for s in (-1,1):
        u=cx+s*(cx-.18)
        jamb(m,u,-.108,0,.289,3.735,.249,'Black bronze','PPC dark',0)
        for h in (.257,2.912):m.box((u,-.147,h),(.372,.261,.126),'PPC dark',.01)
    # Independent oak door to right and the broad retail entrance inboard.
    a,b=1.583,3.456;r=w-1.446
    for i,(l,u)in enumerate(((.304,a),(b,r))):
        bay(m,(l+u)*.5,-.127,.061,u-l,2.97,wood,.391,1,1,.434,False,'Black bronze')
        cardspindle(m,(l+u)*.5,-.416,.069,1.108 if not i else 1.047)
    for x in (a,b,r):jamb(m,x,-.093,.006,.106,2.978,.16,wood,wood,0)
    door(m,(a+b)*.5,.251,.059,b-a-.112,2.469,wood,'Nickel',1,1,1,1,.291,True)
    colour_lights(m,(a+b)*.5,-.123,2.766,b-a-.112,.484,2,1)
    door(m,(r+w-.221)*.5,-.08,.056,w-r-.221,2.928,wood,'Black bronze',1,1,1,-1,1.203)
    m.box(((a+b)*.5,.004,.021),(b-a,.687,.064),'Scott granite',.008)
    # Text and colour by Westminster 2025, replacing the older signage.
    shield(m,cx,-.21,3.588,w-.071,1.064,'Black','Black bronze','Oxblood',.052)
    cast(m,'GIFT BOX   WHITEHALL',cx,-.28,3.717,w-.399,.406,'Post red',1,31,.038)
    m.tube((cx-.172,-.237,3.719),(cx-.172,-.274,3.719),.049,'Post red',12)
    cast(m,'GIFTS & SOUVENIRS',cx,-.275,3.336,w-.621,.153,'Post red',1,77,.031)
    for i in range(4):banner_lamp(m,.444+(w-.888)*i/3,-.257,4.025,arm=.294)
    plaster='Dressed';frame='Cill white'
    surface(m,0,w,4.014,16.09,plaster,-.081,.198)
    for j in range(2):
        u=cx+(j-.5)*2.563
        for k,(z,h)in enumerate(((5.733,2.635),(9.166,2.573),(12.225,2.293),(14.907,1.232))):
            gridwindow(m,u,-.313,z,1.337 if k<3 else 1.137,h,frame,plaster,'sash',2,2,.195,.046,head=(k!=3))
            if k==0:
                pediment(m,u,-.387,7.308,1.805,.323,plaster,.282)
                for s in (-1,1):
                    m.box((u+s*.842,-.324,7.067),(.155,.237,.334),'Stone sash',.008)
                    volute(m,u+s*.824,-.476,7.113,.051,plaster)
                ironwork(m,u,-.257,z-h*.5-.021,1.374,.717,.172,False)
            if k==2:
                m.box((u,-.448,z-h*.5-.141),(1.827,.712,.114),'Tarred iron',.012)
                ironwork(m,u,-.263,z-h*.5-.077,1.756,.924,.511,True)
    m.box((cx,-.506,7.789),(w-.44,.689,.109),'PPC dark',.009)
    ironwork(m,cx,-.252,7.826,w-.523,.951,.573,True)
    for z,scale in ((4.181,.955),(7.686,1.041),(10.836,.738),(13.664,1.333),(15.851,.941),(16.101,1.09)):
        mould(m,0,w,-.148,z,plaster,scale,'Stone sash')
    for sg in (-1,1):m.box((cx+sg*(cx-.213),-.157,10.134),(.302,.095,11.711),plaster,.011)
    ironwork(m,cx,.411,16.134,w-.248,.641,.155,False)
    return m
def gate41(m,w):
    with basis(m,w*.5):
        room(m,w-.135,4.841,4.33,'shop','Recess dark')
        for k in range(4):
            m.box((0,2.539+.317*k,.107+.116*k),(w-.463,.381,.151),'Scott granite',.013)
        for sg in (-1,1):
            jamb(m,sg*(w*.5-.193),-.141,0,.383,4.899,.341,'Scott granite','PPC dark',0)
            m.box((sg*(w*.5-.193),-.179,.624),(.422,.359,1.24),'Stone',.013)
        m.box((0,-.171,3.891),(w-.596,.214,1.983),'PPC dark',.011)
        door(m,0,.196,.127,w-.901,2.179,'Black bronze','Nickel',1,1,1,1,.178,True,True)
        m.box((0,.032,.067),(w-.831,.621,.143),'Stone',.012)
        glass(m,0,-.081,2.917,w-.763,1.334)
        for sign in (-1,1):
            p=[(sign*(w*.5-.293)*q,-.178,3.119+.347*sqrt(1.-q*q))for q in np.linspace(0,1.,22)]
            relief(m,p,.052,'Black bronze')
            m.arc(sign*.462,-.118,2.701,.483,.611,.0,pi,.017,'Bronze',22)
        pendant(m,0,.966,2.661,4.644,.197)
        shield(m,0,-.24,2.388,w-.69,.379,'Black','Black bronze','Black bronze')
        cast(m,'41',0,-.301,2.388,.414,.236,'Ivory',5,39,.024)
        m.box((0,-.388,3.817),(w-.644,.624,.48),'Black',.024)
        cast(m,'WHITEHALL HOUSE',0,-.738,3.797,w-.743,.21,'Ivory',2,41,.032)
        m.box((0,-.399,4.104),(w-.578,.747,.095),'Black bronze',.016)
        for s in (-1,1):m.tube((s*(w*.5-.456),-.518,4.109),(s*(w*.5-.459),-.175,4.512),.013,'Tarred iron',8)
        bell(m,(w*.5-.121),-.331,1.395)
def chandelier(m,x,y,z,ceiling,r=.435):
    m.band(x,y,(z+ceiling)*.5,.011,ceiling-z,'Old gilt',9)
    m.band(x,y,z+.215,.109,.38,'Bronze',14,.036)
    for n in range(8):
        t=n*pi/4.
        u=x+r*cos(t);v=y+r*sin(t)
        m.tube((x,y,z+.18),(u,v,z-.013),.014,'Old gilt',9)
        m.band(u,v,z+.047,.013,.178,'Old gilt',8)
        m.band(u,v,z+.116,.041,.036,'Old gilt',12)
        sphere(m,u,v,z+.193,.046,.046,.081,'Lamp globe',9,6)
        for off in (-.036,.036):
            m.band(u+off,v,z-.083,.017,.171,'Old gilt',7,.009)
            m.band(u+off,v,z-.195,.029,.074,'Opal',7,.012)
    sphere(m,x,y,z-.103,.079,.079,.163,'Interior light',12,6)
def concerto(m,w):
    cx=w*.5
    with basis(m,cx):
        room(m,w-.08,4.567,5.278,'restaurant','Old oak')
        for j in range(3):
            x=w*(j-1)*.305
            chandelier(m,x,1.121,2.806,4.372)
            chandelier(m,x,3.414,2.676,4.402,.391)
        drinkwall(m,0,4.861,3.474,1.018,4)
        public_bar(m,0,4.007,3.884,3.717,False,1)
        for s in (-1,1):
            table(m,s*2.573,1.141,.063,.417,2,'Recess',True)
            table(m,s*2.341,2.882,.063,.423,2,'Waxed wood',True)
            table(m,s*1.191,2.079,.063,.369,2,'Waxed wood',True)
            # Framed mirrors on side walls.
            for k in range(3):
                with basis(m,s*(cx-.213),.941+1.419*k,.0,-s*pi*.5):
                    m.panel(0,-.148,2.204,1.09,1.704,'Reflect',18)
                    m.frame(0,-.174,2.204,1.186,1.785,.069,.144,'Old gilt',.012)
        # Bronze framed two-leaf centre doors. Broad glass, no false brick
        # or unused emergency threshold across the shop.
        for side in (-1,1):
            x=side*(cx-.154)
            jamb(m,x,-.101,0,.253,4.779,.312,'PPC dark','Bronze',0)
            m.box((x,-.127,.559),(.321,.334,1.131),'Black bronze',.013)
            lamp(m,x,-.347,2.376,0)
            l=.926;r=cx-.221;span=r-l
            for j in range(2):
                u=(l+span*(j+.5)/2)*side
                bay(m,u,-.193,.031,span/2,3.523,'Bronze',.137,1,1,.0,False,'Old gilt',.031)
            m.box((side*.918,-.124,1.778),(.067,.194,3.561),'Bronze',.009)
        door(m,0,-.152,.051,1.783,2.734,'Bronze','Old gilt',1,1,1,1,.173,True,True)
        glass(m,0,-.124,3.171,1.765,.871)
        m.box((0,-.153,2.802),(1.857,.161,.056),'Old gilt',.008)
        # Canopy roller and three seams. Gold edging around the red scallops.
        cloth(m,0,-.254,3.879,w-.489,1.804,.796,'Bordeaux','Old gilt')
        cast(m,'Caffè Concerto',0,-2.091,2.959,3.736,.181,'Opal',7,36,.022)
        shield(m,0,-.217,4.392,w-.288,1.021,'Parlour','PPC dark','Old gilt',.028)
        cast(m,'GRAND',0,-.308,4.614,w*.296,.293,'Ivory',5,-15,.044)
        cast(m,'Caffè Concerto',0,-.299,4.167,w*.443,.304,'Opal',7,43,.045)
        cast(m,'Caffè',-w*.369,-.292,4.203,1.242,.282,'Opal',7,38,.046)
        cast(m,'Ristorante',w*.359,-.292,4.203,1.621,.239,'Opal',7,28,.046)
        for side in (-1,1):
            for x in (1.182,3.382):
                m.band(side*x,-1.552,.037,.119,.062,'Bronze',14,.073)
                m.band(side*x,-1.552,.462,.021,.86,'Old gilt',11)
                sphere(m,side*x,-1.552,.923,.055,.055,.055,'Old gilt')
            rope='Burgundy' if side==-1 else 'Dressed'
            relief(m,[(side*x,-1.552,.913-.35*(1-((x-2.282)/1.1)**2))for x in np.linspace(1.182,3.382,17)],.021,rope,8)
            table(m,side*2.143,-.842,.031,.315,2,'Black bronze',True)
        # Menu pedestal to the right, folded easel to the left.
        m.band(1.516,-1.431,.563,.036,1.095,'Bronze',9)
        m.band(1.516,-1.431,.044,.194,.078,'Bronze',14,.118)
        with basis(m,1.516,-1.439,1.179,-.747,'x'):menu_frame(m,0,0,0,.651,.496,1,'concerto')
        with basis(m,-3.111,-1.173,.041,-.391):
            board(m,0,0,0,.613,1.127,'Tarred iron','Nickel',.248,'Caffè Concerto')
def house41(w):
    m=Module();split=3.354;cx=w*.5
    gate41(m,split)
    with basis(m,split):concerto(m,w-split)
    # Individual bays per NHLE 1066105 and street photos 2017-2022.
    stone='Portland';dress='Stone sash';bronze='Black bronze'
    surface(m,0,w,4.811,19.79,stone,-.133,.36)
    # Pale, uninterrupted shared wall above the Dutch gable.
    m.box((.037,3.863,14.389),(.264,8.003,13.831),'Dressed',.009)
    for j in range(6):
        m.box((.03,3.831,12.77+1.468*j),(.281,8.071,.058),'Portland',.004)
    m.box((cx,3.762,20.33),(w-.242,7.471,2.153),stone,.014)
    m.box((cx,4.259,21.423),(6.21,8.341,.194),'Roof lead',.012)
    for j in (-1,1):
        x=cx+j*4.001
        m.box((x,1.555,21.764),(3.051,3.163,3.026),stone,.019)
        for v in (6.42,9.539,12.406,15.453,18.493):
            gridwindow(m,x,-.447,v,1.756,2.338 if v<7 else 1.997,bronze,stone,'transom',2,2,.243,.079,14,.044,True,False)
        for s in (-1,1):
            u=x+s*1.406
            m.box((u,-.281,13.787),(.359,.287,17.951),stone,.021)
            m.box((u,-.432,13.864),(.105,.214,17.762),dress,.013)
            m.box((u,-.196,22.906),(.371,.546,1.624),stone,.017)
            m.box((u,-.204,23.75),(.516,.679,.185),dress,.019)
            m.box((u,-.222,23.914),(.369,.448,.119),stone,.019,rotate(.381))
            gridwindow(m,x+s*.43,-.334,21.544,.718,1.563,bronze,stone,'fixed',1,1,.206,.04,11,.04,True,False)
            lintel_arch(m,x+s*.43,-.447,22.259,.756,.266,dress,.212,size=.117)
        # Bowed stone balconies cantilever in front of the twin top lights.
        m.band(x,-.261,20.316,.472,.411,dress,25,.927)
        m.band(x,-.261,20.625,.958,.141,stone,24,.981)
        for radius,z in ((.929,20.743),(.971,21.493)):
            m.band(x,-.208,z,radius,.113,stone,24,.966)
        for k in range(8):
            a=(k-3.5)*.358
            with basis(m,x,-.229,0,a):
                m.box((.143,-.905,21.091),(.067,.111,.763),stone,.007)
                stone_foil(m,0,-.942,21.136,.157,dress,4)
                m.arc(0,-.918,21.206,.129,.214,.0,pi,.018,stone,10,7)
                m.arc(0,-.927,20.963,.119,.162,pi,pi*2,.021,stone,10,7)
        mould(m,x-1.41,x+1.41,-.16,23.035,dress,1.203)
        ridge(m,x,-.149,23.14,2.898,3.414,1.606,'Roof lead')
    # The rear plate remains on axis. Side windows of the projecting
    # central three-storey oriel are genuinely angled, not painted stripes.
    m.box((cx,-.368,12.384),(3.303,.861,8.987),stone,.023)
    for sign in (-1,1):
        with basis(m,cx+sign*1.906,-.481,12.369,sign*.767):
            m.box((0,0,0),(.982,.458,8.929),stone,.016)
            for j,dy in enumerate((-2.794,.054,3.095)):gridwindow(m,0,-.291,dy,.618,2.071,bronze,stone,'transom',1,2,.18,.079,11,.059,True,False)
    for j,z in enumerate((9.552,12.459,15.489)):
        gridwindow(m,cx,-.911,z,2.961,2.043,bronze,stone,'transom',3,2,.223,.107,13+j,.067,True,False)
    for sg in (-1,1):
        m.box((cx+sg*.551,-.846,10.994),(.313,.063,.313),dress,.011,rotate(pi*.25))
    mould(m,cx-1.748,cx+1.748,-.768,8.192,stone,.96)
    mould(m,cx-1.826,cx+1.826,-.768,16.885,stone,.946)
    m.box((cx,-.446,7.978),(.352,.881,.454),dress,.037)
    for sign in (-1,1):
        relief(m,[(cx+sign*2.144*i,-.474,7.101+.881*sqrt(1.-i*i))for i in np.linspace(0,1.,21)],.076,dress)
        for x in (cx+sign*1.61,cx+sign*.731):
            stone_foil(m,x,-.413,7.806,.152,dress)
    gridwindow(m,cx,-.48,6.177,3.848,2.208,bronze,stone,'transom',5,2,.203,.094,19,.054,True,False)
    lintel_arch(m,cx,-.494,7.269,3.995,.435,stone,.221,size=.175)
    for j in (-1,0,1):
        gridwindow(m,cx+1.314*j,-.422,18.546,1.852 if not j else .663,2.04,bronze,stone,'transom',2 if not j else 1,2,.182,.064,12,.067,True,False)
        if j:stone_foil(m,cx+1.318*j,-.474,19.344,.281,dress,4)
    lintel_arch(m,cx,-.425,19.623,3.858,.468,dress,.227,size=.157)
    mould(m,cx-2.249,cx+2.249,-.279,20.522,stone,1.091)
    # Steep central slate pitch, single mullioned dormer, louvred lantern.
    ridge(m,cx,.0,20.532,5.143,7.048,2.657,'Roof lead',False)
    m.box((cx,.28,21.321),(1.526,1.02,1.408),'Roof lead',.014)
    gridwindow(m,cx,-.358,21.322,1.22,.943,'Black bronze','Roof lead','fixed',3,3,.174,.031,6,.057,False,False)
    m.box((cx,.215,22.084),(1.741,1.133,.136),'Dull lead',.008)
    m.band(cx,3.416,23.553,.897,1.941,'Roof lead',8,.819)
    for j in range(6):m.band(cx,3.416,23.301+.133*j,.936,.054,'Stone sash',8,.891)
    for j in range(8):
        a=j*pi*.25
        m.band(cx+.836*cos(a),3.416+.836*sin(a),23.716,.049,1.431,'Dressed',8)
    m.band(cx,3.416,24.377,.992,.159,'Portland',8,.921)
    m.band(cx,3.416,25.348,.925,1.929,'Verdigris',8,.089)
    m.band(cx,3.416,26.595,.037,.679,'Bronze',9)
    return m
