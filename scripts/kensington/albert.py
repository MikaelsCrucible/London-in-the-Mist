"""Studio interpretation of the Prince Consort National Memorial at pedestrian scale."""
from math import cos, sin, pi, tau
from random import Random

from forms import Model
from imperial import rod

ANGLE=.143
BASE=22.9
COLORS={'gilt':'E6B650','aberdeen':'6D5048','porphyry':'493B38','carving':'E9E3D9',
        'lapis':'214362','pearl':'C3B797','mosaic':'963A23','vine':'262E29','grit':'A89374'}


def rounded(m,p,rx,ry,rz,c,n=8,bands=6):
    x,y,z=p
    points=[(x,y,z-rz)]
    for i in range(1,bands):
        t=pi*(i/bands-.5)
        for j in range(n):
            u=tau*j/n
            points.append((x+rx*cos(t)*cos(u),y+ry*cos(t)*sin(u),z+rz*sin(t)))
    last=len(points)
    points.append((x,y,z+rz))
    faces=[]
    for i in range(n):
        j=(i+1)%n
        faces.append((0,j+1,i+1))
        for k in range(bands-2):
            a=1+k*n
            faces.append((a+i,a+j,a+j+n,a+i+n))
        faces.append((last-n+i,last-n+j,last))
    m.add(points,faces,c)


def figure(m,x,y,z,scale,c,pose=0,seat=False):
    """Simplified robed silhouettes, with variable stance and separately modelled folds."""
    def p(a,b,h):
        return x+scale*a,y+scale*b,z+scale*h
    def form(a,b,h,u,v,w):
        rounded(m,p(a,b,h),u*scale,v*scale,w*scale,c,12 if seat else 7)
    def limb(j,k,r,s):
        rod(m,p(*j),p(*k),r*scale,c,8,s*scale)
    d=.28 if seat else 0
    h=1.83-d
    form(0,-.034,h-.151,.112,.124,.159)
    form(.013,-.134,h-.163,.038,.051,.042)
    form(-.006,.003,h-.081,.11,.113,.104)
    limb((0,0,h-.43),(0,-.028,h-.231),.093,.079)
    form(0,.016,h-.644,.237,.157,.341)
    if seat:
        m.box(x,y+scale*.16,z+.606*scale,.727*scale,.468*scale,1.13*scale,c)
        form(0,-.127,.593,.305,.32,.143)
    else:
        limb((0,0,.083),(0,0,.92),.25,.18)
    for s in (-1,1):
        shoulder=(.205*s,.004,h-.43)
        elbow=(.293*s,-.054-.05*sin(pose),h-.696)
        hand=(.184*s,-.362 if seat else -.22,h-.732+.181*sin(1.59*pose+s))
        limb(shoulder,elbow,.124,.083)
        limb(elbow,hand,.083,.051)
        form(*hand,.061,.082,.059)
        k=-.394 if seat else -.039*s
        limb((.13*s,k,.568),(.143*s,k-.038,.104),.138,.094)
        form(.153*s,k-.093,.069,.101,.174,.065)
        if seat:
            form(.14*s,k,.558,.136,.132,.146)
            for j in range(4):
                limb((s*(.043+j*.051),k-.099,.502),
                     (s*(.038+j*.058),k-.123,.09),.022,.01)
        elif pose%2:
            limb((.041*s,-.159,.982),(.146*s,-.18,.1),.043,.018)
    if seat:
        m.box(x,y-.388*scale,z+.781*scale,.419*scale,.151*scale,.087*scale,'aberdeen',.19)
        m.box(x,y-.389*scale,z+.794*scale,.417*scale,.167*scale,.046*scale,'gilt',.19)


def rose(m,x,y,z,r,c,n=8):
    def p(t,d):
        return x+r*d*cos(t),y,z+r*d*sin(t)
    for i in range(n):
        t=tau*i/n
        m.quad(p(t,.12),p(t-.28,.6),p(t,1),p(t+.28,.6),c)
    rounded(m,(x,y-.026,z),.218*r,.11*r,.218*r,'gilt',8,4)


