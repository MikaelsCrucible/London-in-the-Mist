import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Static, non-portrait casts for the measured Whitehall plinths.
The equestrian cast is adapted from the project's own model. No animated subjects."""
from ornament import *
from groundplan import lots,woods,centreline,sample
from functools import lru_cache

PAT='Black bronze'
RIM='Bronze'
CREST='Tarnished copper'
ASH='Portland'
BASE='Limestone grey'
def casting(m,steps,mat=PAT,k=28,fold=0.,shift=.0,smooth=True):
    # z, centre x, centre y, x radius, y radius
    rows=np.array(steps,'d')
    q=Pchip(rows[:,0],rows[:,1:],axis=0)
    a=np.arange(k)*tau/k
    p=[]
    for level in np.linspace(rows[0,0],rows[-1,0],len(steps)*2):
        x,y,w,d=q(level)
        pleat=fold*(.69*np.sin(a*7.+level*6.171+shift)+.228*np.sin(a*13.-level*2.63)+.163*np.cos(a*5.))
        p.append(np.column_stack([x+w*np.cos(a)*(1.+pleat),y+d*np.sin(a)*(1.+pleat),np.full(k,level)]))
    weave(m,p,mat,smooth=smooth)
def tether(m,pts,s,mat=PAT):
    t=np.linspace(0.,1.,len(pts))
    coords=Pchip(t,np.array(pts),axis=0)(np.linspace(0.,1.,len(pts)*3))
    thread(m,coords,np.interp(np.linspace(0.,1.,len(coords)),t,s),mat,12)
@lru_cache(None)
def face():
    # Reuse untextured head topology of the local player as the casting blank.
    actor=next(a for a in pk.objs if a.get('track',-1)>=0 and a['layer'].split()[0]=='75'and pk.assets[a['geometry']]['shapes']and 'man-in-winter-coat'in a['materials'][0])
    data=pk.prep(actor,False)
    xyz=data['p']
    f=data['f']
    sel=f[(xyz[f,2].min(1)>1.562)&(xyz[f,2].max(1)<1.917)&(abs(xyz[f,1]).max(1)<.155)]
    ids,flat=np.unique(sel,return_inverse=True)
    v=xyz[ids].astype('d')
    v=v[:,[1,0,2]]*[1.,-1.,1.]
    # Set brow casting height and place the neck opening over the collar.
    v[:,2]-=v[:,2].max()
    v[:,1]-=(v[:,1].max()+v[:,1].min())*.5
    v[:,0]-=(v[:,0].max()+v[:,0].min())*.5
    return v,flat.reshape(-1,3).astype('i')
def head(m,hat,b=1.807):
    p,f=face()
    scale=np.array([[1.02,1.,1.02],[.98,.995,1.037],[.969,.99,.979],[1.,.97,1.]][hat])
    m.skin(p*scale*[.872,.90,.977]+[0.,-.031,b],f,PAT)
    m.band(0,0,b-.222,.072,.182,PAT,19,.064)
    for s in [-1.,1.]:
        orb(m,s*.083,-.011,b-.152,.012,.018,.036,PAT,10,7)
    if hat==2:
        # Soft beret with a high left side and a flattened crown.
        with basis(m,.0,-.013,b-.08,.122,axis='y'):
            casting(m,[(-.03,0,0,.091,.101),(-.003,-.006,0,.111,.123),(.048,-.008,0,.134,.132),(.077,.009,0,.112,.102),(.09,.022,0,.002,.001)],PAT,26,.037)
            disk(m,.044,-.112,.024,.016,.018,CREST,14)
            disk(m,.009,-.132,.026,.011,.017,RIM,12)
    elif hat==0:
        # Turned felt brim, one side pinned.
        with basis(m,0,-.01,b-.098):
            rings=[]
            for r in [.061,.133,.18,.184,.151,.063]:
                a=np.arange(39)*tau/39
                rings.append(np.stack([r*np.cos(a),r*1.164*np.sin(a),.123*np.maximum(0.,np.cos(a)*r/.178)**4+.033*np.sin(a*.999)*r/.173],1))
            rings[3:]=[v+[0,0,.008] for v in rings[3:]]
            weave(m,rings,PAT,flip=True)
            casting(m,[(-.017,0,0,.099,.117),(.022,0,.003,.107,.128),(.101,-.008,.002,.091,.097),(.123,-.003,.004,.08,.084),(.13,-.003,0,.01,.01)],PAT,23,.026)
            lathe(m,0,0,[(.108,.006),(.109,.038)],RIM,18,(1.,1.142))
    else:
        lathe(m,0,-.014,[(.091,b-.118),(.096,b-.071),(.129,b-.045),(.128,b-.015),(.084,b+.008),(.003,b+.018)],PAT,28,(1.,1.182))
        orb(m,0,-.128,b-.115,.095,.089,.012,PAT,18,6)
        disk(m,0,-.136,b-.061,.018,.021,CREST,9)
