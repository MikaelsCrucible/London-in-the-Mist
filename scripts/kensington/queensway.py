"""Street detailing and an inspection route from the park north to The Whiteley."""
from math import sin,cos,pi
from random import Random

from forms import Model, furniture
from thurloe import sash
from arcade import shop
from albert import rounded
from fittings import bin_model,cycle,rack
from north_models import landmarks

WAYS=['w1421392425','w822364724','w1116313747','w1070232803','w1070232802','w1070232804',
      'w1070232805','w28171111','w1116229137','w1415891751']
VIEWS=[
    ('Queensway',(-4589.82,615.84,1.68),(-4601.42,618.58,3.751),23),
    ('Corner',(-4571.84,588.26,1.67),(-4604.4,614.1,12.683),23),
    ('HighStreet',(-4612.48,729.41,1.73),(-4621,787,5.29),34),
    ('Bayswater',(-4626.14,827.6,1.67),(-4643.19,824.37,3.116),25),
    ('Zebra',(-4629.64,809.11,1.65),(-4643.89,825.16,2.88),28),
    ('Parade',(-4636.37,835.51,1.68),(-4625.64,856.76,5.23),30),
    ('Westbourne',(-4701.48,1207.37,1.67),(-4758.4,1190.81,5.18),28),
    ('Whiteleys',(-4632.92,984.44,1.62),(-4666.3,1001.43,15.8),19),
    ('Cupola',(-4626.162,982.01,13.641),(-4666.69,1001.91,21.741),35),
    ('Porchester',(-4689.84,1404.42,1.58),(-4713.18,1386.52,7.106),25),
    ('Moscow',(-4893.12,806.214,1.62),(-4901,829.21,11.18),16),
    ('W2',(-4313,449,399),(-4634,1019,7.4),32),
]


def axis(data):
    roads={r['id']:r['xy'] for r in data['streets']}
    points=[]
    for wid in WAYS:
        part=roads[wid]
        if part[-1][1]<part[0][1]:
            part=part[::-1]
        if points and points[-1]!=part[0]:
            raise ValueError(f'Check Queensway junction at {wid}')
        points.extend(part[1:] if points else part)
    if any(b[1]<=a[1] for a,b in zip(points,points[1:])):
        raise ValueError('Queensway centreline no longer monotone')
    return points


def point(points,y,side):
    for (x,v),(u,w) in zip(points,points[1:]):
        if v<=y<=w:
            return x+(u-x)*(y-v)/(w-v)+side,y
    raise ValueError(y)


def route(data):
    curve=axis(data)
    # Offset along the west pavement, reducing the offset where the carriageway narrows.
    points=[(-4636.63,549.18),(-4628.42,554.39),(-4615.43,564.1),(-4603.61,573.11),
            (-4596.37,583.76),(-4593.52,592.29)]
    for y,d in [(602,6.7),(619,6.66),(643,6.462),(679,6.28),(729,5.814),(746,5.84),
                (761,5.664),(778,5.01),(792,4.81),(802,4.79),(810,4.872),(824,5.844),(846,5.844),(870,5.26),
                (884,4.437),(911,4.33),(947,4.183),(968,4.087),(984,4.927),(997,5.614),
                (1031,6.02),(1063,6.28),(1080,6.17),(1113,5.92),(1134,5.86),(1151,5.75)]:
        points.append(point(curve,y,-d))
    return points


