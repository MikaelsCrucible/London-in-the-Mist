"""East front of Kensington Palace and lower-detail street elevations around the park."""
from math import sin, cos, hypot, atan2
from random import Random

from forms import Model
from imperial import rod

XY=(-4590.6,-1.3)
ANGLE=1.868
COLORS={'stockbrick':'705448','londonstock':'937462','rooflead':'555453','sash':'DAD9CA',
        'ironwork':'243131','globe':'F0E5C9','stonepier':'BAAA94'}


def gardens_view():
    # OSM relation 904705. Local +X runs up the facade towards the north.
    def p(u,v,z):
        return XY[0]+u*cos(ANGLE)-v*sin(ANGLE),XY[1]+u*sin(ANGLE)+v*cos(ANGLE),z
    return [('Palace',p(29,-61,1.65),p(22,0,9),40),
            ('EastFront',p(48,-33,1.68),p(25,0,8),31)]


def sash(m,x,y,z,w,h,arched=False):
    if arched:
        m.window(x,y,z,w,h+w*.5,.143,'sash','pane')
        m.arch(x,y-.154,z+h,.5*w,.125,'sash',.17)
        for s in (-1,1):
            m.box(x+s*(w*.5+.081),y-.206,z+h*.5,.183,.221,h,'sash')
            m.box(x+s*(w*.5+.081),y-.206,z+h,.389,.373,.219,'portland')
    else:
        m.box(x,y+.016,z+h*.5,w+.173,.079,h+.22,'porphyry')
        m.box(x,y-.052,z+h*.5,w+.011,.084,h+.012,'night')
        m.box(x,y-.024,z+h+.163,w+.47,.147,.351,'band')
        for s in (-1,1):
            m.box(x+s*w*.5,y-.121,z+h*.5,.081,.082,h,'sash')
    for i in range(5):
        m.box(x,y-.17,z+i*h/4,w,.051,.037 if i!=2 else .103,'sash')
    for i in (-1,1):
        m.box(x+w*i/6,y-.165,z+h*.5,.03,.05,h,'sash')
    m.box(x,y-.084,z-.061,w+.281,.321,.112,'ivory')


def pediment(m,x,y,z,w,h):
    m.add([(x-w/2,y,z),(x+w/2,y,z),(x,y,z+h)],[(0,1,2)],'stockbrick')
    m.box(x,y-.032,z,w+.31,.592,.249,'sash')
    for s in (-1,1):
        for dz,c,r in [(0,'sash',.141),(.131,'rooflead',.066),(-.309,'sash',.056)]:
            rod(m,(x+s*(w/2+.136),y-.11,z+dz),(x,y-.11,z+h+dz),r,c,7)
        for i in range(14):
            q=(i+.25)/14
            m.box(x+s*q*w*.5,y-.245,z+h*(1-q)-.437,.111,.153,.211,'sash')


