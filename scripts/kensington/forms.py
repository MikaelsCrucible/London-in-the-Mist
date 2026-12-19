"""Local metre-space architectural components. Fronts face local -Y."""
from math import cos, sin, pi, tau, sqrt, atan2, hypot
from random import Random

COLORS = {
    'wall':'D7C8B5','roof':'767570','brick':'B66D50','campus':'777C7B','landmark':'7B736D',
    'stone':'D1A782','ground':'C9BCAA','road':'565962','green':'759451','walk':'D5C9BA',
    'plaza':'C5BCB3','water':'508888','cycle':'927164','portland':'F3E4C8','shadow':'675844',
    'buff':'DDB480','band':'AB543F','metal':'253239','gold':'D0A654','copper':'509385',
    'patina':'336357','white':'FDF8E9','pane':'2D4855','sky':'678C97','blind':'B1AD9C',
    'smoke':'172433','oak':'8C5937','navy':'172E58','red':'BE372A','teal':'15545A',
    'sand':'BDAF99','concrete':'97928B','charcoal':'484C52','ivory':'E1D6C2',
    'bark':'604735','leaf':'476931','light':'739644','lime':'94AC51','awning':'873F3B',
    'rail':'414B44','terra':'A56440','ochre':'C98857','lawn':'749946','paving':'B4ACA2',
    'blue':'10468B','slate':'45596C','glass':'84A8B3','ink':'101B20',
}


class Model:
    def __init__(self, name, xy, z=0, angle=0):
        self.name = name
        self.xy = xy
        self.z = z
        self.angle = angle
        self.v, self.f, self.m, self.labels = [], [], [], []

    def add(self, verts, faces, color):
        i = len(self.v)
        self.v.extend(verts)
        self.f.extend(tuple(i+j for j in f) for f in faces)
        self.m.extend([color]*len(faces))

    def quad(self, a, b, c, d, color):
        self.add([a,b,c,d], [(0,1,2,3)], color)

    def box(self, x, y, z, w, d, h, color, angle=0):
        if min(w,d,h) <= 0:
            raise ValueError((self.name,w,d,h))
        c, s = cos(angle), sin(angle)
        verts = [(x+u*c-v*s, y+u*s+v*c, z+t*h/2) for t in (-1,1)
                 for u,v in ((-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2))]
        self.add(verts, [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], color)

    def panel(self, x, y, z, w, h, color):
        self.quad((x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2),color)

    def lathe(self, x, y, profile, color, n=24, phase=0):
        vs = [(x+r*cos(tau*j/n+phase), y+r*sin(tau*j/n+phase), z)
              for z,r in profile for j in range(n)]
        faces = [(i+j, i+(j+1)%n, i+n+(j+1)%n, i+n+j)
                 for i in range(0,len(vs)-n,n) for j in range(n)]
        faces.extend([tuple(reversed(range(n))), tuple(range(len(vs)-n,len(vs)))])
        self.add(vs,faces,color)

    def post(self, x, y, z0, z1, r, color, n=10):
        self.lathe(x,y,[(z0,r),(z1,r)],color,n)

    def arch(self, x, y, z, r, trim, color, depth=.22, n=16):
        # Keystones are true extruded voussoirs, including the soffit.
        for j in range(n):
            vs = [(x+rr*cos(t),v,z+rr*sin(t)) for v in (y-depth,y)
                  for rr,t in ((r,j*pi/n),(r+trim,j*pi/n),(r+trim,(j+1)*pi/n),(r,(j+1)*pi/n))]
            self.add(vs,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],color)

    def window(self,x,y,z,w,h,trim=.14,frame='portland',glass='smoke'):
        r=w/2
        spring=z+h-r
        self.panel(x,y-.015,(spring+z)/2,w,spring-z,glass)
        self.add([(x+r*cos(i*pi/16),y-.015,spring+r*sin(i*pi/16)) for i in range(17)],
                 [tuple(range(17))],glass)
        self.arch(x,y,spring,r,trim,frame)
        for a in (-1,1):
            self.box(x+a*(r+trim/2),y-.1,(spring+z)/2,trim,.22,spring-z,frame)
        self.box(x,y-.12,z,w+trim*3,.3,trim,frame)
        self.panel(x,y-.05,z+h/2,.065,h,'gold')
        self.panel(x,y-.06,spring,w,.07,'gold')

    def text(self, value, x, y, z, width, size=.34, color='white', angle=0):
        self.labels.append((value,x,y,z,width,size,color,angle))