def spire(m,x,y,z,h,r):
    m.lathe(x,y,[(z,r),(z+h*.06,r*1.13),(z+h*.147,r*.93),(z+h*.39,r*.78),
                 (z+h*.418,r),(z+h*.45,r*.81),(z+h*.93,r*.055)],'pearl',8,pi/8)
    for k in range(4):
        t=tau*(k+.5)/4
        a,b=cos(t),sin(t)
        rod(m,(x+a*r*.88,y+b*r*.88,z),(x+a*r*.82,y+b*r*.82,z+h*.413),r*.095,'aberdeen',6)
        rod(m,(x+a*r*.89,y+b*r*.89,z+h*.407),(x,y,z+.961*h),.072*r,'gilt',6)
        for j in range(6):
            d=r*(.82-.123*j)
            m.post(x+a*d,y+b*d,z+(.441+.081*j)*h,z+(.458+.081*j)*h,r*.126,'gilt',6)
    m.lathe(x,y,[(z+.925*h,r*.151),(z+.951*h,r*.251),(z+h,r*.043)],'gilt',8)


def canopy(m):
    # Two-centred Gothic arches, with bands following the springing continuously.
    def arc(j,side,d,y):
        t=pi/2*(1-j/28)+.312*j/28
        return side*((8.05+d)*sin(t)-8.05*sin(.312)),y,18.24+(8.05+d)*cos(t)
    for side in (-1,1):
        for j in range(28):
            a,b=arc(j,side,0,-6.28),arc(j+1,side,0,-6.28)
            m.quad(a,b,(b[0],-5.39,b[2]),(a[0],-5.39,a[2]),'aberdeen')
            m.quad(a,b,(b[0],-6.28,26.72),(a[0],-6.28,26.72),'pearl')
            for d,r,c,y in ((-.18,.137,'carving',-6.54),(.083,.119,'porphyry',-6.61),
                            (.339,.095,'gilt',-6.655),(.72,.087,'aberdeen',-6.59),
                            (.87,.074,'gilt',-6.67)):
                rod(m,arc(j,side,d,y),arc(j+1,side,d,y),r,c,7)
            x,y,z=arc(j+.5,side,.538,-6.703)
            rounded(m,(x,y,z),.113,.096,.114,'gilt' if j%2 else 'mosaic',7,4)
            if j%2==0:
                x,y,z=arc(j+.5,side,-.319,-6.394)
                rounded(m,(x,y,z),.159,.129,.149,'pearl',7,4)
        rose(m,4.77*side,-6.449,24.688,1.039,'mosaic',12)
        for k in range(7):
            rose(m,(k+.5)*side*.99,-6.82,26.847,.364,'carving')
        for j in range(19):
            x=side*(j+.5)*.37
            z=34.81-abs(x)*1.124
            rounded(m,(x,-6.676,z),.147,.151,.158,'gilt',7,4)
            rod(m,(x,-6.677,z),(x+side*.038,-6.69,z+.42),.096,'gilt',6,.021)
            rose(m,x*.84,-6.638,z-.916,.198,'porphyry',5)
        for dz,w,c,y in [(0,.183,'gilt',-6.582),(-.354,.201,'aberdeen',-6.48),
                          (-.702,.124,'pearl',-6.504),(-1.344,.102,'lapis',-6.445),
                          (-1.591,.083,'gilt',-6.494)]:
            rod(m,(side*6.942,y,27.007+dz),(0,y,34.81+dz),w,c,8)
    m.box(0,-6.107,26.187,13.11,.902,.873,'aberdeen')
    m.box(0,-6.643,26.161,12.08,.09,.503,'pearl')
    m.box(0,-6.268,26.813,14.09,.917,.695,'porphyry')
    m.add([(-6.967,-6.355,27.03),(6.967,-6.355,27.03),(0,-6.355,34.819)],
          [(0,1,2)],'gilt')
    for k in range(6):
        m.box(0,-6.384,27.21+k*.111,8.806-.127*k,.04,.047,'aberdeen')
    for side in (-1,1):
        for j in range(9):
            x=(j+.5)*.414*side
            z=32.97-abs(x)*1.142
            for i in range(int((z-27.873)/.356)):
                m.panel(x,-6.429,27.968+i*.356,.376,.33,
                        ['gilt','pearl','mosaic','gilt','gilt','aberdeen'][int(j*1.81+i*3.73)%6])
    rose(m,0,-6.532,30.972,.826,'lapis',14)
    figure(m,0,-6.631,27.63,2.29,'mosaic',2,True)
    rod(m,(0,-6.29,34.697),(0,-6.29,36.07),.164,'gilt',10,.024)

