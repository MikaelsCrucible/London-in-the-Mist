"""The Exhibition Road entrance in metres. Local +X runs north, -Y faces the street.
Proportions are studies from the public 2020 frontage, not construction drawings.
"""
from math import pi, tau, sin, cos, sqrt
from random import Random

from forms import Model

COLORS = {
    'frit':'9CB2AD', 'fin':'758F90', 'opal':'AEC3BC', 'float':'D6F3EC',
    'enamel':'E8E9E4', 'aluminium':'A9B0B4', 'stainless':'CFD3D8',
    'gasket':'162028', 'office':'BAC0BF', 'ashlar':'BDB5A8', 'night':'304049',
    'doorblue':'064E9F', 'luminous':'FFE2BC', 'tube':'FFF4DF', 'slab':'ACABA7',
    'grille':'44505B', 'spandrel':'4B6069', 'ambient':'547781', 'blindlit':'B7B2A3',
    'basalt':'636366', 'rose':'CEC1B2', 'seam':'494643', 'steel':'626569',
    'umber':'75594E', 'wood':'816454', 'safety':'E5E7E5'
}


def rod(m, a, b, r, color, n=8, end=None):
    """Tube between two points, including the nearly vertical truss stays."""
    dx, dy, dz = (v-u for u,v in zip(a,b))
    length = sqrt(dx*dx+dy*dy+dz*dz)
    if length < .0001:
        raise ValueError((a,b))
    h = sqrt(dx*dx+dy*dy)
    u = (-dy/h,dx/h,0) if h else (1,0,0)
    v = (-u[1]*dz/length, u[0]*dz/length, h/length)
    points=[]
    for p,rad in [(a,r),(b,end if end is not None else r)]:
        for j in range(n):
            t = tau*j/n
            points.append(tuple(x+rad*(cos(t)*y+sin(t)*z) for x,y,z in zip(p,u,v)))
    faces=[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]
    m.add(points,faces+[tuple(reversed(range(n))),tuple(range(n,n*2))],color)


def drum(m,x):
    # Two revolving doors. Leave the street and foyer sectors open.
    y,z=.98,.97
    m.post(x,y,z-.025,z+.014,1.57,'gasket',40)
    m.post(x,y,z+.01,z+3.16,.086,'stainless',16)
    for h,r,d,c in [(3.0,1.6,.10,'stainless'),(3.10,1.55,.12,'enamel'),
                    (3.22,1.57,.052,'aluminium'),(3.27,1.57,.036,'stainless')]:
        m.post(x,y,z+h,z+h+d,r,c,64)
    for j in range(40):
        a,b = j*tau/40,(j+1)*tau/40
        if abs(sin((a+b)/2))>.73:
            continue
        def edge(t,h):
            return x+1.51*cos(t),y+1.51*sin(t),z+h
        m.quad(edge(a,0),edge(b,0),edge(b,3),edge(a,3),'float')
        for h in (.09,2.88):
            rod(m,edge(a,h),edge(b,h),.044,'stainless')
        if j%5==0:
            rod(m,edge(a,0),edge(a,3),.046,'enamel')
    for j in range(4):
        a=.54+j*pi/2
        px,py=x+1.46*cos(a),y+1.46*sin(a)
        m.quad((x,y,z),(px,py,z),(px,py,z+2.91),(x,y,z+2.91),'float')
        m.post(px,py,z,z+2.91,.045,'enamel')
        for h in (.074,1.06,2.84):
            rod(m,(x,y,z+h),(px,py,z+h),.036,'stainless')
        for d in (.84,1.24):
            m.post(x+d*cos(a),y+d*sin(a),z+1.02,z+1.49,.021,'steel')