def tower(xy, z):
    """Four stages, 287 ft to the finial. The storey proportions are interpretive."""
    a = .136
    m = Model("Queen's Tower",xy,z,a)
    for w,b,h,col in [(15.4,-1,1.8,'sand'),(14.7,.8,.5,'portland'),(13.7,1.3,10.7,'ivory'),
                      (12.1,12,28,'portland'),(11.7,40,10,'ivory')]:
        m.box(0,0,b+h/2,w,w,h,col)
    for h,w,t in [(2,14.6,.34),(9.3,14.4,.35),(10.5,14.3,.45),(11.3,15,.48),
                  (11.9,14.1,.42),(13.1,12.65,.32),(37.6,12.8,.3),(38.2,13,.46),
                  (39,13.7,.5),(40,12.8,.35),(48.4,12.3,.45),(49,13.3,.42),(49.7,13.8,.48)]:
        m.box(0,0,h,w,w,t,'portland')
    for j in range(13):
        m.box(0,0,14.4+j*1.77,12.15,12.15,.18,'band')
    for j in range(4):
        face = Model('Tower • stonework',xy,z,a+j*pi/2)
        for k in range(7):
            face.box(0,-7.5-k*.31,1.11-k*.171,5.86,.46,.29,'sand')
        for side in (-1,1):
            for k in range(8):
                face.box(side*3.4,-6.96,1.9+k*.98,1.04,.57,.85,'portland')
        face.window(0,-6.86,1.28,4.5,7.3,.46,'portland','oak')
        for k in (-1,1):
            face.box(k*4.99,-6.99,5.4,1.24,.6,8.6,'portland')
            face.box(k*5.23,-6.1,25.35,1.02,.42,24.6,'portland')
            face.box(k*4.5,-6.07,25.35,.21,.28,24.6,'sand')
            for u in (1.5,4.52):
                face.box(k*u,-6,44.5,.53,.64,8,'portland')
            face.window(k*1.47,-6.09,32.5,1.45,3.85)
            face.window(k*2.94,-5.96,41.2,2.1,5.8,.26)
        for h in (15,20.6,26.1):
            face.window(0,-6.09,h,1.48,3.5,.18)
        face.window(0,-5.96,41.2,2.1,5.8,.26)
        for h,w in [(11.6,14.45),(39.22,13.2),(49.9,13.35)]:
            face.box(0,-w/2,h+1.02,w,.32,.2,'portland')
            for i in range(31):
                x=w*(i/30-.5)
                face.box(x,-w/2,h+.48,.32 if i%5==0 else .135,.22,.99,'portland')
        yield face
    m.lathe(0,0,[(49.8,6.55),(50.8,6.42),(51.25,5.38),(60.5,5.38),(61,6.18),
                 (61.7,6.18),(62,5.85),(64,5.85),(64.6,6.4)],'portland',8,pi/8)
    for i in range(8):
        f=Model('Tower • belfry',xy,z,a+i*pi/4)
        f.window(0,-4.99,52.1,2.88,7.6,.29)
        for k in (-1,1):
            f.post(k*1.94,-5.05,51,60.7,.32,'portland')
        if i%2:
            f.lathe(0,-7,[(49,1.07),(57,.85),(57.5,1),(58,.89),(59,.19)],'portland',14)
            f.post(0,-7,58.9,59.65,.14,'gold')
            f.box(0,-5.97,54,.66,1.8,2.1,'ivory')
        yield f
    cap = [(64.5,6.33),(65,6.45),(66,6.45),(67,6.13),(69,5.94),(71,5.22),
           (73,4.06),(74.6,2.32),(75,2.1),(75.45,2.44)]
    m.lathe(0,0,cap,'copper',48)
    for i in range(16):
        t=i*tau/16
        for (b,r),(h,s) in zip(cap,cap[1:]):
            def pt(l,d,v):
                return ((l+.035)*cos(t)-d*sin(t),(l+.035)*sin(t)+d*cos(t),v)
            m.quad(pt(r,-.083,b),pt(r,.083,b),pt(s,.083,h),pt(s,-.083,h),'patina')
    m.lathe(0,0,[(75.4,1.83),(76,1.74),(79.6,1.53),(79.9,1.84)],'smoke',16)
    for i in range(8):
        m.post(1.74*cos(i*pi/4),1.74*sin(i*pi/4),75.4,79.9,.18,'portland')
    m.lathe(0,0,[(79.9,1.95),(80.8,1.91),(82.1,1.2),(82.7,.56),(83.3,.32)],'copper')
    m.lathe(0,0,[(83.25,.19),(83.85,.46),(84.3,.27),(84.6,.09),(287*.3048,.04)],'gold')
    yield m