def fence(m):
    # Keep the public pavement beyond the grounds open on all four sides.
    y=-23.67
    m.box(0,y,-.35,47.39,.431,.664,'aberdeen')
    for z in (.03,.27,1.42,1.63):
        m.box(0,y,z,47.361,.06,.048,'vine')
    for i in range(21):
        x=(i-10)*2.367
        m.lathe(x,y,[(-.26,.102),(.19,.094),(.277,.052),(1.44,.056),(1.54,.094),
                       (1.679,.093),(1.823,.034),(1.883,.075),(2.073,.004)],'gilt',8)
        if i==20:
            continue
        u=x+1.1835
        for s in (-1,1):
            rod(m,(u-1.151,y,.84+s*.553),(u+1.151,y,.84-s*.553),.024,'vine',6)
        for j in range(1,10):
            a=x+j*.2367
            m.post(a,y,.094,1.732,.018,'vine',5)
            m.lathe(a,y,[(1.628,.029),(1.706,.055),(1.832,.007)],'gilt',6)
        for k in range(12):
            def ring(i):
                a=i*tau/12
                return u+.336*cos(a),y-.02,.84+.336*sin(a)
            rod(m,ring(k),ring(k+1),.029,'gilt',6)
        rose(m,u,y-.052,.845,.269,'gilt')


def terrace(m):
    for i in range(20):
        w=47.18-i*1.324
        z=.063+.216*i
        m.box(0,0,z-.584,w,w,1.168,'aberdeen' if i%4 else 'porphyry')
        m.box(0,0,z-.036,w+.087,w+.087,.075,'pearl' if i%5==0 else 'aberdeen')
    for z,w,h,c in [(4.28,20.1,.934,'porphyry'),(4.847,19.458,.251,'aberdeen'),
                    (5.16,18.965,.415,'porphyry'),(6.378,17.911,2.057,'pearl'),
                    (7.393,18.41,.17,'carving'),(7.698,18.965,.47,'aberdeen'),
                    (8.066,18.113,.27,'porphyry'),(8.508,6.17,.643,'aberdeen'),
                    (8.981,5.81,.311,'porphyry'),(9.953,4.98,1.69,'carving'),
                    (10.864,5.44,.21,'aberdeen'),(11.12,5.713,.284,'gilt')]:
        m.box(0,0,z,w,w,h,c)
    figure(m,0,-.02,11.263,3.658,'gilt',1,True)
    for side in (-1,1):
        for s in (-1,1):
            x,y=side*6.38,s*6.38
            m.lathe(x,y,[(8,1.423),(9,1.37),(9.51,1.13),(18.18,1.114),
                         (18.81,1.374),(19.23,1.448),(26.84,1.329)],'porphyry',12)
            for k in range(8):
                a=tau*k/8
                u,v=x+1.024*cos(a),y+1.024*sin(a)
                m.post(u,v,9.1,18.638,.259,'aberdeen' if k%2 else 'pearl',14)
                m.lathe(u,v,[(18.028,.263),(18.27,.403),(18.54,.356),(18.77,.466)],'gilt',10)
                m.post(u,v,19.23,26.87,.316,'pearl' if k%2 else 'porphyry')
            for z,r in [(9.5,1.312),(12,1.373),(18.937,1.527),(19.62,1.386),(26.618,1.58)]:
                m.post(x,y,z,z+.184,r,'gilt',16)
            spire(m,x,y,26.71,11.62,1.218)
            # Corner groups have distinct poses. Faces and iconography are not scans.
            u,v=18.78*side,18.78*s
            for h,width,thickness,c in [(1.507,4.78,5.131,'aberdeen'),(3.971,5.06,.299,'porphyry'),
                                        (4.743,4.112,1.38,'aberdeen'),(5.458,4.497,.214,'carving')]:
                m.box(u,v,h,width,width,thickness,c)
            rounded(m,(u,v,6.554),1.468,1.081,.901,'carving')
            figure(m,u,v,6.587,1.683,'carving',side+2*s)
            for k in (-1,1):
                figure(m,u+k*1.383,v+s*.637,5.517,1.282,'carving',s*k,True)
            figure(m,side*8.094,s*8.124,8.118,1.408,'carving',s+side*2)


