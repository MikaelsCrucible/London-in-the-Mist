"""Working joiner's and shopfitter's tools, in survey metres.
Outside is negative Y. The back of the shop, not a photograph, is visible
through a separate glass mesh. Combine measured typologies at their site.
"""
import sys,math,functools,contextlib,re,itertools,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from joinery import R,D,pk,Module,np,rotate,sin,cos,sqrt,pi,anchored
from workshop import fielded,studs,knock,lock,letterslot,bell,lamp
from mixed_type import cast
from lettering import prism_xz
import shapely as sh
from random import Random
TRI=np.array([[0,1,2],[0,2,3]],'i')
def soft(m,x,y,z,w,h,mat='Reveals',depth=.048,bead=.012):
    if w>.1 and h>.09:m.frame(x,y,z,w,h,.026,depth,mat,bead)
def reveal(m,x,y,z,w,h,mat='Old oak',thick=.093,deep=.21,b=.009,external=.03):
    m.frame(x,y+deep*.492,z,w+thick*1.97,h+thick*1.97,thick,deep,mat,b,shade=.11)
    m.frame(x,y-.003,z,w+thick*1.81,h+thick*1.81,external,.042,mat,.007)
    return y
@contextlib.contextmanager
def basis(m,x=0.,y=0.,z=0.,ang=0.,axis='z',scale=(1.,1.,1.)):
    xf=m.xform;tr=m.t
    m.xform=xf@rotate(ang,axis)@np.diag(scale)
    m.t=tr+xf@np.array([x,y,z])
    try:yield m
    finally:m.t=tr;m.xform=xf
def glass(m,x,y,z,w,h,mat='Plate • shop'):
    # Four corners CCW viewed from the street.
    m.poly([(x-w*.5,y,z-h*.5),(x+w*.5,y,z-h*.5),(x+w*.5,y,z+h*.5),(x-w*.5,y,z+h*.5)],TRI,mat)
def raised(m,x,y,z,w,h,wood,inner=None,trim=None):
    m.box((x,y+.008,z),(w,.075,h),wood,.012)
    if min(w,h)<.138:return
    m.frame(x,y-.036,z,w-.046,h-.034,.036,.053,trim or wood,.006,.13)
    m.frame(x,y-.052,z,w-.106,h-.098,.014,.021,inner or wood,.004)
    if min(w,h)>.201:m.box((x,y-.021,z),(w-.164,.053,h-.158),inner or wood,.021,shade=.16)
def slab(m,l,r,y,a,b,mat,thick=.184,s=.007):
    if r-l<.001 or b-a<.001:return
    m.box(((l+r)*.5,y,(a+b)*.5),(r-l,thick,b-a),mat,s)
def jamb(m,x,y,z,w,h,d,mat,trim=None,classic=1):
    trim=trim or mat
    m.box((x,y,z+h*.5),(w,d,h),mat,.016)
    if not classic:return
    for off,ww,thick in [(.015,1.31,.22),(.267,1.19,.064),(.33,1.08,.053),(h-.245,1.165,.084),(h-.148,1.234,.069),(h-.085,1.38,.103)]:
        m.box((x,y,z+off+thick*.5),(w*ww,d+ww*.059,thick),trim,.011)
    for side in [-1,1]:
        m.box((x+w*.376*side,y-d*.502,z+h*.509),(.024,.031,h-.734),trim,.006,shade=.11)
    if classic==2:
        h1=h-.642
        for j in range(5):
            m.band(x+(j-2)*w*.144,y-d*.52,z+h*.522,w*.048,h1,mat,10)
def mould(m,l,r,y,z,mat='Portland',size=1.,accent=None):
    w=r-l;x=(l+r)*.5
    for a,h,d,f in [(-.093,.081,.114,0),(-.041,.029,.177,0),(.004,.048,.223,1),(.057,.066,.274,0),(.112,.037,.326,1)]:
        m.box((x,y-d*size*.421,z+a*size),(w+d*.31*size,d*size,h*size),accent if f and accent else mat,.011*size)
def profile_poly(m,polygon,y,d,mat):
    g=sh.Polygon(polygon)
    if not g.is_valid:g=g.buffer(0.)
    for q in sh.get_parts(g):
        if q.area>1.e-6:prism_xz(m,q,y,d,mat)