def shopfront(m, x, width, name, i):
    col = ['teal','navy','awning','rail','charcoal'][i%5]
    m.box(x,-.25,1.45,width-.08,.33,3.44,col)
    m.panel(x,-.425,1.54,width-.42,2.38,'pane')
    for j in range(5):
        m.box(x+(width-.4)*(j/4-.5),-.45,1.51,.074,.09,2.52,col)
    m.box(x,-.48,2.33,width-.25,.08,.085,'gold')
    m.box(x,-.32,3.12,width,.54,.78,col)
    m.box(x,-.38,3.56,width+.04,.7,.1,'sand')
    m.text(name.upper(),x,-.61,3.11,width*.85,.4,'white')
    if i%3:
        m.quad((x-width*.47,-1.51,2.37),(x+width*.47,-1.51,2.37),
               (x+width*.47,-.5,2.77),(x-width*.47,-.5,2.77),col)
        m.box(x,-1.49,2.34,width*.94,.06,.17,col)


def station(doors, z, arcade):
    (x,y),(a,b) = [n['xy'] for n in doors]
    angle = atan2(y-b,x-a)+pi/2
    length = hypot(a-x,b-y)
    m = Model('South Kensington • station arcade',(x,y),z,angle)
    # Shop ranges flank a clear six-metre passage. The through route links the surveyed entrances.
    for side, count in [(-1,7),(1,6)]:
        m.box(6.05*side,length/2,1.95,5.94,length,6.6,'ivory')
        m.box(6.05*side,length/2,5.27,6.04,length,.27,'slate')
        for i in range(count):
            d = length/count
            u,v = 3.1*side,(i+.5)*d
            f = Model('Arcade • bay',(x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle)),
                      z,angle-side*pi/2)
            f.box(0,.03,2.17,d,.3,4.58,'teal')
            f.panel(0,-.14,1.6,d-.6,2.55,'glass')
            for j in (-1,1):
                f.box(j*(d/2-.13),-.2,2.2,.32,.48,4.9,'portland')
                f.box(j*(d/2-.13),-.2,4.31,.56,.59,.18,'sand')
                f.box(j*.84,-.17,1.55,.1,.1,2.9,'gold')
            f.box(0,-.22,3.4,d,.22,.12,'gold')
            yield f
    # Restore the curved western parade beyond the straight arcade.
    western=[]
    for px,py in arcade['coordinates'][0][:-1]:
        dx,dy=px-x,py-y
        u=dx*cos(angle)+dy*sin(angle)
        v=-dx*sin(angle)+dy*cos(angle)
        if u>=9:
            western.append((u,v))
    western.sort(key=lambda p:p[1])
    western=[(9,2.7),*western,(9,length-3.1)]
    for i,((u,v),(r,t)) in enumerate(zip(western,western[1:])):
        roof = list(dict.fromkeys([(9,v,5.4),(u,v,5.4),(r,t,5.4),(9,t,5.4)]))
        m.add(roof,[tuple(range(len(roof)))],'slate')
        m.quad((u,v,-1),(r,t,-1),(r,t,5.4),(u,v,5.4),'ivory')
        a0=atan2(t-v,r-u)
        dx,dy=(u+r)*.5,(t+v)*.5
        f=Model('Arcade • parade',(x+dx*cos(angle)-dy*sin(angle),y+dx*sin(angle)+dy*cos(angle)),z,angle+a0)
        w=hypot(r-u,t-v)
        if w>2.5:
            f.panel(0,-.12,1.71,w-.24,3.38,'pane')
            f.box(0,-.16,3.74,w,.33,.66,'teal')
            f.box(0,-.16,4.22,w,.49,.28,'sand')
            if i==0:
                f.text('VIANDAS',0,-.34,3.76,w*.8,.41,'gold')
            yield f
    for j in range(16):
        t,u = j*pi/16,(j+1)*pi/16
        a,b,c,d = 3.16*cos(t),4.78+3.16*sin(t),3.16*cos(u),4.78+3.16*sin(u)
        m.quad((a,0,b),(a,length,b),(c,length,d),(c,0,d),'glass')
        m.box(a,length/2,b,.07,length,.07,'metal')
    for i in range(12):
        m.arch(0,length*i/11,4.78,3,.2,'metal',.17)
    for i in range(2):
        xy = doors[i]['xy']
        f = Model('Thurloe Street' if not i else 'Pelham Street',xy,z,angle+i*pi)
        for side in (-1,1):
            f.box(5.99*side,0,2.32,6,.56,5.92,'ivory')
            f.window(6*side,-.3,.51,3.84,4.12,.24,'sand','pane')
            for j in (3.14,8.74):
                f.box(j*side,-.33,2.57,.54,.59,5.66,'portland')
                f.box(j*side,-.37,5.28,.88,.7,.35,'sand')
            f.box(6*side,-.23,5.58,6.1,.91,.28,'portland')
        f.arch(0,-.25,4.78,3,.36,'metal',.41,28)
        for j in range(-10,11):
            h=sqrt(9-(j*.28)**2)
            f.box(j*.28,-.33,4.78+h/2,.052,.07,h,'rail')
        f.box(0,-.4,4.81,6.8,.52,1.03,'teal')
        f.text('SOUTH KENSINGTON',0,-.69,4.99,6.3,.44,'gold')
        f.text('S T A T I O N',0,-.69,4.58,4,.27)
        f.box(0,-.4,4.22,6.75,.6,.12,'gold')
        f.post(0,-.47,7.9,9.16,.069,'metal')
        f.arch(0,-.45,8.58,.56,.2,'red',.15,24)
        for j in range(24):
            a,b = j*pi/24, (j+1)*pi/24
            def point(t,r):
                return r*cos(t),-.61,8.58-r*sin(t)
            f.quad(point(a,.56),point(b,.56),point(b,.76),point(a,.76),'red')
        f.box(0,-.7,8.58,1.95,.18,.36,'navy')
        f.text('UNDERGROUND',0,-.8,8.58,1.83,.205)
        yield f
    yield m