def legs(m,kind):
    for s in [-1,1]:
        x=s*[.148,.117,.174][kind]
        v=([.077,-.107,.093][kind]*s)
        zz=.395+.079*(s>0 and kind==2)
        with basis(m,x,v,.036,s*.149):
            orb(m,0,-.067,.059,.074,.165,.059,PAT,21,9)
            orb(m,0,-.072,.011,.076,.17,.017,PAT,21,7)
            casting(m,[(.042,0,.021,.064,.083),(.106,0,.006,.062,.076),(.205,0,.009,.052,.067),(.34,0,.01,.071,.084),(zz,0,0,.076,.087),(zz+.028,0,0,.081,.091)],PAT,18,.021)
        casting(m,[(.201,x,v,.071,.081),(.228,x+.007*s,v,.096,.091),
            (.303,x-.009*s,v,.088,.085),(.418,x*.916,v,.092,.092),(.484,x*.833,v*.88-.018,.092,.109),(.531,x*.726,v*.76-.014,.089,.107),
            (.676,x*.711,v*.58,.108,.104),(.898,s*.094,0,.088,.116),(1.011,s*.089,.01,.086,.108)],PAT,23,.076,s*.13)
        thread(m,[(x+.081*s,v,.293),(x*.817+.086*s,v*.898,.497),(s*.191,v*.37,.782),(s*.184,-.003,.978)],.004,RIM,6)
def torso(m,i):
    hem=[.717,.687,.801][i]
    u=[.211,.233,.238][i]
    g=[.135,.154,.17][i]
    casting(m,[(hem,.0,0,.204,.122),(hem+.013,.003,.016,.219,.152),
        (.927,.0,.014,.207,.149),(1.087,.0,.003,.177,.139),(1.162,.0,0,.172,.135),
        (1.231,.0,.002,.192,.146),(1.349,.0,.006,u,g),(1.447,.0,.018,u,.134),(1.496,.0,.023,.143,.094),(1.519,.0,.027,.061,.069)],PAT,35,.041,i*.556)
    # Raised lapels and cross-belt, gussets, medal bars, buttons, pockets.
    lathe(m,0,.011,[(.108,1.465),(.105,1.493),(.083,1.552),(.071,1.539)],PAT,24,(1.21,1.03))
    lathe(m,0,.0,[(.183,1.088),(.184,1.15),(.177,1.153)],RIM,27,(1.,.794))
    m.box((0,-.147,1.121),(.093,.022,.061),CREST,.008)
    for s in [-1.,1.]:
        pierce(m,[(s*.061,1.477),(s*.158,1.422),(s*.114,1.386),(s*.147,1.359),(s*.021,1.21),(0.,1.246)],-.137-.023*(i==2),.104,PAT)
        for z,wd in [(.923,.116),(1.287,.091)]:
            x=s*(.128 if z<1. else .136)
            m.box((x,-.107,z),(wd,.061,.103),PAT,.01)
            m.box((x,-.139,z+.038),(wd+.009,.014,.038),RIM,.006)
            disk(m,x,-.151,z+.023,.008,.008,CREST,7)
        orb(m,s*.184,.011,1.459,.09,.063,.022,RIM,12,6)
    for k in range(4):
        m.box((.095+.021*k,-.154,1.37),(.018,.015,.032),RIM,.003)
        disk(m,.095+.021*k,-.169,1.35,.009,.013,CREST,8)
    for j in range(7):orb(m,0,-.15,1.003+.051*j,.009,.01,.01,RIM,9,4)
    if i!=2:
        thread(m,[(-.146,-.069,1.493),(-.117,-.15,1.427),(.018,-.163,1.284),(.162,-.117,1.139)],.021,RIM,8)