def relief(m,points,thick,material='Stone',steps=10):
    for a,b in zip(points,points[1:]):
        if np.linalg.norm(np.subtract(a,b))>1.e-5:m.tube(a,b,thick,material,steps)
def curve(m,x,y,z,w,r,mat='Portland',thick=.052,steps=30):
    q=[(x+w*.5*sin(a),y,z+r*cos(a))for a in np.linspace(-pi*.5,pi*.5,steps+1)]
    relief(m,q,thick,mat,9)
def lintel_arch(m,x,y,z,w,r,mat='Portland',deep=.22,pitch=0.,size=.13,steps=26):
    # Elliptical rubbed archivolt, with two reveal beads.
    inner=[(x+sin(a)*w*.5,z+r*cos(a)) for a in np.linspace(-pi/2,pi/2,steps+1)]
    outer=[(x+sin(a)*(w*.5+size),z+(r+size)*cos(a))for a in np.linspace(pi/2,-pi/2,steps+1)]
    profile_poly(m,inner+outer,y,deep,mat)
    curve(m,x,y-.016,z,w+.023,r+.012,mat,.012,steps)
    curve(m,x,y-.016,z,w+size*1.61,r+size*.86,mat,.024,steps)
def grille(m,x,y,z,w,h,c,r,mat,bar=.034,lead=False,thick=None):
    thick=bar*1.46 if thick is None else thick
    for j in range(1,c):
        m.box((x+w*(j/c-.5),y,z),(bar,thick,h),mat,min(bar*.18,.0032))
    for j in range(1,r):
        m.box((x,y-.0011,z+h*(j/r-.5)),(w,thick,bar),mat,min(bar*.21,.004))
    if lead:
        grille(m,x,y+.024,z,w,h,max(c,round(w/.182)),max(r,round(h/.219)),'Bronze',.009,False,.009)
def gridwindow(m,x,y,z,w,h,paint='Cill white',surround='Portland',family='sash',cols=1,rows=2,depth=.19,bar=.048,room=0,sill=.118,leads=False,head=True):
    room=int(room or (abs(round((x+3.64)*9.+z*3.)))%28+1)
    # The surface must sit in front of both the backing AND the host
    # wall. Several thin transoms used to cut into a .079 m glazing plane.
    m.box((x,y+.157,z),(w+.069,.037,h+.076),'Recess dark',.006,shade=.68)
    m.panel(x,y+.061,z,w,h,'Window',room)
    m.frame(x,y+.052,z,w+.052,h+.045,.054,.086,paint,.008)
    if family=='sash':
        m.frame(x,y+.019,z+h*.248,w-.048,h*.5,.039,.057,paint,.005)
        m.frame(x,y+.037,z-h*.248,w-.048,h*.5,.039,.036,paint,.006)
        m.box((x,y-.013,z+.018),(w+.022,.074,.054),paint,.007)
        m.box((x,y-.022,z-.032),(.113,.048,.024),'Bronze',.004)
        if cols>1:grille(m,x,y+.008,z,w,h,cols,1,paint,bar)
        if rows>2:grille(m,x,y+.006,z,w,h,1,rows,paint,.018)
    else:
        if rows>1 and family=='transom':
            m.box((x,y-.025,z+h*.181),(w+.025,.152,bar*1.09),paint,.009)
            grille(m,x,y-.018,z,w,h,cols,1,paint,bar,False,.121)
            if leads:grille(m,x,y+.054,z,w,h,1,1,paint,bar,True)
        else:grille(m,x,y-.024,z,w,h,cols,rows,paint,bar,leads,.113)
    m.frame(x,y+depth*.53,z,w+.17,h+.168,.085,depth,surround,.01,shade=.18)
    m.frame(x,y-.012,z,w+.11,h+.115,.029,.068,surround,.006)
    if sill:
        m.box((x,y-.053,z-h*.5-.082),(w+.285,.349,sill),surround,.012)
        m.box((x,y-.154,z-h*.5-.122),(w+.229,.121,.029),'Reveals',.004)
    if head:
        m.box((x,y-.016,z+h*.5+.112),(w+.28,.282,.116),surround,.012)
        m.box((x,y-.082,z+h*.5+.167),(w+.319,.206,.056),surround,.008)
