"""Full-size terrace joinery assembled on a two-sided survey plane.
Every opening has solid reveals, sill, meeting rails and separate bars.
The window seed follows the room, not the viewer. Details measured in m.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from craft import *
from workshop import studs,fielded,knock,letterslot,lock,bell,lamp
from lettering import prism_xz
from equipment import sphere
S='Dressed';C='Cill white';I='Tarred iron';P='Portland';J='Stone sash';E='Reveals';B='Black bronze';M='Bell metal'
MAT={'channel':P,'render':P,'stock':'Stock','brown':'Lambeth stock','red':'Brick red','arcade':P,'stone':'Limestone grey','zinc':'Inky','grey':'Slate','concrete':'Concrete','dark':'PPC dark'}
W=2.346
H=3.492
FACE=-.208
def clip(m,x,y,z,w,h,mat,dy=.24,bevel=0.,shade=.0):
    if w>.0024 and h>.0024:m.box((x,y+dy*.5,z+h*.5),(w,dy,h),mat,bevel,shade=shade)
def out(m,x0,y,z,v,h):
    return (x0+v[0]*cos(h),y,z+v[1]*sin(h))
def curve(m,a,y,z,r,h,ab,girth,col,steps=25):
    m.arc(a,y,z,r,h,ab[0],ab[1],girth,col,steps,7)
def arch_band(m,c,y,z,r,h,extra,d,mat,n=20,keystone=''):
    for j in range(n):
        a,b=pi*(j+.013)/n,pi*(j+.987)/n
        key=bool(keystone and j==n//2)
        pitch=extra+(.073 if key else .0)
        shape=[(c+cos(t)*w,z+sin(t)*h0)for w,h0,t in ((r,h,a),(r,h,b),(r+pitch,h+pitch,b),(r+pitch,h+pitch,a))]
        prism_xz(m,sh.Polygon(shape),y-(.033 if key else .0),d,keystone if key else mat)
def voussoirs(m,x0,z,w,mat,corner=False):
    # Gauged soldier bricks over a flat head, with splayed mortar joints.
    w+=.059
    steps=17 if w>1.11 else 15
    m.box((x0,FACE-.012,z+.132),(w+.092,.05,.269),'Lime')
    for j in range(steps):
        a=(j+.039)/steps-.5;b=(j+.962)/steps-.5
        cap=corner and j==steps//2
        up=.303 if cap else .261
        pts=[(x0+w*a,z),(x0+w*b,z),(x0+(w+.271)*b,z+up),(x0+(w+.271)*a,z+up)]
        prism_xz(m,sh.Polygon(pts),FACE-(.093 if cap else .053),.09,S if cap else mat)
def radial(m,x0,y,z,w,h,paint,pattern='fan'):
    curve(m,x0,y,z,w*.496,h,(.0,pi),.023,paint)
    if pattern=='plain':return
    curve(m,x0,y-.006,z,w*.181,h*.37,(.0,pi),.012,paint,17)
    for a in np.linspace(.12,pi-.12,8):
        x1=w*.5*cos(a);z1=h*sin(a)
        m.tube((x0+x1*.351,y,z+z1*.36),(x0+x1*.98,y,z+z1*.98),.009,paint,7)
    if pattern in ('ogee','loop','trellis','trellisPair','lozenge'):
        for s in (-1,1):
            for rad in (.269,.411):
                aa=np.linspace(.0,pi,12)
                pts=[(x0+s*(rad*.303+rad*.428*cos(v))*w,y-.002,z+sin(v)*h*.769)for v in aa]
                for u,v in zip(pts,pts[1:]):m.tube(u,v,.009,paint,6)
def opening(m,width,bot,h,typ,arch=.0,ground=False,face=FACE):
    # The rectangular jamb between adjacent openings. Rounded spandrels
    # cover the extra corners of the window plane at the arch.
    mm=MAT[typ];radius=width*.5
    low=-.676 if ground else 0.
    right=(W-width)*.5
    for d in (-1,1):clip(m,d*(radius+right*.5),face,low,right,H-low,mm,.318)
    clip(m,0,face,low,width,bot-low,mm,.318)
    top=bot+h
    clip(m,0,face,top,width,H-top,mm,.318)
    if arch>.001:
        for d in (-1,1):
            points=[(d*radius,top)]+[(d*radius*cos(a),top-arch+arch*sin(a))for a in np.linspace(0.,pi*.5,17)]
            prism_xz(m,sh.Polygon(points),face,.239,mm)
    for side in (-1,1):
        m.box((side*(radius-.014),face+.102,(top+bot)*.5),(.031,.169,h+.005),'Reveals',shade=.462)
    if ground:
        for z,d,h0,co in [(.074,.078,.243,'Stone'),(.194,.099,.077,J),(.257,.044,.048,E)]:
            if z+h0<bot:m.box((0,face-d*.5,z),(W,d,h0),co,.004)
    if typ in ('channel','arcade'):
        for level in np.arange(.366,H-.03,.374):
            x0=0.
            if bot-.014<level<top+.01:
                x0=radius
                if arch>.001 and level>top-arch:
                    x0=radius*sqrt(max(0.,1.-((level-top+arch)/arch)**2))
            for d in (-1,1):
                length=W*.5-x0
                m.box((d*(x0+length*.5),face-.002,level),(length,.017,.019),'Reveals',.004)
                m.box((d*(x0+length*.5),face-.01,level+.013),(length,.018,.009),'Stone sash')
def timber(m,x0,y,z,w,h,kind,room,paint=C,shut=0):
    # A pair of real sliding sashes on separate tracks. The parallax
    # shader has a single continuous frustum through both of them.
    m.panel(x0,y+.022,z,w,h,'Half blind' if shut else 'Window',room)
    m.frame(x0,y-.019,z,w+.061,h+.052,.054,.087,paint,.007,.103)
    for side in (-1,1):
        yy=y-.057 if side>0 else y-.092
        b=h*.5-.023;cz=z+side*(h*.25-.007)
        m.frame(x0,yy,cz,w-.044,b,.036,.047,paint,.004)
        m.frame(x0,yy-.014,cz,w-.115,b-.071,.013,.034,paint,.002,shade=.11)
        nx,nz={'bar':(3,2),'plain':(1,1),'margin':(1,1),'eight':(2,2),'shortSix':(3,1),'casements':(2,1),'six':(3,1),'thin':(2,1),'small':(4,2)}.get(kind,(3,2))
        for k in range(1,nx):m.box((x0+(w-.107)*(k/nx-.5),yy-.017,cz),(.017,.043,b-.065),paint,.003)
        for k in range(1,nz):m.box((x0,yy-.017,cz+(b-.061)*(k/nz-.5)),(w-.094,.046,.019),paint,.003)
        if kind=='margin':
            for s in (-1,1):
                m.box((x0+s*(w*.5-.183),yy-.019,cz),(.018,.048,b-.062),paint,.002)
            m.box((x0,yy-.016,cz+side*(b*.5-.167)),(w-.102,.046,.019),paint,.002)
    m.box((x0,y-.106,z),(w-.063,.067,.052),paint,.004)
    if w>=.9:
        for s in (-1,1):
            m.box((x0+s*.232*w,y-.132,z-.5*h+.056),(.087,.016,.023),'Bronze',.003)
            m.box((x0+s*.232*w,y-.149,z-.5*h+.062),(.068,.024,.014),M,.003)
def hood(m,x,y,z,w,kind,mat=S):
    for s in (-1,1):
        a=x+s*(w*.5-.068)
        m.box((a,y-.037,z-.139),(.104,.157,.303),mat,.017)
        m.box((a,y-.113,z-.057),(.11,.111,.144),mat,.018)
        m.tube((a-.059,y-.131,z-.145),(a+.059,y-.131,z-.145),.059,mat,15)
    for d,q,h,dz,ma in [(.226,.083,.076,.026,E),(.333,.18,.094,.074,mat),(.37,.228,.041,.122,J)]:
        m.box((x,y-d*.39,z+dz),(w+q,d,h),ma,.008)
    if kind in ('pediment','openHood','reeded'):
        if kind!='openHood':
            prism_xz(m,sh.Polygon([(x-w*.5,z+.133),(x+w*.5,z+.133),(x,z+.422)]),y-.11,.107,mat)
        for s in (-1,1):
            st=(x+s*(w*.5+.094),y-.144,z+.17);end=(x+s*.005,y-.144,z+.449)
            m.tube(st,end,.049,mat,8)
            m.tube((st[0],y-.216,z+.204),(end[0],y-.216,z+.479),.027,J,7)
    if kind=='segment':
        for d,r,g in ((.089,.331,.073),(.166,.401,.031),(.234,.358,.024)):
            m.arc(x,y-d,z+.146,w*.537,r,.05,pi-.05,g,mat,32,8)
def bay(m,bot,h,w,kind,room,edge='both'):
    # Timber-cased canted oriel. Interior planes are distinct on each face.
    a=w*.5
    xy=[(-a,-.201),(-a*.604,-.739),(a*.604,-.739),(a,-.201)]
    for j,(A,B0)in enumerate(zip(xy,xy[1:])):
        angle=math.atan2(B0[1]-A[1],B0[0]-A[0]);d=math.dist(A,B0)
        with basis(m,*np.mean([A,B0],0),0.,angle):
            clip(m,0.,-.034,bot-.243,d+.036,.334,'Stone sash',.119,.012)
            clip(m,0.,-.067,bot+h-.019,d+.061,.189,C,.151,.01)
            clip(m,0.,-.089,bot-.052,d+.11,.107,S,.173,.008)
            timber(m,0.,.021,bot+h*.5,d-.057,h,kind if j==1 else 'plain',room+j)
            for side in (-1,1):m.box((side*d*.5,-.091,bot+h*.5),(.076,.142,h+.057),S,.011)
            if edge=='crown':
                for r in np.linspace(-d*.448,d*.448,max(2,round(d/.142))):
                    m.band(r,-.086,bot+h+.326,.023,.339,C,7,.039)
                    m.band(r,-.086,bot+h+.297,.039,.046,J,7)
                m.box((0.,-.099,bot+h+.523),(d+.108,.166,.102),C,.008)
    for zz,mat,above in [(bot-.189,J,False),(bot+h+.059,'Dull lead',True)]:
        m.poly([(x0,y0,zz)for x0,y0 in xy],TRI if above else TRI[:,::-1],mat)
def sash_open(m,wall,level,sash,lintel,shape,variant=0):
    ground=level=='low'
    wide='broad'in shape
    w=1.353 if not wide else 1.681
    bot,bh={'low':(.713,2.067),'tall':(.268,2.572),'main':(.559,2.185),'short':(.747,1.794),'attic':(.913,1.548)}[level]
    arc=lintel in ('arch','arcade')or 'round' in shape
    if arc and ground:bot=.593;bh=2.332
    curve_h=min(.519,w*.43)if arc else 0.
    if 'blind' in shape:
        clip(m,0.,FACE,0.,W,H,MAT[wall],.333)
        clip(m,0.,FACE-.012,bot,w,bh,E,.03,shade=.44)
        clip(m,0.,FACE-.022,bot+.055,w-.11,bh-.11,MAT[wall],.044,shade=.29)
        voussoirs(m,0.,bot+bh,w,MAT[wall])
        return
    opening(m,w,bot,bh,wall,curve_h,ground)
    sr=bot+bh-curve_h
    room=2+(variant*13+int(bot*12)+int(w*13))%82
    if 'bay' in shape:
        clip(m,0.,-.007,bot,w,bh,'Reveals',.084,shade=.77)
        bay(m,bot,bh,1.896,sash,room,'crown' if 'crown' in shape else '')
    else:
        timber(m,0.,-.054,(bot+sr)*.5,w,sr-bot,sash,room,C,variant==6)
        if arc:
            m.panel(0.,-.037,sr+curve_h*.5,w,curve_h,'Office',room)
            radial(m,0.,-.098,sr,w,curve_h,C,'loop' if 'lace' in shape else 'fan')
            arch_band(m,0.,-.251,sr,w*.5,curve_h,.18,.126,MAT[wall],19,S if lintel=='arcade' else '')
            if wall in ('render','channel','arcade'):
                m.arc(0.,-.258,sr,w*.52,curve_h+.038,.0,pi,.028,S,31,7)
            for s in (-1,1):clip(m,s*(w*.5+.062),-.283,sr-.052,.197,.081,C,.113,.004)
        elif lintel in ('flat','red')and wall in ('stock','brown','red'):
            voussoirs(m,0.,sr,w,'Brick red' if lintel=='red' else MAT[wall])
        if lintel in ('hood','mould','segment','pediment','architrave') and not arc:
            for d,dy,w1,th in [(.045,.124,.052,J),(.083,.104,.118,S),(.107,.14,.021,C)]:
                for s in (-1,1):
                    m.box((s*(w*.5+w1*.5+.009),FACE-d*.5,(bot+sr)*.5),(w1,dy,bh+.116),th,.005)
                m.box((0.,FACE-d*.5,sr+w1*.5),(w+w1*2+.029,dy,w1),th,.004)
            if lintel in ('hood','segment','pediment'):hood(m,0.,-.237,sr+.13,w+.19,lintel)
        for z0,depth,thick,m0,extra in [(bot-.052,.418,.112,S,.223),(bot-.119,.36,.051,J,.177),(bot-.018,.435,.019,C,.256)]:
            m.box((0.,-.183,z0),(w+extra,depth,thick),m0,.008)
        if 'apron' in shape:
            m.box((0.,-.24,bot-.256),(w+.021,.087,.239),S,.009)
            m.frame(0.,-.287,bot-.269,w-.148,.167,.017,.036,J,.004)
PAINT={'ink':'West End door ink','black':'West End door black','navy':'Prussian','iron':'PPC dark',
       'timber':'Walnut','pale':'Cill white','anthracite':'Gunmetal','green':'West End door green',
       'red':'West End door wine','white':'Ivory lacquer','slate':'West End door sky'}
def leaf(m,x0,y,z,ww,h,style,finish,small=False):
    paint=PAINT.get(finish,finish);metal='Old gilt' if finish not in ('slate','iron','anthracite') else 'Nickel'
    with basis(m,x0,y,z,scale=(ww/1.061,1.,h/2.127)):
        m.box((0.,.046,1.0635),(1.061,.092,2.127),paint,.014)
        m.frame(0.,-.022,1.064,1.174,2.19,.081,.118,J,.007)
        m.frame(0.,-.033,1.064,1.113,2.17,.032,.103,paint,.006)
        if style in ('trellisPair','trellis','lozenge','openHood','bracket'):
            m.panel(0.,-.013,1.572,.835,.816,'Office',39)
            m.frame(0.,-.036,1.572,.873,.847,.041,.062,paint,.006)
            for u in (-1,1):
                for v in (-1,1):
                    m.tube((.406*u,-.068,1.572),(.0,-.068,1.572+.395*v),.012,paint,7)
            if style in ('trellis','trellisPair','openHood','bracket'):
                for a0 in (-.214,.0,.214):m.box((a0,-.069,1.576),(.021,.029,.773),paint,.003)
                m.box((0.,-.072,1.579),(.811,.029,.022),paint,.002)
            for s in (-1,1):fielded(m,s*.226,-.031,.535,.399,.649,paint,B)
        elif style in ('three','seven'):
            for z0,h0 in ((.4,.41),(1.245,.638),(1.864,.31)):
                if style=='three':fielded(m,0.,-.026,z0,.871,h0,paint,B)
                else:
                    for d in (-1,1):fielded(m,d*.219,-.026,z0,.39,h0,paint,B)
            if style=='seven':fielded(m,.0,-.021,.775,.795,.196,paint,B)
        elif style in ('apartment','aluminium'):
            m.panel(0.,-.01,1.175,.834,1.652,'Office',202)
            m.frame(0.,-.026,1.175,.862,1.719,.045,.064,paint,.006)
            m.box((0.,-.071,.824),(.84,.072,.103),paint)
            m.tube((.322,-.113,.579),(.322,-.113,1.676),.021,metal,14)
            for z0 in (.687,1.551):m.tube((.322,-.014,z0),(.322,-.117,z0),.022,metal,12)
        else:
            for d in (-1,1):
                for z1,h1 in ((.445,.522),(1.256,.678),(1.846,.364)):
                    fielded(m,d*.226,-.023,z1,.382,h1,paint,B)
                    m.frame(d*.226,-.049,z1,.265,h1-.126,.012,.016,paint,.003)
            if not small:knock(m,.0,-.035,1.557,metal)
        if style not in ('apartment','aluminium'):
            letterslot(m,.0,-.042,.966 if style in ('trellis','trellisPair','lozenge','openHood','bracket')else .809,metal)
        lock(m,.456,-.025,1.091,metal)
        for z1 in (.308,1.146,1.917):
            m.band(-.503,-.039,z1,.016,.155,metal,10)
        m.box((.0,-.015,.096),(.974,.031,.092),metal,.004)
        studs(m,0.,-.031,.101,.934,.064,.004,'Bronze')
        m.box((0.,-.056,.153),(1.032,.073,.034),paint,.004,rotate(-.18,'x'))
def entrance(m,wall,style,finish):
    pair=style=='trellisPair'
    width=1.834 if pair else 1.294
    roundtop=style in ('fan','ogee','consoleFan','reeded','lozenge','three','seven')
    start=.132;fanZ=2.379
    cap=fanZ+(.583 if roundtop else .406)
    opening(m,width,start,cap-start,wall,.583 if roundtop else .0,True)
    # Stones and brass weather bar at the threshold.
    m.box((0.,-.022,.024),(width+.238,1.027,.221),'Aberdeen granite',.013)
    m.box((0.,-.058,.13),(width+.146,.813,.063),J,.008)
    m.box((.0,.213,.164),(width,.083,.012),M,.002)
    for side in (-1,1):
        dx=side*(width*.5-.029)
        m.box((dx,.147,1.241),(.092,.548,2.281),P,.004,shade=.244)
        for off,d,bar in ((.031,.177,.12),(.079,.111,.037),(.121,.083,.031)):
            clip(m,side*(width*.5+off),-.24-off,.148,bar,2.236 if roundtop else cap-.12,S,d,.005)
        clip(m,side*(width*.5+.057),-.368,.092,.221,.272,J,.191,.008)
        clip(m,side*(width*.5+.057),-.371,fanZ-.051,.235,.092,S,.178,.009)
    fy=.314
    m.box((0.,.451,1.344),(width+.021,.184,2.578),B,shade=.52)
    if pair:
        for s in (-1,1):leaf(m,s*.449,fy,.138,.841,2.149,style,finish,True)
    else:leaf(m,.0,fy,.138,1.114,2.147,style,finish)
    m.box((0.,.217,fanZ-.061),(width+.026,.293,.102),S,.011)
    m.box((0.,.094,fanZ-.021),(width+.025,.092,.038),J,.007)
    m.panel(0.,.294,(cap+fanZ)*.5,width-.026,cap-fanZ,'Office',7)
    if roundtop:
        radial(m,0.,.119,fanZ,width-.034,.565,C,style)
        arch_band(m,.0,-.262,fanZ,width*.5,.582,.168,.182,
                   'Stock' if wall in('brown','stock') else S,19,'Dressed')
        m.arc(0.,-.288,fanZ,width*.5+.04,.611,.0,pi,.027,C,30,7)
        m.arc(0.,-.276,fanZ,width*.5+.144,.723,.0,pi,.021,S,30,7)
    else:
        m.frame(.0,.039,(fanZ+cap)*.5,width+.011,cap-fanZ+.037,.054,.137,C,.005)
        for k in range(-1,2):clip(m,k*width*.238,-.021,fanZ+.027,.022,cap-fanZ-.041,S,.067,.004)
    if style in ('bracket','openHood','consoleFan','reeded','square'):
        hood(m,.0,-.287,cap+.041,width+.169,style)
    if style in ('trellis','trellisPair'):
        for side in (-1,1):
            with basis(m,side*(width*.5+.094),-.627,.056,ang=pi*.5):
                m.frame(0.,.0,1.246,.752,2.495,.046,.068,S,.003)
                for k in range(4):
                    for d in (-1,1):
                        m.tube((-.331*d,0.,.612*k+.04),(.331*d,.0,.612*(k+1)+.04),.016,S,6)
        m.box((.0,-.683,2.623),(width+.41,1.046,.109),C,.012)
        for j in range(6):
            m.box((.0,-.688,2.714+j*.044),(width+.41-.12*j,1.037-j*.127,.071),'Roof lead',.012)
    # Door number is typeset separately using the verified address.
    m.box((-.384,-.303,2.286),(.013,.021,.016),B)
    m.box((.0,-.283,2.307),(.394,.084,.135),B,.013)
    m.frame(.0,-.336,2.307,.381,.128,.012,.018,'Old gilt',.003)
    bell(m,-(width*.5+.066),-.373,1.258)
def finial(m,x,y,z,mat,form):
    if form in ('spear','low'):
        m.band(x,y,z+.023,.028,.046,mat,7,.011)
        m.band(x,y,z+.086,.031,.089,mat,7,.002)
        m.band(x,y,z+.023,.016,.028,mat,7,.03)
    elif form=='torch':
        m.band(x,y,z+.032,.02,.054,mat,7,.034)
        m.band(x,y,z+.078,.032,.043,mat,8,.012)
        sphere(m,x,y,z+.121,.029,.029,.058,'Old gilt')
def honeysuckle(m,x0,y,z,k=.113):
    # Cast anthemion lobes with a bead, connected at the base.
    for q in range(-2,3):
        a=q*.321
        m.tube((x0,y,z),(x0+k*sin(a),y,z+k*(1.776-.217*abs(q))),.007,I,6)
        m.tube((x0+k*sin(a),y,z+k*(1.776-.217*abs(q))),(x0+k*1.098*sin(a),y,z+k*(1.91-.217*abs(q))),.017,I,6,.003)
    m.tube((x0,y-.032,z),(x0,y+.026,z),.028,I,9)
def grille(m,w,z,depth,kind,outer=False):
    low=kind=='low'
    h=.769 if low else .972
    y=-depth
    pitch=.126 if outer else .159
    intervals=max(2,round(w/pitch));rail=S if kind=='stone'else I
    for up,dy,dz in ((.087,.044,.041),(h-.117,.032,.035),(h,.064,.061)):
        m.box((0.,y,z+up),(w+.004,dy,dz),rail,.005)
    if not outer:
        m.box((0.,-(depth+.08)*.5,z-.043),(w+.015,depth-.057,.167),J,.011)
        m.box((0.,-(depth+.091)*.5,z+.032),(w+.034,depth-.043,.049),'Dull lead',.003)
        for s in (-1,1):
            x0=s*(w*.5-.026)
            for up in (.085,h-.117,h):m.box((x0,-(depth+.158)*.5,z+up),(.043,depth-.139,.049),rail,.004)
            for yy in np.arange(-depth+.104,-.237,.137):
                m.box((x0,yy,z+h*.5),(.023,.023,h),rail,.003)
            if depth>.61:
                m.tube((s*w*.35,-.216,z-.391),(s*w*.35,-depth+.064,z-.106),.037,I,7)
                m.box((s*w*.35,-.306,z-.151),(.083,.247,.284),S,.014)
    for j in range(intervals+1):
        x0=w*(j/intervals-.5)
        big=j in (0,intervals) or (j%8==0 and outer)
        if kind=='stone':
            m.band(x0,y,z+.489,.036,.911,J,8)
            for step,ra,rb,h0 in [(.137,.068,.056,.136),(.312,.036,.079,.248),(.492,.079,.036,.109),(.614,.036,.041,.171),(.751,.041,.074,.107),(.842,.079,.066,.074)]:
                m.band(x0,y,z+step,ra,h0,S,9,rb)
        else:
            width=.034 if big else .017
            m.box((x0,y,z+h*.5),(width,width,h+.016),rail)
            if big:
                for dz in (.097,h-.131,h):m.band(x0,y,z+dz,.034,.068,rail,8)
                m.band(x0,y,z+h+.046,.048,.091,rail,10,.02)
                m.band(x0,y,z+h+.116,.019,.065,rail,8,.001)
            elif outer:finial(m,x0,y,z+h,I,kind)
        if j>0 and kind in ('iron','anthemion','bar') and j%2==0:
            a=x0-w/intervals
            if kind=='anthemion':honeysuckle(m,a,y,z+.11)
            for s in (-1,1):
                m.arc(a+s*.061,y,z+.542,.058,.294,.0,2*pi,.008,I,13,6)
                m.arc(a+s*.054,y,z+h-.129,.044,.042,0,2*pi,.009,I,10,6)
    if outer:
        m.box((.0,y,z-.074),(w+.011,.146,.22),'Stone',.008)
def return_rail(m,w,kind):
    # Short right and left returns stop at the door opening.
    with basis(m,0.,-.838,.0,pi*.5):grille(m,w,.103,0.,kind,True)
def fluted(m,x,y,z,h,r,order):
    for a,k1,k2,h1 in ((.026,1.392,1.36,.049),(.057,1.24,1.201,.028),(.081,1.17,1.096,.019),(.498,1.0,.828,.827),(.911,.913,1.236,.081),(.965,1.358,1.377,.032)):
        m.band(x,y,z+a*h,r*k1,h*h1,P,22,r*k2)
    m.box((x,y,z+h*.986),(r*3.16,r*3.16,h*.031),S,.012)
    m.box((x,y,z+h*.024),(r*2.784,r*2.784,h*.045),J,.007)
    for a in np.arange(18)*2*pi/18:
        v=(cos(a),sin(a))
        m.tube((x+v[0]*r,y+v[1]*r,z+h*.092),(x+v[0]*r*.827,y+v[1]*r*.827,z+h*.891),r*.039,S,6)
    if order in ('ionic','leafPorch','column'):
        for sx in (-1,1):
            m.tube((x+sx*r*.932,y+r,z+h*.93),(x+sx*r*.932,y-r*1.161,z+h*.93),r*.424,S,15)
            m.arc(x+sx*r*.932,y-1.198*r,z+h*.93,.316*r,.316*r,0,2*pi,.009,E,14,6)
        if order!='ionic':
            for a in np.arange(12)*2*pi/12:
                v=(cos(a),sin(a))
                m.tube((x+v[0]*r*.818,y+v[1]*r*.818,z+h*.854),(x+v[0]*r*1.269,y+v[1]*r*1.269,z+h*.928),r*.201,S,7,r*.093)
def portico(m,style):
    for s in (-1,1):fluted(m,.877*s,-1.308,.183,2.827,.138,style)
    for z,w,h,d,cl in [(3.053,2.218,.097,1.523,S),(3.144,2.267,.071,1.57,J),(3.247,2.268,.147,1.579,P),(3.341,2.331,.071,1.664,S),(3.428,2.462,.098,1.749,J)]:
        m.box((0,-.083-d*.5,z),(w,d,h),cl,.012)
    m.box((.0,-.765,.037),(2.359,1.713,.242),P,.011)
    m.box((.0,-.813,.157),(2.394,1.739,.048),S,.006)
    for x0 in np.linspace(-1.083,1.083,16):m.box((x0,-1.683,3.273),(.066,.133,.112),S,.006)
    m.band(0,-.879,2.982,.127,.104,B,14)
    m.band(0,-.879,2.926,.103,.045,'Kerb LED',15)
def crown(m,kind):
    if kind=='stone':
        m.box((0.,-.138,-.069),(W,.403,.143),P,.006)
        m.box((0.,-.126,.031),(W,.469,.059),J,.005)
        m.box((0.,-.157,-.154),(W,.326,.044),E)
        return
    if kind=='greekKey':
        m.box((0.,-.232,.02),(W,.087,.252),P)
        for k in range(7):
            x0=W*((k+.5)/7-.5)
            for dx,z,w,h in ((.0,.11,.294,.022),(.0,-.068,.289,.023),(-.131,.032,.023,.139),(.0,.026,.154,.024),(.104,.062,.019,.087)):
                m.box((x0+dx,-.287,z),(w,.038,h),J)
        return
    for z,d,h0,mat in [(-.271,.139,.036,E),(-.218,.184,.073,S),(-.157,.221,.046,J),(-.122,.319,.064,S),(-.054,.349,.081,P),(.0,.405,.048,S)]:
        m.box((0.,-.184-d*.5,z),(W,d,h0),mat,.004)
    if kind in ('dentil','brickdentil','modillion'):
        size=8 if kind=='modillion' else 14
        for q in range(size):
            a=(q+.5)*W/size-W*.5
            m.box((a,-.369,-.314),(.094,.183,.098),'Brick red'if kind=='brickdentil' else S,.005)
            if kind=='modillion':
                m.box((a,-.313,-.387),(.103,.126,.083),J,.007)
                m.tube((a-.053,-.382,-.367),(a+.053,-.382,-.367),.036,J,12)
def order(m,kind):
    if kind=='column':fluted(m,0.,-.521,.246,6.498,.227,kind)
    elif kind in ('giant','pilaster'):
        high=6.724 if kind=='giant'else H-.103
        m.box((0.,-.273,high*.5),(.42,.257,high),P,.014)
        for s in (-1,1):m.box((s*.177,-.423,high*.5),(.031,.056,high-.023),S,.006)
        for z,d,h in ((.09,.551,.191),(.232,.503,.141),(.351,.468,.083),(high-.383,.47,.16),(high-.226,.538,.148),(high-.081,.621,.132)):
            m.box((0.,-.338,z),(d,.302,h),S,.007)
        for i in range(7):
            m.box((.054*(i-3),-.421,high-.332),(.028,.065,.283),J,.007)
    elif kind=='quoin':
        for i in range(9):m.box((0.,-.244,H*(i+.5)/9),(.389 if i%2 else .537,.183,H/9-.016),P,.011)
    elif kind=='rwp':
        # Lead offset, iron hopper, socketed downpipe and pipe brackets.
        m.band(0.,-.351,H*.5,.047,H,I,12)
        for z0 in (.253,1.992):
            m.band(0.,-.351,z0,.066,.082,B,13)
            m.box((0.,-.289,z0),(.193,.191,.045),I,.007)
def door_garage(m,finish):
    width=1.992
    opening(m,width,.06,2.637,'render',.0,True)
    for s in (-1,1):
        a=s*.494
        m.box((a,-.044,1.368),(.978,.142,2.649),PAINT[finish],.015)
        for k in range(8):m.box((a+.11*(k-3.5),-.131,1.066),(.101,.041,1.892),PAINT[finish],.008)
        m.panel(a,-.128,2.342,.846,.5,'Window',10)
        m.frame(a,-.147,2.341,.941,.633,.052,.093,C,.004)
        for dx in (-.144,.144):m.box((a+dx,-.178,2.343),(.024,.061,.561),C,.004)
        m.box((a,-.188,2.345),(.846,.043,.027),C,.004)
        lock(m,s*.129,-.163,.998,'Bronze')
        for z0 in (.229,1.856):
            m.box((s*.813,-.171,z0),(.382,.057,.044),I,.004)
            m.band(s*.966,-.211,z0,.023,.219,I,10)
            studs(m,s*.82,-.203,z0,.23,.019,.007,B)
    clip(m,.0,-.337,2.696,2.169,.201,S,.314,.009)
    clip(m,.0,-.403,.008,2.138,.068,'Aberdeen granite',.618,.005)
def attic(m,typ,side='middle',light=True,left=.0,right=.0):
    # Make a slate roof from the parapet toward the rear pitch. All party
    # lines share the same planes. A separate offset for every dormer cheek.
    a=W*.5;thin=typ=='slate'
    o=.04
    if typ=='lowMansard':pts=[(-.07,0.),(1.829,1.385),(4.5,2.213)]
    elif typ=='slate':pts=[(-.103,.0),(4.5,2.206)]
    elif typ=='gambrel':pts=[(-.135,.0),(1.384,1.697),(4.5,2.212)]
    else:pts=[(-.069,.0),(.864,1.808),(4.5,2.209)]
    pts+= [(9.-u,v)for u,v in reversed(pts[:-1])]
    for t,((y,z),(u,v))in enumerate(zip(pts,pts[1:])):
        d=math.hypot(u-y,v-z);ang=math.atan2(v-z,u-y)
        with basis(m,0.,(u+y)*.5,(v+z)*.5,ang,'x'):
            m.box((0,0,-.047),(W+.003,d+.024,.109),'Court • Welsh slate')
            count=round(d/.164)
            for q in range(count):
                m.box((0,d*((q+.5)/count-.5),.014),(W+.002,d/count-.014,.039),'Slate',.003)
            for b in (-1,1):
                m.box((b*a,0,.028),(.051,d+.005,.058),'Dull lead',.006)
                if side=='both' or side==('left' if b<0 else 'right'):
                    m.box((b*(a-.064),0.,.105),(.127,d+.021,.316),'Stock')
                    m.box((b*(a-.064),0.,.28),(.154,d+.029,.067),'Lime',.004)
    m.box((0.,4.5,2.247),(W,.143,.086),'Roof lead',.019)
    for s in (-1,1):
        if side in ('both',('right' if s>0 else 'left')):
            with basis(m,s*(a-.079),0.,.0,pi*.5):prism_xz(m,sh.Polygon(pts),-.073,.151,'Stock')
    if light and not thin:
        y=.133 if typ!='lowMansard' else .568
        m.box((0.,y+1.087,.943),(1.201,2.173,1.799),'Roof lead')
        m.box((0.,y+1.153,1.866),(1.347,2.437,.094),'Dull lead',.008)
        m.box((0.,y-.025,1.793),(1.267,.153,.084),C,.009)
        m.box((0.,y-.062,.315),(1.265,.351,.129),J,.014)
        timber(m,0.,y-.061,1.015,1.037,1.253,'shortSix',47)
        for s in (-1,1):clip(m,s*.589,y-.081,.283,.073,1.406,C,.192,.007)
    if left or right:
        # Vary the bay width continuously to the rear party line. Keep
        # adjacent bays welded, and evaluate normals after the projection.
        for p in m.p:
            p[:,0]+=np.clip(p[:,1]/9.,0.,1.)*(left+(p[:,0]/W+.5)*(right-left))
def cheek(m,style):
    clip(m,0.,FACE,.0,W,H,MAT[style],.32)
def chimneys(m):
    m.box((0.,0.,.984),(.558,1.649,2.093),'Stock')
    for z,w,d in ((1.712,.638,1.716),(1.826,.683,1.819),(2.081,.724,1.845)):
        m.box((0.,0.,z),(w,d,.093),'Brick red',.006)
    for k in range(4):
        y=(k-1.5)*.378
        m.band(0.,y,2.383,.145,.545,'Brick red',15,.106)
        m.band(0.,y,2.616,.139,.069,'Brick red',15,.121)
        m.band(0.,y,2.657,.079,.005,'Black bronze',13)
def kit(code):
    name,*args=code
    row={'HouseSash':sash_open,'HouseDoor':entrance,'HouseOrder':order,'HouseCornice':crown,
         'HouseCheek':cheek,'HouseRoof':attic,'HouseFlues':chimneys,'HouseGarage':door_garage,
         'HousePortico':portico,'HouseGrille':grille,'HouseReturn':return_rail}
    if name not in row:return
    m=Module()
    row[name](m,*args)
    return m.block()