def arms(m,i):
    poses=[
        [(-.292,.009,1.103,-.263,-.148,.903),(.31,-.071,1.149,.116,-.207,1.09)],
        [(-.283,.169,1.182,-.059,.219,.971),(.279,.144,1.185,.049,.213,.986)],
        [(-.305,.015,1.135,-.135,-.137,.972),(.317,.013,1.128,.181,-.106,.985)]]
    for s,(x,y,z,u,v,w)in zip([-1.,1.],poses[i]):
        pts=[(.167*s,.021,1.442),(.22*s,.015,1.396),(.236*s+.174*x,.011+y*.434,1.256),(x,y,z),(.536*x+.464*u,.532*y+.468*v,.544*z+.456*w),(u,v,w)]
        tether(m,pts,[.064,.087,.073,.069,.067,.047])
        orb(m,u,v,w-.036,.043,.047,.068,PAT,12,8)
        for k in range(4):
            a=u+s*(k-1.5)*.013
            m.tube((a,v-.034,w-.021),(a+.007,v-.041,w-.08+.007*abs(2-k)),.008,RIM,6)
    if i==0:
        thread(m,[(-.201,-.157,.928),(-.274,-.151,.909),(-.294,-.162,.825),(-.355,-.263,.042)],[.014,.017,.014,.009],RIM,8)

def fillet(m,x,y,w,d,lo,hi,chip=ASH,b=.009):
    m.box((x,y,(hi+lo)*.5),(w,d,hi-lo),chip,min((hi-lo)*.29,b))

def garland(m,y,z,r):
    for sign in [-1,1]:
        ts=np.linspace(.01,2.74,16)
        thread(m,[(sign*r*sin(a),y,z-r*cos(a))for a in ts],r*.051,RIM,6)
        for a in ts[:-1]:
            for side in [-1,1]:
                b=a+.19;rr=r*(1.+.237*side)
                u=sign*r*sin(a);v=z-r*cos(a)
                e=sign*rr*sin(b);f=z-rr*cos(b)
                with basis(m,(u+e)*.5,y-.008,(v+f)*.5,atan2(e-u,f-v),axis='y'):
                    orb(m,0,0,0,r*.061,r*.048,math.hypot(u-e,v-f)*.62,CREST,7,5)
        for j in (-1,1):
            with basis(m,sign*r*.19,y-.003,z-r,sign*.372*j,axis='z'):
                orb(m,0.,0.,.0,r*.196,r*.076,r*.094,RIM,8,4)
    disk(m,0,y-r*.102,z-r,r*.147,r*.111,CREST,10)

def foot(m,n,i):
    w=[1.071,1.129,1.155][i]
    d=[1.189,1.152,1.187][i]
    h=[1.494,1.348,1.477][i]
    for a,b,c,col in [(-.246,.064,.522,BASE),(.064,.168,.328,BASE),(.168,.225,.17,ASH),
                         (.225,.258,.091,ASH),(.258,h-.151,0.,ASH),(h-.151,h-.123,.03,ASH),
                         (h-.123,h-.038,.083,ASH),(h-.038,h,.055,ASH)]:
        fillet(m,0,0,w+c,d+c,a,b,col,.016 if c>.1 else .006)
    n.box((0,0,h*.5-.094),(w+.135,d+.131,h+.189),ASH)
    n.box((0,0,.04),(w+.522,d+.522,.225),ASH)
    fillet(m,0,0,w-.037,d-.052,h,h+.084,PAT,.011)
    fillet(m,0,0,w-.071,d-.091,h+.084,h+.105,RIM,.007)
    y=-d*.5-.006
    words(m,['SLIM','ALANBROOKE','MONTGOMERY'][i],0,y,h*.631,w*.872,.094 if i==0 else .078,PAT,1)
    words(m,'FIELD MARSHAL',0,y,h*.755,w*.705,.041,PAT,1)
    words(m,['1891   1970','1883   1963','1887   1976'][i],0,y,h*.53,w*.417,.043,RIM,1)
    garland(m,y-.004,h*.34,.129)
    return h+.093

def shield(m,y,z):
    pierce(m,[(-.236,z+.19),(-.22,z-.06),(-.159,z-.189),(0.,z-.289),(.159,z-.189),(.22,z-.06),(.236,z+.19),(0.,z+.216)],y-.019,.046,PAT)
    thread(m,[(-.227,y-.035,z+.18),(-.209,y-.035,z-.061),(-.155,y-.035,z-.176),(0.,y-.035,z-.278),(.155,y-.035,z-.176),(.209,y-.035,z-.061),(.227,y-.035,z+.18),(0,y-.035,z+.199),(-.227,y-.035,z+.18)],.01,RIM,8)
    for i in range(3):
        for s in [-1.,1.]:
            zt=z+.148-.071*i
            m.tube((0,y-.04,zt),(s*.185,y-.04,zt-.1),.019,CREST,7)
    orb(m,0,y-.01,z+.308,.204,.041,.086,PAT,21,7)
    for x in range(-3,4):
        u=x*.055
        orb(m,u,y-.033,z+.36-.041*(x/3.)**2,.022,.019,.038,RIM,9,7)
    with basis(m,0,y-.05,z+.371):
        m.box((0,0,.056),(.024,.025,.107),RIM,.005)
        m.box((0,0,.074),(.071,.025,.024),RIM,.005)

