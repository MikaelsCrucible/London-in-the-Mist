import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Small building-specific replacements over City_30. Conservative boundary lock."""
from kit import *
from loft import Surface,weave,thread,lathe,loop
from scout import frame,faces,geo
from surgery import placed,position,rc
from film_taphouse import relief,drip,pipe,carved,stationlamp
from film_courts import collision
import instances,struct
@lru_cache(None)
def pool(key):
    with (pk.dm/(key+'.bin')).open('rb')as fp:
        head,n,k,uv=struct.unpack('<4sIII',fp.read(16))
        assert head==b'TMS4'
        return np.fromfile(fp,'<f4',3*n).reshape(-1,3)[:,[1,0,2]].astype('d')*.01
STYLE=('Fenestration','Entry / residential')
def strip(gone,ids,why,keys=STYLE):
    n0=len(gone)
    for j in ids:
        h=frame(j)
        for a,c,t,v,ll in placed(h,[-h.w*.5-.021,-.034,-.76],[h.w*.5+.021,.034,faces()[j]['height']+1.]):
            if not any(label.startswith(keys)for label in ll):continue
            if any(not permitted(position(t,pool(u))).all() for u in (c['mesh'],c.get('proxy')) if u):continue
            entry=dict(actor=a['label'],mesh=c['mesh'],transform=t,reason=why)
            if entry not in gone:gone.append(entry)
    print(why,len(gone)-n0)
def keep(p,gone):
    p.save()
    if gone:instances.attach(p.name,gone)
def split(x,n,w):return [x+w*((j+.5)/n-.5)for j in range(n)]
def cap(m,pts,y,d,mat,bevel=0.):
    # Counterclockwise convex outline in x/z, positive depth behind.
    k=len(pts);q=[(x,v,z)for v in [y,y+d]for x,z in pts]
    f=[[0,j,j+1]for j in range(1,k-1)]+[[k,k+j+1,k+j]for j in range(1,k-1)]
    for j in range(k):
        i=(j+1)%k;f.extend([[j,j+k,i+k],[j,i+k,i]])
    m.poly(q,np.array(f,'i'),mat,bevel)
def triangle(m,x,y,z,w,h,col,depth=.12,trim=.064):
    cap(m,[(x-w*.5,z),(x+w*.5,z),(x,z+h)],y,depth,col,.066)
    m.box((x,y-.081,z),(w+.111,.201,trim*1.764),col,.006)
    for s in [-1,1]:
        m.box((x+w*.25*s,y-.054,z+h*.5+.012),(np.hypot(w*.5,h)+trim*1.6,.153,trim),col,.007,rotate(atan2(h,w*.5*s),'y'))
def half(m,x,y,z,w,h,mat,depth=.05,n=20):
    cap(m,[(x+w*.5*cos(a),z+h*sin(a))for a in np.linspace(0,pi,n+1)],y,depth,mat)
def fan(m,x,y,z,w,h,stone,sash,glass=JET,n=6):
    half(m,x,y,z,w,h,glass)
    arc(m,x,y-.042,z,w+.091,h+.057,.129,stone,20,.16,False)
    arc(m,x,y-.094,z,w-.021,h+.012,.053,sash,20)
    arc(m,x,y-.123,z,w+.24,h+.147,.049,stone,22)
    m.box((x,y-.045,z),(w+.071,.162,.079),sash,.006)
    for i in range(1,n):
        a=pi*i/n
        m.tube((x,y-.051,z),(x+w*.5*cos(a),y-.051,z+h*sin(a)),.014,sash,8)
    m.box((x,y-.139,z+h+.118),(.163,.154,.276),stone,.009)
def course(m,x,y,b,w,h,layers,dy,col,seed=0,run=1.3,shade=.12):
    r=Random(seed)
    m.box((x,y+dy*.625,b+h*.5),(w,.854*dy,h),col,.004,shade=.177)
    for j in range(layers):
        u=-w*.5
        while u<w*.5-.017:
            size=min(w*.5-u,r.uniform(.76,1.26)*run)
            if w*.5-u-size<.34:size=w*.5-u
            m.box((x+u+size*.5,y+dy*.5+r.uniform(-.003,.003),b+(j+.5)*h/layers),(size-.006,dy,h/layers-.009),col,.004,shade=r.uniform(.02,shade))
            u+=size
def slat(m,x,y,b,w,h,c,bar=.028,deep=.03,n=None):
    n=int(w/.121)if n is None else n
    for u in split(x,n,w):
        m.box((u,y,b+h*.5),(w/n-.006,deep,h),c,.004,shade=.055+.035*sin(u*4.61))
    rim(m,x,y-.017,b+h*.5,w,h,bar,deep*1.75,c)
def cornice(m,x,y,z,w,col,dentils=True,gain=1):
    for dz,d,h,sh0 in [(-.281,.141,.092,.11),(-.187,.166,.119,.085),(-.133,.183,.044,.024),(-.067,.241,.103,.122),(.031,.308,.081,.015),(.101,.372,.099,.021)]:
        d*=gain
        m.box((x,y-d*.45,z+dz*gain),(w,d,h*gain),col,.004,shade=sh0)
    if dentils:
        for u in split(x,max(1,int(w/(.204*gain))),w):
            m.box((u,y-.226*gain,z-.125*gain),(.087*gain,.139*gain,.157*gain),col,.004)
def baluster(m,x,y,z,w,height,c,n=0):
    m.box((x,y,z+.051),(w,.332,.103),c,.007)
    m.box((x,y,z+height-.072),(w,.384,.136),c,.01)
    for u in split(x,n or max(1,int(w/.29)),w):
        with basis(m,u,y,z,scale=(1,1,height)):
            lathe(m,0,0,[(.097,.088),(.097,.141),(.064,.178),(.085,.217),(.099,.299),(.083,.401),(.047,.524),(.041,.648),(.057,.681),(.076,.707),(.067,.757),(.089,.79),(.089,.875)],c,10,smooth=True)
def paneldoor(m,x,y,z,w,h,col,light='Black label',glaze=False,paired=True):
    leaves=2 if paired else 1;dw=w/leaves
    m.box((x,y+.047,z+h*.5),(w,.127,h),JET,.007)
    for i,u in enumerate(split(x,leaves,w)):
        m.box((u,y-.022,z+h*.5),(dw-.017,.079,h-.028),col,.009)
        for v,f in [(z+h*.201,.304),(z+h*.673,.547)]:
            rim(m,u,y-.083,v,dw-.141,h*f,.047,.059,col)
            if glaze and f>.32:
                m.panel(u,y-.081,v,dw-.229,h*f-.086,'Window',1619+i*47)
                pane(m,u,y-.112,v,dw-.229,h*f-.086)
                for j in [-1,1]:m.box((u,y-.118,v+h*f*j/6),(dw-.166,.038,.034),col,.003)
                m.box((u,y-.123,v),(.033,.061,h*f-.075),col,.005)
            elif f>.32:
                m.box((u,y-.068,v),(dw-.224,.025,h*f-.099),light,.005)
        sign=-1 if i==1 else 1
        xx=u+sign*(dw*.5-.103)
        for b in (z+.956,z+1.281):m.tube((xx,y-.057,b),(xx,y-.176,b),.018,'Old gilt',9)
        m.band(xx,y-.172,z+1.119,.024,.377,'Old gilt',11)
        m.box((u,y-.081,z+.068),(dw-.037,.032,.103),'Black bronze',.004)
def take(p,h,m,belts,gauge=.21,x=0,w=None,tier='Blocks'):
    if m.p:h.add(p,m,tier)
    if gauge is None:return
    if w is None:w=h.w
    belts.box((x,-.5*gauge,1.267),(w,gauge,3.13),JET)
def check(h,pts):
    for v in pts:
        n=limits(h.child('',*v))
        print(h.name[:9],v,n,within(h,[v]))
