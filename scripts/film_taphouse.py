"""Surveyed pub fronts. Shared castings are deliberately separate from the elevation sheets.
X follows the frontage, Y points back into the bar, Z is local to the threshold.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from film_gable import *
from film_finish import Finish
from film_tracklight import spot
from math import hypot,ceil,cos,sin,sqrt,atan2
NERO='Black label'; JET='Tarred iron';WHITE='Dressed';OLIVE='Privet';BOTTLE='Verde';MARL='Cill white'
INKWASH='Inky'; CARAMEL='Teak';STOCK='Lambeth stock';REDBRICK='Brick';DARK='Black bronze'
FLOWERS=('Pearl white','Civic cream','Bordeaux','Tea rose','Claret','Cayenne')
def rod(m,x,y,z,u,t,r,mat,n=8):
    if abs(x-u)+abs(z-t)>.0001:m.tube((x,y,z),(u,y,t),r,mat,n)
def arc(m,x,y,z,w,h,thick,mat,n=24,step=0.,rounds=True):
    # Planar moulded archivolt. Each piece is tangent to the elliptical arc.
    ax=x+w*.5;az=z
    for i in range(n):
        a=(i+1)*pi/n
        xx=x+.5*w*cos(a);zz=z+h*sin(a)
        if rounds:rod(m,ax,y,az,xx,zz,thick*.5,mat,7)
        else:m.box(((ax+xx)*.5,y,(az+zz)*.5),(hypot(xx-ax,zz-az)+.005,step,thick),mat,.003,rot=rotate(-atan2(zz-az,xx-ax),'y'))
        ax,az=xx,zz
def drip(m,x,y,z,w,dye,ornament=False,scale=1.):
    with basis(m,x,y,z,scale=(1.,scale,scale)):
        for i,(a,b,c,d)in enumerate([(0,.062,.075,.143),(-.06,.137,.057,.184),(-.09,.19,.061,.219),(-.074,.241,.04,.183),(-.11,.298,.082,.274)]):
            m.box((0,a,b),(w+i*.023,d,c),dye,.008,shade=.05 if i==1 else .12)
        if ornament:
            for j in range(int(w/.193)):
                m.box(((j-(int(w/.193)-1)*.5)*.193,-.117,.004),(.086,.148,.112),dye,.006)
def relief(m,x,y,b,w,h,r,storey,colour=WHITE,tri=False,roundtop=False,n=1,blinds=False):
    # Stock sash set back between a projecting stop and the cornice.
    frame(m,x,y,b,w,h,r,n,False,False,blinds)
    for s in (-1,1):
        u=x+s*(w/2+.092)
        m.box((u,y-.208,b+h*.5),(.097,.218,h+.171),colour,.005)
        m.box((u+s*.061,y-.242,b+h*.5),(.039,.119,h+.183),colour,.004)
        m.box((u,y-.295,b+h-.067),(.184,.174,.139),colour,.006)
    if storey==1:
        m.box((x,y-.269,b+.97),(w+.021,.041,.039),DARK,.003)
        for s in (-1,1):m.box((x+s*w*.409,y-.236,b+.45),(.029,.041,.86),DARK,.002)
    if roundtop:
        # True half-round fanlight between the springing blocks.
        z=b+h+.025
        radius=w*.467
        v=[(x,y-.242,z)]+[(x+radius*cos(i*pi/20),y-.242,z+radius*sin(i*pi/20)) for i in range(21)]
        m.poly(v,np.array([[0,i+1,i+2] for i in range(20)]),INKWASH)
        arc(m,x,y-.237,z,w+.153,radius+.081,.118,colour,24,.172,False)
        arc(m,x,y-.323,z,w-.017,radius+.015,.045,colour)
        for i in range(1,6):
            a=pi*i/6;rod(m,x,y-.264,z,x+radius*cos(a),z+radius*sin(a),.011,colour)
        m.box((x,y-.301,z+radius+.05),(.133,.143,.204),colour,.007)
    else:
        drip(m,x,y-.203,b+h+.049,w+.36,colour,False,.656)
    if tri:
        for s in (-1,1):
            x1=x+s*(w+.353)*.5
            z=b+h+.241
            pts=[(x,y-.254,z+.373),(x1,y-.254,z),(x,y-.254,z)]
            m.poly(pts,np.array([[2,1,0]if s==1 else [0,1,2]]),colour)
            for dy,offset,t in [(.307,.0,.053),(.343,.057,.039),(.356,.09,.017)]:
                rod(m,x,y-dy,z+.362+offset,x1,z+offset,t,colour)
        m.box((x,y-.344,b+h+.278),(w+.301,.149,.053),colour,.005)
def blossom(m,x,y,z,r,mat,amp):
    # A small terminal flower with five folded petals, visible from the pavement.
    v=[(x,y,z)];f=[]
    a=r.random()*tau
    for i in range(5):
        t=a+i*tau/5.
        for c in [-.49,0.,.49]:
            d=amp*(.76 if c else 1.)
            v.append((x+cos(t+c)*d,y+(.008 if c else -.005),z+sin(t+c)*d))
        j=1+i*3;f.extend(((0,j,j+1),(0,j+1,j+2)))
    m.poly(v,np.array(f),mat)
    if amp>.028:sphere(m,x,y-.009,z,.009,.007,.009,'Gilt',5,3)
def spray(m,x,y,z,r,s,fall,colour):
    l=r.uniform(.119,.266);q=r.uniform(-.04,.082)
    last=(x,y,z);p=[];faces=[]
    for j in range(5):
        f=(j+1.)/5.
        pt=(x+s*l*f,y-f*.163,z+.37*f*(1-f)+q*f-f*f*fall)
        m.tube(last,pt,.0035,'Spruce',4)
        for k in [-1,1]:
            a=k*r.uniform(.47,1.49);d=r.uniform(.049,.118)
            end=(pt[0]+sin(a)*d,pt[1]-r.uniform(.009,.036),pt[2]+cos(a)*d-(.085 if fall else .008))
            c=np.mean((pt,end),axis=0)
            j1=len(p)
            p.extend((pt,c+(.014,0.,.021*k),end,c-(.013,.013,.019*k)))
            faces.extend(((j1,j1+1,j1+3),(j1+2,j1+3,j1+1),(j1+3,j1+1,j1),(j1+1,j1+3,j1+2)))
        last=pt
    m.poly(p,np.asarray(faces),r.choice(['Privet','Hedge','Spruce','Verde']))
    if colour:blossom(m,*last,r,colour,r.uniform(.021,.039))
def boxflowers(m,x,y,z,w,r,mat=NERO,assort=FLOWERS,full=False):
    m.box((x,y,z+.096),(w,.252,.186),mat,.009)
    for dz in [.032,.178]:m.box((x,y,z+dz),(w+.033,.28,.027),mat,.005)
    for s in (-1,1):
        m.box((x+s*.366*w,y,z-.023),(.051,.289,.068),JET,.006)
    for j in range(max(4,round(w*(22 if full else 13)))):
        u=x+r.uniform(-w*.47,w*.47)
        spray(m,u,y+r.uniform(-.024,.083),z+r.uniform(.193,.327),r,r.choice([-1,1]),r.uniform(.148,.584) if j%4==2 else 0.,r.choice(assort) if j%4!=1 else '')
def stationlamp(m,x,y,z,mat=JET,bulb='Lamp globe',high=False):
    # Tapered lantern with 4 iron ribs, spreading cap, mounting elbow and escutcheon.
    m.box((x,y+.011,z+.284),(.181,.127,.489),mat,.017)
    m.tube((x,y-.041,z+.302),(x,y-.496,z+.546),.023,mat,10)
    m.tube((x,y-.041,z+.374),(x,y-.496,z+.537),.016,mat,9)
    y-=.467
    sphere(m,x,y,z+.484,.059,.061,.076,mat)
    m.band(x,y,z+.344,.211,.178,mat,8,.056)
    m.band(x,y,z+.239,.224,.034,mat,8)
    m.band(x,y,z+.012,.109,.413,bulb,8,.173)
    for j in range(4):
        a=(j+.5)*pi*.5;xx,yy=cos(a),sin(a)
        m.tube((x+xx*.115,y+yy*.115,z-.202),(x+xx*.18,y+yy*.18,z+.239),.012,mat,6)
    m.band(x,y,z-.211,.111,.069,mat,8,.137)
    m.band(x,y,z-.283,.038,.086,mat,8,.089)
    sphere(m,x,y,z-.346,.037,.036,.041,mat)
def pipe(m,x,y,b,h):
    m.tube((x,y,b),(x,y,h),.052,JET,12)
    for i in np.arange(b+.316,h-.094,2.254):
        m.band(x,y,i,.067,.112,JET,12)
        m.box((x,y+.113,i),(.061,.231,.041),DARK,.005)
        for z in [-.043,.043]:m.band(x,y,i+z,.075,.016,DARK,10)
def title(m,x,y,z,w,h,text,base=NERO,gilt='Old gilt'):
    # Closed sign box, including a soffit all the way back to the old fascia.
    deep=max(.141,.023-y)
    m.box((x,y+deep*.5,z-.023),(w,deep,h+.054),base,.011)
    for s in (-1,1):
        m.box((x,y-.028,z+s*(h*.5-.008)),(w+.043,.112,.038),base,.006)
        m.box((x,y-.035,z+s*(h*.5-.057)),(w-.026,.039,.016),gilt,.003)
    print_line(m,text,x,y-.027,z,min(w*.848,.246*len(text)),min(h*.42,.271),gilt,1)

def medal(m,x,y,z,w,h,trim,field,words,seal=0):
    m.box((x,y,z),(w,.112,h),field,.013)
    for s in (-1,1):
        m.box((x,y-.062,z+s*(h*.5-.054)),(w-.071,.017,.019),trim,.004)
        m.box((x+s*(w*.5-.045),y-.062,z),(.019,.017,h-.111),trim,.004)
    if seal:
        # A raised geometric seal; no copied pub artwork.
        for yy,rr,mt in [(.069,.212,trim),(.079,.193,field),(.092,.126,trim)]:
            m.tube((x,y-yy+.014,z+.102),(x,y-yy,z+.102),rr,mt,24)
        for i in range(8):
            a=i*pi/4.
            m.tube((x+.156*cos(a),y-.076,z+.102+.156*sin(a)),(x+.156*cos(a),y-.09,z+.102+.156*sin(a)),.011,trim,5)
    print_line(m,words,x,y-.086,z-.224 if seal else z,w*.783,.098,trim,1)
def pole(m,x,y,z,w,h,name,base=INKWASH,gilt=GOLD):
    m.box((x,y+.02,z+.13),(.178,.127,.614),JET,.017)
    m.tube((x,y+.047,z),(x,y-w-.524,z),.027,JET)
    m.tube((x,y+.013,z+.399),(x,y-w-.443,z),.019,JET)
    for j in range(2):
        rr=.069+j*.042;t=y-.674+j*.257
        with basis(m,x,t,z,pi*.5):
            arc(m,0,0,.028,rr*2,rr*1.66,.022,JET,12)
    yy=y-.323-w*.5
    for s in (-1,1):
        m.tube((x,yy+s*w*.343,z),(x,yy+s*w*.343,z-.211),.014,JET,7)
        with basis(m,x+s*.024,yy,z-.187-.5*h,pi*.5*s):
            medal(m,0,0,0,w,h,gilt,base,name,True)
    sphere(m,x,y-w-.528,z,.071,.059,.061,GOLD)
def tap(m,x,y,z,width,stiles,colour,letters='',old=False):
    m.box((x,y+.063,z+.226),(width,.142,.484),colour,.012)
    m.box((x,y-.006,z-.005),(width+.052,.149,.094),colour,.009)
    w=width/stiles
    for i in range(stiles):
        xx=x+w*(i-(stiles-1)*.5)
        arc(m,xx,y-.074,z+.032,w-.076,.383,.094,colour,21,.107,False)
        arc(m,xx,y-.135,z+.021,w-.196,.313,.023,DARK,21)
        for s in [-1,1]:
            m.box((xx+s*(w/2-.066),y-.082,z+.021),(.175,.121,.132),colour,.009)
        if i==stiles-1 and letters:print_line(m,letters,xx,y-.049,z+.159,w*.616,.089,'Pearl white',1)
        if old:
            for j in [-1,0,1]:rod(m,xx,y-.031,z+.011,xx+j*w*.286,z+.256-.087*abs(j),.012,GOLD)
def clarence_return(m,h):
    r=h.r;length=14.375
    # Great Scotland Yard end, measured 14.23 m. Window heads and iron balconies
    # follow the corner photo. Leave the transition to the next lease clear.
    w=length;x=w*.5
    m.box((x,.296,8.889),(w,.591,17.656),REDBRICK,.007)
    m.box((x,-.043,.321),(w,.186,.519),'Stock',.013)
    for z in (3.23,6.814,13.334,17.037):drip(m,x,-.151,z,w,WHITE,z>11.,.9)
    for j,u in enumerate([1.51,3.817,6.123,8.43,10.737,13.043]):
        if j in (0,1,3,4,5):
            relief(m,u,0.,.913,1.024,1.719,r,0,WHITE,False,False,1,True)
            boxflowers(m,u,-.347,.752,1.077,r,JET,('Privet','Hedge','Vellum'))
        else:
            # Door over which the first-floor rail continues.
            m.box((u,-.036,1.327),(1.471,.191,2.57),REVEAL,.011)
            door(m,u,-.167,.099,1.309,2.524,DARK,GOLD,1,3,2,1,.508,True)
            drip(m,u,-.172,2.633,1.607,WHITE,False,.68)
        if j in (0,2,3,5):
            relief(m,u,.018,3.742,1.213,2.391,r,1,WHITE,False,False,1,True)
            m.box((u,-.284,3.608),(1.868,.674,.127),WHITE,.007)
            for t in np.linspace(-.82,.82,14):m.band(u+t,-.576,4.096,.015,.912,JET,7)
            for z in (3.719,4.419,4.563):m.box((u,-.575,z),(1.859,.041,.046),JET,.004)
            for s in (-1,1):
                m.box((u+s*.897,-.352,4.562),(.048,.477,.048),JET,.006)
                m.band(u+s*.897,-.567,4.138,.029,.984,JET,8)
        if j in (1,3,5):
            relief(m,u,.016,7.414,1.456,2.227,r,2,WHITE,False,True,2)
            relief(m,u,.016,11.175,1.262,1.418,r,3,WHITE,False,True,2)
        relief(m,u,.016,14.364,.909,1.274,r,4,WHITE,False,True)
    for u in [2.724,9.518]:pipe(m,u,-.125,.25,17.249)
def clarence(m,h):
    w=h.w;x=h.x;r=h.r
    y=-.609
    m.box((x+.277,y+.348,10.496),(w+.607,.691,14.346),REDBRICK,.01)
    m.box((x,y+.199,3.245),(w,.592,.489),NERO,.013)
    # Front elevation and right return share a brick corner, 3 sash axes per storey.
    with basis(m,w+.601,-.598,.0,pi*.5-.00192):clarence_return(m,h)
    for z in (3.302,6.976,10.697,13.317,17.032):
        drip(m,x+.202,y-.109,z,w+.632,WHITE if z>3.4 else NERO,z>12.,1.121 if z>11 else .832)
    m.box((x+.267,y+.267,17.494),(w+.661,.923,.422),WHITE,.012)
    for j in range(23):
        dx=.428 if j%2==0 else .258
        z=3.568+j*.577
        m.box((w+.609-dx*.5,y-.033,z),(dx,.161,.551),WHITE,.013)
        m.box((w+.622,y+dx*.5,z),(.163,dx,.554),WHITE,.013)
    for j,u in enumerate([1.474,x,6.886]):
        relief(m,u,y,3.907,1.497,2.423,r,1,WHITE,True,False,1,True)
        relief(m,u,y,7.631,1.325,2.052,r,2,WHITE,False,False,1,True)
        relief(m,u,y,11.062,1.169,1.391,r,3,WHITE,False,True)
        relief(m,u,y,14.235,1.069,1.342,r,4,WHITE,False,True)
        boxflowers(m,u,y-.326,3.649,1.608,r,NERO,('Civic cream','Ivory','Tea rose','Claret'),True)
    m.box((x,y-.133,10.363),(4.119,.174,.545),REDBRICK,.006)
    print_line(m,'THE CLARENCE',x,y-.249,10.345,3.923,.368,GOLD,1)
    pipe(m,.126,y-.088,3.604,17.11)
    title(m,x,-.725,3.031,w-.076,.554,'THE CLARENCE',NERO,'Pearl white')
    tap(m,x,-.466,2.263,w-.322,3,NERO,'53 WHITEHALL')
    for j,u in enumerate([.186,x,8.181]):
        if j==1:
            with basis(m,u,-.524,2.362,scale=(.659,.659,.659)):stationlamp(m,0.,0.,0.,NERO)
        else:stationlamp(m,u,-.598,2.582,NERO)
        if j!=1:boxflowers(m,u,-1.037,1.953,.371,r,NERO,('Ivory','Pearl white'),True)
    for u in [.189,w-.189,2.797,5.565]:
        m.box((u,-.281,1.287),(.238,.265,2.51),NERO,.014)
        for dx in (-.083,.083):m.box((u+dx,-.426,1.268),(.031,.055,2.104),JET,.006)
        for z in [.146,.343,2.154,2.246]:m.box((u,-.311,z),(.311,.316,.066),NERO,.011)
    for u in (2.848,5.571):
        m.box((u,-.437,1.512),(.216,.063,.372),'Pearl white',.01)
        m.box((u,-.484,1.517),(.191,.042,.348),GOLD,.009)
        print_line(m,'53',u,-.518,1.542,.151,.133,NERO,1)
    pole(m,w-.256,y-.161,5.821,.848,1.111,'CLARENCE',INKWASH,'Pearl white')

def stucco(m,x,y,w,b,t,dye='Portland'):
    m.box((x,y+.381,(b+t)/2),(w,.763,t-b),dye,.008)
    m.box((x,y+.013,b+.082),(w+.044,.284,.139),dye,.009)
    m.box((x,y+.167,t-.069),(w+.031,.469,.149),'Roof lead',.011)
def sidebox(m,x,y,z,height,dye):
    m.box((x,y,z+.5*height),(.351,.393,height),dye,.014)
    m.box((x,y-.213,z+.503*height),(.26,.069,.792*height),dye,.013)
    m.box((x,y-.255,z+.472*height),(.182,.033,.682*height),dye,.007)
    for zz in [z+.088,z+.322,z+height-.277,z+height-.139,z+height]:
        m.box((x,y-.036,zz),(.413,.483,.076),dye,.008)
def imperial(m,h):
    x=h.x;w=h.w;r=h.r;y=-.598
    paint='English green';stone='Dressed'
    stucco(m,x,y,w-.069,4.337,14.096)
    for z in [4.476,9.163,13.286]:
        drip(m,x,y-.121,z,w-.038,stone,z>12.,.866)
    for j,u in enumerate((1.281,x,5.454)):
        relief(m,u,y+.03,5.051,1.212,2.183,r,1,stone,False,False,2,True)
        relief(m,u,y+.03,9.873,1.161,2.322,r,2,stone,False,False,2)
        arc(m,u,y-.197,7.471,1.812,.964,.149,stone,22,.19,False)
        arc(m,u,y-.211,7.451,1.572,.841,.041,stone)
        m.box((u,y-.267,8.437),(.128,.165,.208),stone,.007)
    for j,u in enumerate([.225,2.328,4.407,6.51]):
        m.box((u,y-.118,8.863),(.236,.261,8.45),stone,.009)
        for z in [4.793,7.511,8.934,9.632,13.094]:
            m.box((u,y-.146,z),(.349,.332,.143),stone,.008)
            m.box((u,y-.157,z+.094),(.37,.37,.049),stone,.004)
    # Pediment with fluted circular shell and flanking scrolls.
    m.box((x,y+.011,13.822),(2.35,.389,.617),stone,.019)
    arc(m,x,y-.149,13.97,2.135,.688,.156,stone,26,.243,False)
    for t in np.linspace(.0,pi,20):
        rod(m,x,y-.173,13.976,x+1.011*cos(t),13.964+.642*sin(t),.031,stone,6)
    for s in (-1,1):
        u=x+s*1.37
        m.tube((u,y-.196,13.878),(u,y+.073,13.878),.263,stone,20)
        m.tube((u,y-.259,13.878),(u,y-.181,13.878),.112,stone,16)
        pipe(m,x+s*(x-.071),y-.033,4.478,13.89)
        sidebox(m,x+s*(x-.213),-.326,.037,3.537,paint)
    title(m,x,-.731,3.913,w-.106,.776,'THE IMPERIAL',paint,'Pearl white')
    tap(m,x,-.432,2.938,w-.454,3,paint,'',True)
    m.box((x,-.509,4.332),(w,.638,.155),paint,.011)
    for i in range(25):
        u=.33+i*(w-.66)/24.
        m.band(u,-.866,4.618,.013,.456,JET,6)
        arc(m,u,-.863,4.494,.211,.151,.017,JET,7)
    for z in (4.419,4.813):m.box((x,-.862,z),(w-.379,.036,.036),JET,.003)
    boxflowers(m,x,-.674,4.379,w-.461,r,NERO,('Bordeaux','Tea rose','Claret','Vellum'),True)
    pole(m,x,y-.326,7.139,1.172,1.602,'IMPERIAL',NERO,GOLD)
    stationlamp(m,w-.318,-.492,2.724,paint)
def guinea(m,h):
    x=h.x;w=h.w;r=h.r;y=-.604;mahogany='Old oak.001';trim='Pearl white'
    stucco(m,x,y,w-.112,3.25,12.033,'Portland')
    for z in [3.517,7.189,11.554]:
        m.box((x,y-.041,z),(w-.064,.167,.131),WHITE,.008)
        m.box((x,y-.087,z+.089),(w-.059,.221,.048),WHITE,.005)
    for j,u in enumerate([1.892,x,6.917]):
        for b,k in [(4.208,1.97),(8.188,2.352)]:
            frame(m,u,y,b,1.461,k,r,1,False,False,b>8)
            for s in (-1,1):
                m.box((u+s*.718,y-.252,b+k*.5),(.078,.051,k+.046),JET,.004)
                m.box((u,y-.252,b+k*(s+1)*.5),(1.535,.056,.054),JET,.004)
                m.box((u+s*.244,y-.244,b+k*.5),(.021,.035,k),DARK,.003)
            m.box((u,y-.249,b+.471*k),(1.473,.052,.096),JET,.004)
        boxflowers(m,u,y-.334,3.948,1.518,r,NERO,('Civic cream','Vellum','Tea rose'),True)
    m.box((x,y-.013,12.094),(w-.082,.49,.166),'Roof lead',.011)
    for i in range(7):m.band(.314+(w-.624)*i/6.,y+.068,12.447,.016,.699,JET,8)
    m.box((x,y+.068,12.79),(w-.5,.05,.05),JET,.005)
    for u in (.126,w-.126):
        pipe(m,u,y-.059,3.341,12.17)
        sidebox(m,u,-.302,.0,2.627,mahogany)
    title(m,x,-.727,2.941,w-.031,.557,'THE GUINEA',mahogany,trim)
    for u in [1.013,2.771,6.033,7.771]:
        for s in (-1,1):
            m.box((u+s*.684,-.222,1.55),(.129,.179,2.203),mahogany,.013)
        m.box((u,-.259,2.527),(1.497,.344,.136),mahogany,.011)
        boxflowers(m,u,-.397,.716,1.193,r,mahogany,('Tea rose','Vellum','Claret'))
        m.box((u,-.233,.341),(1.387,.177,.59),mahogany,.012)
        m.box((u,-.33,.348),(1.167,.058,.412),mahogany,.008)
        # Cafe shades face the real pavement behind the pub windows.
        m.band(u,.128,1.772,.159,.186,'Lamp globe',13,.074)
        m.band(u,.128,1.68,.162,.025,'Claret',13)
        m.tube((u,.128,1.828),(u,.128,2.653),.009,GOLD,7)
    for u in [2.143,4.4,6.661]:
        m.tube((u,-.624,3.452),(u,-1.186,3.523),.019,JET,9)
        m.band(u,-1.187,3.466,.117,.116,mahogany,12,.064)
        m.band(u,-1.187,3.409,.08,.03,'Lamp globe',10)
def walkers(m,h):
    # Historic brick return, not the main Whitehall frontage.
    r=h.r;x=h.x;w=h.w;y=-.583
    stucco(m,x,y,w-.085,4.055,14.739,STOCK)
    for j in range(3):
        u=x+(j-1)*2.002
        for k in range(3):
            b=5.212+k*3.294
            frame(m,u,y,b,1.051,1.891-.145*k,r,1,False,True,False)
            for t in range(9):
                m.box((u+(t-4)*.143,y-.221,b+2.07-.145*k),(.131,.242,.286),STOCK,.004)
        stationlamp(m,u,y-.068,5.212,'Bronze','Lamp globe')
    for u in [.144,w-.16]:
        pipe(m,u,y-.081,.116,14.811)
        m.box((u,-.227,1.991),(.282,.438,3.819),STOCK,.007)
    for s in [-1,1]:
        u=x+s*1.846
        m.box((u,-.26,.355),(2.073,.251,.689),STOCK,.007)
        m.box((u,-.339,.225),(2.104,.274,.391),'Roof lead',.008)
        for ss in [-1,1]:m.box((u+ss*1.01,-.274,1.827),(.137,.371,3.515),STOCK,.007)
    m.box((x,-.382,3.866),(w-.005,.621,.859),STOCK,.013)
    m.box((x,-.541,3.365),(w-.116,.301,.109),NERO,.007)
    boxflowers(m,x,-.657,3.714,w-.374,r,NERO,('Bordeaux','Cayenne','Vellum','Tea rose'),True)
    boxflowers(m,x,-.661,3.451,w-.532,r,NERO,('Privet','Spruce','Privet','Claret'),True)
    for u in [.681,w-.647]:
        m.tube((u,-.661,3.358),(u,-.831,2.751),.017,JET)
        boxflowers(m,u,-.835,2.486,.459,r,NERO,('Vellum','Tea rose'),True)
    pole(m,.619,y-.107,5.623,.852,1.013,'WALKERS',NERO,GOLD)
    # Replace the old shop strip with the discreet, wall-mounted identification.
    medal(m,x+.877,-.477,1.739,.491,.964,GOLD,NERO,'WALKERS',True)
    m.box((x,-.353,3.026),(1.532,.316,.252),NERO,.011)
    print_line(m,'WALKERS OF WHITEHALL',x,-.519,3.024,1.387,.109,GOLD,1)

def archwalk(m,x,y,z,w,h,col,w2=.19,n=26):
    # Vault soffit has true thickness. Cast radial joints on the front.
    for i in range(n):
        a=i*pi/n;b=(i+1)*pi/n
        points=[]
        for inset,dy in [(0.,0.),(w2,0.),(0.,.331),(w2,.331)]:
            for angle in [a+.003,b-.003]:points.append((x+(.5*w+inset)*cos(angle),y+dy,z+(h+inset)*sin(angle)))
        f=[[0,2,3],[0,3,1],[0,1,5],[0,5,4],[0,4,6],[0,6,2],[1,3,7],[1,7,5],[3,2,6],[3,6,7],[4,5,7],[4,7,6]]
        m.poly(points,np.array(f),col)
    arc(m,x,y-.018,z,w+.019,h+.011,.065,col,n)
    arc(m,x,y-.03,z,w+2*w2,h+w2,.086,col,n)
def carved(m,x,y,z,w,b,h,mat=WHITE):
    # A deep upper storey jamb with an impost and an incised middle fillet.
    m.box((x,y,z+.5*h),(w,b,h),mat,.013)
    m.box((x,y-.5*b,z+.488*h),(w*.621,.067,.702*h),mat,.009)
    for dz,d in [(.086,.112),(.18,.047),(h-.261,.118),(h-.168,.079),(h-.057,.114)]:
        m.box((x,y-.043,z+dz),(w+.099,b+.086,d),mat,.009)
def waxys(m,h):
    x=h.x;r=h.r;y=-.619;w=11.361
    # The frontage register carries the central lease. The stone upper storeys
    # span its two flanking bays. No neighbouring doors are filled in.
    stucco(m,x,y,w,4.537,17.918,'Bath')
    for s in (-1,1):
        u=x+s*4.418
        stucco(m,u,y-.042,2.49,3.934,17.942,'Bath')
        archwalk(m,u,y-.595,2.528,2.047,1.278,'Cut stone',.175,18)
        for t in (-1,1):carved(m,u+t*1.184,y-.22,.113,.242,.728,3.011,'Cut stone')
        for j in range(3):
            for t in [-1,1]:
                v=u+t*.498
                carved(m,v,y-.164,4.294+j*4.224,.18,.313,1.134,'Cut stone')
        m.band(u,y-.243,18.244,.243,1.363,'Cut stone',8,.182)
        m.band(u,y-.243,18.931,.236,.146,'Cut stone',8)
        sphere(m,u,y-.24,19.154,.202,.203,.246,'Cut stone')
        m.band(u,y-.238,19.611,.106,.663,'Cut stone',9,.009)
    for j,z in enumerate((4.887,9.194,13.226,17.415)):
        drip(m,x,y-.404,z,w,'Cut stone',True,1.164)
        for i in range(28):
            u=x+(i-13.5)*.386
            m.box((u,y-.437,z-.111),(.181,.134,.22),'Bath',.012)
    for j,(b,l) in enumerate(((5.694,2.105),(9.903,2.341),(13.857,2.031))):
        for n in range(5):
            dx=(n-2)*2.186;u=x+dx
            proud=-.347 if j==1 and n in (1,3) else 0.
            if proud:m.box((u,y-.16,b+l*.5),(2.073,.573,l+1.264),'Bath',.009)
            relief(m,u,y+proud-.122,b,1.347 if j==0 else 1.226,l,r,j+1,'Cut stone',False,j!=1,2,True)
        for n in range(6):carved(m,x+(n-2.5)*2.158,y-.294,b-.282,.217,.248,l+1.144,'Bath')
    stucco(m,x,y+.137,6.481,17.789,19.733,'Cut stone')
    for j in range(3):
        frame(m,x+(j-1)*1.94,y-.023,18.181,1.081,1.089,r,1,False,False)
    drip(m,x,y-.211,19.545,6.629,'Bath',False,.761)
    for s in [-1,1]:
        rod(m,x,y-.251,21.197,x+s*3.318,19.834,.122,'Bath',10)
        m.poly([(x,y+.037,21.179),(x+3.273*s,y+.037,19.796),(x,y+.037,19.796)],np.array([[2,1,0]if s==1 else[0,1,2]]),'Cut stone')
    oculus(m,x,y-.141,20.315,.293)
    # Arch across the principal doors, with gilt letters tangent to the curve.
    m.box((x,y+.136,4.024),(6.327,.518,1.584),'Bath',.013)
    archwalk(m,x,y-.51,1.944,5.384,2.447,'Cut stone',.271,34)
    arc(m,x,y-.385,1.944,4.996,2.207,.444,NERO,39,.301,False)
    m.box((x,y-.028,3.091),(4.406,.489,.563),NERO,.051)
    label="WAXY O'CONNOR'S"
    for i,k in enumerate(label):
        if k==' ':continue
        distances=[.056 if q==chr(39) else (.113 if q==' 'else .145)for q in label]
        t=pi*.5+.5*sum(distances)-sum(distances[:i])-.5*distances[i]
        with basis(m,x+2.508*cos(t),y-.574,1.944+2.193*sin(t),.5*pi-t,'y'):
            if k==chr(39):m.box((0.,.01,.102),(.044,.034,.087),GOLD,.005,rot=rotate(.177,'y'))
            else:print_line(m,k,0,0,0,.285,.309,GOLD,1)
    for s in [-1,1]:
        u=x+s*2.857
        carved(m,u,y-.059,.054,.389,.971,2.266,'Cut stone')
        sidebox(m,u,y-.389,.024,1.883,'Black label')
        for t in range(3):
            m.box((u+s*t*.137,y-.192,2.339),(.067,.628,.174),'Cut stone',.006)
        stationlamp(m,x+s*2.169,y-.318,2.206,DARK)
    pole(m,x+3.537,y-.382,4.589,.782,.955,'WAXY',NERO,GOLD)
def doghouse(m,h):
    # Tall Lombard arches with pale moulded surrounds over yellow stocks.
    w=11.126;x=3.633;r=h.r;y=-.587
    stucco(m,x,y,w,3.761,10.872,STOCK)
    for j,u in enumerate(np.linspace(x-w*.375,x+w*.375,4)):
        relief(m,u,y,4.432,1.376,1.427,r,1,'Dressed',False,True)
        arc(m,u,y-.205,5.946,2.214,1.185,.112,WHITE,23,.186,False)
        m.box((u,y-.221,7.077),(.127,.276,.209),WHITE,.014)
        relief(m,u,y,7.901,1.25,1.923,r,2,'Dressed',False,False)
        boxflowers(m,u,y-.319,4.042,2.159,r,NERO,('Vellum','Claret','Tea rose'),True)
    for z in (3.899,7.396,10.636):drip(m,x,y-.143,z,w,WHITE,z>9.,.719)
    for j,u in enumerate(np.linspace(x-w*.5+.164,x+w*.5-.164,5)):
        carved(m,u,y-.129,4.107,.159,.202,1.963,'Dressed')
        m.tube((u,y-.17,6.812),(u,y-.331,6.812),.184,WHITE,18)
        m.tube((u,y-.23,6.812),(u,y-.378,6.812),.112,STOCK,16)
    title(m,h.x,-.693,3.475,h.w+.007,.679,'THE DOG HOUSE','Bar tiles','Civic cream')
    for u in (h.x-2.879,h.x+2.879):
        sidebox(m,u,-.297,.067,2.94,'Bar tiles')
        stationlamp(m,u,-.538,2.926,JET)
        boxflowers(m,u,-.881,2.269,.556,r,NERO,('Vellum','Claret','Tea rose'),True)
    for u in [x-w*.5+.077,x+w*.5-.077]:pipe(m,u,y-.023,3.942,10.898)

JOBS={
    25:(walkers,'Black label',173946510,14.739,'Craig’s Court, partial brick frontage. Set-back volumes retained.'),
    26:(clarence,'Black label',174383556,17.72,'Whitehall and Great Scotland Yard. Principal frontage and first return.'),
    30:(doghouse,'Bar tiles',130170426,10.897,'Older photo for detail. Green front, upper dressings and planting checked in the June 2026 vista. Interior changes after refit not assumed.'),
    49:(waxys,'Black label',175988817,21.20,'Rupert Street side, upper stone front spans neighbouring window bays. Not the narrow rear door.'),
    85:(imperial,'English green',175988820,14.74,'Three arch and three upper window axes. Original nonfigurative bracket plaque.'),
    98:(guinea,'Old oak.001',183247300,12.79,'Bruton Place frontage with brown joinery and planters.')
}
def finish_bar(f,h,dye,photo):
    # Paint never changes the shader, UV set or optical behaviour of the real glass.
    coat='Black bronze' if h.fascia=='tavern'else 'Bar tiles'
    colour,frameDye,ceiling={
        25:('Walnut','Bronze','Vellum'),26:('Black bronze','Old oak.001','Pearl white'),
        30:('Teak','Black bronze','Dove'),49:('Black bronze','English green','Walnut'),
        85:('Verde','Old oak','Bone china'),98:('Old oak.001','Old oak','Vellum')
    }[h.i]
    for a,k in h.items:
        t=k[0];paint={};shift=(0.,0.,0.)
        if t in ('Business','Apron','Fascia','DisplayLight'):
            paint[coat]=dye;paint['PPC dark']=dye
            if h.i==30 and t=='Apron':paint['Old gilt']='Bronze'
            if h.i in (25,26,30):paint['Old gilt']='Bronze'
            if h.i==98:paint['Old gilt']='Pearl white'
        elif t=='Island':
            # Lamps remain physically attached to the ceiling. Vary the fixture
            # spacing with the table plan while retaining the route clearances.
            shift=(0.,{25:.36,26:.08,30:.531,49:.755,85:.147,98:.363}[h.i],0.)
            paint={'Black bronze':colour,'Bronze':frameDye}
        elif t=='Back':
            paint={'Old oak':frameDye,'Old gilt':colour}
        elif t=='Space':
            paint={'Old oak.001':frameDye,'Walnut':colour,'Civic cream':ceiling}
        elif t=='Goods':
            if k[1]=='seat-pub':
                paint={'Old oak.001':colour,'Waxed wood':frameDye,'Leather hide':('Claret'if h.i in (25,49,98)else 'Verde')}
            if k[1]in ('seat-pub','craft')and -a[3]<1.:
                # Clear the display and leave the historic bar line intact.
                shift=(0.,{25:.811,26:.178,30:.364,49:1.031,85:.534,98:.721}[h.i],0.)
        if paint or any(shift):f.edit(h,a,k,'C%d, interior colour and layout interpreted'%photo,paint,shift)
def check(h,pkts):
    fov=78.;w=h.w;x=h.x;d={25:4.31,26:17.43,49:10.33,85:9.31,98:6.553}.get(h.i,12.877)
    idx=h.i
    for i,(u,v,z,y2,z2,f) in enumerate([
        (x,-d,1.69,.01,7.941,88.1),(x-1.639,-4.17,1.663,-.022,3.368,79.),
        (x+1.19,-2.75,1.671,.014,1.779,81.),(x+3.34,-4.33,1.66,.01,3.151,78.),
        (x-w*.41,-d*.82,1.697,-.087,9.561,89.)]):
        pkts.append(view(h.p,h.a,(u,v,z),(x,y2,z2),2600+idx*10+i,f))
    for i,k in enumerate((4,5)):
        pkts.append(view(h.p,h.a,(x+.792,-5.406,1.688),(x,.0,2.294),2600+idx*10+5+i,fov,k))
    if idx==26:
        for j,(cam,aim)in enumerate([
            ((w+6.84,-13.79,1.679),(x,1.988,6.185)),((w+7.04,7.23,1.675),(w,5.522,5.56)),
            ((w+3.23,9.481,1.688),(w,5.02,2.879)),((x,-20.295,1.714),(x,0.,8.786))]):
            pkts.append(view(h.p,h.a,cam,aim,2890+j,81.))
def build():
    from film_courts import collision
    refs=[q[2]for q in JOBS.values()]+[175988819,158718077]
    p=Package('Taprooms',certified(refs,['© OpenStreetMap contributors, ODbL 1.0','EA DSM & DTM (OGL 3.0), facade heights checked in local 1 m map.','https://www.punchpubs.com/punch-pubs-co-will-breathe-new-life-into-kennington-pub-with-a-character-led-refurbishment/','2026-06 https://www.google.com/maps/@51.4892147,-0.1113493,5a,75y,84h,100t/data=!3m8!1e1!3m6!1sF3uhaHn7j6BYIemDep1i9g!2e0!5s20260601T000000']))
    f=Finish();shots=[]
    for i,(func,colour,photo,peak,note)in JOBS.items():
        h=Outlet(book()['shops'][i]);m=Module()
        func(m,h)
        finish_bar(f,h,colour,photo)
        p.block(m,h.p,h.a,h.desc,'Blocks',True)
        # The original kit puts the blocking boundary at the window. Advance
        # it only where an actual low-level plinth, pier or wall projects.
        def stop(x,y,w,d):
            g.box((x,y,1.173),(w,d,2.361),JET)
        g=Module()
        if i==26:
            stop(h.w+.443,6.754,1.164,14.469)
            for x in [.189,h.w-.189,2.797,5.565]:stop(x,-.199,.313,.451)
            for u in [1.487,4.181,6.907]:
                spot(p,h,u,-1.011,3.27,u,-.485,1.551,124,51,(1.,.753,.461),name='sash lamp')
        elif i==25:
            for u in [.187,h.w-.191]:stop(u,-.17,.364,.491)
            for u in [h.x-2.002,h.x,h.x+2.002]:spot(p,h,u,-1.224,5.14,u,-.842,3.546,163,55,(1.,.766,.527),name='flower trough')
        elif i==49:
            for x in [h.x+t for t in [-5.602,-3.234,-2.851,2.851,3.234,5.602]]:stop(x,-.482,.394,1.493)
            for s in (-1,1):spot(p,h,h.x+s*2.169,-1.443,2.214,h.x+s*1.961,-.499,.694,192,57,name='gateway')
        elif i==98:
            for u in (2.143,4.4,6.661):spot(p,h,u,-1.198,3.401,u,-.741,2.365,88,49,name='pendant lights')
        else:
            for u in [.176,h.w-.176]:stop(u,-.161,.377,.473)
        collision(p,g,h.p,h.a,h.desc)
        check(h,shots)
        p.notes.append(dict(shop=i,front=h.wall,upper=peak,appearance=note,photo=photo))
        print(i,h.name,len(m.p),'parts',len(g.p),'blockers')
    f.save(p)
    csv_view(shots,'TapReview')
if __name__=='__main__':build()
