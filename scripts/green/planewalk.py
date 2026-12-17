import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Victoria Embankment. Restore footway trees on their actual side of the kerb.
Only the distinct source trees listed below change position. No changes to
the geographic register in Blender or the previous staged source."""
from ornament import *
from groundplan import woods,sample,centreline,STORE
from collections import defaultdict
from check_plane_walk import IDS
D={60:[-2.1,0],61:[-1.78,-0.71],81:[-2.5,0],82:[-2.46,0],90:[-1.83,0],113:[-2.25,0],117:[-2.22,0],124:[2.87,0],146:[1.03,2.596],149:[-1.78,0],259:[-1.69,0],260:[-6.024,1.094],261:[-5.856,1.03],302:[-1.78,-0.46],303:[-1.99,0],304:[-1.92,0]}

REFS=[
'Google Street View, June 2026, footway looking inland at a square pit and the cycle track. https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5048419%2C-0.1228981&heading=289&pitch=-27',
'Google Street View, July 2025, hotel to the flight of steps. https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5017663%2C-0.1241165&heading=303&pitch=-16',
'Google Street View, July 2025, west pavement. https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5025315%2C-0.1239121&heading=285&pitch=-19',
'Google Street View, July 2025, carriageway. https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5045256%2C-0.12334&heading=196&pitch=-14']
VERGE='Plane tree: footway beside cycle track'
WEST='Plane tree: correct kerb alignment'
def placement(w,rec,reason,delta,**attrs):
    label,tier,j,k,g,proxy,n,t=rec
    dst=[round(float(d),4)for d in np.array(t[:3])+100.*delta[[1,0,2]]]+t[3:]
    for key in [g,proxy]:
        if not key:continue
        for tr in [t,dst]:assert permitted(position(tr,buf(key)['p'])).all(),(label,g,dst)
    key=(label,g,tuple(t))
    assert key not in w.moves
    w.moves[key]=dict(actor=label,mesh=g,transform=t,destination=dst,reason=reason,**attrs)
    w.n[reason]+=1
def evict(w,i,u,delta):
    h=Facing('Coping %s'%i,u,0.)
    def trunk(v,d,attrs):
        ends=np.minimum(np.abs(v[:,:,2]+.1),np.abs(v[:,:,2]-3.11)).max(1)
        return (np.abs(v[:,:,:2]).max((1,2))<.421)&(ends<.0004)
    def roots(v,d,attrs):
        # Only substrate and circular metal edging centred on the old tree.
        return (np.abs(v[:,:,:2]).max((1,2))<.776)&(v[:,:,2].max(1)<.089)&np.isin(mat({'nav':False,'m':attrs[2][:,0,0]}),['Root mat','Bronze'])
    n=0
    for rec,d,v,ii in field(h,w.q,[-1.33,-1.33,-.147],[1.33,1.33,3.25],{'Walk','Detail'}):
        name=rec[4][:8]
        if name=='W_704fc9':
            assert trunk(v,d,None).sum()==20
            w.c.cut(rec,h,[-.48,-.48,-.138],[.48,.48,3.17],'Remove trunk, retain every course of quay',only=trunk)
            n+=1
        elif name=='T_cd3c5b':
            assert np.isin(mat(d)[ii],['Root mat','Bronze']).sum()==280
            w.c.cut(rec,h,[-.781,-.781,-.016],[.781,.781,.091],'Retire ring on coping',only=roots)
            n+=1
        elif name in ('M_a6a243','M_cc5053','M_d911d8','M_7f7734'):
            assert {'Blade','Clover','Loam'}.issubset(set(mat(d)[ii]))
            placement(w,rec,VERGE,delta)
    assert n==2,n

def realign(w,i,tree,parts):
    src=woods()[i];xy=src[:2]+D[i]
    hgt=float(sample(xy,'height'))
    target=np.r_[xy,hgt-.022]
    delta=target-src
    assert sample(xy)in (4,5)and centreline().distance(sh.Point(xy))>1.54
    group=parts[tuple(tree['t'][:2])]
    branch=i in (260,261)
    reason=VERGE if branch else WEST
    if branch:evict(w,i,src,delta)
    moves=[]
    for rec in group:
        label,tier,j,k,g,proxy,n,t=rec
        if tier=='Foliage':
            assert t==tree['t']
            attrs=dict(tree=tree['id'],resurveyed=True)if proxy else {}
            moves.append('s'if proxy else 'l')
        else:
            assert tier=='Walk' and not branch and g.startswith('W_55104e')
            attrs=dict(treeContact=tree['id'])
            moves.append('c')
        placement(w,rec,reason,delta,**attrs)
    assert sorted(moves)==list('lls' if branch else 'clls'),(i,moves)
    a={146:1.813,113:-.1542,117:-.153,124:-.175,149:-.225,260:-.183,261:-.183}.get(i,-.127)
    return Facing('London plane '+str(tree['id']),np.r_[xy,hgt],a)

# Direction of the kerb and size of each untarred area were measured in plan.
# Narrow cuts beside cycle hoops have no raised lip. Avoid regular decorative
# rings - June '26 shows compacted aggregate within a darker stretcher course.
RECT={60:(.75,.88),61:(.66,.94),81:(.68,.85),82:(.858,1.16),
90:(.85,1.06),113:(.757,1.049),117:(.95,1.154),124:(.726,.84),
146:(1.09,1.271),149:(.688,.834),259:(.82,.942),260:(.924,1.34),
261:(.91,1.166),302:(.74,.884),303:(.86,1.014),304:(.744,.896)}
def pit(i,h):
    m=Surface();rng=Random(i+8107)
    rx,ry=RECT[i]
    # The high tile moves below or above the crossfall where a street repair
    # meets an older course. Sample on both sides to embed the cut ends.
    def projected(x,y):return h.p[:2]+(rotate(h.a,'z')[:2,:2]@np.array([x,y]))
    def decent(rx,ry):
        a=np.array([projected(rx*x,ry*y)for x in [-1,0,1] for y in [-1,0,1]])
        return np.isin(sample(a),[4,5,7]).all()
    while rx>.51 and not decent(rx+.024,ry+.024):
        rx=round(rx-.038,4);ry=round(ry-.018,4)
    assert decent(rx,ry),(i,rx,ry)
    from scipy.interpolate import RectBivariateSpline
    from scipy.ndimage import maximum_filter,gaussian_filter
    xs=np.arange(-12,13)*.13;ys=xs
    q=np.array([[projected(x,y)for y in ys]for x in xs])
    grade=np.where(np.isin(sample(q),[4,5,7]),np.clip(sample(q,'height')-h.p[2],-.065,.069),0.)
    p=RectBivariateSpline(xs,ys,gaussian_filter(maximum_filter(grade,size=3),.87))
    def ground(x,y):return float(p.ev(x,y))
    def top(x,y):
        r=np.hypot(x/rx,y/ry)
        meander=.007*sin(12.63*x+4.71*y)*cos(11.3*y)
        return ground(x,y)+.017+.0205*np.exp(-r*r*2.8)+meander
    # Small joints and chipped stone units following the grade. The dark
    # frame is submerged so there is no false step or player obstacle.
    def curb(x,y,sx,sy,col):
        a,b=sx*.5,sy*.5
        step=.019 if col=='Slate'else rng.uniform(.021,.026)
        pts=[(x-a,y-b),(x+a,y-b),(x+a,y+b),(x-a,y+b)]
        rim=[(l,r,ground(l,r)+step) for l,r in pts]
        m.poly(rim,np.array([(0,1,2),(2,3,0)]),col,shade=rng.uniform(.006,.056))
        for k in range(4):
            u,v=rim[k],rim[(k+1)%4]
            m.poly([u,(*u[:2],u[2]-.054),(*v[:2],v[2]-.054),v],np.array([(0,1,2),(2,3,0)]),col)
    for s in [-1,1]:
        for j in [0,1]:
            length=(rx+.083 if j else ry)*2
            count=round(length/rng.uniform(.226,.31))
            for k in range(count):
                t=length*((k+.5)/count-.5)
                a=rx if not j else ry
                u=s*(a+.031)
                args=(t,u,length/count-.006,.081)if j else(u,t,.081,length/count-.006)
                curb(*args,rng.choice(['Tidal granite','Granite','Aberdeen granite','Slate','Limestone grey']))
    # Non-planar gravel, scuffed gravel margins and shallow erosion at roots.
    X=16;Y=20
    pts=[];fs=defaultdict(list)
    for b in range(Y+1):
        for a in range(X+1):
            x=rx*(2*a/X-1)+(rng.uniform(-.022,.022)if 0<a<X else .0)
            y=ry*(2*b/Y-1)+(rng.uniform(-.03,.03)if 0<b<Y else .0)
            z=top(x,y)+rng.uniform(-.0037,.0037)
            pts.append((x,y,z))
            if a and b:
                k=len(pts)-1;j=k-X-1
                fs[rng.choices(['Root mat','Ground • bark','Dirt','Loam'],[39,2,2,1])[0]].extend([(j-1,j,k),(k,k-1,j-1)])
    for material,faces in fs.items():m.poly(pts,np.asarray(faces),material,shade=.032)
    # Irregular warm and grey aggregate, wet leaf fragments, remainders of
    # previous street-tree watering tubes on the promenade, and litter.
    for j in range(231):
        x=rng.uniform(-rx,rx);y=rng.uniform(-ry,ry)
        if np.hypot(x,y)<.27:continue
        z=top(x,y)+.005
        r=rng.uniform(.006,.028)
        a=rng.uniform(0.,tau)
        rim=[(x+r*cos(a+t*1.257),y+r*sin(a+t*1.257)*.827,z-rng.uniform(.002,.009)) for t in range(5)]
        m.poly([*rim,(x-.22*r,y,z+r*.32)],np.array([(b,(b+1)%5,5)for b in range(5)]),rng.choice(['Root mat','Loam','Dirt','Granite','Granite','Tidal granite','Ground • bark','Limestone grey','Slate']))
    for j in range(12):
        a=rng.uniform(0.,tau)
        r=rng.uniform(.63,.98)
        x=cos(a)*r*rx;y=sin(a)*r*ry
        u=top(x,y)+.009
        d=rng.uniform(.022,.055)
        with basis(m,x,y,u,a+1.7):
            m.poly([(.0,-d,.0),(.76*d,-.42*d,.002),(.42*d,.17*d,.0),(.54*d,.59*d,.006),(.17*d,.44*d,.0),(0,d*1.42,.009),(-d,.7*d,.006),(-d,-d*.53,.003),(-.1*d,0.,.014)],np.array([(k,(k+1)%8,8)for k in range(8)]),rng.choice(['Loam','Ochre','Litter','Dirt']))
    if i in (260,261,146):
        x=-.672*rx;y=.44*ry;z=top(x,y)+.018
        m.band(x,y,z-.016,.053,.064,'Tarred iron',14)
        with m.coat('41683e'):m.band(x,y,z+.016,.046,.011,'Dressed',16)
        m.band(x,y,z+.025,.016,.006,'Black bronze',10)
    return m,rx,ry

def shots(w,hs):
    for i,h in hs.items():
        img=8500+IDS.index(i)
        eye={260:(-1.4,-4.029,1.59),261:(2.07,4.716,1.63),146:(-7.,1.373,1.64),124:(4.48,-2.98,1.63)}.get(i,(6.34,(-1)**i*3.16,1.595))
        w.cameras.append(h.view(img,eye,(0,0,1.54),76,1))
    for j,(i,eye,to)in enumerate([
        (260,(2.218,-2.176,1.391),(0,0,.206)),(260,(3.28,1.84,1.639),(0,.0,.87)),
        (261,(2.874,-19.06,1.66),(1.477,10.2,1.994)),(117,(14.,2.48,1.712),(0.,.0,2.74)),
        (90,(3.596,-1.701,1.287),(.0,.0,.82)),(302,(-1.459,-3.21,1.612),(1.,.0,1.06)),
        (81,(3.7,-16.4,1.59),(-.5,6.6,1.67)),(259,(3.6,-7.3,1.714),(.3,5.4,1.814)),
        (260,(2.257,3.69,1.672),(1.82,-16.83,1.403))]):
        w.cameras.append(hs[i].view(8520+j,eye,to,76,1))
        if j in (0,2,4,5,6,8):w.cameras.append(hs[i].view(8520+j,eye,to,76,3))
    # Reproduce the evaluation lens, including the eye height and the pitch.
    w.cameras.append((1,5216,102.5673,-128.8103,6.7829999999999995,3.35,82.50328994169053,82))
def build():
    w=Repair('PlaneRoots','lamplight')
    w.p.credit=REFS.copy()
    T=read(STORE/'arbor.json');parts=defaultdict(list)
    for r in w.q.raw:
        if r[7]in ('Walk','Foliage'):parts[tuple(r[13][:2])].append(r[6:])
    hs={}
    for i in IDS:
        h=realign(w,i,T[i],parts);hs[i]=h
        m,rx,ry=pit(i,h)
        n=Module()
        if i in (260,261):
            n.band(0.,0.,1.483,.366 if i==260 else .390,3.21,'Granite',8)
        w.add(h,m,n)
        w.p.notes.append(dict(register=T[i]['id'],tree=i,fromUE=woods()[i].tolist(),footway=h.p.tolist(),radius=[rx,ry]))
        print('bed',i,round(rx,3),round(ry,3),m.face)
    assert len(w.moves)==80
    shots(w,hs)
    w.save('Saplings')
    assert sorted(v['removed'] for v in w.c.results)==[40,560]
if __name__=='__main__':build()