def palace(grade):
    m=Model('Kensington Palace • east front',XY,23.46,ANGLE)
    # Capped bays overlap the independent survey extrusion, preserving the courtyard footprint.
    for a,b,y,h,n,col in [(0,12.54,-.316,13.531,3,'band'),(12.54,22.44,-.269,13.09,3,'stockbrick'),
                         (22.44,35.77,-2.322,16.944,3,'stockbrick'),(35.77,44.41,-.086,13.09,3,'stockbrick'),
                         (44.41,91.39,24.058,13.027,14,'stockbrick')]:
        w=b-a
        centre=(a+b)*.5
        deep=13.882 if a<44 else 17.493
        m.box(centre,y+deep*.5,(h-1)/2,w,deep,h+1,col)
        m.box(centre,y-.097,.467,w,.21,3.542,'ivory')
        for z,d,t,c in [(2.151,.481,.21,'portland'),(h-.16,.522,.235,'sash'),
                        (h+.126,.81,.169,'sash'),(h+.275,.918,.103,'rooflead')]:
            m.box(centre,y,z,w+.112,d,t,c)
        for j in range(round(w/.461)):
            m.box(a+.247+j*.461,y-.24,h-.328,.179,.234,.291,'sash')
        if h>16:
            pediment(m,centre,y-.051,h+.403,w,2.766)
            for layer in range(2):
                m.box(centre,y-.127,6.617+.218*layer,w,.317,.214,'band' if not layer else 'ivory')
        else:
            for j in range(2):
                dy=y+deep*j
                m.quad((a-.207,dy,h+.29),(b+.207,dy,h+.29),(b-2.12,y+deep*.5,h+2.074),
                       (a+2.12,y+deep*.5,h+2.074),'rooflead')
            for s in (-1,1):
                u=centre+w*.5*s
                m.add([(u+.207*s,y,h+.29),(u+.207*s,y+deep,h+.29),(u-2.12*s,y+deep*.5,h+2.074)],
                      [(0,1,2)],'rooflead')
        for j in range(n):
            x=a+(j+.5)*w/n
            pane=min(1.76,.481*w/n)
            sash(m,x,y-.264,.301,pane*.811,1.526)
            sash(m,x,y-.031,2.516,pane,3.399)
            sash(m,x,y-.036,7.247,pane,3.902 if h>16 else 3.304,h>16 and j==1)
            if h>16:
                m.box(x,y-.063,14.351,pane+.372,.15,1.842,'band')
                m.box(x,y-.146,14.259,pane,.047,1.723,'porphyry')
            if j%3==1:
                m.box(x,y+6.04,h+1.489,1.372,1.764,3.43,'stockbrick')
                m.box(x,y+6.04,h+3.203,1.628,1.961,.14,'rooflead')
                for dx in (-.391,0,.391):
                    m.post(x+dx,y+6.04,h+3.26,h+3.932,.156,'terra')
        for s in (-1,1):
            m.post(centre+s*(w/2-.266),y-.102,0,h,.091,'ironwork')
    yield m
    rail=Model('Kensington Palace • forecourt',XY,23.46,ANGLE)
    for a,b in ((-.56,17.88),(23.547,44.17)):
        for j in range(round((b-a)/.163)):
            x=a+.163*j
            z=grade(XY[0]+x*cos(ANGLE)+8.86*sin(ANGLE),XY[1]+x*sin(ANGLE)-8.86*cos(ANGLE))-23.46
            rail.post(x,-8.86,z-.14,z+1.363,.018,'ironwork',5)
            for h in (.149,1.211):
                rail.box(x,-8.86,z+h,.17,.041,.035,'ironwork')
            if j%11==0:
                rail.lathe(x,-8.86,[(z,.073),(z+1.259,.048),(z+1.347,.084),
                                    (z+1.478,.006)],'ironwork',7)
    yield rail


def skyline(tile,exclude=()):
    """One compact mesh per edge tile. Skip internal tile seams and short party-wall returns."""
    x0,y0,x1,y1=tile['bounds']
    if y0<0 and (x0>=-4400 or y0<-385):
        return
    m=Model('Gardens • perimeter',((x0+x1)/2,(y0+y1)/2))
    for row in tile['features']:
        if row['layer']!='building' or row['height']<5.8 or row['id'] in exclude:
            continue
        palace=row['id']=='r904705'
        rng=Random(row['id'])
        skin='stockbrick' if palace else rng.choice(['londonstock','buff','band','ivory','ivory','portland'])
        h=row['height']
        base=row['ground']
        shape=row['geometry']
        if shape['type']!='Polygon':
            continue
        ring=shape['coordinates'][0]
        pairs=list(zip(ring,ring[1:]))
        direction=1 if sum(x*v-y*u for (x,y),(u,v) in pairs)>0 else -1
        for (x,y),(u,v) in pairs:
            w=hypot(x-u,y-v)
            if w<2.61 or (x==u and x in (x0,x1)) or (y==v and y in (y0,y1)):
                continue
            if palace and x>-4646 and u>-4646 and y>-4 and v>-4:
                continue
            nx,ny=direction*(v-y)/w,direction*(x-u)/w
            def p(q,d,z):
                return x+(u-x)*q+nx*d-m.xy[0],y+(v-y)*q+ny*d-m.xy[1],base+z
            def panel(a,b,d,z,k,c):
                m.quad(p(a,d,z),p(b,d,z),p(b,d,k),p(a,d,k),c)
            panel(0,1,.061,-2.962,h,skin)
            panel(0,1,.159,h-.369,h-.107,'sash')
            panel(0,1,.171,h-.107,h,'rooflead')
            nf=max(2,round(h/3.57))
            n=max(1,round(w/3.331))
            for i in range(nf):
                panel(0,1,.113,(i+.177)*h/nf,(i+.206)*h/nf,'pearl')
                for j in range(n):
                    pane=rng.choice(['pane','night','charcoal','sky','night'])
                    panel((j+.264)/n,(j+.736)/n,.081,(i+.208)*h/nf,(i+.799)*h/nf,pane)
                    panel((j+.239)/n,(j+.751)/n,.121,(i+.518)*h/nf,(i+.551)*h/nf,'sash')
            if w>7:
                q=rng.uniform(.23,.77)
                m.box(*p(q,-1.4,h+.741),1.113,.754,1.712,skin,atan2(v-y,u-x))
    if m.f:
        return m