def doors(m):
    # Separate risers and lighter nosings. The pavement slopes uphill to the north.
    for i in range(7):
        front=-4.48+.38*i
        top=.009+.137*(i+1)
        m.box(0,front+.201,top-.52,18.38,.402,1.04,'ashlar')
        m.box(0,front+.016,top-.012,18.38,.048,.026,'slab')
        for j in range(-5,6):
            m.box(1.65*j+(.4 if i%2 else 0),front+.18,top+.001,.008,.36,.004,'seam')
    m.box(0,11,.375,18.4,25.65,1.17,'slab')
    for x in (-9.16,0,9.16):
        for y,h in [(-4.21,.19),(-2.19,.935),(-.65,.96)]:
            m.post(x,y,h-.06,h+.92,.03,'stainless')
            m.post(x,y,h-.03,h+.04,.078,'steel')
        rod(m,(x,-4.34,1.06),(x,-2.19,1.855),.038,'stainless',12)
        rod(m,(x,-2.19,1.855),(x,-.57,1.855),.038,'stainless',12)
    for x in (-3.04,3.04):
        drum(m,x)
    # The striped identity panels sit on the glass, below the suspended lecture block.
    for x,w in [(-7,4.34),(0,2.72),(7,4.34)]:
        m.panel(x,.34,3.82,w,5.7,'float')
        m.box(x,.285,2.59,w,.043,1.72,'doorblue')
        if x:
            m.text('Imperial College',x,.25,2.97,3.7,.389)
            m.text('London',x-.89,.25,2.57,2.05,.385)
            m.text('MAIN ENTRANCE',x-.36,.25,2.05,3,.138)
    for x in (-9.09,-7.88,-6.52,-4.76,-1.34,1.34,4.76,6.52,7.88,9.09):
        m.box(x,.385,3.8,.061,.13,5.71,'stainless')
    m.box(0,.35,4.39,18.28,.13,.1,'steel')
    m.panel(0,.36,5.52,18.2,2.16,'float')
    for x in (-7.55,7.55):
        m.box(x,3.7,3.76,.85,.94,5.6,'opal')
    for i in range(5):
        m.box(0,3.6+i*3.16,6.45,17.8,.112,.036,'tube')
    m.panel(0,19,3.29,18.3,6.55,'night')
    m.box(-5.9,7.6,1.47,5.4,1.1,1.02,'wood')
    m.box(-5.9,7.6,2.01,5.55,1.16,.065,'slab')
    for i in range(52):
        m.box(-8.48+.101*i,7.029,1.48,.036,.071,.94,'oak')
    for x in (-6.5,-5.2):
        m.box(x,7.67,2.26,.58,.064,.35,'gasket')
        m.post(x,7.68,2,2.31,.03,'steel')


def louvres(m):
    # Fritted pale-green blades wrap around both returns, with a thin exposed glass edge.
    m.box(0,10.7,15.01,17.65,20.9,16.90,'fin')
    m.box(0,10.7,6.524,18.01,21.2,.13,'aluminium')
    for i in range(44):
        h=6.67+i*.387
        col=('opal','frit','frit','frit','frit','opal')[i%6]
        m.quad((-9.18,-.56,h),(9.18,-.56,h),(9.18,-.409,h+.37),(-9.18,-.409,h+.37),col)
        m.box(0,-.55,h,18.36,.042,.021,'enamel')
        for side in (-1,1):
            x=side*9.18
            m.quad((x,-.56,h),(x,21,h),(x-.15*side,21,h+.37),(x-.15*side,-.56,h+.37),col)
            m.box(x,10.22,h,.026,21.56,.021,'opal')
    for i in range(13):
        x=-9.18+i*1.53
        m.box(x,-.354,15.15,.032,.295,17.21,'steel')
        for j in range(44):
            m.box(x,-.565,6.69+.387*j,.053,.052,.045,'stainless')
    for s in (-1,1):
        for j in range(14):
            m.box(9.14*s,.97+1.53*j,15.15,.047,.038,17.21,'stainless')
    for i in range(16):
        m.box(-8.66+i*1.154,0,6.4,.056,1.31,.13,'steel')


def colonnade(m):
    for i in range(13):
        x=-30+6.4*i
        m.lathe(x,-5.13,[(-1.48,.31),(.18,.31),(23.91,.232),(24.3,.232)],'enamel',24)
        for z in (1.59,8.45,16.3,23.88):
            r=.32-.0033*z
            m.post(x,-5.13,z,z+.025,r,'aluminium',24)
    m.box(8.4,-5.13,24.25,77.27,.46,.62,'enamel')
    for j in range(25):
        x=-30+j*3.2
        end=24.95 if x<-9 else .53
        m.box(x,(end-5.13)/2,24.25,.124,end+5.26,.46,'enamel')
        for z in (24.015,24.485):
            m.box(x,(end-5.13)/2,z,.31,end+5.13,.042,'enamel')
        if j%2==0:
            m.box(x,-5.38,24.24,.411,.046,.604,'enamel')
    for y in (-2.18,2.7,8.3,14.2,19.9):
        m.box(8.4 if y<0 else -19.15,y,24.19,76.71 if y<0 else 21.8,.13,.14,'enamel')
    for x in (-30,-23.6,-17.2,-10.8):
        m.post(x,24.32,-2,24,.294,'enamel',24)


