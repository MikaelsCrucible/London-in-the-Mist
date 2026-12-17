import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Measured drainage, inspection covers and dropped kerbs. No change to Walk meshes."""
from streetview import *
from exterior import *
from streets import Collection,position,transform
FLOOR='Light grey'; BONE='Dressed'
IRON='Wrought'
GRATE='Gunmetal'
def fitted(x,y,z,yaw,sx,sy):
    u=np.array((cos(yaw),sin(yaw),cos(yaw)*sx+sin(yaw)*sy))
    u/=np.linalg.norm(u);up=np.array([-sx,-sy,1.])
    up/=np.linalg.norm(up)
    r=np.column_stack((u,np.cross(up,u),up))
    swap=np.eye(3)[[1,0,2]]
    return [*pk.xyz(np.array([x,y,z])),*__import__('scipy').spatial.transform.Rotation.from_matrix(swap@r@swap).as_quat().round(7).tolist(),1,1,1]
def tread(controlled,alternate):
    r=Random(513+int(alternate))
    m=Surface()
    colour=(['a75142','ba5d4b']if controlled else['c7b280','ceb58e'])[alternate]
    m.box((0,0,-.015),(.398,.398,.031),'Light grey',.004)
    with m.coat(colour):
        m.box((0,0,.0005),(.396,.396,.012),'Dressed',.003)
        for x in split(0,6,.399):
            for y in split(0,6,.399):
                m.band(x,y,.00855,.013,.0048,BONE,9,.01055)
    # Worn casting and one chipped corner kept at millimetre scale.
    for k in range(16):
        u,v=r.uniform(-.183,.183),r.uniform(-.181,.181)
        m.band(u,v,.00656,r.uniform(.0007,.0031),.00048,r.choice([FLOOR,GRATE]),5)
    return m
def utility(m,x,y,z,w,l,c):
    for s in (-1,1):
        m.box((x+s*(w-.018)*.5,y,z),(.018,l,.026),c,.003)
        m.box((x,y+s*(l-.018)*.5,z),(w-.038,.018,.026),c,.003)
def cover(variant):
    m=Surface()
    m.box((0,0,-.012),(.616,.408,.021),JET,.006)
    utility(m,0,0,-.007,.614,.407,GRATE)
    if variant==0:
        for j,x in enumerate(split(0,15,.564)):
            m.box((x,0,-.006),(.021,.368,.024),GRATE,.004,shade=(j%3)*.047)
        for y in [-.121,0,.121]:
            m.box((0,y,-.012),(.561,.021,.028),IRON,.003)
        r=Random(428)
        for i in range(5):
            u=r.uniform(-.19,.188);v=r.choice([-.158,.142])+r.uniform(-.024,.023)
            with basis(m,u,v,.008,r.random()*tau):
                leaf(m,(0,0,.002),(.044,.014,.002),(-.006,.024,.001),r.choice(['Ochre','Bud','Old oak']),.004)
    elif variant==1:
        for s in [-1,1]:
            m.box((s*.139,0,-.013),(.274,.355,.027),GRATE,.004)
            for j in range(6):
                for k in range(7):
                    x=s*(.035+j*.043);y=(k-3)*.046
                    m.box((x,y,.002),(.036,.013,.005),IRON,.001,rot=rotate((-.71 if (k+j)%2 else .71),'z'))
        for x in [-.204,.2]:m.box((x,.12,.004),(.065,.022,.003),JET)
    else:
        for y in split(0,10,.365):
            m.box((0,y,-.008),(.573,.021,.028),IRON,.004)
        for j in range(7):
            m.box((-.234+j*.078,.0,-.011),(.017,.362,.031),GRATE,.004)
    for x in [-.254,.254]:
        for y in [-.193,.193]:m.band(x,y,.0061,.0065,.0028,TEAK,6)
    return m
def hydrant():
    m=Surface()
    m.box((0,0,-.012),(.49,.411,.036),IRON,.007)
    utility(m,0,0,-.006,.492,.412,STEEL)
    m.box((0,0,.001),(.442,.356,.016),GRATE,.005)
    for j in range(11):
        for k in range(9):
            if j in range(3,8)and k in range(3,6):continue
            m.box(((j-5)*.038,(k-4)*.037,.011),(.026,.009,.006),IRON,.001,rot=rotate(.681 if j%2 else -.681,'z'))
    with basis(m,0,0,.013,pi/2,'x'):words(m,'FH',0,0,0,.152,.068,'Corn',2)
    for x in [-.176,.176]:m.box((x,0,.011),(.041,.063,.005),JET,.003)
    return m
def plaque():
    m=Surface()
    with m.coat('efcc35'):m.box((0,0,0),(.195,.019,.205),WHITE,.008)
    for s in [-1,1]:
        m.box((s*.062,-.011,0),(.018,.006,.162),JET,.001)
        for o in [-1,1]:m.tube((s*.083,-.009,o*.084),(s*.083,-.014,o*.084),.005,STEEL,7)
    m.box((0,-.012,0),(.126,.006,.019),JET)
    return m
def build():
    src=read(STREET);q=read(SURF)
    p=Collection('Passage',['https://www.london-fire.gov.uk/about-us/services-and-facilities/techniques-and-procedures/hydrant-inspection/','https://www.westminster.gov.uk/media/document/westminsters-streets-and-spaces-public-realm-guidance-spd-august-2025','https://assets.publishing.service.gov.uk/media/61df0c91e90e07037794fe90/guidance-on-the-use-of-tactile-paving-surfaces.pdf'])
    gone=[]
    for i in range(3):p.add('gully'+str(i),cover(i))
    for green in [True,False]:
        for v in range(2):p.add(('red' if green else 'buff')+str(v),tread(green,v))
    p.add('cover',hydrant())
    p.add('sign',plaque())
    profiles=np.load(ROOT/'build/green/drainprofiles.npy')
    for j,x in enumerate(src['12']):
        h=anchor(x,'Gully')
        t=x['transform'];z=profiles[j]
        if not np.isfinite(z[2:5]).all() or np.abs(z[2:5]).max()>.049:continue
        gain=np.nanmedian(z[1:6,2]-z[1:6,0])/.584
        if abs(gain)>.076:continue
        axis=h.world(1,0)[:2]-h.p[:2]
        xf=fitted(*h.p[:2],h.p[2]+.014,h.a,*(axis*gain))
        if any(not permitted(position(t,pool(u))).all()for u in (x['mesh'],x['proxy'])if u):continue
        if not p.fit_all(['gully'+str([0,2,0,1,0,2,0][j%7])],xf):continue
        gone.append(dict(actor=x['actor'],mesh=x['mesh'],transform=t,reason='Pavement grating'))
    signs=[]
    for j,(i,t,x,y,z,ax,ay,err) in enumerate(q['fire_hydrant']):
        a=[.006,-1.538,-1.602,1.584,-1.625][j]
        if err>.025:continue
        for dx in ([0] if 'fire_hydrant:count'not in t else [-.257,.257]):
            xx=x+dx*cos(a);yy=y+dx*sin(a)
            p.place('cover',fitted(xx,yy,z+.001+ax*(xx-x)+ay*(yy-y),a,ax,ay))
        # Only put a vertical sign on an actual existing support.
        dist,host=min(((np.linalg.norm(v.p[:2]-[x,y]),v)for k in ('16','26','27')for v in (anchor(r,k)for r in src[k])),key=lambda v:v[0])
        if dist<=4.8:
            b=atan2(x-host.p[0],host.p[1]-y)
            site=host.child('H marker',angle=b-host.a).child('H',0,-.081,1.469)
            if p.fit_all(['sign'],transform(site)):signs.append(site.view(3840+len(signs),(.41,-.951,.161),(0,0,0),68))
    placed=[];used=[]
    from walkside import FIT
    for _,(i,a,red,blocks) in read(FIT)['groups']:
        floor=[]
        for j,(x,y,z,gx,gy,err)in enumerate(blocks):
            if err>.0143 or any((x-u)**2+(y-v)**2<.147 for u,v in used):continue
            xf=fitted(x,y,z+.0003,a,gx,gy)
            label=('red'if red else 'buff')+str(int((i+j)%5==0))
            if p.fits(label,xf):floor.append((x,y,xf,label))
        if len(floor)!=len(blocks):continue
        for x,y,xf,label in floor:
            p.place(label,xf);used.append((x,y))
        placed.append(i)
    if signs:csv_view(signs,'HydrantSigns')
    print(len(gone),'drains',len(placed),'crossings',len(used),'tactile pavers',len(signs),'markers')
    p.notes=['Cast iron cover groups on the five tagged hydrant locations, including the pair. Signs only where an existing post is close enough. Individual lid orientation and post choice inferred.','Tactile slabs on tagged dropped kerbs with usable support. Reference colours for controlled and uncontrolled crossings are distinct. No inference of certified accessibility.',str(placed)]
    p.write()
    instances.attach(p.name,gone)
if __name__=='__main__':build()
