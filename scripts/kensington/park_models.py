"""Kensington Gardens additions. All coordinates are metres in the survey scene."""
from math import pi, atan2, sqrt, sin, cos, floor

from forms import Model, furniture


def memorial(xy):
    # OSM w372965954. The surrounding measured mound rises to 27 m AOD.
    m = Model('Albert Memorial • terrace',xy,22.9,.143)
    for i in range(16):
        size=43-i*1.36
        m.box(0,0,i*.245-1.16,size,size,2.97,'sand' if i%3==0 else 'ivory')
    for z,w,h,col in [(4.1,19,1.8,'portland'),(5,16.8,1.2,'shadow'),(5.8,17.3,.52,'portland'),
                      (6.8,15.7,1.72,'ivory'),(7.72,16.6,.42,'portland'),(8.17,15.5,.5,'band'),
                      (9,7.2,1.55,'metal'),(10,6,1.3,'gold')]:
        m.box(0,0,z,w,w,h,col)
    # A simplified gilded sculpture within the canopy.
    m.box(0,.54,12,3.62,2.6,4.35,'gold')
    m.lathe(0,-.45,[(10.4,1.95),(12,1.9),(13.8,1.37),(15.15,1.19),(15.36,.43)],'gold',16)
    m.lathe(0,-.47,[(15.2,.35),(15.85,.68),(16.5,.54),(16.78,.19)],'gold',16)
    for side in (-1,1):
        m.box(side*.69,-2.02,11.48,1.05,1.39,2.56,'gold')
        for s in (-1,1):
            x,y=side*6.38,s*6.38
            m.lathe(x,y,[(8,1.36),(9,1.36),(9.5,.86),(19,.86),(19.5,1.24),(20,1.32)],'terra',12)
            for u,v in ((0,1),(0,-1),(1,0),(-1,0)):
                m.post(x+.79*u,y+.79*v,9.1,19.4,.21,'slate')
            for z in (9.5,12,18.9,19.6):
                m.post(x,y,z,z+.3,1.07,'gold')
            m.lathe(x,y,[(19.9,1.33),(25,1.1),(27,1.2),(30,.86),(34,.07)],'gold',8)
            m.box(side*18,s*18,.72,4.35,4.35,5.44,'sand')
            m.box(side*18,s*18,3.56,4.62,4.62,.31,'portland')
            m.box(side*18,s*18,4.54,3.8,3.8,1.82,'ivory')
            m.lathe(side*18,s*18,[(5.45,1.65),(6.8,1.09),(7.85,.3)],'portland',9)
    for i in range(4):
        f=Model('Memorial • gable',xy,22.9,.143+i*pi/2)
        f.arch(0,-6.2,18.6,5.49,.69,'gold',.75,28)
        for j in range(19):
            x=(j-9)*.66
            base=18.6+sqrt(max(0,5.68**2-x*x))
            top=31.7-abs(x)*.96
            f.box(x,-6.16,(base+top)/2,.69,.76,top-base,'navy')
            f.box(x,-6.39,top,.69,.92,.73,'gold')
            f.post(x,-6.42,top,top+.99,.108,'gold')
        f.lathe(0,-6.3,[(31.72,.58),(33.14,.12)],'gold')
        for j in range(25):
            x=(j-12)*.59
            f.post(x,-7.88,6,7.26,.16,'portland',7)
        yield f
    m.lathe(0,0,[(24.2,8.97),(28.5,7.3),(32.6,4.82),(34.6,4.63)],'slate',4,pi/4)
    m.lathe(0,0,[(31,4.85),(32,4.94),(33,3.8),(38,3.8),(39,4.25),(41,3.1),(50,.42)],'gold',8)
    for i in range(8):
        a=i*pi/4
        m.lathe(cos(a)*3.88,sin(a)*3.88,[(32,.63),(38.8,.57),(42,.08)],'slate',7)
    m.post(0,0,49.8,53.55,.18,'gold')
    m.box(0,0,52.44,1.98,.37,.35,'gold')
    yield m