def models(xy):
    rng=Random(1872)
    core=Model('Albert • terrace and seated figure',xy,BASE,ANGLE)
    terrace(core)
    yield core
    words=['QUEEN VICTORIA AND HER PEOPLE','TO THE MEMORY OF ALBERT PRINCE CONSORT',
           'AS A TRIBUTE OF THEIR GRATITUDE','FOR A LIFE DEVOTED TO THE PUBLIC GOOD']
    for i in range(4):
        angle=ANGLE+i*pi/2
        front=Model('Albert • canopy and frieze',xy,BASE,angle)
        canopy(front)
        front.text(words[i],0,-6.701,26.161,11.846,.352,'porphyry')
        for x in (-1.62,0,1.62):
            rose(front,x,-2.52,9.941,.67,'gilt')
        count=47 if i!=3 else 46
        for j in range(count):
            x=17.574*((j+.5)/count-.5)
            figure(front,x,-9.02,5.398,rng.uniform(.847,1.052),'carving',j+i*3,j%5==0)
        for s in (-1,1):
            figure(front,6.44*s,-7.779,12.161,1.817,'porphyry',i+s)
            figure(front,6.432*s,-7.634,19.813,2.091,'porphyry',i+2*s)
        yield front
        rail=Model('Albert • park railings',xy,BASE,angle)
        fence(rail)
        yield rail
    lantern=Model('Albert • lantern',xy,BASE,ANGLE)
    lantern.lathe(0,0,[(25.83,8.753),(27.247,8.612),(34.2,4.251),(35.11,3.887)],'lapis',4,pi/4)
    lantern.lathe(0,0,[(31,4.66),(34.41,4.041),(35.578,3.483),(39.625,3.42),
                       (40.361,3.922),(41.26,3.008),(44.493,2.006),(49.48,.414)],'lapis',8,pi/8)
    for h,r in ((34.6,4.271),(35.563,3.88),(40.247,4.081),(44.092,2.565),(49.57,.626)):
        lantern.lathe(0,0,[(h-.13,r*.948),(h,r),(h+.248,r*.931)],'gilt',8,pi/8)
    for i in range(8):
        a=i*pi/4
        x,y=cos(a),sin(a)
        spire(lantern,x*3.748,y*3.748,34.914,8.859,.601)
        figure(lantern,x*3.531,y*3.531,35.749,1.774,'gilt',i)
        figure(lantern,x*1.982,y*1.982,43.974,1.617,'gilt',i+1)
        for j in range(9):
            t=j/9
            spire(lantern,x*(1.919-1.476*t),y*(1.919-1.476*t),44.7+4.56*t,.93,.211)
    lantern.lathe(0,0,[(49.1,.744),(49.652,.917),(50.128,.357),(51.369,.176),(53.55,.127)],'gilt',12)
    lantern.box(0,0,52.389,2.06,.321,.358,'gilt')
    for x,z in ((0,53.546),(-1.061,52.389),(1.061,52.389)):
        rounded(lantern,(x,0,z),.217,.192,.221,'gilt')
    yield lantern
