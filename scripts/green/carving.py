import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Polychrome fairground carving. Curvature-controlled cross sections, relief tack and figured saddles."""
from fairwork import *
from scipy.interpolate import PchipInterpolator
def curve(pts,n=2):
    a=np.array(pts)
    return PchipInterpolator(np.arange(len(a)),a)(np.linspace(0,len(a)-1,(len(a)-1)*n+1))
def flanks(m,slices,n=20,mat=WHITE):
    # Section = centre x, height, radius in Y, radius along the sloping spine normal, inclination.
    v=np.arange(n)*tau/n
    weave(m,[[(x-r*sin(a)*sin(t),w*cos(t),z+r*cos(a)*sin(t)) for t in v]for x,z,w,r,a in curve(slices)],mat)
def stroke(m,pts,rad,col,n=7,sub=2):
    smooth=curve(pts,sub)
    if isinstance(rad,(list,tuple)):rad=curve(rad,sub)
    thread(m,smooth,rad,col,n)
def foot(m,x,y,z,lean):
    with basis(m,x,y,z,lean,'y'):
        lathe(m,0,0,[(.001,-.064),(.048,-.063),(.05,-.056),(.044,-.037),(.034,-.013),(.032,.004)],INK,12,(1.18,.93),smooth=True)
        lathe(m,0,0,[(.048,-.063),(.051,-.062),(.051,-.056),(.049,-.054)],'Gunmetal',12,(1.18,.93))
        lathe(m,0,0,[(.031,-.011),(.037,-.007),(.037,-.002),(.032,.009)],BRASS,12,(1.14,.94))
def legs(m,s,hide,j):
    # Hindquarters, stifle, hock, fetlock, short pastern. The outside diagonal pair is extended.
    back=[(-.42,.684,.089),(-.38,.575,.087),(-.321,.494,.069),(-.351,.446,.056),(-.436,.347,.042),(-.451,.31,.044),(-.455,.287,.031),(-.472,.163,.024),(-.476,.134,.036),(-.458,.095,.026)]if s==1 else [(-.42,.693,.083),(-.374,.569,.091),(-.385,.497,.069),(-.429,.455,.055),(-.549,.391,.044),(-.58,.379,.047),(-.588,.36,.033),(-.675,.259,.024),(-.708,.229,.036),(-.706,.192,.027)]
    front=[(.214,.744,.089),(.221,.617,.076),(.229,.538,.054),(.274,.419,.04),(.324,.351,.041),(.337,.329,.032),(.401,.178,.024),(.413,.139,.033),(.451,.103,.026)]if s==-1 else [(.226,.732,.086),(.253,.636,.069),(.293,.594,.058),(.377,.57,.046),(.473,.563,.038),(.519,.568,.042),(.515,.529,.03),(.448,.41,.022),(.421,.379,.032),(.429,.342,.025)]
    for group,chain in enumerate([back,front]):
        v=[(x,s*(.116+.01*sin(i*.611+j)),z)for i,(x,z,r) in enumerate(chain)]
        radius=[k[-1] for k in chain]
        with m.coat(hide):
            stroke(m,v,radius,WHITE,10)
            sphere(m,*v[-2],.033,.032,.036,WHITE,11,6)
            # Taper on the tendons behind the hock.
            stroke(m,[(x-.017,y+s*r*.59,z)for (x,y,z),r in zip(v[-5:-1],radius[-5:-1])],[.008,.012,.007,.013],WHITE,6)
        with m.coat('dccfae' if j in [1,3,4] else '754733'):
            a=v[-3];b=v[-2]
            m.tube(a,b,radius[-3]*1.07,WHITE,11,radius[-2]*1.05)
        foot(m,*v[-1],(.34 if s==1 else -.210) if group==0 else -.268)
def muzzle(m,s,hide):
    with m.coat(hide):
        # Cheek, dark recess inside the ear, eyelid, carved lip.
        sphere(m,.458,s*.06,1.167,.084,.058,.087,WHITE,14,8)
        stroke(m,[(.424,s*.061,1.269),(.408,s*.066,1.316),(.418,s*.071,1.365),(.439,s*.076,1.397)],[.035,.036,.022,.003],WHITE,10)
        stroke(m,[(.495,.099*s,1.217),(.522,.11*s,1.228),(.543,.103*s,1.227),(.557,.096*s,1.215)],[.007,.01,.01,.003],WHITE,7)
    with m.coat('713d30'):
        stroke(m,[(.45,s*.067,1.311),(.437,.084*s,1.342),(.432,.081*s,1.378)],[.009,.012,.002],WHITE,6)
    sphere(m,.533,.103*s,1.21,.018,.011,.013,'Black label',11,6)
    sphere(m,.54,.113*s,1.214,.005,.002,.004,IV,7,4)
    stroke(m,[(.504,.11*s,1.208),(.518,.114*s,1.218),(.543,.112*s,1.223),(.567,.093*s,1.215)],[.003,.005,.004,.0015],INK,6)
    sphere(m,.726,s*.062,1.067,.016,.009,.012,JET,10,6)
    stroke(m,[(.697,s*.065,1.077),(.716,s*.068,1.084),(.731,s*.064,1.08),(.743,s*.058,1.064)],[.002,.005,.005,.002],TEAK,6)
    thread(m,[(.675,.066*s,1.013),(.692,.067*s,1.011),(.721,.064*s,1.013),(.749,.045*s,1.021),(.761,0,1.024)],.0048,WINE,6)
    # Double browband, check piece, brass rosettes, bit and reins.
    pts=[(.425,.065*s,1.283),(.449,.118*s,1.182),(.509,.117*s,1.115),(.632,.077*s,1.063),(.668,.073*s,1.031)]
    stroke(m,pts,.014,INK)
    stroke(m,[(x,y+s*.012,z+.006)for x,y,z in pts],.0037,GOLD,5)
    stroke(m,[(.434,.067*s,1.29),(.509,.095*s,1.264),(.561,.064*s,1.257),(.596,.001*s,1.251)],.0097,WINE)
    loop(m,.655,s*.083,1.013,.022,.029,.005,GOLD,13,5)
    stroke(m,[(.657,s*.083,1.023),(.56,s*.155,.931),(.389,.243,.844),(.233,.219,.874),(.123,.167,.998)],.0085,TEAK)
    for u,y,z,r in [(.445,.127,1.189,.027),(.665,.079,1.033,.016),(.51,.104,1.268,.013)]:
        sphere(m,u,s*y,z,r,.011,r,GOLD,10,6)
        sphere(m,u,s*(y+.01),z,r*.52,.006,r*.52,WINE,8,4)
def tack(m,s,silk,j):
    # Hand cut numnah, piping, strap and raised pommel.
    with basis(m,0,0,0,pi if s>0 else .0,scale=(1.,1.,1.)):
        sign=-1 if s>0 else 1
        q=[(x*sign,z)for x,z in [(-.315,.872),(-.286,.76),(-.29,.627),(-.2,.652),(-.148,.578),(-.086,.627),(.008,.593),(.096,.689),(.118,.921),(.018,.914),(-.103,.897),(-.228,.931)]]
        profile(m,q,-.19,.045,WHITE,silk)
        edging(m,q,-.194,.0097,GOLD,6)
        inner=inset(m,q,-.192,.003,.024,WHITE,silk)
        edging(m,inner,-.196,.0039,IV,5)
        curl(m,-.149*sign,-.199,.763,.068,-sign,1,GOLD)
        for i in range(4):
            acanthus(m,-.15*sign,-.207,.702,.059,.86,(-.92+.51*i)*sign,GOLD,sign,i==2)
        for x,z in [(-.238,.704),(-.153,.669),(-.061,.682),(.028,.686)]:sphere(m,x*sign,-.201,z,.011,.006,.011,GOLD,6,4)
    strap=[(.031,s*.113,.948),(.005,s*.222,.751),(.077,s*.235,.546)]
    stroke(m,strap,.0115,TEAK,7)
    sphere(m,.015,s*.217,.824,.014,.01,.014,GOLD,7,5)
    loop(m,.083,.238*s,.489,.05,.06,.0075,BRASS,17,6)
    m.box((.083,.238*s,.435),(.09,.042,.013),GOLD,.003)
    # Shoulder riding collar with a scalloped brass edge and rosettes.
    c=[(.086,.14*s,.91),(.186,.183*s,.811),(.267,.187*s,.747),(.337,.158*s,.725),(.401,.103*s,.735),(.431,.002*s,.736)]
    stroke(m,c,.023,INK)
    stroke(m,[(x,y+.017*s,z+.013)for x,y,z in c],.0061,GOLD,6)
    for i in [1,2,3,4]:
        x,y,z=c[i]
        sphere(m,x+.01,y+.021*s,z,.019,.012,.019,GOLD,8,5)
        with m.coat(silk):sphere(m,x+.013,y+.031*s,z,.011,.007,.011,WHITE,6,5)
def locks(m,j,mane):
    with m.coat(mane):
        for i in range(6):
            a=i*1.047
            v=[(-.514,.035*cos(a),.852+.01*sin(a)),(-.632,.044*cos(a),.819+.044*sin(a)),(-.676,.06*cos(a),.731+.052*sin(a)),(-.732,.047+.061*cos(a),.6+.064*sin(a)),(-.799,.085+.04*cos(a),.497+.049*sin(a)),(-.837+.016*cos(a),.036+.032*cos(a),.411+.022*sin(a)),(-.857,.019+.044*cos(a),.421-.028*sin(a))]
            stroke(m,v,[.023,.038,.038,.039,.026,.019,.003],WHITE,7)
        for s in [-1,1]:
            for i in range(8):
                u=i/8
                a=.445-.313*u;z=1.3-.338*u
                pts=[(a,.006*s,z),(a-.084,.051*s,z+.037),(a-.12,(.073+.048*u)*s,z-.018),(a-.101,(.109+.056*u)*s,z-.099),(a-.134,(.103+.055*u)*s,z-.162+.017*sin(i*2.7)),(a-.162,(.114+.041*u)*s,z-.158+.017*cos(i))]
                stroke(m,pts,[.026,.045,.044,.033,.024,.003],WHITE,8)
                stroke(m,[(x-.009,y+s*(.032 if v<3 else .018),z+.002)for v,(x,y,z)in enumerate(pts[1:])],[.009,.013,.011,.006,.002],WHITE,5)
        for side in [-1,0,1]:
            stroke(m,[(.455,side*.025,1.288),(.511,side*.037,1.307),(.544,.035*side,1.281),(.54+.006*side,side*.059,1.251)],[.021,.028,.017,.002],WHITE,7)
def galloper(m,j):
    hide,mane,silk=[
        ('dfd4c3','af8650','2b5168'),('8a4325','34231d','81232b'),('c6a073','5c321c','17574a'),
        ('343030','c9bc9c','863e34'),('ddd5bf','493625','273f64'),('884132','2b1815','744121')][j%6]
    with m.coat(hide):
        flanks(m,[(-.599,.749,.024,.041,0.),(-.567,.744,.112,.127,0.),(-.468,.729,.174,.19,0.),(-.361,.731,.176,.202,0.),(-.21,.696,.17,.185,0.),(-.054,.693,.174,.196,0.),(.108,.706,.171,.207,0.),(.26,.75,.181,.218,0.),(.367,.773,.134,.167,0.),(.423,.803,.071,.09,.03),(.439,.809,.012,.024,.03)])
        flanks(m,[(.181,.786,.131,.176,.68),(.231,.857,.153,.18,.99),(.273,.97,.143,.167,1.227),(.323,1.078,.126,.151,1.285),(.366,1.168,.106,.132,1.05),(.417,1.236,.083,.082,.46),(.469,1.246,.048,.043,.16)],18)
        flanks(m,[(.372,1.18,.037,.049,.03),(.425,1.188,.103,.103,.01),(.499,1.179,.108,.116,-.29),(.562,1.159,.094,.093,-.56),(.623,1.113,.074,.079,-.537),(.679,1.062,.066,.067,-.561),(.716,1.04,.071,.066,-.306),(.747,1.04,.05,.047,-.133),(.766,1.041,.006,.013,.0)],18)
        for s in (-1,1):
            sphere(m,-.395,s*.093,.69,.151,.1,.182,WHITE,15,9)
            sphere(m,.214,s*.092,.733,.126,.099,.172,WHITE,15,9)
    for s in [-1,1]:
        legs(m,s,hide,j)
        muzzle(m,s,hide)
        tack(m,s,silk,j)
    # Raised seat and carved cantle.
    sphere(m,-.109,0,.904,.212,.17,.064,TEAK,19,9)
    for x,z,u in [(-.27,.942,.066),(.081,.955,.058)]:
        sphere(m,x,0,z,u,.129,.057,INK,11,7)
        thread(m,[(x,.12*cos(a),z+.056*sin(a)) for a in np.linspace(0,pi,12)],.007,BRASS,5)
    stroke(m,[(.643,-.069,1.009),(.679,-.07,1.094),(.699,0,1.14),(.679,.07,1.094),(.643,.069,1.009)],.013,WINE)
    locks(m,j,mane)