def promenade(xy,grade):
    """Seven spans, stone balusters and globe lanterns on the axis of Serpentine Bridge."""
    from albert import rounded
    a=atan2(95.94,44.98)
    m=Model('Serpentine • masonry',xy,15,a)

    def level(x):
        if abs(x)<=53:
            return 5.39-.28*(x/53)**2
        q=(abs(x)-53)/19
        g=grade(xy[0]+x*cos(a),xy[1]+x*sin(a))-15
        return (1-q)*5.11+q*(g+.038)

    for x in range(-72,72):
        l,r=level(x),level(x+1)
        for y1,y2,c in [(-8.96,-5.1,'slab'),(-5.1,5.1,'road'),(5.1,8.96,'slab')]:
            m.quad((x,y1,l),(x+1,y1,r),(x+1,y2,r),(x,y2,l),c)
        for s in (-1,1):
            y=s*8.914
            if x<-53 or x>=53:
                m.quad((x,y,-2.2),(x+1,y,-2.2),(x+1,y,r),(x,y,l),'sand')
            if -54<=x<54:
                m.box(x+.5,s*5.121,(l+r)/2+.026,1.005,.232,.096,'ashlar')
                for k in range(3):
                    u=x+(k+.5)/3
                    m.box(u,s*9.098,level(u)-.293,.173,.227,.157,'ivory')
            if x%4==0:
                m.box(x,y,l+.579,.54,.619,1.193,'stonepier')
                m.box(x,y,l+1.146,.61,.737,.174,'portland')
            for z,b,d,c in [(.141,.421,.309,'stonepier'),(1.053,.457,.144,'ivory'),
                            (1.151,.526,.068,'portland'),(-.061,.54,.186,'ivory')]:
                m.box(x+.5,y,(l+r)/2+z,1.004,b,d,c)
            for k in range(3):
                u=x+(k+.5)/3
                if abs(u-4*round(u/4))<.3:
                    continue
                m.lathe(u,y,[(level(u)+z,radius) for z,radius in
                             ((.268,.106),(.354,.126),(.399,.074),(.519,.104),(.72,.064),
                              (.802,.052),(.88,.083),(.911,.116),(.993,.114))],'portland',9)
    edges=[-53,-42.5,-25.5,-8.5,8.5,25.5,42.5,53]
    for x in edges:
        m.box(x,0,.637,1.71,18.209,.262,'stonepier')
        m.box(x,0,-.354,1.456,18.101,3.62,'stonepier')
        for s in (-1,1):
            m.lathe(x,s*9.031,[(-.934,1.16),(.459,1.176),(.657,1.241),(.841,1.051),
                              (1.49,.541),(1.536,.657),(1.753,.029)],'sand',6)
    for lo,hi in zip(edges,edges[1:]):
        def arch(t):
            return .808+3.411*(1-t*t)
        for j in range(32):
            t=j/16-1
            x,q=lo+(hi-lo)*j/32,lo+(hi-lo)*(j+1)/32
            l,r=arch(t),arch(t+1/16)
            m.quad((x,9,l),(q,9,r),(q,-9,r),(x,-9,l),'stonepier')
            for s in (-1,1):
                y=9*s
                m.quad((x,y,l),(q,y,r),(q,y,level(q)),(x,y,level(x)),'ivory')
                u=y+s*.071
                m.quad((x,u,l),(q,u,r),(q,u,r+.402),(x,u,l+.402),'stonepier' if j%3==2 else 'sand')
                rod(m,(x,u,l+.441),(q,u,r+.441),.056,'stonepier',7)
                m.quad((x,u,l),(q,u,r),(q,y,r),(x,y,l),'sand')
                m.box(x,u,(l+.196),.013,.055,.403,'aberdeen')
        for s in (-1,1):
            m.box((lo+hi)/2,s*9.162,4.581,.608,.359,.897,'stonepier')
            m.box((lo+hi)/2,s*9.144,4.965,.725,.428,.196,'portland')
    for x in (-52,-28,0,28,52):
        for s in (-1,1):
            y=8.914*s
            h=level(x)
            m.lathe(x,y,[(h+z,r) for z,r in ((1.111,.218),(1.335,.179),(1.396,.089),
                (1.646,.109),(1.786,.077),(3.51,.046),(3.63,.13),(3.721,.118),(3.792,.236))],'ironwork',12)
            rounded(m,(x,y,h+4.091),.261,.254,.322,'globe',14,8)
            m.lathe(x,y,[(h+4.363,.154),(h+4.437,.197),(h+4.51,.08),(h+4.76,.015)],'ironwork',10)
            for side in (-1,1):
                rod(m,(x,y,h+3.799),(x+side*.326,y,h+4.03),.025,'ironwork')
                rod(m,(x+side*.326,y,h+4.03),(x,y,h+4.43),.025,'ironwork')
    return m