def bays(row,grade):
    x0,y0=row['xy']
    w=row['length']
    a=row['angle']
    rng=Random(row['id'])
    h=row['base']+row['height']-grade(x0,y0)
    # Use a richer set of details on the retail strip and only a few planes per distant window.
    street=row['street']
    high=street=='Queensway' and 598<y0<1251
    retail=sorted(row['shops'])
    major=high or bool(retail)
    m=Model('W2 • '+street+' • '+row['id'],(x0,y0),grade(x0,y0),a)
    stock=rng.choice(['stockbrick','londonstock','band','buff','brick']) if major else rng.choice(
        ['portland','ivory','ivory','cream','londonstock'])
    if h<=2.381:
        return m
    m.box(0,.021,h*.5-1.072,w,.374,h+2.144,stock)
    n=max(1,round(w/2.746))
    pitch=w/n
    storey=max(1,round((h-4.01)/3.41))
    if h>6.211:
        dh=(h-3.936)/storey
        for j in range(storey):
            base=3.918+j*dh
            if j in (0,storey-1):
                m.box(0,-.261,base,w,.443,.149,'ivory')
            for i in range(n):
                u=(i+.5)*pitch-w/2
                z=base+dh*.503
                width=min(1.594,pitch*.537)
                height=dh*(.724 if j<2 else .571)
                col=rng.choice(['night','tint','smoke','pane','charcoal'])
                if high:
                    sash(m,u,z,width,height,'portland',col)
                    if j==1:
                        m.arch(u,-.226,z+height/2-.057,width/2+.107,.101,'ivory',.196,10)
                    if j==0 or (j==1 and i%3==0):
                        depth=1.038 if j==0 else .514
                        m.box(u,-depth/2,base,pitch,depth,.163,'cream')
                        for k in range(11):
                            v=u+pitch*(k-5)/11
                            m.post(v,-depth,base,base+.994,.018,'iron',5)
                        for k in (.182,.912,.994):
                            m.box(u,-depth,base+k,pitch,.048,.047,'iron')
                else:
                    m.panel(u,-.194,z,width+.361,height+.261,'sash')
                    m.panel(u,-.208,z,width,height,col)
                    m.panel(u,-.223,z,width,.061,'enamel')
                    m.panel(u,-.226,z,.049,height,'sash')
                    m.box(u,-.233,z-height/2-.115,width+.451,.371,.112,'ivory')
                if i%3==0 and j==storey-1:
                    m.box(u,1.47,h+.51,.642,1.71,1.62,'umber')
                    m.box(u,1.47,h+1.33,.736,1.82,.191,'stonepier')
                    for t in (-1,1):
                        m.post(u,1.47+t*.446,h+1.42,h+1.993,.137,'terra',8)
    for dh,d in ((-.414,.473),(-.096,.698),(.246,.501)):
        m.box(0,-.171,h+dh,w+.066,d,.161,'portland')
    if retail:
        edges=[-w*.5]+[(a[0]+b[0])*.5 for a,b in zip(retail,retail[1:])]+[w*.5]
        if min(b-a for a,b in zip(edges,edges[1:]))<3.057:
            edges=[w*(i/len(retail)-.5) for i in range(len(retail)+1)]
        for i,(_,name,source) in enumerate(retail):
            u=(edges[i]+edges[i+1])/2
            span=edges[i+1]-edges[i]
            color=rng.choice(['teagreen','iron','plum','ticket','oxblood','leather','railblue'])
            sill=grade(x0+u*cos(a),y0+u*sin(a))-m.z+.122
            if high or street=='Westbourne Grove':
                shop(m,u,span-.03,name,color,source,sill=sill,awning=i%3==1 and row['offset']>7.6)
            else:
                m.box(u,-.284,sill+1.473,span-.083,.429,3.954,color)
                m.panel(u,-.514,sill+1.728,span-.393,2.494,'night')
                m.box(u,-.368,sill+3.467,span-.029,.569,.633,color)
                m.text(name.upper(),u,-.676,sill+3.441,span-.389,.374,'sash')
    else:
        m.box(0,-.156,1.304,w,.281,4.964,'cream')
        for j in range(8):
            m.panel(0,-.341,.192+j*.473,w,.024,'stonepier')
        for i in range(n):
            x=(i+.5)*pitch-w*.5
            if i%3==0:
                m.box(x,-.408,1.304,1.546,.267,3.417,rng.choice(['ticket','teagreen','iron','oxblood']))
                m.panel(x,-.566,2.623,1.219,.531,'night')
                m.box(x,-.569,1.147,.503,.068,.096,'bronze')
                if row['offset']>8.49:
                    for s in (-1,1):
                        m.post(x+s*1.019,-.851,-.934,3.237,.147,'portland')
                    m.box(x,-.687,3.37,2.483,1.193,.297,'ivory')
            else:
                m.panel(x,-.371,1.76,pitch*.586,2.291,'pane')
                m.panel(x,-.385,1.803,pitch*.591,.106,'sash')
    return m

CROSSINGS=((610,9),(666,5),(744,7),(824,3.2),(868,7),(879,5),(986,6),(1069,6),(1164,9))


def pavement_height(y):
    # Evaluate at both ends of each strip, including across 40 m mesh boundaries.
    distance=min(abs(y-centre)-radius for centre,radius in CROSSINGS)
    t=min(1.,max(0.,distance/1.5))
    return .051*(1-t)+.143*t