def ironwork(m,x,y,z,w,h=.926,proj=.341,ornate=True):
    for off in (.036,h):
        m.box((x,y-proj,z+off),(w,.043,.046),'Tarred iron',.007)
        for side in [-1,1]:
            m.box((x+side*w*.5,y-proj*.5,z+off),(.037,proj+.03,.039),'Tarred iron',.006)
    count=max(2,round(w/.157))
    for j in range(count+1):
        u=x+w*(j/count-.5)
        m.band(u,y-proj,z+h*.5,.0099 if 0<j<count else .019,h,'Tarred iron',9)
        if ornate:
            m.band(u,y-proj,z+h*.152,.019,.041,'Tarred iron',8,.016)
            if j<count:
                v=u+w/count*.5
                m.arc(v,y-proj,z+h*.794,w*.492/count,h*.14,.0,pi*2,.008,'Tarred iron',12,6)
                m.arc(v,y-proj,z+h*.106,w*.457/count,h*.069,.0,pi*2,.0078,'Tarred iron',10,5)
            else:m.band(u,y-proj,z+h+.04,.025,.052,'Tarred iron',9,.011)
def pediment(m,x,y,z,w,r,mat='Dressed',deep=.212):
    profile_poly(m,[(x-w*.5,z),(x+w*.5,z),(x,z+r)],y,deep,mat)
    for shift,d in [(0.,.046),(.092,.051)]:
        relief(m,[(x-w*.546,y-.079,z-.024+shift),(x,y-.079,z+r+shift),(x+w*.546,y-.079,z-.024+shift)],d,mat,9)
    m.box((x,y-.034,z),(w+.153,.288,.093),mat,.012)
def ridge(m,x,y,z,w,length,rise,mat='Roof lead',cap=True):
    pts=np.array([(x-w*.5,y,z),(x+w*.5,y,z),(x+w*.5,y+length,z),(x-w*.5,y+length,z),(x,y+length*.5,z+rise)])
    m.poly(pts,np.array([(0,1,4),(1,2,4),(2,3,4),(3,0,4),(2,1,0),(3,2,0)]),mat)
    for corner in pts[:4]:m.tube(corner,pts[4],.032,'Dull lead',8)
    if cap:
        m.band(x,y+length*.5,z+rise+.16,.037,.36,'Black bronze',8)
        m.band(x,y+length*.5,z+rise+.338,.075,.121,'Old gilt',12,.047)
def shield(m,x,y,z,w,h,mat,wood='Old oak',gilt='Old gilt',trim=.032):
    m.box((x,y+.049,z),(w,.123,h),mat,.012)
    m.frame(x,y-.019,z,w-.006,h-.012,trim,.073,wood,.008)
    m.frame(x,y-.032,z,w-.076,h-.079,.012,.023,gilt,.003)
def pull(m,x,y,z,mat='Old gilt',length=.4,kind=0):
    if kind:
        lock(m,x,y,z,mat);return
    for a in (-length*.5,length*.5):
        m.tube((x,y,z+a),(x,y-.099,z+a),.018,mat,11)
        m.tube((x,y,z+a),(x,y-.018,z+a),.042,mat,15,.034)
    m.band(x,y-.084,z,.019,length+.094,mat,13)
    for sign in (-1,1):
        m.band(x,y-.084,z+sign*(length*.5+.04),.025,.016,'Bronze',10)
