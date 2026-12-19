"""Exhibition Road's diagonal setts, tree pits and mast seats."""
from math import pi, sin, cos, tau, floor
from forms import Model
from imperial import rod

ANGLE=.145
AXIS=-3671.55


def spine(u,v):
    return AXIS + u*cos(ANGLE)-v*sin(ANGLE), -627+u*sin(ANGLE)+v*cos(ANGLE)


def ground(grade):
    # Geometry follows the triangulated terrain. Paving joints use continuous UVs across chunks.
    for start in range(-320,120,40):
        ox,oy=spine(0,start)
        m=Model('Exhibition • setts',(ox,oy),0,ANGLE)
        def vertex(u,v,extra=0):
            return (u,v,grade(*spine(u,v+start))+.034+extra)
        bands=[(-16,-11.47,'rose'),(-11.47,-10.96,'grille'),(-10.96,-10.69,'steel'),
               (-10.69,3.45,'basalt'),(3.45,3.72,'steel'),(3.72,4.23,'grille'),(4.23,7.45,'rose')]
        for a,b,c in bands:
            count=1+int((b-a)*1.6)
            for i in range(count):
                u=a+(b-a)*i/count
                t=a+(b-a)*(i+1)/count
                for j in range(80):
                    v=j*.5
                    m.quad(vertex(u,v),vertex(t,v),vertex(t,v+.5),vertex(u,v+.5),c)
        # Regular drainage slots and lengths of ribbed directional paving.
        for x in (-10.82,3.58):
            for j in range(80):
                y=j*.5+.25
                for dx in (-.08,.08):
                    m.box(x+dx,y,vertex(x+dx,y)[2]+.005,.017,.48,.016,'gasket')
                if j%11==0:
                    for k in range(11):
                        v=y-.22+k*.044
                        m.box(x,v,vertex(x,v)[2]+.012,.135,.021,.012,'gasket')
            x=x-.398 if x<0 else x+.398
            for j in range(40):
                for k in range(6):
                    u=x+(k-2.5)*.083
                    m.quad(vertex(u-.019,j+.01,.013),vertex(u+.019,j+.01,.013),
                           vertex(u+.019,j+.99,.013),vertex(u-.019,j+.99,.013),'slab')
        yield m
    for i in range(-12,5):
        v=i*25-6
        x,y=spine(-6.6,v)
        yield mast((x,y),grade(x,y)+.03)


def mast(xy,z):
    m=Model('Exhibition • light mast',xy,z,ANGLE)
    m.lathe(0,0,[(-.23,1.12),(.095,1.12),(.132,1.09)],'basalt',48)
    for i in range(10):
        x=.92*cos(i*tau/10)
        y=.92*sin(i*tau/10)
        m.post(x,y,.13,.137,.025,'steel')
    m.lathe(0,0,[(.128,.19),(.23,.19),(.25,.169),(13.62,.106),(20,.024)],'aluminium',20)
    for z0 in (.22,1.35,7.6,11.84,13.75,15.81):
        r=.175-.004*z0
        m.post(0,0,z0,z0+.035,r,'steel',20)
    for side in (-1,1):
        for j in range(3):
            z0=12.5+1.18*j
            rod(m,(0,0,z0),(.28*side,0,z0-.03),.046,'steel')
            m.box(.29*side,0,z0-.06,.24,.37,.155,'steel')
            m.box(.29*side,0,z0-.144,.215,.35,.019,'tube')
    return m


def railing(m,a,b,y,top):
    for z in (.19,top-.18,top):
        m.box((a+b)/2,y,z,b-a,.053,.05,'rail')
    n=round((b-a)/.132)
    for i in range(n+1):
        m.post(a+i*(b-a)/n,y,-.32,top+.059,.026 if i%9==0 else .014,'rail',6)


def terrace(row,grade):
    """White stucco reveals on the eastern side. Sashes recessed behind cornices."""
    w,h=row['length'],row['height']
    m=Model('Princes Gate • terrace',row['xy'],grade(*row['xy']),row['angle'])
    m.box(0,.055,h/2-1,w,.42,h+2,'ivory')
    floors=5
    for k in range(floors):
        dz=(h-.6)/floors
        z=dz*k
        wt=.19 if k==1 else .09
        m.box(0,-.24,z+dz-.18,w,.37,wt,'portland')
        if k==0:
            for j in range(9):
                m.box(0,-.16,z+j*dz/9,w,.06,.042,'ashlar')
        n=max(1,round(w/2.42))
        for i in range(n):
            x=(i+.5)*w/n-w/2
            wide=min(1.57,w/n*.65)
            ht=dz*(.76 if k<3 else .68)
            base=z+.53
            if not k and i==0 and w>5:
                m.box(x,-.26,1.42,1.64,.23,3.45,'navy')
                for u in (-.31,.31):
                    for v in (.6,1.64,2.51):
                        m.box(x+u,-.388,v,.55,.05,.78,'night')
                m.box(x,-.426,1.12,.4,.074,.097,'gold')
                m.box(x,-.65,.01,2,1.2,.36,'ashlar')
                continue
            m.panel(x,-.209,base+ht/2,wide,ht,'pane' if (i+k)%4 else 'smoke')
            for d in (-.5,.5):
                m.box(x+d*wide,-.278,base+ht/2,.112,.21,ht,'enamel')
                m.box(x+d*(wide+.19),-.337,base+ht/2,.104,.32,ht+.32,'portland')
            for u in (-1,0,1):
                m.box(x+u*wide/4,-.255,base+ht/2,.032,.083,ht,'enamel')
            for j in range(5):
                m.box(x,-.287,base+ht*j/4,wide,.083,.038 if j%2 else .082,'enamel')
            for t in (base-.061,base+ht+.07):
                m.box(x,-.373,t,wide+.51,.46,.146,'portland')
            if k in (1,2):
                m.box(x,-.39,base+ht+.225,wide+.61,.54,.098,'ivory')
                if k==1:
                    m.box(x,-.637,base-.12,wide+.55,1.08,.157,'portland')
                    for j in range(15):
                        m.post(x+(j-7)*.134,-1.09,base-.06,base+.82,.018,'rail',6)
                    for v in (.11,.78,.88):
                        m.box(x,-1.09,base+v,2,.057,.055,'rail')
    for i in range(int(w/.27)):
        m.box(-w/2+.15+i*.27,-.42,h-.35,.14,.36,.26,'portland')
    m.box(0,-.46,h-.14,w,.89,.22,'ivory')
    if w>3.4:
        railing(m,-w/2+1.99,w/2,-1.02,.95)
    return m
