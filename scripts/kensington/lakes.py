"""Level studio water in two basins. The source DTM includes bridge and bank returns."""
from math import cos, sin, tau, atan2, hypot, floor
from random import Random

from forms import Model
from imperial import rod
from albert import rounded

POND=24.425
LAKE=14.883


def level(x,y):
    if -4432<x<-4211 and 23<y<205:
        return POND
    if -3815<x<-3071 and -14<y<607 and (y>42 or x>-3462):
        return LAKE


class Banks:
    def __init__(self):
        self.edges={}

    def flatten(self,ground):
        vertices=ground['vertices']
        generated={}
        for i,(face,material) in enumerate(zip(ground['faces'],ground['materials'])):
            if material!='water':
                continue
            points=[tuple(vertices[j]) for j in face]
            z=level(*(sum(v)/3 for v in zip(*[p[:2] for p in points])))
            if z is None:
                continue
            new=[]
            for x,y,h in points:
                if (x,y) not in generated:
                    generated[x,y]=len(vertices)
                    vertices.append([x,y,z])
                new.append(generated[x,y])
            ground['faces'][i]=new
            # Ignore shared edges even at tile boundaries. Preserve land coordinates exactly.
            for a,b in zip(points,points[1:]+points[:1]):
                key=tuple(sorted((a[:2],b[:2])))
                if key in self.edges:
                    del self.edges[key]
                else:
                    self.edges[key]=(a,b,z)

    def models(self,grade):
        cells={}
        for a,b,z in self.edges.values():
            x,y,h=a
            u,v,k=b
            if x==u==-3072 or (x==u and y==v):
                continue
            m=cells.setdefault((floor(x/128),floor(y/128)),Model('Water • revetment',(x,y),z))
            def p(pt):
                return pt[0]-m.xy[0],pt[1]-m.xy[1],pt[2]-z
            low,high=(x,y,z-.128),(u,v,z-.128)
            m.quad(p(low),p(high),p(b),p(a),'aberdeen' if z==POND else 'umber')
            if z==POND:
                length=hypot(u-x,v-y)
                count=max(1,round(length/1.172))
                for j in range(count):
                    t=(j+.5)/count
                    w=x+(u-x)*t
                    q=y+(v-y)*t
                    m.box(w-m.xy[0],q-m.xy[1],h+(k-h)*t-z-.034,length/count+.004,
                          .32,.164,'slab',atan2(v-y,u-x))
                    # A compacted strip on the land side of the Round Pond coping.
                    for s in (-1,1):
                        dx,dy=(v-y)*s/length,(x-u)*s/length
                        if grade(w+.48*dx,q+.48*dy,surface=True)[1]=='water':
                            continue
                        def surf(f,r):
                            e=x+f*(u-x)+r*dx
                            n=y+f*(v-y)+r*dy
                            return p((e,n,grade(e,n)+.024))
                        for r in (.141,1.152,2.163):
                            m.quad(surf(j/count,r),surf((j+1)/count,r),
                                   surf((j+1)/count,r+1.011),surf(j/count,r+1.011),'grit')
                        break
        yield from cells.values()


def swan(xy,z,a,bend):
    m=Model('Round Pond • mute swan',xy,z,a)
    rounded(m,(-.068,0,.114),.489,.256,.236,'alabaster',24,14)
    for s in (-1,1):
        rounded(m,(-.103,s*.113,.217),.422,.13,.149,'alabaster',14)
        for i in range(8):
            t=i/7
            rod(m,(-.134-.223*t,s*(.188-t*.088),.239+.068*t),
                (-.481-.158*t,s*(.117-.059*t),.26+.14*t),.048,'alabaster',9,.009)
    neck=[(.211,.17,.144),(.304,.298,.098),(.315,.444,.073),(.311,.584,.065),
          (.344,.719,.058),(.388,.826,.062),(.453,.871,.066)]
    # Continuous skin between centreline sections. Keep shared normals across rings.
    vertices,faces=[],[]
    n=18
    for j,(x,h,r) in enumerate(neck):
        u,k,_=neck[max(j-1,0)]
        v,l,_=neck[min(j+1,len(neck)-1)]
        length=hypot(v-u,l-k)
        dx,dh=(l-k)/length,(u-v)/length
        for i in range(n):
            t=i*tau/n
            vertices.append((x+r*cos(t)*dx,r*sin(t),h+r*cos(t)*dh))
            if j:
                a,b=(j-1)*n+i,(j-1)*n+(i+1)%n
                faces.append((a,b,b+n,a+n))
    m.add(vertices,faces,'alabaster')
    rounded(m,(.498,0,.884),.111,.078,.083,'alabaster',13,8)
    rod(m,(.573,0,.868),(.703,0,.789),.041,'tubeorange',10,.021)
    rounded(m,(.597,0,.883),.029,.041,.037,'gasket')
    for s in (-1,1):
        rounded(m,(.549,s*.063,.893),.015,.012,.014,'gasket')
    for i,(x,y,h) in enumerate(m.v):
        t=max(0,min(1,(h-.317)/.55))
        m.v[i]=(x+t*t*bend*.235,y+.138*t*bend,h-.272*t*t*abs(bend))
    for i in range(3):
        for j in range(36):
            def wake(k,r):
                t=k*tau/36
                d=.68+.181*i+.039*sin(4*t)+r
                return -.136+d*cos(t),.649*d*sin(t),.0019+.002*sin(8*t+i)+r*.069
            m.quad(wake(j,0),wake(j+1,0),wake(j+1,.018),wake(j,.018),'ripple')
    return m


def waterbirds(grade):
    rng=Random(7021)
    for i,(x,y) in enumerate([(-4215.2,113.2),(-4217.6,114.6),(-4219,110.5),
                             (-4223,123.8),(-4222,125.1),(-4224,128.3),
                             (-4240.1,155),(-4237,152.1),(-4242.5,151.4),
                             (-4234.6,160.2),(-4231.63,161.7),(-4231.39,164.64),
                             (-4242.93,164.1),(-4247.23,162.2),(-4233.95,164.5)]):
        if grade(x,y,surface=True)[1]=='water':
            yield swan((x,y),POND,rng.uniform(-2.7,2.55),rng.uniform(-.18,.95))


VIEWS=[
    ('LakeEdge',(-4210.32,114.09,1.07),(-4216.3,112.47,.62),33),
    ('Waterfowl',(-4225.91,165.84,1.13),(-4232.9,162.5,.626),44),
    ('Bridge',(-3491,138,1.417),(-3579,168,3.34),40),
    ('Crossing',(-3588.6,134.34,6.992),(-3553.8,237.9,2.5),34),
    ('Balustrade',(-3614,193,1.54),(-3579,168,3.411),34),
    ('LongWater',(-3599,253,1.94),(-3652,273,3.62),31),
    ('Lancaster',(-3935.2,-161.8,1.682),(-3921.3,-261.4,18.54),34),
    ('Finial',(-3906.44,-353.82,12.68),(-3921.3,-261.4,25.8),43),
    ('Gilding',(-3913.77,-298.9,1.692),(-3921.3,-261.4,12.4),26),
]
