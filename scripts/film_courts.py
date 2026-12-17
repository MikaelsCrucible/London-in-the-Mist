"""Period houses inside the green and violet perimeter. Select by known door, era and register.
Supplement only geometry that fits completely. Record boundary omissions rather than cutting ornaments in half.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_survey import *
from film_sashes import House,fitting,hopper,pane
from film_steps import entry,grate,corbel
from film_add import Package,Module,basis,rotate
from film_renew import attach,target,roles
from random import Random
from collections import Counter
from math import sin,cos,pi
HE='https://historicengland.org.uk/listing/the-list/list-entry/'
IDS=[148424630,132054037,171611472,193474745,165074335,155267323,189208686,166214678]
IRON='Tarred iron';WHITE='Dressed';LEAD='Roof lead'
def permit(m,h):return len(m.p)>0 and fits(m,h.yaw,h.org)
def collision(p,m,org,angle,name):
    if not m.p:return
    b=m.block()
    b=dict(nav=True,p=b['p'],f=b['f'],id=np.full(len(b['f']),pk.groups['Walk'],dtype='u1'))
    p.block(b,org,angle,name,'Walk',False)
def sill(m,x,z,w):
    m.box((x,-.267,z+.019),(w,.227,.038),'Portland',.003)
    m.box((x,-.328,z-.047),(w,.126,.062),'Reveals',.006)
    m.box((x,-.267,z-.091),(w,.241,.035),'Portland',.006)
def keyband(m,x,z,w):
    m.box((x,-.363,z),(w,.068,.141),'Stone',.004)
    m.box((x,-.385,z+.087),(w,.087,.033),'Dressed',.004)
    m.box((x,-.385,z-.087),(w,.087,.033),'Dressed',.004)
    n=max(3,round(w/.173));size=w/n
    for i in range(n):
        x0=x-w*.5+(i+.5)*size
        for dx,v,b,h in [(-.39,.001,.122,.117),(.359,.016,.122,.081),(.0,.053,.817,.016),(.151,-.022,.515,.018),(-.086,-.04,.12,.05),(.203,-.057,.609,.019)]:
            m.box((x0+dx*size,-.405,z+v),(size*b,.031,h),'Portland')
def ironrail(m,x,y,z,w,h,r):
    m.box((x,y,z+.039),(w,.037,.067),IRON,.004)
    m.box((x,y,z+h-.027),(w+.019,.043,.052),'Black bronze',.008)
    m.box((x,y,z+h-.116),(w,.023,.027),IRON,.004)
    n=max(4,round(w/.124));u=w/n
    for j in range(n+1):
        c=x+(j/n-.5)*w
        m.band(c,y,z+h*.52,.012 if j%n else .021,h*.925,IRON,7)
        if j%n==0:
            m.band(c,y,z+.186,.031,.058,IRON,9)
            m.band(c,y,z+h,.033,.049,IRON,9)
            m.band(c,y,z+h+.049,.038,.057,IRON,8,.008)
        elif j%2==0:
            m.band(c,y,z+h-.095,.019,.048,IRON,7,.034)
    for j in range(n):
        if j%2==1:continue
        c=x+(j/n-.5)*w+u*.5
        for s in (-1,1):
            for t in (-1,1):
                m.tube((c,y,z+h*.42),(c+s*u*.396,y,z+h*(.42+t*.225)),.007,'Black bronze',5)
def balcony(m,x,z,w,kind,r):
    y=-.838 if kind=='cambridge' else -.756
    m.box((x,y*.6,z-.056),(w+.062,abs(y)-.069,.12),'Portland',.014)
    m.box((x,y-.019,z-.041),(w+.079,.057,.078),'Dressed',.009)
    for side in [-1,1]:
        corbel(m,x+side*(w*.5-.169),-.478,z-.14)
        with basis(m,x+side*w*.5,(y-.254)*.5,z,pi*.5):
            ironrail(m,0.,0.,0.,abs(y)-.254,.834,r)
    ironrail(m,x,y,z,w,.834,r)
    if kind=='anthemion':
        for j in range(3):
            mid=x+(j-1)*w/3.
            for k in range(-3,4):
                end=(mid+.157*sin(k*.39),y-.028,z+.419+.19*cos(k*.422))
                m.tube((mid,y-.028,z+.286),end,.008,IRON,5,.017)
                m.band(end[0],end[1],end[2]+.023,.018,.046,'Black bronze',6,.004)
def rim(m,x,w,z):
    for h,d,k,col in [(.043,.569,0,'Dressed'),(.11,.441,-.069,'Stone'),(.046,.511,-.14,'Dressed')]:
        m.box((x,-d*.5,z+k),(w,d,h),col,.004)
    n=max(3,int(w/.207))
    for j in range(n):m.box((x+((j+.5)/n-.5)*w,-.419,z-.199),(.092,.128,.103),'Portland',.006)
def surround(m,x,z,w,h,deep=False):
    # Side beads attach to the outside of the existing sash frame.
    for s in (-1,1):
        m.box((x+s*(w*.5+.082),-.282,z+h*.5),(.128,.166,h+.132),'Portland',.012)
        m.box((x+s*(w*.5+.028),-.369,z+h*.5),(.043,.04,h+.124),'Dressed',.006)
    m.box((x,-.302,z+h+.092),(w+.381,.201,.12),'Dressed',.007)
    m.box((x,-.307,z+h+.161),(w+.506,.256,.044),'Portland',.004)
    if deep:
        for s in [-1,1]:
            m.tube((x+s*(w/2+.248),-.39,z+h+.193),(x,-.39,z+h+.481),.048,'Dressed',7)
def flatfit(m,h,z,x,w,r):
    # Small cornice, inset relief lintel and paired brackets on apartment windows.
    m.box((x,-.24,z+.047),(w+.276,.206,.102),'Dressed',.008)
    for s in (-1,1):
        m.box((x+s*(w*.5+.057),-.319,z+.033),(.151,.094,.149),'Stone',.009)
        m.box((x+s*(w*.5+.061),-.358,z+.065),(.173,.067,.027),'Portland',.003)
def houses_in_set():
    for row in book()['homes']:
        if row['method']in('documented','street photo'):continue
        yield House(int(row['wall']),row,list(assignments(row)))
def build():
    p=Package('Courts',certified(IDS,[HE+str(i) for i in [1080446,1299968,1066341,1211167,1066858]]))
    results=[];cameras=[];edits=[];totals=Counter();seen=Counter();perimeter=[]
    for h in houses_in_set():
        stats=Counter();r=Random(34913*h.i+154412)
        w=h.width;street=h.street;num=h.record['number']
        square=street=='Courtenay Square' and num in (str(v)for v in range(2,17))
        place='';ref=''
        if square:place='courtyard';ref=HE+('1299968'if int(num)%2 else '1080446')
        if street=='Cambridge Street' and num=='51':place='cambridge';ref=HE+'1066341'
        if street=='Eaton Terrace' and num in ('89','88','90','92'):
            place='anthemion' if num=='89'else 'eaton';ref=HE+('1066858'if num=='89'else '1211167')
        closed=0;nav=Module()
        def submit(m,tag,cast=False):
            nonlocal closed
            if not m.p:return False
            if not permit(m,h):closed+=1;return False
            p.block(m,h.org,h.yaw,h.name,'Street',cast);stats[tag]+=1;return True
        for a,k in h.family('HouseDoor'):
            m=Module();kk=k
            if square:kk=['HouseDoor','stock','trellis','pale']
            with h.axes(m,a):entry(m,h,kk,r)
            if submit(m,'thresholds'):
                if square:
                    edits.append(target(h,a,k,kk,ref))
                    with h.axes(nav,a):
                        for s in (-1,1):nav.box((s*.741,-.957,1.075),(.069,.099,2.15),'Cast')
        first_level=min([a[2]for a,k in h.family('HouseSash')if a[2]>h.base+1.8]+[h.top+1.])
        for a,k in h.family('HouseSash'):
            m=Module();kk=k;local=Counter()
            if square and k[2]=='low':kk=['HouseSash','stock','low','bar','arch','']
            b,height,width=pane(kk)
            with h.axes(m,a):
                fitting(m,kk,r,local)
                if kk[2]=='low' and not 'blind'in kk[5]:
                    grate(m,width*.298,.315,-.249);local['airBricks']+=1
            if not submit(m,'fittedWindows'):continue
            if k!=kk:edits.append(target(h,a,k,kk,ref))
            stats.update(local)
            x=a[1];z=a[2]+b*a[6];wid=width*a[4]
            if place in ('cambridge','anthemion','eaton') and abs(a[2]-first_level)<.23 and not h.record['balcony']:
                m=Module();ww=min(wid+.46,min(x,w-x)*2-.23)
                if ww>1.07:
                    balcony(m,x,z-.084,ww,place,r)
                    submit(m,'balconettes',True)
            if place=='cambridge' and a[2]>h.base+2. and kk[2]!='attic':
                m=Module();surround(m,x,z,wid,a[6]*height,False);submit(m,'architraves',True)
            if street=='Cardigan Street' and h.record['series']=='Later housing':
                m=Module();flatfit(m,h,z+height*a[6],x,wid,r);submit(m,'lintels')
            if square and kk[2]=='low':
                m=Module();deck=Module();length=max(.9,min(wid+.738,min(x,w-x)*2-.13))
                ironrail(m,x,-1.056,h.base+.022,length,.711,r)
                if submit(m,'areaRails',True):
                    nav.box((x,-1.056,h.base+.38),(length,.048,.77),'Cast')
        for a,k in h.family('HouseOrder'):
            if k[1]=='rwp':
                m=Module();hopper(m,h,a[1],a[4])
                if submit(m,'rainwaterGoods'):
                    m=Module()
                    for z in np.arange(h.base+1.04,h.top-.45,2.065):
                        m.band(a[1],-.351,z,.077,.046,'Cast',10)
                        m.box((a[1],-.259,z),(.241,.075,.058),IRON,.007)
                        for s in [-1,1]:m.tube((a[1]+s*.091,-.306,z),(a[1]+s*.091,-.321,z),.016,'Black bronze',6)
                    submit(m,'pipeCollars')
        if place in('courtyard','cambridge','eaton','anthemion'):
            m=Module();rim(m,w*.5,w-.018,h.top-.091)
            submit(m,'cornices',True)
        if square:
            m=Module();keyband(m,w*.5,first_level+.104,w-.017)
            submit(m,'keyPattern')
        if place in ('cambridge','eaton','anthemion'):
            m=Module();sill(m,w/2,first_level+.06,w-.014)
            submit(m,'stringCourses')
        if nav.p:collision(p,nav,h.org,h.yaw,h.name)
        if closed:perimeter.append([h.i,closed])
        if stats:
            results.append(dict(name=h.name,wall=h.i,source=ref or (h.record['era']+' street character'),details=dict(stats)))
            totals.update(stats)
            if len(cameras)<46 and ((place and seen[place]<3)or seen[street]<1 or closed and seen['edge']<5):
                seen[place]+=1;seen[street]+=1
                if closed:seen['edge']+=1
                views=[((w*.5-2.86,-6.14,h.base+1.68),(w*.5,-.25,h.base+min(3.2,h.height*.486)),78)]
                if place or seen['close']<7:
                    views.append(((h.door+1.092,-3.41,h.base+1.62),(h.door,-.19,h.base+1.531),61));seen['close']+=1
                for a,b,fov in views:
                    cameras.append(view(h.org,h.yaw,a,b,1210+len(cameras),fov))
    assert len(results)>=115
    csv_view(cameras,'GardenHouses')
    p.notes.append(dict(parts=dict(totals),results=results,scopeEdges=perimeter,items=len(results),scopeNote='Per-feature boundary. Linked listings for exact features. Other locations use street and era references, without invented plaques or numbers.'))
    print(len(results),'rows',len(cameras),'cameras',len(edits),'component substitutions',dict(totals));p.save()
    attach(LAYER/'Courts.json',edits)
if __name__=='__main__':build()