def atrium(m):
    # A transparent single skin and triangular cable trusses in front of the teaching wing.
    start,step=9.22,2.09
    w=step*18
    m.box(28.04,10.1,.24,w,20.4,1.44,'slab')
    m.box(28.04,11,23.59,w,22,.26,'office')
    m.box(28.04,20,11,w,1.23,26,'office')
    for j in range(19):
        x=start+j*step
        m.box(x,.024,12.23,.04,.07,22.72,'gasket')
        if j<18:
            m.panel(x+step/2,0,12.23,step-.016,22.76,'float')
            for h in (1.93,2.58):
                for k in range(12):
                    m.panel(x+.081+.173*k,-.012,h,.041,.044,'safety')
        if j%3==0:
            m.post(x,1.6,.91,23.47,.061,'stainless')
        if j%6==0:
            m.post(x,4,.9,23.55,.26,'enamel',18)
    for k in range(1,7):
        z=.94+3.22*k
        m.box(28.03,.04,z,w,.075,.049,'gasket')
        rod(m,(start,1.6,z),(start+w,1.6,z),.056,'stainless')
        for j in range(6):
            x=start+step*j*3
            for u in (x,x+step*3):
                rod(m,(u,1.6,z),(x+1.5*step,.04,z),.037,'stainless')
            for u in (x+step,x+2*step):
                rod(m,(u,0,z),(x+1.5*step,1.6,z),.028,'stainless')
    rng=Random(448)
    for j in range(5):
        z=2.89+4.05*j
        m.box(28,18.46,z-1.47,w,2.13,.31,'office')
        m.box(28,18.33,z+1.36,w,.175,.091,'office')
        for i in range(15):
            x=start+1.25+i*2.5
            m.panel(x,19.28,z,2.1,1.87,rng.choice(['ambient','night','blindlit']))
            m.box(x,19.17,z,.063,.15,1.89,'aluminium')
    for i in range(9):
        x=11+i*3.85
        for y in (6.3,10):
            m.post(x,y,1,1.76,.06,'steel')
            m.post(x,y,1.76,1.8,.69,'wood',20)
            for s in (-1,1):
                m.box(x+s*.82,y,1.43,.4,.45,.067,'night')
                m.box(x+s*.98,y,1.67,.079,.45,.51,'night')
                m.post(x+s*.82,y,.956,1.39,.04,'steel')
    for i in range(7):
        m.box(28,1.41+2.5*i,23.38,36,.1,.052,'tube')


def escape(m):
    # Folded stair and balustrades on the south elevation.
    m.box(-19.52,-.49,-.82,20.72,1.07,3.49,'ashlar')
    m.box(-19.52,-.49,.961,20.72,1.17,.093,'slab')
    m.box(-19.52,8,-.15,20.65,16,1.69,'concrete')
    for k in range(7):
        z=.94+2.71*k
        sign=1 if k%2==0 else -1
        y=6-2.6*sign
        m.box(-10.65,y,z,3.1,1.67,.17,'enamel')
        m.box(-12.14,y,z+.48,.12,1.65,1.09,'enamel')
        m.box(-10.65,y-.78*sign,z+.48,3.08,.13,1.09,'enamel')
        if k==6:
            break
        x=-10.67+.73*sign
        for j in range(16):
            m.box(x,y+sign*(.83+.224*j),z+.1694*(j+1),1.45,.24,.085,'aluminium')
        for a in (-.665,.665):
            rod(m,(x+a,y,z+.86),(x+a,y+5.2*sign,z+3.57),.039,'stainless')
            for j in range(12):
                h=z+.226*j
                v=y+sign*(.73+j*.31)
                m.post(x+a,v,h,h+.97,.026,'enamel')
    for x in (-12,-9.48):
        for y in (2.67,9.3):
            m.post(x,y,-1,18.5,.08,'enamel')


def entrance(rows, grade):
    front, = [r for r in rows if r['style']=='gate' and r['angle']>1]
    xy,angle=front['xy'],front['angle']
    z=grade(*xy)
    for name,build in [('Portal',doors),('Solar screen',louvres),('White frame',colonnade),
                       ('Glass atrium',atrium),('Escape stair',escape)]:
        m=Model('Imperial • '+name,xy,z,angle)
        build(m)
        yield m
