import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Golden Jubilee bridge, upstream flight at Embankment. Solid boundary
checks preserve the entire rail bridge and the neighbouring cycle racks.
The centre rail is gently offset from the inherited route centreline."""
from twostairs import *
from uplift import lift,MotionPack
from kit import warm,words
from importlib import import_module
REFS=["https://www.google.com/maps/@51.5065929,-0.1223486,19a,90y,287h,99t/data=!3m7!1e1!3m5!1sfsjuTV-lIT-AqQViti0AEA!2e0","https://www.google.com/maps/@51.5066667,-0.1227504,18a,75y,53.89h,76.17t/data=!3m7!1e1!3m5!1sDoWO8JWbOlwsKUd0L4Rwig!2e0","https://www.google.com/maps/@51.5066751,-0.1223408,6a,90y,291h,94t/data=!3m7!1e1!3m5!1s8NY4puOEkA4ZZy0p-veF4A!2e0"]
A=J.world(.05,.0,11.846)
B=np.array([-128.362,313.221,5.164])
RUN=np.linalg.norm((A-B)[:2]);ANG=np.arctan2(*((A-B)[1::-1]))
S=Facing('Embankment • original flight',B,ANG)
H=Facing('Embankment • landings and handrail',J.world(.05,.0,Z),ANG+pi)
NORTH=J.child('Embankment • upstream step-free access',-1.508,3.783,5.113,angle=pi)
REST=1.522
BASE=5.129
STAIR=(H,4,10,(RUN-3*REST)/40.,REST,BASE,4.451)
def clear(w):
    expected=dict(ce84d9=36,d69c89=72)
    expected.update({'8d83ee':1752,'4dc8be':1268})
    for rec in w.q.touching(S,[-.246,-2.31,-.499],[RUN+.23,2.314,7.892]):
        g=rec[4];a=g[2:8]
        if a not in expected:continue
        def only(v,d,attrs):return covers(v,RUN,6.682,2.24)
        d=buf(g)
        v=S.local(position(rec[-1],d['p']))[d['f']]
        assert int(only(v,None,None).sum())==expected.pop(a),g
        w.c.cut(rec,S,[-.188,-2.281,-.771],[RUN+.179,2.279,7.943],'Original forty-step stair',only=only)
        if a in ('8d83ee','4dc8be'):
            # Only the two short lengths of old side railing above deck level.
            w.c.cut(rec,J,[-.096,2.139,11.851],[4.426,2.898,13.342],'West lift landing • open cheek')
    assert not expected,expected
def divider(w):
    m=Surface();nav=Module();y=-.472
    rails=list(flight(*STAIR))
    path=[(-.211,y,.746),(-.211,y,.871),(-.192,y,.912),(-.141,y,.922)]
    k=(Z-BASE)/40.
    for i,x,b,z,u in rails:
        path.extend([(x,y,z+.922),(b,y,u+.922)])
        for t in [.05,.431,.93]:
            a=(1-t)*x+t*b;level=z+(u-z)*t
            ft=z-(int(t*10)+1)*k
            m.box((a,y,(ft+level+.916)/2),(.076,.061,level-ft+.916),STEEL,.011)
            m.box((a,y,ft+.027),(.153,.135,.056),IRON,.011)
            for j in range(10):m.box((a+.032,y,ft+.177+.028*j),(.022,.063,.009),DARK,.002)
            m.tube((a,y-.093,level+.878),(a,y+.093,level+.878),.021,IRON,9)
            m.box((a,y,level+.886),(.101,.102,.051),N,.007)
        with basis(nav,(x+b)*.5,y,(z+u)*.5+.361,atan2(z-u,b-x),axis='y'):
            nav.box((.0,.0,.0),(sqrt((b-x)**2+(z-u)**2)+.081,.083,1.061),DARK)
        if i<3:
            nav.box((b+REST*.5,y,u+.428),(REST+.046,.083,.903),DARK)
            m.box((b+REST*.5,y,u+.432),(.061,.053,.927),STEEL,.005)
    path+=[(RUN+.152,y,BASE-Z+.922),(RUN+.202,y,BASE-Z+.909),(RUN+.217,y,BASE-Z+.871),(RUN+.217,y,BASE-Z+.709)]
    thread(m,path,.036,N,15)
    for p in (path[0],path[-1]):orb(m,*p,.036,.036,.036,IRON,10,6)
    # On the abutment end the earlier continuous strip outside the deck had no return.
    for s in [-1,1]:
        low=.19 if s>0 else .33
        m.tube((-.294,s*2.024,.893),(-.294,s*2.024,.021),.024,IRON,8)
        m.band(-.294,s*2.024,.03,.079,.056,STEEL,15)
    w.add(H,m,nav)
def deck(w):
    m=Surface();n=Module()
    slab(m,n,(-.014,2.339),(4.579,5.387),Z)
    guard(m,n,(.005,5.315),(4.482,5.315),Z,1.31)
    guard(m,n,(4.475,5.317),(4.475,2.366),Z,1.313)
    guard(m,n,(-.014,2.273),(-.015,2.471),Z,1.171)
    guard(m,n,(-.013,5.071),(-.013,5.286),Z,1.277)
    m.box((2.29,5.291,Z-.25),(4.766,.227,.682),'Cladding',.014)
    for x in [.149,2.119,4.362]:
        m.box((x,3.698,Z-.589),(.212,3.333,.419),'Cladding',.014)
        for s in [-1,1]:
            m.box((x,3.698,Z-.599+.198*s),(.286,3.381,.053),STEEL,.007)
        m.tube((x,5.279,Z-.729),(x,2.31,Z-1.433),.107,IRON,14)
    m.box((.003,3.809,Z-.27),(.168,3.171,.612),'Cladding',.013)
    # Glazing projects beyond the lift face. Two fine posts at the corners.
    for y in [-2.137,5.095]:
        x=3.986
        m.band(x,y,Z+1.479,.082,3.019,WHITE,18)
        n.band(x,y,Z+1.477,.097,3.016,N,10)
        for z,r,h,t in [(Z+.114,.117,.247,STEEL),(Z+.009,.139,.029,IRON),(Z+2.821,.125,.276,WHITE)]:
            m.band(x,y,z,r,h,t,14)
    for x in [.107,1.295,2.533,3.983]:
        with basis(m,x,1.487,Z+2.991,-.021,'x'):
            m.box((.0,.0,.0),(.132,8.181,.158),WHITE,.019)
            m.box((.0,.0,.106),(.18,8.291,.061),STEEL,.013)
            for j in range(7):
                m.band(.0,-3.891+j*1.297,.101,.053,.201,STEEL,10)
                m.band(.0,-3.891+j*1.297,.199,.067,.023,N,11)
    for y in [-2.532,5.502]:
        m.box((2.046,y,Z+3.061-.021*(y-1.487)),(4.37,.201,.223),WHITE,.011)
    for j in range(6):
        a=j*1.343-2.512
        m.box((2.14,a,Z+3.11-.021*(a-1.487)),(4.353,.061,.067),N,.005)
        for i in range(3):
            x=.042+i*1.402
            pts=[(u,v,Z+3.166-.021*(v-1.487))for u,v in [(x,a),(x+1.371,a),(x+1.371,a+1.312),(x,a+1.312)]]
            m.poly(pts,np.array([[0,1,2],[0,2,3]],'i'),'Balcony glass')
    for x in [.273,3.863]:
        m.box((x,1.347,Z+2.859),(.113,4.785,.079),STEEL,.008)
        m.box((x,1.347,Z+2.809),(.076,4.679,.026),'Canopy light',.005)
    warm(w.p,J,2.779,1.889,Z+2.671,(2.063,1.94,Z+.091),143,92,(.896,.927,1.))
    w.add(J,m,n)
def bank(w):
    p=MotionPack('NorthLift',REFS)
    lift(w,p,NORTH,740,{0:('EMBANKMENT',0.,pi*.5,'G'),2:('JUBILEE BRIDGE',6.725,-pi*.5,'2')})
    p.notes.append('North bank. Two independent stops behind the glass side landing, with the station ground entrance looking west. Current opening in real life may differ.')
    p.write()
def views(w):
    for i,(p,t,a) in enumerate([((17.87,2.25,13.507),(-.715,3.407,13.779),75),((6.981,-.686,13.531),(-.651,3.693,13.017),76),((3.079,3.743,13.459),(.0,3.792,13.387),77),((-7.169,5.536,6.764),(-1.593,3.359,8.041),78),((-8.66,1.313,6.759),(-.531,4.285,8.523),81),((-14.18,3.978,6.723),(-1.713,3.891,7.176),76),((-1.411,-7.042,6.781),(-.771,3.554,8.834),77),((-27.442,-3.382,6.781),(-16.688,-.376,7.726),78),((-24.976,4.286,6.816),(-14.32,-1.89,7.741),81),((-10.69,-1.462,10.287),(-1.26,.06,12.468),75),((-.157,-.687,13.481),(-21.3,-.947,6.82),83),((-4.091,3.823,6.747),(-2.914,3.556,6.393),78)]):
        for sky in [1,5] if i in (1,3,8)else [1]:w.cameras.append(J.view(8310+i,p,t,a,sky))
    for j,(x,z)in enumerate([(.75,-.253),(6.135,-1.66),(10.95,-3.32),(18.337,-5.57)]):
        w.cameras.append(H.view(8325+j,(x,.503,z+1.603),(x-5.,.023,z+3.),71))
def main():
    w=Repair('EmbankmentStair','charing')
    w.p.credit=REFS+[REF[0]]
    clear(w);run(w,STAIR);divider(w);deck(w);bank(w);views(w)
    w.p.notes+=['Forty-tread crossing with three rest platforms, stainless nosing, glass cheeks, lighting in the landings, a longitudinal middle rail offset from both protected auto routes and an independent lift at the north end.']
    for arg in sys.argv[1:]:import_module(arg).build(w)
    w.save('NorthBank')
if __name__=='__main__':main()
