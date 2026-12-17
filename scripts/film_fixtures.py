"""Additional entrance fittings, local display lighting and brasswork on ordinary shops.
No edits to the fixed sign or unit layout. Selected only from the street register.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_shopbook import *
from film_tracklight import head
from film_survey import certified
from math import atan2
from film_add import shift
GLASS='Plate • shop'
FOOD=set('wok dining pub cafe bakery sushi fast noodles bar ramen fast_food ice_cream tea restaurant confectionery ice cocoa pasta brasserie grocer deli'.split())
MODERN=set('office lobby foyer phone salon jewels device saleroom gallery'.split())
def contact(m,x,y,z,col):
    m.tube((x,y+.014,z),(x,y-.009,z),.0245,col,12)
    m.tube((x,y-.008,z),(x,y-.012,z),.0191,'Steel',12)
    m.box((x,y-.013,z-.004),(.003,.004,.012),'Black bronze',.001)
    m.tube((x,y-.011,z),(x,y-.014,z),.0036,'Black bronze',8)
def patch(m,x,y,z,w,H,material):
    m.box((x,y,z),(w,.018,H),material,.003)
    for dx in [-.5*w+.016,.5*w-.016]:
        for dz in [-H/2+.014,H/2-.014]:
            m.tube((x+dx,y-.009,z+dz),(x+dx,y-.012,z+dz),.0035,STEEL,6)
def pulltag(m,x,y,z,word,col):
    patch(m,x,y,z,.086,.172,col)
    print_line(m,word,x,y-.014,z,.072,.026,IRON if col in (GOLD,STEEL)else PAPER,1)
def closer(m,sgn,bright,double):
    x=sgn*(.579 if double else .281)
    m.box((x,-.041,2.236),(.244,.059,.057),bright,.006)
    for y0 in [-1,1]:
        u=x+.086*y0
        m.band(u,-.044,2.269,.019,.031,bright,12)
    m.tube((x,-.041,2.277),(x-sgn*.145,-.093,2.287),.013,bright,7)
    m.tube((x-sgn*.145,-.093,2.287),(x-sgn*.285,-.157,2.293),.009,bright,7)
    m.box((x-sgn*.285,-.154,2.291),(.066,.038,.026),bright,.004)
def bristle(m,dark,w):
    m.box((0,.257,.094),(w,.484,.017),dark,.005)
    for j in range(16):
        y=.043+j*.0283
        m.box((0,y,.105),(w-.032,.014,.009),'Rubber' if dark=='Black' else 'Old oak',.002)
    for x in [-w*.5,w*.5]:m.box((x,.261,.102),(.016,.485,.012),'Dull lead',.003)
def hours(m,x,mode,r,wood):
    # No invented hours, reviews, prices or brand names.
    z=1.615 if mode!=1 else 1.738
    face=wood if wood not in ('Steel',STEEL) else INK
    if mode==1:
        # Enamel open sign with real rods and suction cup facing the inside.
        m.tube((x,.003,z+.199),(x,.018,z+.199),.014,STEEL,10)
        for sg in (-1,1):m.tube((x+sg*.105,-.016,z+.051),(x,.002,z+.199),.0027,GOLD,5)
        patch(m,x,-.012,z,.276,.108,face)
        m.box((x,-.023,z),(.257,.005,.089),PAPER,.002)
        m.box((x,-.026,z),(.247,.004,.081),face,.001)
        print_line(m,'OPEN',x,-.034,z,.192,.047,PAPER,1)
    elif mode==2:
        for j,c in enumerate([PAPER,IRON]):
            y=-.002-.003*j
            m.box((x,y,z),(.291-j*.012,.002,.155-j*.012),c)
        print_line(m,'TAKE AWAY',x,-.01,z+.025,.241,.039,PAPER,1)
        for s in (-1,1):m.box((x+s*.074,-.009,z-.017),(.121,.003,.003),GOLD)
        m.box((x,-.011,z-.037),(.168,.005,.005),PAPER)
    elif mode==3:
        # White etched glass strip on public entrance.
        for j in range(5):
            m.tube((x+.047*(j-2),.011,z),(x+.047*(j-2),.004,z),.0126,PAPER,12)
def hinge(m,x,c):
    for z in (.297,1.008,1.962):
        m.box((x,-.096,z),(.053,.026,.089),c,.005)
        m.band(x,-.108,z,.015,.145,c,9)
        for sg in (-1,1):m.band(x,-.108,z+.063*sg,.016,.009,'Dull lead',8)
def portal(m,h,k):
    r=h.r;double=k[2];edge=.829 if double else .519
    metal=GOLD if k[1]in ('tavern','brass','polished','public','sienna')else STEEL
    wood=r.choice([WINE,'Spruce','Marine',INK])
    bristle(m,r.choice(['Quay • blackened steel','Black','Walnut']),min(1.431 if double else .956,h.w*.791))
    closer(m,-1 if r.random()<.35 else 1,metal,double)
    hinge(m,-edge+.011,metal)
    if double:hinge(m,edge-.011,metal)
    else:contact(m,.477,-.038,.987,metal)
    if r.random()<.57:pulltag(m,.058 if double else .392,-.032,1.743,'PULL',metal)
    x=-.337 if double else -.146
    if h.kind in MODERN:mode=3
    elif h.kind in ('sushi','tea','noodles','ramen','fast','fast_food','confectionery')and h.name:mode=2
    else:mode=r.choice([0,0,1,1,3])
    if mode==2 and not h.row['name displayed']:mode=0
    hours(m,x,mode,r,wood)
    # Rub strips and corner stop on service side.
    for sg in [-1,1]:
        w=.733 if double else .431
        patch(m,sg*(w*.5+.021),-.022,.156,w,.084,metal if r.random()<.27 else 'Dull lead')
def shoproom(m,h):
    r=h.r;t=h.sy;w=h.w
    # Moulded ceiling returns above the fitted display, oriented to the real room.
    for z,y,th,material in [(2.881,.231,.092,'Old oak'),(2.826,.241,.024,'Dull lead'),(2.786,.25,.038,INK)]:
        m.box((w*.5,y,z*t),(w-.117,.151,th*t),material,.005)
    for s in (-1,1):
        x=.089 if s<0 else w-.089
        m.box((x,h.d*.5,2.85*t),(.109,h.d-.24,.067*t),INK,.006)
        m.box((x,h.d*.5,2.911*t),(.157,h.d-.235,.043*t),OAK,.004)
        m.box((x,h.d*.5,.224*t),(.074,h.d-.357,.026),GOLD if h.kind=='pub'else INK,.004)
        m.box((x,h.d*.5,.152*t),(.071,h.d-.362,.127),OAK,.004)
        for z in (.61,1.958):
            m.box((x,.28,z*t),(.021,.314,.027),STEEL,.004)
    # Hide no original sash. A small return and floor-level weather seal.
    m.box((w*.5,.025,.071*t),(w-.079,.034,.026),INK,.003)
def track(p,h):
    r=h.r;t=h.sy;w=h.w
    metal=GOLD if h.kind in ('bar','pub','jewels')else INK
    lanes=[]
    for a,k in h.parts('Goods'):
        if a[3]>1.49 or min(a[1],w-a[1])<.318:continue
        if any(abs(x-a[1])<.872 for x,_,_ in lanes):continue
        lanes.append((a[1],a[3],k[1]))
    if not lanes:
        lanes=[(h.x,.92,h.kind)]
    # One local source per display or two for a large divided window. Extra lamp
    # heads remain visible at a distance without requesting omni lights.
    lanes.sort(key=lambda e:e[0])
    ids={0,len(lanes)-1}if len(lanes)>1 and w>5.04 else {h.i%len(lanes)}
    m=Module()
    m.box((w*.5,.438,2.884*t),(w-.368,.043,.041),INK,.006)
    for x in np.linspace(.239,w-.239,max(2,round(w/1.778))):
        m.band(x,.438,2.93*t,.014,.107*t,STEEL,7)
    if not h.accept(p,m,'lightingRails'):return
    for i,(x,y,kind)in enumerate(lanes):
        m=Module();z=2.654*t
        m.box((x,.438,2.858*t),(.128,.086,.049),metal,.006)
        m.band(x,.438,z+.136*t,.012,.189*t,INK,8)
        m.tube((x,.432,z+.079),(x,.451,z+.079),.027,STEEL,10)
        h2=.859 if kind.startswith('seat-')else 1.181
        angle=-atan2(y-.451+.081,z-h2)
        a0=np.array([x,.438,z+.072])
        v=rotate(angle,'x')@np.array([0.,0.,-.157])
        # Body and inset glass ring along the actual aiming axis.
        if v[1]<0:v[1]*=-1
        m.tube(a0,a0+.837*v,.041,metal,13,.061)
        m.tube(a0+.82*v,a0+v,.061,IRON,14,.069)
        m.tube(a0+v,a0+1.039*v,.053,'Lamp globe',12)
        if h.accept(p,m,'heads') and i in ids and h.include(x,y+.082):
            warm=(1.,.811,.575)if h.kind in FOOD else (1.,.88,.701) if h.kind in MODERN else (1.,.847,.686)
            q=a0+v*1.28
            if h.include(*q[:2]):
                spot(p,h,*q,x,y+.082,h2*t,round((135 if h.kind in FOOD else 178)*t*t),44,warm,name='window')
def build():
    p=Package('Fixtures',['Frozen oriented positions, door frames and interior widths in the local shop survey. Additional fittings are illustrative.'])
    tags=[];total=Counter()
    for h in outlets():
        for x,a,k in h.door:
            m=Module()
            with h.frame(m,a):portal(m,h,k)
            h.accept(p,m,'entrances')
        m=Module();shoproom(m,h);h.accept(p,m,'mouldings')
        track(p,h)
        tags.append(dict(item=h.i,wall=h.wall,shop=h.name,details=dict(h.taken)));total.update(h.taken)
    print('Fitted doors, frames and fixtures',len(tags),len(p.lamps),dict(total))
    p.notes.append(dict(parts=dict(total),items=tags,lamps=len(p.lamps),source='129 register shops, exclude hand-designed 0-15. No changes to recorded tenancy, name or business activities.'))
    p.save()
if __name__=='__main__':build()