def museum(m, style, w, h, angle):
    natural = style=='natural'
    science = style=='science'
    front = (natural and w>30 and abs(angle-.15)<.15) or (science and w>60 and angle>1.55) or (
        style=='va' and (angle< -1.3 or abs(angle-.25)<.23) and w>24)
    col = 'ochre' if natural else 'ivory' if science else 'band'
    trim = 'terra' if natural else 'portland'
    h=min(h*.86,19 if natural else 21 if science else 16)
    m.box(0,0,h/2-1,w,.42,h+2,col)
    n=max(1,round(w/5.4))
    gap=w/n
    for j in range(n):
        x = (j+.5)*gap-w/2
        for k in (0,1):
            if front:
                m.window(x,-.24,1.3+k*h*.44,gap*.6,h*.39,.27,trim,'pane')
            else:
                m.panel(x,-.26,h*(.26+k*.45),gap*.53,h*.3,'pane')
        if front:
            m.box(x-gap*.5,-.38,h/2,.55,.67,h,trim)
            if science:
                m.post(x-gap*.5,-.91,3,h-1,.52,'portland',14)
                m.box(x-gap*.5,-.91,h-1,1.4,1.4,.58,'portland')
        if natural and front and j%3==1:
            m.box(x,-.72,h/2,1.12,1.24,h+2,'ochre')
            m.lathe(x,-.72,[(h+1,1.1),(h+4,.09)],'slate',4,pi/4)
    for z in (.54,h*.5,h-.66,h):
        m.box(0,-.35,z,w+.2,.83,.44,trim)
    if natural and 30<w<34 and front:
        for side in [-1,1]:
            x=side*11.6
            m.box(x,-1.4,17.5,7.1,5.4,36,'ochre')
            for z in [5,11,18,25,27,33,35.4]:
                m.box(x,-1.4,z,7.45,5.75,.41,'terra')
            for j in (-1,1):
                for q in (11.5,19,27):
                    m.window(x+j*1.31,-4.15,q,1.74,5.52,.22,'buff')
                m.box(x+j*3.15,-4.14,18,.64,.73,34.5,'terra')
            m.lathe(x,-1.4,[(35.5,5.78),(37,5.61),(51.2,.13)],'slate',4,pi/4)
        for k in range(6):
            m.box(0,-.39,19+k*1.81,16-k*2.23,.9,1.95,'ochre')
        m.window(0,-.96,3.1,6.3,7,.25,'buff')
        m.window(0,-.66,.1,9.6,12,.95,'terra','ink')
        for i in range(3):
            m.arch(0,-.85,7.3,5.35+i*.44,.43,'buff' if i%2 else 'terra',.8-i*.15)
    if science and front:
        for j in range(3):
            m.box(0,-.41,h+j*.42,w+.4+j*.19,1.27,.33,'portland')
        for j in range(23):
            m.box(0,0,h+1.39+j*.32,w*(1-j/23),.95,.35,'ivory')
        m.box(0,-1.5,5.16,17,3.5,.71,'charcoal')
        m.text('SCIENCE MUSEUM',0,-3.28,5.16,15,.74)
    if style=='va' and w>75 and angle<0:
        m.box(-w*.3,-.99,6.25,4,1.64,10,'red')
        m.text('V&A',-w*.3,-1.83,7.82,3.45,1.5)