def street(data,grade):
    axis_points=axis(data)
    # Overlay metre-spaced strips on the original terrain. Leave pedestrian crossings flush.
    for y0 in range(600,1160,40):
        xy=point(axis_points,y0,0)
        m=Model('Queensway • paving',xy,0)
        def p(d,y,z):
            x,v=point(axis_points,y,d)
            return x-xy[0],v-xy[1],grade(x,v)+z
        for j in range(80):
            y=y0+j*.5
            h0,h1=pavement_height(y),pavement_height(y+.5)
            opening=min(h0,h1)<.143
            def stripe(d,u,z,c,end=None):
                d,u=sorted((d,u))
                end=z if end is None else end
                m.quad(p(d,y,z),p(u,y,z),p(u,y+.5,end),p(d,y+.5,end),c)
            stripe(-3.528,3.528,.033,'road')
            for s in (-1,1):
                for d,u,c in ((3.518,3.758,'slab'),(3.758,5.4,'tilefloor'),(5.4,7.08,'tilefloor'),
                              (7.08,9.42,'tilefloor')):
                    stripe(s*d,s*u,h0,c,h1)
                # Face the carriageway at the kerb and close the back against the terrain.
                for d,normal in ((s*3.518,-s),(s*9.42,s)):
                    edge=[p(d,y,-.15),p(d,y+.5,-.15),p(d,y+.5,h1),p(d,y,h0)]
                    m.quad(*(edge if normal>0 else edge[::-1]),'slab')
                for d in (3.271,3.414):
                    if not opening:
                        stripe(s*d,s*(d+.064),.048,'marigold')
            if y==821.5 or y==826.5:
                for i in range(13):
                    stripe(-3.293+.52*i,-3.128+.52*i,.054,'enamel')
            if 822.5<=y<826:
                for i in range(7):
                    stripe(-3.33+i*1.018,-2.879+i*1.018,.054,'enamel')
        yield m
    for s in (-1,1):
        xy=point(axis_points,824.43,s*4.069)
        m=Model('Queensway • Belisha beacon',xy,grade(*xy))
        for i in range(8):
            m.post(0,0,i*.353,(i+1)*.353,.061,'iron' if i%2==0 else 'sash',10)
        m.post(0,0,-.176,.389,.119,'iron')
        rounded(m,(0,0,2.963),.167,.162,.166,'marigold',14,10)
        yield m
    for j,y in enumerate((629,652,694,719,757,792,811,837,854,898,932,954,1009,1041,1102,1135)):
        xy=point(axis_points,y,(-1 if j%2 and y not in (898,954) else 1)*3.991)
        m=Model('Queensway • street lamp',xy,grade(*xy))
        m.lathe(0,0,[(-.234,.145),(.22,.161),(.31,.097),(5.173,.059),(6.265,.045)],'iron',10)
        m.box(.178,0,6.282,.717,.262,.114,'steel')
        m.box(.229,0,6.214,.574,.202,.036,'globe')
        yield m
    for y in (644,709,780,819,844,889,981,1109):
        xy=point(axis_points,y,4.55)
        m=bin_model(xy,grade,1.734)
        m.z+=.145
        yield m
    for i,y in enumerate((685,716,838,877,995,1051,1139)):
        off=4.781 if i%2 else -4.13
        x,_=point(axis_points,y,off)
        for j in range(3):
            xy=(x+.167*j,y-j*.98)
            frame=rack(xy,grade,.166)
            frame.z+=.146
            yield frame
            if j!=1:
                yield cycle(xy,grade(*xy)+.169,.166,'postbox' if j==0 else 'skyblue')


def populate(data,grade,materials,place):
    from park_models import CROSSING
    if route(data)[0]!=CROSSING[0]:
        raise ValueError('Walks should meet at the north gate')
    for m in landmarks(grade):
        place(m,materials)
    from north_props import props
    for m in props(grade,axis(data),point):
        place(m,materials)
    for m in street(data,grade):
        place(m,materials)
    for row in data['walls']:
        m=bays(row,grade)
        if m.f:
            place(m,materials)
    for f in data['fixtures']:
        if f['kind']=='bench' and (f['xy'][1]>874 or f['xy'][0]<-4820):
            place(furniture(f,grade),materials)
