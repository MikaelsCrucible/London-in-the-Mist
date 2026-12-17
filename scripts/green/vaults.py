import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""First return, approach to Waterloo. Fittings never touch track or rungs.
Only the plane tree that broke through the second window needs moving. Its
mesh, individual sprays, proxy and root guard are preserved together."""
from edgestock import *
from handwork import Repair
from groundplan import woods
from importlib import import_module
from scalpel import position
from ironbridge import J
SOURCE=["https://www.google.com/maps/@51.5052514,-0.1184819,10a,75y,66.65h,90t/data=!3m7!1e1!3m5!1sNY5EZNMcozFIYzkRfMFuzw!2e0","https://www.google.com/maps/@51.5051089,-0.1185172,7a,75y,282.49h,90t/data=!3m7!1e1!3m5!1s8qWS4neL98wb9YYQ2ppptw!2e0","https://www.google.com/maps/@51.5051089,-0.1185172,7a,75y,19.98h,90t/data=!3m7!1e1!3m5!1s8qWS4neL98wb9YYQ2ppptw!2e0"]
def shift(w):
    n=242;e=J.local(woods()[n])
    assert np.linalg.norm(e[:2]-[363.72,9.18])<.02
    at=np.array([360.744,6.186,e[2]])
    delta=J.world(*at)-J.world(*e)
    count=0
    for rec,d,a,ii in w.each(J,e+[-5.,-5.,-.23],e+[5.,5.,12.],{'Foliage','Detail'}):
        if rec[4][2:8] not in {'9cd72a','d55c4c','815023','c4c7d8'}:continue
        actor,tier,j,k,g,proxy,n,t=rec
        if np.linalg.norm(np.array(t[:2])*.01-woods()[242][[1,0]])>.03:continue
        assert permitted(position(t,d['p'])[:,:2]).all()
        dst=[round(t[0]+delta[1]*100,3),round(t[1]+delta[0]*100,3),*t[2:]]
        assert permitted(position(dst,d['p'])[:,:2]).all()
        tag='Plane at approach arch two'
        key=(actor,g,tuple(t))
        record=dict(actor=actor,mesh=g,transform=t,destination=dst,reason=tag)
        if tier=='Foliage':record.update(tree=12249052266)
        w.moves[key]=record;w.n[tag]+=1
        count+=1
    assert count==4,count
    m=Surface();c=Module()
    # Former collision cylinder lies entirely inside the new solid blind bay.
    # A smaller envelope follows the trunk on the open pavement.
    c.band(at[0],at[1],6.617,.297,3.143,D,11)
    with basis(m,at[0],at[1],5.109):
        for i in range(4):
            with basis(m,0.,0.,0.,pi*.5*i):
                m.box((0.,-.787,.0),(1.611,.061,.027),'Granite',.004)
                m.box((.0,-.739,.0),(1.477,.029,.02),S,.003)
                for j in range(30):
                    x=(j-14.5)*.046
                    band(m,x-.016,x+.016,-.618,.0,.212,.019,'Ground • bark')
    w.add(J,m,c)
    w.p.notes.append('Local plane tree 12249052266 intersected the second blind arch. Same instance group translated about 4.2 m beside the pier, clear of the kerb, including the canopy and basal guard. Its previous cylinder is now inside the blind wall.')
def corner(m,r):
    # West return faces the markets. Deliberately butt the downstream stone
    # against the old pier behind the first row of the overhanging girder.
    with basis(m,352.427,8.115,0.,-pi*.5):
        mass(m,-3.482,-.003,.0,5.119,9.487,BRICK,r)
        band(m,-3.54,.07,-.019,5.184,.221,.189,'Granite',.014,.188)
        band(m,-3.537,-.003,-.019,7.542,.218,.174,P,.009,.145)
        for j in range(9):
            x=-.211 if j%2 else -.121
            band(m,x*2,.027,-.046,5.43+j*.442,.121,.191,P,.008,.19)
        cap(m,-3.54,.01,.0,5)
        m.box((-.911,-.069,6.947),(1.101,.069,.604),Z,.011)
        m.box((-.912,-.117,6.941),(1.044,.056,.539),D,.007)
        for j in range(9):m.box((-.911,-.165,6.702+.058*j),(.989,.122,.019),Q,.004,rot=rotate(-.376,'x'))
    m.box((352.832,9.84,7.592),(.773,3.549,5.002),'Brick red',.031)
    # Two wrought brackets for the handrail power loom.
    for z in [7.073,7.349]:
        thread(m,[(352.386,10.487,z),(352.336,8.222,z),(352.387,8.04,z),(352.657,7.979,z),(353.541,7.979,z)],.021,D)
def creeper(m,x,y,z,r):
    # Small mats on the coping. Direction of each leaf follows a hanging stem.
    for i in range(15):
        xx=x+r.uniform(-.426,.426)
        d=r.uniform(.07,.847);a=r.random()*tau
        pt=[(xx+.082*sin(t*4.53+a),y-.06*t,z-d*t+.051*sin(t*6.17))for t in np.linspace(.0,1.,9)]
        thread(m,pt,.0042,'Privet',4)
        for j,p in enumerate(pt):
            for flip in [-1.,1.]:
                L=r.uniform(.041,.132);b=a+2.43*j
                leaf(m,p,(L*flip,-L*.37,-L*.281+.03*sin(b)),(.014,.026,.43*L),r.choice(['Garden shade','Acanthus','Olive','Privet']),.014)
def south(w):
    m=Surface();c=Module();r=Random(664)
    corner(m,r)
    c.box((352.85,9.869,7.612),(.912,3.698,5.088),P)
    for i in range(2):
        x=X+(i+.5)*STEP
        y=8.183+i*.415
        with basis(m,x,0.,0.),basis(c,x,0.,0.):
            m.box((.0,y+.367,7.566),(STEP,.231,4.971),'Stock',.008,shade=.126)
            c.box((.0,y+.681,7.603),(STEP,1.122,5.11),D)
            brow(m,y,r);grille(m,y,r)
            cap(m,-STEP/2,STEP/2,y,2+i)
            for sx in [-2.136,.793,2.857]:creeper(m,sx,y-.412,10.234,r)
    for j in range(3):
        x=X+j*STEP
        y=8.117+max(0,j-1)*.386
        stack(m,x,y,r)
        c.box((x,y+.042,7.612),(1.566,.583,5.168),P)
        if j>0:
            drain(m,c,x+.239,y-.27)
            m.box((x+.412,y+.159,8.613),(.586,.576,1.762),'Stock',.012,shade=.141)
    w.add(J,m,c)
    w.p.notes+=['The two amber blind arches at the head of the bridge use pale opaque glazing, splayed rings of brick, iron mullions, heavy coping, service cables and a dressed red-brick end pier. Images identify features only. Fitting and exact pitches are interpreted.']
    for i,(pos,aim,f)in enumerate([((353.548,-1.229,6.728),(359.466,8.379,7.515),76),((356.528,3.472,6.761),(356.723,8.121,7.468),79),((358.461,6.244,6.725),(360.53,8.069,7.314),73),((367.878,.443,6.731),(362.918,8.711,7.393),78),((350.308,3.533,6.723),(353.331,8.76,7.335),76)]):
        w.cameras.append(J.view(8080+i,pos,aim,f))
def main():
    w=Repair('Vaults','landing')
    w.p.credit=SOURCE.copy()
    shift(w);south(w)
    for k in sys.argv[1:]:import_module(k).build(w)
    w.save('UnderTrack')
if __name__=='__main__':main()