def facade(row):
    s,w,h = row['style'], row['length'], row['height']
    if h<3.1:
        return
    m=Model(row['name'] or s,row['xy'],row['base'],row['angle'])
    if s in ('natural','science','va'):
        museum(m,s,w,h,row['angle'])
        return m
    rng=Random(row['id'])
    modern=s not in ('brick','terrace','mines')
    glass=s in ('gate','business','city')
    col = {'eee':'charcoal','blackett':'concrete','sherfield':'sand','library':'ivory',
           'city':'slate','business':'pane','gate':'pane','mines':'portland'}.get(
               s,rng.choice(['band','ivory','buff','brick']) if not modern else rng.choice(['ivory','sand','concrete']))
    m.box(0,.02,h/2-.75,w,.33,h+1.5,col)
    floors=max(1,round(h/(3.74 if modern else 3.3)))
    n=max(1,round(w/(1.77 if modern else 3.2)))
    dw,dh=w/n,h/floors
    for k in range(floors):
        if not k and row['shops']:
            continue
        height=dh*(.86 if glass else .59 if modern else .55)
        z=(k+.54)*dh
        for j in range(n):
            x=(j+.5)*dw-w/2
            width=dw*(.966 if glass else .87 if modern else .53)
            pane=rng.choice(['pane','sky','pane','smoke'] if modern else ['smoke','pane','pane'])
            m.panel(x,-.171,z,width,height,pane)
            m.panel(x,-.186,z+.15*height,width,.067,'metal' if modern else 'white')
            if rng.random()<.17:
                m.panel(x,-.181,z+.35*height,width,.27*height,'blind')
            if not modern:
                m.panel(x,-.19,z,.068,height,'ivory')
                m.box(x,-.2,z-height/2,width+.3,.32,.13,'portland')
        if modern:
            m.box(0,-.2,k*dh+.25,w,.42,.19 if glass else .41,'slate' if glass else 'ivory')
    if modern:
        for j in range(n+1):
            m.box(j*dw-w/2,-.23,h/2,.082 if glass else .18,.31,h,'metal' if glass else 'sand')
    m.box(0,-.09,h,w+.2,.65,.29,'portland' if not glass else 'metal')
    shops=sorted(row['shops'])
    for i,(_,name,_) in enumerate(shops):
        shopfront(m,w*((i+.5)/len(shops)-.5),w/len(shops),name,i)
    if s=='gate' and row['angle']>1:
        m.box(0,-1.6,4.21,w,3.6,.52,'slate')
        m.box(0,-.58,2,7.8,.84,4,'metal')
        for i in [-1,1]:
            m.panel(i*1.85,-1.021,1.61,3.52,3.18,'sky')
            m.post(i*.34,-1.1,.87,1.94,.065,'gold')
        m.box(0,-.48,h-3.3,w,.56,4.2,'blue')
        m.text('Imperial',0,-.8,h-3.3,w*.83,3.7)
        m.text('IMPERIAL COLLEGE LONDON',0,-3.43,4.24,w-.5,.45)
    if s=='sherfield':
        for j in range(1,n,3):
            m.box(j*dw-w/2,-.43,h/2,.29,.96,h,'ivory')
        for j in range(floors):
            m.box(0,-.49,j*dh+.32,w,1.1,.52,'concrete')
    if s=='eee':
        for j in range(1,n,2):
            m.box(j*dw-w/2,-.38,h/2,.29,.96,h,'charcoal')
    if s=='library':
        for j in range(floors):
            m.box(0,-.36,j*dh+.34,w,.96,.63,'ochre')
    if (s=='library' and row['angle']>1 and w>24 or s=='sherfield' and w>90 or
            s=='eee' and w>50 or s=='blackett' and w>40):
        m.box(0,-.85,3.6,min(w,15),1.5,.69,'blue')
        m.text(row['name'].upper(),0,-1.62,3.6,min(w-.5,14),.43)
        m.box(0,-.78,1.6,4,1.06,3.24,'metal')
        m.panel(0,-1.33,1.57,3.64,2.89,'sky')
    return m


