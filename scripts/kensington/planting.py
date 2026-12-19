"""Linked foliage for the campus and the park."""
from math import sin,cos,tau,pi,floor,hypot
from random import Random

from forms import Model
from imperial import rod


def leaf(m,rng,x,y,z,size,c):
    t=rng.random()*tau
    u,v=size*cos(t),size*sin(t)
    tilt=rng.uniform(-1.3,.84)*size
    m.quad((x-u,y-v,z-tilt),(x+v*.53,y-u*.53,z+.12*size),
           (x+u,y+v,z+tilt),(x-v*.53,y+u*.53,z),c)


def crown(seed,park=False):
    m=Model('London plane • branches',(0,0))
    rng=Random(seed)
    # One gently bent trunk carries successive forks. Reuse these meshes at different scales.
    m.lathe(0,0,[(-.47,.37),(.05,.339),(.43,.248),(1.3,.226),(2.22,.208),(3.05,.176)],'bark',14)
    for i in range(9):
        t=tau*i/9
        rod(m,(0,0,.38),(.65*cos(t),.65*sin(t),-.12),.135,'bark',7,.069)
    for i in range(10):
        a=i*2.4
        h=2.05+.094*i
        d=rng.uniform(.62,1.58) if i<8 else .36
        elbow=d*cos(a),d*sin(a),h+rng.uniform(1.46,2.17)
        rod(m,(0,0,h),elbow,.144,'bark',9,.101)
        for j in range(4):
            t=a+rng.uniform(-1.48,1.48)
            d=rng.uniform(.8,2.21) if i<8 else .91
            b=elbow[0]+d*cos(t),elbow[1]+d*sin(t),elbow[2]+rng.uniform(1.32,3.25)
            rod(m,elbow,b,.076,'bark',7,.039)
            for k in range(5 if park else 6):
                v=k*2.4+t
                r=rng.uniform(.56,1.53)
                p=b[0]+r*cos(v),b[1]+r*sin(v),b[2]+rng.uniform(-.54,1.88)
                rod(m,b,p,.036,'bark',5,.011)
                base=rng.choice(['moss','plane','deep','sage']) if i%2 else rng.choice(['deep','plane','lemon'])
                for branch in range(2 if park else 4):
                    w=tau*rng.random()
                    dist=rng.random()*.69
                    x,y,z=p[0]+dist*cos(w),p[1]+dist*sin(w),p[2]+rng.uniform(-.56,.75)
                    rod(m,p,(x,y,z),.014,'bark',4,.003)
                    for l in range(10 if park else 22):
                        t0=tau*rng.random()
                        radius=.73*rng.random()**.5
                        cx=x+radius*cos(t0)
                        cy=y+radius*sin(t0)
                        cz=z+rng.uniform(-.32,.3)-.43*radius
                        c=rng.choice([base,'plane','moss','deep' if cz<6.5 else 'lemon'])
                        leaf(m,rng,cx,cy,cz,rng.uniform(.143,.318) if park else rng.uniform(.067,.172),c)
    return m


def garden_plant(seed):
    rng=Random(seed)
    m=Model('Border • shrub',(0,0))
    for j in range(48):
        a=j*2.4
        r=.62*rng.random()**.5
        x,y,z=r*cos(a),r*sin(a),1-r*.69+rng.uniform(-.13,.13)
        rod(m,(0,0,.023),(x,y,z),.016,'bark',4,.003)
        for k in range(26):
            t=rng.random()*tau
            d=.205*rng.random()
            c=rng.choice(['deep','moss','plane','lemon'] if seed else ['crimson','deep'])
            if seed==1 and k%11==0:
                c='petal'
            leaf(m,rng,x+d*cos(t),y+d*sin(t),z+rng.uniform(-.27,.04),rng.uniform(.046,.105),c)
    return m


def scatter(m,grade,xy,rng,rx,ry,n):
    x,y=xy
    for i in range(n):
        u,v=rng.uniform(-rx,rx),rng.uniform(-ry,ry)
        a=rng.random()*tau
        h=grade(x+u,y+v)-m.z+.013
        size=rng.uniform(.048,.101)
        c=rng.choice(['fallen','dry','wood','fresh'])
        pts=[(u,v,h+.008)]+[(u+cos(a+j*pi/5)*size*r,v+sin(a+j*pi/5)*size*r,h+.012*rng.random())
                            for j,r in enumerate((1,.41,.91,.41,.85,.49,.74,.34,.75,.51))]
        m.add(pts,[(0,j+1,(j+1)%10+1) for j in range(10)],c)


def lawn(grade):
    # Grass close to the south and west camera paths. Retain clear margins on the stone walks.
    origin=(-3892,-723)
    m=Model('Queen’s Lawn • blades',origin,grade(*origin))
    rng=Random(67432)
    for j in range(72000):
        x,y=rng.uniform(-23,47),rng.uniform(-25.7,20.5)
        u=x*.989-y*.147
        v=x*.147+y*.989
        h,material=grade(origin[0]+u,origin[1]+v,surface=True)
        if material!='green':
            continue
        h-=m.z
        t=rng.random()*tau
        dx,dy=.012*cos(t),.012*sin(t)
        w=rng.uniform(.019,.062)
        col=rng.choice(['verdant','moss','lemon','fresh'])
        m.add([(u-dx,v-dy,h-.009),(u+dx,v+dy,h-.009),(u+dy*2,v-dx*2,h+w),
               (u-dy,v+dx,h-.011),(u+dy,v-dx,h-.011),(u-dx*3,v-dy*3,h+w*.77)],
              [(0,1,2),(3,4,5)],col)
    scatter(m,grade,origin,rng,19,17,641)
    return m


def populate(fixtures,grade,materials,place):
    import bpy
    cache={}
    def plant(builder,index,xy,h,rot,source):
        key=(builder,index)
        x,y=xy
        if key not in cache:
            model=builder(index)
            model.xy=xy
            obj=place(model,materials)
            cache[key]=obj.data,max(v[2] for v in model.v)
        else:
            mesh=cache[key][0]
            obj=bpy.data.objects.new(mesh.name,mesh)
            bpy.data.collections[f'SK_{floor(x/128)}_{floor(y/128)}'].objects.link(obj)
        obj.location=(x,y,grade(x,y))
        obj.rotation_euler.z=rot
        obj.scale=(h/cache[key][1],)*3
        obj['source']=source
    rng=Random(4588)
    for f in fixtures:
        if f['kind']!='tree':
            continue
        xy=f['xy']
        h=14.2 if abs(xy[0]+3908.34)<.1 else rng.uniform(8.9,15.4)
        plant(crown,f['id']%5,xy,h,rng.random()*tau,'OSM n'+str(f['id']))
    for j in range(2):
        for i in range(22):
            x,y=(-3916.6+.147*i,-726-.989*i) if not j else (-3920.2-.147*i,-712+.69*i)
            plant(garden_plant,rng.randrange(3),(x,y),rng.uniform(.57,1.6),rng.random()*tau,'Library border study')
    place(lawn(grade),materials)