def bridge(xy,grade):
    # OSM w403692200, five water arches and two shorter land spans.
    a=atan2(95.94,44.98)
    m=Model('Serpentine Bridge',xy,15,a)
    def level(x):
        if abs(x)<=53:
            return 5.39-.28*(x/53)**2
        g=grade(xy[0]+x*cos(a),xy[1]+x*sin(a))-15
        q=(abs(x)-53)/19
        return (1-q)*5.11+q*(g+.02)
    for x in range(-72,72):
        left,right=level(x),level(x+1)
        for y1,y2,c in [(-8.8,-5.1,'ivory'),(-5.1,5.1,'road'),(5.1,8.8,'ivory')]:
            m.quad((x,y1,left),(x+1,y1,right),(x+1,y2,right),(x,y2,left),c)
        for y in (-8.8,8.8):
            if x < -53 or x >= 53:
                m.quad((x,y,-1),(x+1,y,-1),(x+1,y,right),(x,y,left),'sand')
            m.box(x+.5,y,(left+right)/2+.57,1.01,.37,1.16,'sand')
            m.box(x+.5,y,(left+right)/2+1.17,1.01,.51,.15,'portland')
    edges=[-53,-42.5,-25.5,-8.5,8.5,25.5,42.5,53]
    for x in edges:
        m.box(x,0,1.82,2.1,18.65,6.75,'sand')
        for s in (-1,1):
            m.box(x,9.16*s,4.6,2.18,.56,3.42,'ivory')
            m.box(x,9.16*s,6.29,2.49,.77,.21,'portland')
    for lo,hi in zip(edges,edges[1:]):
        for i in range(24):
            x0,x1=lo+(hi-lo)*i/24,lo+(hi-lo)*(i+1)/24
            def soffit(x):
                return .9+3.65*sqrt(max(0,1-((2*x-lo-hi)/(hi-lo))**2))
            z0,z1=soffit(x0),soffit(x1)
            m.quad((x0,9,z0),(x1,9,z1),(x1,-9,z1),(x0,-9,z0),'sand')
            for y in (-9,9):
                m.quad((x0,y,z0),(x1,y,z1),(x1,y,level(x1)),(x0,y,level(x0)),'ivory')
                m.quad((x0,y*1.003,z0),(x1,y*1.003,z1),(x1,y*1.003,z1+.35),
                       (x0,y*1.003,z0+.35),'sand')
    return m


def populate(data,grade,materials,place,studio=False):
    import bpy
    if studio:
        from albert import models
        from planting import crown
        from park_edge import palace, promenade
        for m in palace(grade):
            place(m,materials)
    for m in (models(data['memorial']) if studio else memorial(data['memorial'])):
        place(m,materials)
    place((promenade if studio else bridge)(data['bridge'],grade),materials)
    for bench in data['benches']:
        # Align seating along the nearest segment to keep the walking corridor clear.
        seat=furniture(bench,grade)
        x,y=seat.xy
        best=3.5
        for (u,v),(s,t) in zip(CROSSING,CROSSING[1:]):
            dx,dy=s-u,t-v
            k=max(0,min(1,((x-u)*dx+(y-v)*dy)/(dx*dx+dy*dy)))
            d=((x-u-dx*k)**2+(y-v-dy*k)**2)**.5
            if d<best:
                best=d
                seat.angle=atan2(dy,dx)+(pi if dx*(y-v)<dy*(x-u) else 0)
        place(seat,materials)
    # Shared geometry limits the memory cost of the tree canopy.
    prototypes={}
    for i,(x,y,height,source) in enumerate(data['trees']):
        variant=i%12
        if variant not in prototypes:
            f=dict(id=variant,kind='tree',xy=[x,y])
            if studio:
                model=crown(117+variant,park=True)
                model.name='Park • plane tree'
                model.xy=(x,y)
            else:
                model=furniture(f,grade)
            tree=place(model,materials)
            prototypes[variant]=(tree.data,max(v[2] for v in model.v))
        else:
            tree=bpy.data.objects.new('Garden tree',prototypes[variant][0])
            bpy.data.collections[f'SK_{floor(x/128)}_{floor(y/128)}'].objects.link(tree)
        tree.location=(x,y,grade(x,y))
        tree.rotation_euler.z=i*2.39996
        scale=height/prototypes[variant][1]
        tree.scale=(scale,scale,scale)
        tree['source']=f'OSM n{source}' if source else 'DSM canopy estimate'


VIEWS=[
    ('Gardens',(-4390,-490,545),(-3911,220,4),26),
    ('Memorial',(-3904,-327,1.7),(-3921,-261,20),23),
    ('Pond',(-4212,42,4),(-4450,139,2),29),
    ('Serpentine',(-3432,145,26),(-3579,168,6),34),
]

# Surveyed path from the north end of Broad Walk around Round Pond to the memorial.
CROSSING = [
    (-4636.63, 549.18), (-4621.85, 539.55), (-4569.4, 495.0), (-4474.3, 429.37),
    (-4378.91, 355.17), (-4340.02, 312.68), (-4324.38, 310.88), (-4301.26, 303.74),
    (-4268.17, 286.03), (-4233.74, 262.18), (-4218.14, 248.54), (-4195.47, 220.63),
    (-4180.22, 193.74), (-4172.96, 187.01), (-4167.38, 188.79), (-4150.59, 175.74),
    (-4112.93, 153.17), (-4092.08, 141.69), (-4061.55, 129.39), (-4015.88, 107.86),
    (-3963.47, 73.62), (-3951.96, -5.24), (-3934.75, -166.63), (-3928.47, -214.85),
    (-3880.76, -208.07), (-3868.41, -293.73), (-3914.61, -301.22), (-3914.91, -299.3),
]