def furniture(f,grade):
    x,y=f['xy']
    rng=Random(f['id'])
    m=Model(f['kind'],(x,y),grade(x,y),.146)
    if f['kind']=='tree':
        h=rng.uniform(6.9,13)
        m.lathe(0,0,[(-.47,.3),(1,.19),(.38*h,.14),(.72*h,.074)],'bark',9)
        for j in range(16):
            a=j*2.4
            d=rng.uniform(.1,.24)*h
            t=rng.uniform(.53,.78)
            if j>11:
                d*=.48
                t+=.13
            r=rng.uniform(.115,.218)*h
            u,v=d*cos(a),d*sin(a)
            col=rng.choice(['leaf','light','leaf','lime'] if j<12 else ['light','lime'])
            m.lathe(u,v,[(h*t+r*q,r*w) for q,w in [(-1,.3),(-.39,.94),(.4,1),(.94,.35)]],
                    col,7,a)
            if j<9:
                # Branches run into the crowns rather than ending in mid-air.
                base=.32*h
                vs=[(dx+.081*cos(i*tau/5),dy+.081*sin(i*tau/5),z)
                    for dx,dy,z in [(0,0,base),(u,v,h*t)] for i in range(5)]
                m.add(vs,[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)],'bark')
    elif f['kind']=='bench':
        for u in (-.71,.71):
            for v in (-.18,.18):
                m.box(u,v,.17,.075,.08,.57,'metal')
            m.box(u,.225,.58,.075,.08,.72,'metal')
        for i in range(5):
            m.box(0,-.2+i*.1,.47,1.88,.087,.046,'oak')
        for i in range(3):
            m.box(0,.2,.63+i*.108,1.88,.05,.088,'oak')
    elif f['kind']=='lamp':
        m.lathe(0,0,[(-.2,.17),(1,.14),(1.3,.08),(5,.065),(5.1,.33)],'metal')
        m.post(0,0,5.08,5.38,.28,'white')
        m.post(0,0,5.38,5.46,.37,'metal')
    return m


def exhibition(grade):
    # Cross bands are subdivided and draped over the same triangles as the road.
    for start in range(-960,-540,60):
        def axis(y):
            return -3634.48-(y+875.93)*.147
        m=Model('Exhibition Road • granite',(axis(start),start))
        for j in range(30):
            y0=start+j*2
            for i in range(-10,10):
                def point(u,v):
                    x=axis(v)+u-5
                    return x-axis(start),v-start,grade(x,v)+.043
                m.quad(point(i,y0),point(i+1,y0),point(i+1,y0+2),point(i,y0+2),
                       'sand' if (i+j)%4==0 else 'paving')
        for offset in range(0,60,10):
            for sign in [-1,1]:
                for j in range(-10,10):
                    def edge(u,t):
                        y0=start+offset+sign*u+t
                        x=axis(y0)+u-5
                        return x-axis(start),y0-start,grade(x,y0)+.079
                    m.quad(edge(j,0),edge(j+1,0),edge(j+1,.34),edge(j,.34),'charcoal')
            if offset%30==0:
                y0=start+offset
                u=axis(y0)-8
                z=grade(u,y0)
                m.lathe(u-axis(start),offset,[(z,.19),(z+1.2,.16),(z+10,.086),(z+10.65,.19)],'metal',10)
                m.post(u-axis(start),offset,z+10.65,z+10.96,.24,'white')
        yield m
