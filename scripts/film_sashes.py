"""Close detail for the residential fronts shown in violet on the brief.
Author in the SAME component space as the parent, at the exact baked scale.
Room layouts and the position of each blind are interpretative. No invented
addresses or new openings. Keep the hinges and actual sliding tracks clear."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_add import Package,BASE,LAYER,read,rows,houses,walls
from craft import *
from collections import defaultdict,Counter
from dataclasses import dataclass
from math import atan2
from row_joinery import W,H,FACE
REFS=[132054037,121460786,174311137,130170575,130170571,193474763,148802077,173766664,161648175,193630131,202903388,131838906,189208686,173138231,173138177,176611120]
def source():
    led=[]
    for i in REFS:
        doc=read(BASE.parents[1]/('data/evidence/review/C%d.json'%i))
        led.append({k:doc.get(k)for k in ['page','date','author','link','license']})
    return led
@dataclass
class House:
    i:int
    record:dict
    items:list
    def __post_init__(self):
        f=walls()
        self.name=self.record['number']+' '+self.record['street']
        self.width=float(f['L'][self.i])
        self.org=np.r_[f['p'][self.i],0.]
        self.yaw=atan2(*f['t'][self.i][::-1])
        self.height=float(self.record['parapet'])
        self.base=min(x[2]for x,k in self.items if k[0]=='HouseDoor')
        self.street=self.record['street']
        self.door=float(self.record['door_m'])
        self.top=self.base+self.height
    def family(self,kind):
        for a,k in self.items:
            if k[0]==kind:yield a,k
    def axes(self,m,at,scale=True):
        return basis(m,float(at[1]),-float(at[3]),float(at[2]),scale=at[4:7] if scale else (1.,1.,1.))
def index():
    recipe=read(BASE/'architecture.json')['roles']
    byid={int(k['wall']):k for k in houses()}
    pts=np.load(BASE/'placements.npy')
    picks=pts[np.isin(pts[:,0],list(byid))]
    by=defaultdict(list)
    for v in picks:
        k=int(v[7]);assert recipe[k]['code']==k
        by[int(v[0])].append((v.astype('d'),recipe[k]['recipe']))
    return [House(i,k,by[i])for i,k in byid.items()]
def pane(recipe):
    _,wall,level,sash,lintel,shape,*_=recipe
    w=1.681 if 'broad'in shape else 1.353
    rail,bh={'low':(.713,2.067),'tall':(.268,2.572),'main':(.559,2.185),'short':(.747,1.794),'attic':(.913,1.548)}[level]
    arch=lintel in ('arch','arcade')or 'round'in shape
    if arch and level=='low':rail=.593;bh=2.332
    return rail,bh-(min(.519,w*.43)if arch else 0.),w
def blind(m,x,w,top,h,material,small=False):
    n=round(h/.052)
    if n<2:return
    # Width-by-width louvres with an alternating shaded return. The dark
    # separation belongs to the backing, so the gaps remain transparent.
    for j,z in enumerate(np.linspace(top-h,top,n)):
        m.box((x,-.065,z),(w,.019,.035),material,rot=rotate(.273,'x'),shade=.304)
        m.box((x,-.076,z-.015),(w,.008,.004),'Stone sash',shade=.452)
    m.box((x,-.066,top-h-.024),(w,.028,.03),'Dove',.006,shade=.118)
    for s in (-1,1):
        m.box((x+s*w*.376,-.078,top-h*.5),(.008,.009,h+.055),'Civic cream',shade=.176)
def linen(m,start,end,base,top,s,tint,weight,seed):
    u=np.linspace(0.,1.,17)
    heights=np.linspace(0.,1.,10)
    p=[]
    for t in heights:
        z=base+(top-base)*t
        # A narrow, irregularly gathered edge behind the first timber rebate.
        x=start+(end-start)*u*(.957-.35*weight*np.exp(-((t-.373)*4.11)**2)+.074*sin(t*pi+seed))
        y=-.058-.009*np.cos(25.132*u+t*.82)-.005*np.sin(7*u+1.9*t)-.002*(1-t)
        p.append(np.column_stack((s*x,y,z+.016*(1.-t)**5*np.cos(22*u+seed))))
    pos=np.vstack(p)
    ix=np.arange(10*len(u)).reshape(10,-1)[:-1,:-1].ravel()
    faces=(ix[:,None,None]+np.array([[0,1,18],[0,18,17]])).reshape(-1,3)
    if s<0:faces=faces[:,::-1]
    m.poly(pos,faces,tint,shade=.471)
    relief(m,[q[-1]+np.array([.0,-.003,0.])for q in p],.0038,'Sill chalk',5)
def hardware(m,w,base,h,ground):
    # Recessed fastener and two individual brass stays on the fixed rail.
    z=base+h*.5
    m.box((.0,-.198,z+.008),(.116,.014,.038),'Black bronze',.005)
    m.box((.0,-.207,z+.013),(.08,.009,.021),'Tarnished copper',.003)
    m.tube((.005,-.201,z+.017),(.023,-.207,z+.047),.0076,'Bell metal',7)
    m.tube((.023,-.207,z+.048),(.046,-.207,z+.045),.006,'Old gilt',7)
    for s in (-1,1):
        m.box((s*(w/2-.086),-.198,z-.021),(.022,.023,.091),'Stone sash',.004)
        if not ground:continue
        m.tube((s*.045,-.208,z+.011),(s*.045,-.201,z+.011),.004,'Dove',8)
        m.box((s*(w*.5-.129),-.165,base+.132),(.031,.033,.055),'Nickel',.007)
def fitting(m,k,r,stats):
    b,h,w=pane(k);ground=k[2]=='low'
    if 'blind'in k[5] or 'bay'in k[5]:
        stats['preservedBlindOrBay']+=1;return
    room=r.randint(0,495)
    # Dedicated sash key range, assigned only here, on a secondary pane
    # 10 mm in front of the original glass, behind the timber members.
    m.panel(0.,-.042,b+h*.5,w-.042,h-.022,'Window',1536+room)
    hardware(m,w,b,h,ground)
    stats['innerGlass']+=1
    v=r.random()
    if v<(.29 if ground else .19):
        mat=r.choice(['Stone sash','Civic cream','Dove','Sill chalk'])
        blind(m,0.,w-.135,b+h-.087,h*r.uniform(.22,.772),mat)
        stats['blinds']+=1
    elif v<(.63 if ground else .571):
        material=r.choice(['Sill chalk','Dove','Civic cream','Vellum','Drape'])
        for s in (-1,1):
            a=w*.5-.063
            linen(m,a,a-r.uniform(.081,.219)*w,b+.066,b+h-.064,s,material,r.random(),r.random()*pi)
        stats['gatheredPairs']+=1
    elif v<.807:
        # Linen roller shade, brass bead cord and hem.
        h0=r.uniform(.124,.253)*h;top=b+h-.035
        m.box((0.,-.051,top-h0*.5),(w-.097,.012,h0),'Stone sash',shade=.512)
        m.box((0.,-.064,top-h0),(w-.105,.014,.021),'Dove',.004,shade=.231)
        if ground:
            x=w*.5-.103
            m.band(x,-.076,top-h0-.201,.004,.439,'Civic cream',6)
            m.band(x,-.076,top-h0-.427,.009,.051,'Old oak',7)
        stats['roller']+=1
    else:stats['open']+=1
def hopper(m,home,x,diameter):
    z=home.top-.34
    m.band(x,-.349,z-.097,.058,.189,'Tarred iron',9,.146)
    m.box((x,-.342,z+.004),(.281,.249,.064),'Cast',.012)
    m.box((x,-.342,z+.036),(.224,.203,.011),'Blackout',.001)
    for i in (-1,1):
        m.tube((x+i*.096,-.477,z+.014),(x+i*.096,-.449,z+.014),.013,'Black bronze',8)
    base=home.base
    m.band(x,-.351,base+.44,.066,.496,'Tarred iron',12)
    m.band(x,-.351,base+.702,.077,.053,'Black bronze',12)
    m.box((x,-.354,base+.045),(.245,.288,.053),'Quay • blackened steel',.008)
def build():
    pack=Package('Sashes',source())
    listing=Counter();stats=Counter();tags=[]
    for home in index():
        m=Module()
        r=Random(6419443+home.i*1001)
        before=stats['innerGlass']
        for at,k in home.family('HouseSash'):
            with home.axes(m,at):fitting(m,k,r,stats)
        for at,k in home.family('HouseOrder'):
            if k[1]=='rwp':
                hopper(m,home,at[1],at[4])
                stats['gutterReturns']+=1
        if not m.p:raise ValueError('No work on '+home.name)
        pack.block(m,home.org,home.yaw,home.name,'Street',False)
        listing[home.street]+=1
        tags.append(dict(wall=home.i,address=home.name,windows=stats['innerGlass']-before,reference=home.record['listing']))
    assert len(tags)==213
    pack.notes=[dict(total=len(tags),streets=dict(listing),parts=dict(stats),index=tags,interpretation='Existing surveyed openings. Unseen curtains, hardware, waterspouts and residential interiors inferred.')]
    print(dict(stats))
    pack.save()
if __name__=='__main__':build()