def mounted(w):
    h=Facing('Whitehall middle island - Haig',[-355.69,35.72,4.184],.198)
    m=Surface();n=Module()
    width=1.712;d=3.938
    for z,t,b in [(-.293,.038,.701),(.038,.162,.53),(.162,.294,.29),(.294,.351,.148),(.351,.4,.022),(.4,2.34,0.),(2.34,2.385,.044),(2.385,2.487,.102),(2.487,2.565,.181),(2.565,2.731,.239),(2.731,2.854,.162),(2.854,2.975,-.182)]:
        fillet(m,0,0,width+b,d+b,z,t,BASE if z<.351 else ASH,.019)
    n.box((0,0,1.378),(width+.132,d+.132,2.917),ASH)
    n.box((0,0,.084),(width+.649,d+.649,.248),BASE)
    for angle in (0.,pi):
        with basis(m,0,0,0,angle):
            y=-d*.5-.009
            shield(m,y,1.747)
            words(m,'HAIG',0,y,1.206,.824,.168,PAT,1)
            words(m,'1861    1928',0,y,.92,.578,.063,RIM,1)
        with basis(m,0,0,0,angle+pi*.5):
            y=-width*.5-.01
            for x in [-1.439,1.439]:
                with basis(m,x,0,0):garland(m,y,1.524,.24)
            words(m,'FIELD MARSHAL',0,y,1.626,1.491,.119,PAT,1)
            words(m,'EARL HAIG',0,y,1.317,1.273,.131,PAT,1)
    fillet(m,0,0,1.316,3.761,2.958,3.04,PAT,.021)
    with m.coat('41443f'),basis(m,0.,.295,3.027-.08,-pi*.5,scale=(1.416,)*3):
        for j in [3402,3393]:
            d1=pk.prep(pk.objs[j],False)
            p=d1['p'].astype('d');f=d1['f']
            if j==3393:f=f[p[f,2].max(1)<2.28]
            ids,flat=np.unique(f,return_inverse=True)
            m.skin(p[ids],flat.reshape(-1,3).astype('i'),PAT)
        with basis(m,-.044,0,2.366-1.674,pi*.5):head(m,3)
    w.add(h,m,n)
    w.cameras.extend([h.view(6753,(-4.6,-11.2,1.68),(0,0,3.145),62),h.view(6754,(10.4,-2.,1.68),(0,0,3.448),67),h.view(6755,(-7.,3.,2.06),(0,0,4.38),62,3)])
def build(w):
    w.p.credit.extend(['Whitehall, July 2024 street view along public right of way https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5038291%2C-0.1262328&heading=130',
        'Whitehall conservation area audit https://www.westminster.gov.uk/sites/default/files/media/documents/Whitehall%20conservation%20area%20audit.pdf#page=35',
        'Historic England list entry 1066109 https://historicengland.org.uk/listing/the-list/list-entry/1066109?section=official-list-entry',
        'https://www.english-heritage.org.uk/visit/london-statues-and-monuments/statues-gallery/'])
    for i,(name,x,y) in enumerate([('Slim',-326.99,-17.24),('Alanbrooke',-324.32,-40.61),('Montgomery',-324.88,-65.1)]):
        h=Facing('Whitehall - '+name,[x,y,float(sample([x,y],'height'))],.06-pi/2)
        m=Surface();n=Module()
        z=foot(m,n,i)
        with m.coat(['41443e','393b36','414943'][i]),basis(m,0,.043,z,[.098,-.061,.155][i],scale=([1.326,1.46,1.38][i],)*3):
            legs(m,i);torso(m,i);arms(m,i)
            with basis(m,0,0,0,[-.248,.101,-.18][i]):head(m,i)
        w.add(h,m,n)
        w.cameras.append(h.view(6750+i,(.44,-8.1,1.64),(0,0,2.176),64))
        w.cameras.append(h.view(6756+i,(-3.22,-3.5,1.7),(0,0,2.96),54))
    mounted(w)
    w.p.notes.append('Whitehall. Four static interpretations, nonportrait. Registered to in-game kerbs and walkways. No external game meshes or borrowed textures.')