def door(m,x,y,z,w,h,wood='Walnut',metal='Old gilt',panes=1,cols=2,rows=2,handle=1,stall=.628,double=False,modern=False):
    # Solid, glazed and panelled door leaves, with the glazing correctly
    # recessed behind the stops. y denotes the front plane of the joinery.
    count=2 if double else 1
    if not modern:
        m.box((x,y-.035,z+.024),(w+.138,.268,.048),'Scott granite',.008)
    for j in range(count):
        u=x+w*((.5+j)/count-.5);ww=w/count-.009
        latch=1 if j==0 else -1
        if not double:latch=handle if handle else 1
        edge=.057 if modern else .104
        m.frame(u,y+.037,z+h*.5,ww,h,edge,.092,wood,.009)
        if panes:
            ph=h-stall-edge
            glass(m,u,y+.051,z+stall+ph*.5,ww-edge*1.7,ph+.026)
            m.frame(u,y+.022,z+stall+ph*.5,ww-edge*1.55,ph+.054,.032,.041,wood,.005)
            grille(m,u,y+.015,z+stall+ph*.5,ww-edge*1.806,ph+.02,cols,rows,wood,.022 if not modern else .026)
            if stall>.22:
                m.box((u,y+.039,z+stall*.5),(ww-edge,.061,stall),wood,.007)
                fielded(m,u,y-.006,z+stall*.51,ww-edge*2.12,stall-.184,wood,wood)
                m.box((u,y-.015,z+stall),(ww-.057,.088,.074),wood,.012)
        else:
            m.box((u,y+.066,z+h*.5),(ww-.098,.061,h-.116),wood,.011)
            n=2 if ww>.807 else 1
            for k,(z0,z1) in enumerate(((.16,.423*h),(.494*h,.812*h),(.863*h,h-.117))):
                if z1-z0>.102:
                    for a in range(n):
                        width=(ww-.192)/n
                        fielded(m,u+width*(a+.5-.5*n),y+.015,z+(z0+z1)*.5,width-.033,z1-z0,wood,wood)
        m.box((u,y-.019,z+.071),(ww-.042,.014,.089),metal,.003)
        edge0=u+latch*(ww*.5-.093)
        if handle:pull(m,edge0,y-.03,z+1.091,metal,.525 if not modern else .791)
        m.tube((edge0,y-.022,z+.737),(edge0,y-.041,z+.737),.019,metal,11)
        m.box((edge0,y-.041,z+.737),(.005,.005,.021),'Black')
        for v in (.244,h*.5,h-.221):m.band(u-latch*(ww*.5-.012),y-.01,z+v,.013,.118,metal,10)
def bay(m,x,y,z,w,h,wood='Old oak',stall=.661,cols=3,rows=3,top=.0,lead=False,metal='Old gilt',frame=.062):
    # Glazed lights above the panelled stall-riser, lower ledge and kickplate.
    if w<.145:return
    wh=h-stall;hh=wh-top;wc=x;yc=y+.037
    glass(m,wc,yc,z+stall+wh*.5,w-.016,wh-.018)
    m.frame(x,y,z+stall+wh*.5,w,wh,frame,frame*1.76,wood,.007)
    if hh>.088 and w>.18:
        grille(m,x,y+.003,z+stall+hh*.5,w-frame,hh-.047,cols,rows,wood,.026,lead,.046)
        if w>.247 and hh>.17:m.frame(x,y-.012,z+stall+hh*.5,w-.086,hh-.088,.017,.031,wood,.004)
    if top>.12:
        m.box((x,y-.007,z+stall+hh),(w,.144,.084),wood,.011)
        grille(m,x,y-.014,z+stall+hh+top*.5,w-.03,top-.04,cols,1,wood,.034,lead)
    if stall>.035:
        m.box((x,y+.033,z+stall*.5),(w-.002,.159,stall-.002),wood,.009)
        if stall>.32 and w>.264:
            count=max(1,round(w/.911))
            for j in range(count):
                pw=w/count
                raised(m,x+pw*(j+.5-.5*count),y-.072,z+stall*.52,pw-.074,stall-.162,wood)
        m.box((x,y-.071,z+stall),(w+.016,.134,.066),metal,.011)
        m.box((x,y-.029,z+.054),(w+.012,.142,.095),wood,.011)
def banner_lamp(m,x,y,z,mat='Tarred iron',arm=.358):
    m.box((x,y,z),(.074,.052,.116),mat,.007)
    m.tube((x,y,z),(x,y-arm*.68,z+.137),.016,mat,8)
    m.tube((x,y-arm*.68,z+.137),(x,y-arm,z+.064),.016,mat,8)
    m.tube((x,y-arm,z+.064),(x,y-arm,z-.034),.022,'Black bronze',10)
    m.band(x,y-arm,z-.058,.089,.099,mat,12,.035)
    m.band(x,y-arm,z-.11,.071,.014,'Interior light',12)
