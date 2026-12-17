import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Whitehall Gardens western boundary. Individual courses and weathered capstones, rail returns and street furniture."""
from foundry import *
from abbeygreen import merlon
import shapely as sh
BLACK='Tarred iron'
IRON='Black bronze'
SLAB='Portland'
BASE='Limestone grey'
def sketch(a,b,title):
    a=np.array(a);b=np.array(b);v=b-a
    coords=np.linspace(a,b,62)
    mid=(a+b)*.5
    z=sample(coords,'height')
    assert np.max(z)-np.min(z)<.248
    assert sh.LineString([a,b]).distance(centreline())>1.67
    h=Facing(title,(*mid,np.mean(z)),np.arctan2(v[1],v[0]),np.linalg.norm(v))
    return h,-np.arctan2(z[-1]-z[0],h.w)
def apron(m,n,width):
    r=Random(76+int(100*width))
    # The oblique joints in the two ashlar courses do not line up with the coping.
    m.box((0,0,.268),(width-.004,.42,.688),BASE)
    for a,b,depth,count in [(-.107,.131,.576,.81),(.131,.196,.493,.95),(.196,.421,.467,.711),(.421,.629,.469,.703),(.629,.665,.495,.94),(.665,.765,.584,.94)]:
        num=max(2,round(width/count))
        xx=np.linspace(-width*.5,width*.5,num+1)
        for k in range(1,num):xx[k]+=r.uniform(-.055,.055)
        for x,y in zip(xx,xx[1:]):
            mat=SLAB if b>.161 else BASE
            m.box(((x+y)/2,0,(a+b)/2),(y-x-.004,depth+r.uniform(-.003,.003),b-a-.002),mat,.004,shade=r.uniform(.0,.046))
    for s in [-1.,1.]:
        x=s*(width*.5-.093)
        for z,h,r0,mat in [(.306,.801,.645,BASE),(.719,.068,.674,SLAB),(.776,.069,.623,SLAB)]:
            m.box((x,0,z),(.39,r0,h),mat,.012)
        for q in (-1.,1.):
            vy=q*.308
            m.band(x,vy,.143,.021,.484,IRON,9)
            m.band(x,vy,.379,.034,.045,BLACK,10)
    n.box((.0,.0,.334),(width+.173,.591,.868),SLAB)
def rail(m,n,width,g=1.953):
    ncols=round(width/2.046)
    pitch=width/ncols
    for k in range(ncols):
        lo=-width*.5+pitch*k
        m.box((lo+.5*pitch,.0,.108),(pitch-.006,.242,.36),BASE,.006)
        for z in (.341,.424,g-.249,g-.167):
            m.box((lo+.5*pitch,0,z),(pitch,.041,.032),IRON,.005)
        cols=round(pitch/.153)
        for j in range(cols+(k==ncols-1)):
            x=lo+j*pitch/cols
            a=(j%cols==0)
            r=.043 if a else .021
            m.box((x,0,(g+.278)*.5),(r,r,g-.29),BLACK)
            merlon(m,x,.0,g,a)
            if a:m.band(x,0,.338,.057,.087,IRON,9,.044)
    n.box((0,0,.926),(width,.181,2.01),SLAB)
def bollard(m,n):
    lathe(m,0,0,[(.091,-.056),(.095,.034),(.074,.061),(.073,.163),(.091,.169),(.091,.205),(.066,.216),(.055,.681),(.071,.695),(.071,.727),(.057,.74),(.057,.831),(.077,.839),(.077,.869),(.061,.886),(.04,.912),(.001,.934)],BLACK,17)
    for z,r in [(.207,.089),(.679,.065),(.832,.067)]:m.band(0,0,z,r,.019,IRON,15)
    for u in range(12):
        a=u*tau/12.
        m.tube((.067*cos(a),.067*sin(a),.219),(.056*cos(a),.056*sin(a),.678),.004,IRON,5)
    for s in (-1,1):disk(m,.0,s*.059,.786,.031,.034,CREST,9)
    n.box((0,0,.445),(.176,.176,.975),SLAB)
def build(w):
    w.p.credit+=['Public realm references only. Google Street View, Whitehall looking southeast, July 2024. No Street View pixels or map tiles used.',
       '© OpenStreetMap contributors. Survey walls 230501419, 230501413, 477685633, 477685634 and railings 547280176, 547280193. Registered to local pavement.',
       'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5039199%2C-0.1262454&heading=52']
    ways={i:np.array(p)[:,:2] for i,tags,p in lots()['ways'] if i in (230501419,230501413,477685633,477685634,547280176,547280193)}
    for i,q in enumerate([230501419,230501413,477685633,477685634]):
        a,b=ways[q]+[1.453,0]
        if i==3:b=a+(b-a)*.715
        h,da=sketch(a,b,'Whitehall Gardens - stone '+str(q))
        m=Surface();n=Module()
        with basis(m,0,0,0,da,axis='y'),basis(n,0,0,0,da,axis='y'):apron(m,n,h.w)
        w.add(h,m,n)
    u,v=ways[547280193]
    pts=[(ways[547280176][2],u+[-1.02,0])]
    ray=np.linspace(u,v,7)+np.array([[-1.02,0.],[.013,.0],[.935,0],[1.13,0],[1.056,0],[.57,0],[0,0]])
    pts.extend(zip(ray[:-1],ray[1:]))
    for i,(a,b)in enumerate(pts):
        h,da=sketch(a,b,'Whitehall Gardens - wrought iron '+str(i))
        m=Surface();n=Module()
        with basis(m,0,0,0,da,axis='y'),basis(n,0,0,0,da,axis='y'):rail(m,n,h.w)
        w.add(h,m,n)
    for i,(x,y)in enumerate([(-331.55,-.49),(-330.65,-15.96),(-330.46,-21.93),(-329.42,-38.99),(-328.72,-45.12),(-327.82,-62.85),(-326.98,-68.86),(-326.24,-81.31),(-324.55,-81.49)]):
        z=float(sample([x,y],'height'))
        assert sh.distance(centreline(),sh.Point(x,y))>1.5
        h=Facing('Whitehall Gardens - ironwork '+str(i),[x,y,z],.061-pi*.5)
        m=Surface();n=Module();bollard(m,n);w.add(h,m,n)
    h=Facing('Whitehall Gardens',[-334.061,-39.975,4.17],.061-pi*.5)
    for i,(x,y,xt,yt)in enumerate([(-29,-1,-2,7),(-5,-.84,25,5),(23,.75,-9.,4.),(-15.,10.,22,11.),(20.26,.34,15.,7.)]):
        w.cameras.extend(h.view(6760+i,(x,y,1.64),(xt,yt,1.88),74,weather)for weather in (1,3)if weather==1 or i in [0,2])
    w.p.notes.append('Four separate low walls with pedestrian clearances. Lines clipped to keep southern crossing clear. Excludes purple zone.')
