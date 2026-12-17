"""Individually measured public-house elevations, green / violet edition.
Anchor and width from the local OSM frontage register. Upper storeys checked
against the EA DSM and the source photograph. Coordinates are local metres.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_shopbook import *
from film_survey import certified
from film_courts import ironrail
from film_add import shift
from math import sqrt,ceil
OAT='Bath';PALE='Cut stone';MORTAR='Weather bed';CL='Cill white';SQ='Square';TERR='Brick'
TERRA='Teak';ROOF='Roof lead';BROWN='Walnut';STUCCO='Portland';REVEAL='Reveals'
def stonework(m,x,y,z,w,height,r,course=.324):
    # Separate shallow ashlar courses with staggered bed and perpends.
    n=round(height/course);dy=height/n
    m.box((x,y+.24,z+height*.5),(w,.444,height),MORTAR,.003)
    for i in range(n):
        left=-w*.5;top=z+(i+.5)*dy
        while left<w*.5-.001:
            size=r.uniform(.515,.947)if left+w*.5>.02 or i%2 else .366
            size=min(size,w*.5-left)
            if w*.5-left-size<.27:size=w*.5-left
            if size<.05:break
            q=r.uniform(-.005,.005)
            m.box((x+left+size/2,y+q+.034,top),(size-.006,.068,dy-.005),r.choice([OAT,OAT,PALE,OAT,'Lime',PALE]),.003,shade=r.random()*.107)
            left+=size
def band(m,x,y,z,w,colour=OAT):
    for k,d,h in [(0,.18,.073),(.075,.23,.084),(-.059,.143,.035)]:
        m.box((x,y-.5*d,z+k),(w+.062,d+.035,h),colour,.006)
def ring(m,x,y,z,r,rr,material,n=32):
    for i in range(n):
        a=i*tau/n;b=(i+1)*tau/n
        m.tube((x+cos(a)*r,y,z+sin(a)*r),(x+cos(b)*r,y,z+sin(b)*r),rr,material,7)
def oculus(m,x,y,z,rad):
    for offset,rr,c in [(-.057,rad+.096,TERR),(-.091,rad+.04,BROWN),(-.131,rad,'Black bronze')]:
        m.tube((x,y+.012,z),(x,y+offset,z),rr,c,36)
    ring(m,x,y-.13,z,rad+.07,.046,TERRA)
    ring(m,x,y-.137,z,rad+.009,.028,CL)
    for j in [-1,0,1]:
        v=.414*rad*j;h=sqrt(rad**2-v*v)*1.934
        m.box((x+v,y-.139,z),(.021,.024,h),CL,.003)
        m.box((x,y-.141,z+v),(h,.023,.021),CL,.003)
    m.box((x,y-.046,z+rad+.133),(.285,.143,.139),PALE,.007)
    m.box((x,y-.074,z-rad-.087),(.496,.211,.082),MORTAR,.007)
def frame(m,x,y,b,w,h,r,count=2,traditional=True,transom=True,curtain=False):
    # Dark deep reveal, secondary reflected pane and joinery. Actual occlusion
    # changes as the observer walks past the splay.
    z=b+h*.5;fill=TERRA if traditional else 'Dressed';drip='Brick' if traditional else STUCCO
    m.box((x,y-.022,z),(w+.253,.117,h+.232),drip,.006)
    m.box((x,y-.084,z),(w+.079,.069,h+.047),REVEAL,.006)
    m.box((x,y-.116,z),(w-.021,.032,h-.038),INK,.002)
    for k in range(count):
        ww=(w-.051)/count
        u=x+(k-.5*(count-1))*ww
        m.panel(u,y-.138,z,ww-.019,h-.037,'Window',1536+r.randrange(496))
        if curtain and r.random()<.65:
            d=r.uniform(.234,.462)
            m.box((u,y-.145,b+h-d*.5),(ww-.063,.009,d),r.choice(['Dove','Porcelain','Linen']),.003,shade=.41)
            m.box((u,y-.151,b+h-d),(ww-.055,.016,.016),CL,.002)
        if transom:
            cap=b+h-.411
            m.box((u,y-.199,cap),(ww-.021,.047,.058),CL,.003)
            for j in [-1,1]:
                m.box((u+ww*j*.167,y-.185,cap+.2),(.019,.036,.389),CL,.003)
            m.box((u,y-.186,cap+.209),(ww-.04,.037,.018),CL,.002)
            m.box((u,y-.167,b+.5*(h-.411)),(.021,.044,h-.444),CL,.002)
        else:
            m.box((u,y-.167,b+h*.476),(ww-.011,.068,.082),CL,.005)
        if k<count-1:m.box((u+ww*.5,y-.187,z),(.099,.112,h+.064),fill,.007)
    for s in (-1,1):
        m.box((x+s*w/2,y-.158,z),(.086,.172,h+.057),fill,.006)
        m.box((x+s*(w*.5-.042),y-.224,z),(.045,.064,h-.021),CL,.003)
        m.box((x,y-.181,z+s*h*.5),(w+.081,.116,.07),CL,.004)
        for j in [0,1]:
            m.tube((x+s*(w*.5-.019),y-.245,b+.414+j*.751),(x+s*(w*.5-.019),y-.281,b+.414+j*.751),.019,STEEL,7)
    m.box((x,y-.176,b-.116),(w+.278,.283,.099),fill,.011)
    m.box((x,y-.187,b-.051),(w+.332,.316,.043),ROOF if traditional else CL,.005)
    m.box((x,y-.168,b+h+.093),(w+.217,.21,.133),fill,.009)
    if traditional:
        for j in range(8):
            m.box((x+((j+.5)/8-.5)*(w+.189),y-.274,b+h+.107),((w+.17)/8-.009,.021,.176),TERR,.003)
    else:m.box((x,y-.184,b+h+.176),(w+.281,.219,.043),'Dressed',.004)
def panel(m,x,y,z,w,h):
    m.box((x,y-.035,z),(w,.089,h),TERR,.006)
    m.box((x,y-.083,z),(w-.097,.022,h-.077),BROWN,.003)
    for e in (-1,1):
        m.box((x+e*(w*.5-.044),y-.104,z),(.063,.041,h-.064),TERRA,.003)
        m.box((x,y-.112,z+e*(h*.5-.036)),(w-.077,.054,.062),TERRA,.004)
    d=min(w,h)*.263
    for a in np.arange(8)*pi/4:
        end=(x+cos(a)*d,y-.121,z+sin(a)*d)
        m.tube((x,y-.107,z),end,.022,TERRA,6)
        ring(m,end[0],end[1],end[2],d*.283,.017,TERRA,9)
    m.tube((x,y-.104,z),(x,y-.146,z),.058,'Lime',12)
def bay(m,x,y,r):
    # Three faces of the oriel, projecting from the first to the third storey.
    z0=4.39;z1=13.716
    half=1.575;off=.814;front=.891;ang=atan2(off,half-front)
    for j in (-1,0,1):
        u=x+j*(half+front)/2
        v=y-off*(1 if j==0 else .5)
        w=2*front if j==0 else hypot(half-front,off)
        with basis(m,u,v,0.,ang*j):
            m.box((0,.123,(z0+z1)/2),(w+.021,.266,z1-z0+.015),TERRA,.005)
            for z,h,col in [(4.43,.132,OAK),(4.58,.114,TERR),(7.392,.159,BROWN),(8.363,.132,TERRA),(10.22,.144,TERR),(11.318,.148,TERRA),(13.51,.186,TERR),(13.674,.104,ROOF)]:
                m.box((0.,-.113,z),(w+.133,.269,h),col,.006)
            for z in [7.872,10.758]:
                if j==0:
                    for s in [-1,1]:panel(m,s*w*.241,-.057,z,w*.472,.812)
                else:panel(m,0.,-.056,z,w-.086,.813)
            for z,h in [(4.809,2.346),(8.526,1.511),(11.504,1.777)]:
                frame(m,0.,-.023,z,w-.228,h,r,2 if j==0 else 1,True,True)
    # Closed hipped copper canopy, seams and finial.
    base=[(x+u,y+v,13.721)for u,v in [(-half-.129,.096),(-front-.088,-off-.238),(front+.088,-off-.238),(half+.129,.096)]]
    top=(x,y-.019,14.399)
    m.poly(base+[top],np.array([(0,1,4),(1,2,4),(2,3,4),(3,0,4)]),'Verdigris')
    for q in base:m.tube(q,top,.024,'Patina',7)
def stepstone(m,x,y,b,w,h,j):
    m.box((x,y+.162,b+h*.5),(w,.383,h+.016),PALE,.006)
    for dz,d,v,c in [(0.,.248,.067,MORTAR),(.069,.299,.083,OAT),(.132,.316,.049,ROOF)]:
        m.box((x,y+.141,b+h+dz),(w+.104,2*d,v),c,.005)
    if j==8:return
    for s in (-1,1):
        cx=x+s*(w*.5-.379);cz=b+h+.449
        m.tube((cx,y-.094,cz),(cx,y+.136,cz),.322,MORTAR,24)
        ring(m,cx,y-.119,cz,.307,.037,OAT,28)
        prev=None
        for t in range(28):
            a=t*pi*.129;d=.247*(1.-t/37.)
            q=(cx+s*d*cos(a),y-.148,cz+d*sin(a))
            if prev is not None:m.tube(prev,q,.029,PALE,6)
            prev=q
def gable(m,x,y,width,r):
    # Roof body stops short of the stepped parapet. Silhouette from 2026-05.
    z0=16.864
    m.box((x,y+2.799,16.98),(width-.187,5.821,.533),'Brick',.019)
    for sg in (-1,1):
        half=width*.5;run=half-.292
        m.box((x+sg*run*.5,y+2.936,18.917),(hypot(run,3.498),5.613,.189),ROOF,.012,rot=rotate(sg*atan2(3.498,run),'y'))
        for j in range(7):
            m.tube((x+sg*run,y+.407+.825*j,17.194),(x,y+.407+.825*j,20.706),.033,'Dull lead',7)
        m.poly([(x+sg*run,y+5.749,17.11),(x,y+5.749,17.11),(x,y+5.749,20.689)],np.array([(0,1,2)if sg==1 else (1,0,2)]),'Brick')
    m.tube((x,y+.221,20.664),(x,y+5.74,20.664),.124,ROOF,11)
    step=.683
    for j in range(9):
        ww=max(.812,width-j*(width-.812)/8.)
        stepstone(m,x,y,z0+j*step,ww,step,j)
    frame(m,x,y-.084,17.937,1.36,.978,r,2,True,True)
    z=z0+step*9
    m.band(x,y+.032,z+.255,.321,.379,MORTAR,8,.226)
    m.band(x,y+.032,z+.729,.211,.658,TERR,8,.093)
    m.band(x,y+.032,z+1.148,.128,.428,ROOF,8,.006)
    for side in (-1,1):
        xx=x+side*(width*.5-.427)
        m.box((xx,y+1.036,17.667),(.46,.656,1.718),'Brick',.018)
        m.box((xx,y+1.036,18.559),(.581,.779,.134),MORTAR,.006)
        for s in (-1,1):
            m.band(xx,y+1.036+.16*s,18.86,.119,.489,TERRA,12,.1)
            m.band(xx,y+1.036+.16*s,19.115,.126,.084,TERR,12)
            m.band(xx,y+1.036+.16*s,19.16,.09,.011,IRON,12)
def insignia(m,x,y,z):
    m.box((x,y+.009,z),(.984,.216,.179),ROOF,.016)
    m.box((x,y+.147,z+.094),(.201,.544,.197),BROWN,.008)
    for j in range(4):
        u=x+(j-1.5)*.206
        m.tube((u,y-.012,z-.088),(u,y-.012,z-.218),.016,IRON,6)
        m.box((u,y-.027,z-.284),(.158,.113,.177),INK,.016)
        m.box((u,y-.089,z-.282),(.111,.014,.127),'Lamp globe',.003)
def lanterns(m,h):
    x=h.x-.209;y=-.563;w=wallframes()['L'][h.wall]-.18;r=h.r
    z0=4.479
    stonework(m,x,y,z0,w,16.889-z0,r)
    m.box((x,y+.386,10.732),(w,.714,12.436),PALE,.007)
    band(m,x,y,z0,w+.057,MORTAR)
    for side in [-1,1]:
        # Alternating end blocks, cast-iron rainwater system and ties.
        for j in range(18):
            ds=.291 if j%2 else .158
            m.box((x+side*(w/2-ds*.5),y-.034,4.82+j*.674),(ds,.138,.655),TERR,.009)
        xx=x+side*(w/2-.131)
        m.band(xx,y-.179,9.23,.067,9.581,'Cast',9)
        m.band(xx,y-.179,14.056,.077,.396,TERRA,9,.153)
        for z in np.arange(4.71,14.,1.952):
            m.box((xx,y-.078,z),(.203,.253,.087),IRON,.006)
            m.band(xx,y-.179,z,.092,.049,IRON,10)
        for u in [1.984,4.557]:
            frame(m,x+u*side,y,8.504,1.114,1.895,r,1,True,True)
        frame(m,x+side*4.041,y,11.831,1.662,1.879,r,2,True,True)
        frame(m,x+side*4.673,y,4.976,1.103,1.985,r,1,True,True)
        oculus(m,x+side*2.481,y,15.717,.448)
    frame(m,x,y,14.741,2.66,1.493,r,2,True,True)
    bay(m,x,y-.154,r)
    gable(m,x,y+.164,w,r)
    # Align the upper mass to the existing doors. Preserve both public thresholds.
    for sg in (-1,1):
        xx=x+sg*3.969
        for dx in (0.,sg*.397):
            m.box((xx+dx,-.364,2.361),(.339,.528,4.042),TERR,.013)
            for zz in (.478,1.011,3.377,3.639,4.053):
                m.box((xx+dx,-.47,zz),(.432,.52,.105),TERRA,.013)
        m.box((xx+sg*.157,-.461,4.277),(.914,.632,.253),TERRA,.014)
    for a,k in h.parts('Business'):
        insignia(m,a[1],-.658,3.672)
    m.box((h.x,-.516,3.934),(h.w+.26,.285,.56),'Walnut',.018)
    m.box((h.x,-.669,3.932),(h.w+.102,.036,.453),'Black bronze',.009)
    print_line(m,'THE THREE LANTERNS',h.x,-.713,3.93,5.479,.281,'Ivory',1)
    for u in [h.x-2.66,h.x+2.66]:
        m.tube((u,-.285,4.387),(u,-.973,4.352),.028,IRON,8)
        m.box((u,-.963,4.307),(.464,.165,.118),IRON,.026)
        m.box((u,-.955,4.239),(.387,.097,.021),'Lamp globe',.003)
def bear(m,h):
    r=h.r;w=h.w-.081;x=h.x;y=-.438
    # Lidar median 10.4 m across the first six metres. Original shallow front
    # in the ground-floor register is only 3.37 metres high.
    m.box((x,3.258,6.781),(w,7.282,6.879),STUCCO,.016)
    m.box((x,y+.064,6.528),(w,.163,6.315),'Dressed',.004)
    for j in range(2):
        for i in range(5):
            u=x+(i-2)*w*.183
            frame(m,u,y,3.931+j*3.012,1.127,1.929-j*.322,r,1,False,j==1,True)
    for dx in (-1.,1.):
        u=x+dx*(w*.5-.183)
        m.box((u,y-.021,6.441),(.287,.227,5.974),STUCCO,.006)
        for k in (.069,.179):m.box((u,y-.149,9.249+k),(.439,.173,.084),'Dressed',.006)
    for z,wid,ma in [(3.427,w+.04,'Black bronze'),(9.38,w+.242,STUCCO),(9.619,w+.35,'Dressed'),(10.149,w+.092,STUCCO)]:
        band(m,x,y,z,wid,ma)
    m.box((x,3.246,10.259),(w+.047,7.344,.111),ROOF,.006)
    for s in [-1,1]:
        m.box((x+s*(w*.5-.159),3.241,10.361),(.261,7.379,.279),STUCCO,.009)
        u=x+s*(w*.5-.53)
        m.box((u,2.472,10.749),(.6,.89,1.233),'Brick',.009)
        m.box((u,2.472,11.347),(.678,1.02,.121),STUCCO,.007)
        for j in range(2):
            m.band(u,2.279+j*.39,11.586,.131,.527,TERRA,12,.109)
            m.band(u,2.279+j*.39,11.857,.14,.073,TERR,15)
            m.band(u,2.279+j*.39,11.896,.098,.01,IRON,15)
    print_line(m,'THE WHITE BEAR',x,y-.075,6.433,4.672,.329,IRON,1)
    for u in np.linspace(.32,w-.32,5):
        if min(abs(u-d[0])for d in h.door)<1.015:continue
        m.box((u,-.351,1.54),(.231,.293,2.969),'Black bronze',.016)
        m.box((u,-.419,.309),(.313,.358,.597),IRON,.011)
        for zz in (.585,.719,2.411,2.691,2.812):
            m.box((u,-.454,zz),(.325,.357,.071),'Black bronze',.006)
    m.box((x,-.394,2.939),(w+.042,.18,.591),IRON,.014)
    print_line(m,'THE WHITE BEAR',x,-.509,2.943,4.221,.276,'Bone china',1)
    for u in [1.14,w-1.14]:
        m.box((u,-.286,3.708),(.121,.546,.053),IRON,.006)
        m.band(u,-.581,3.661,.141,.172,'Black bronze',14,.085)
        m.band(u,-.581,3.579,.115,.021,'Lamp globe',14)
def build():
    p=Package('Gable',certified([192812693,150084244],['Environment Agency LiDAR, local DSM minus DTM. Contains public sector information licensed under the Open Government Licence v3.0.','© OpenStreetMap contributors, ODbL 1.0']))
    plates=[]
    for index,func,photo,peak in [(31,bear,150084244,10.4),(82,lanterns,192812693,21.2)]:
        h=Outlet(book()['shops'][index]);m=Module()
        func(m,h)
        pp=shift(m.block(),h.p,h.a)['p']
        print(index,'surface',len(m.f),'max',pp.max(0)[2]-h.base,'mask',permitted(pp[:,:2]).mean())
        p.block(m,h.p,h.a,h.desc,'Blocks',True)
        p.notes.append(dict(seq=index,label=h.desc,wall=h.wall,photo=photo,roofSurvey=peak,review='Measured width and alignment. Photo-derived elevations. Ornament, wall coursing, roof details and glazing divisions inferred. Storefront retained at the street boundary.'))
        shots=[(-.09,-18.2,1.69,8.5,75),(-4.45,-13.6,1.68,6.4,78),(2.6,-8.721,1.68,5.1,74),(.75,-6.16,1.69,2.034,72),(-1.92,-1.989,1.69,2.93,83)]
        if index==82:shots+=[(-.3,-19.452,6.4,12.633,78),(1.512,-12.89,12.2,15.211,73),(-3.38,-8.12,17.631,18.721,73),(-.4,-21.441,1.694,10.98,88)]
        for ux,y,z,d,fov in shots:
            plates.append(view(h.p,h.a,(h.x+ux,y,z),(h.x,-.416,d),1710+len(plates),fov))
    csv_view(plates,'TavernSky')
    p.save()
if __name__=='__main__':build()
