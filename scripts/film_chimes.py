"""Independent changing meshes for the alpine clock in Swiss Court.
Time-of-day, actor location, clock drive, travel and timing remain native.
Non-moving parts use their original world-space centre."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_cantons import *
from film_zone import LAYER,walls,domain,permitted
from carillon import PHOTOS,cow,person
from math import atan2
from shapely.geometry import Point
def jacket(m,k,scale):
    with basis(m,scale=(scale,)*3):
        c=W if k%2 else R
        # Layered collars, piping, buttons and working clothes.
        for s in [-1,1]:
            m.tube((.039*s,-.051,.737),(.103*s,-.053,.651),.021,c,9,.006)
            m.tube((.094*s,-.059,.677),(.052*s,-.082,.458),.012,'Teak',7)
            for j in range(5):
                sphere(m,.028*s,-.087,.488+j*.037,.007,.011,.008,'Old gilt',7,5)
            sphere(m,s*.084,-.003,.831,.019,.013,.026,'Skin 1',9,6)
            m.tube((s*.014,-.079,.868),(s*.052,-.076,.873),.004,'Roast',5)
            m.band(s*.063,-.003,.102,.046,.059,'Vellum',9,.043)
        m.box((.0,-.107,.446),(.075,.016,.044),Y,.005)
        m.box((.0,-.118,.446),(.048,.009,.026),INK,.004)
        m.band(.0,.0,.933,.086,.032,R if k%2 else 'English green',18,.079)
        m.tube((.073,-.012,.919),(.119,-.016,.997),.017,PAPER,6,.002)
        if k%2:
            with basis(m,.0,-.136,.512):
                m.box((0.,.0,.0),(.221,.067,.111),'Oxford'if 'Oxford'in pk.palette else 'Roast',.008)
                for j in range(11):
                    m.box(((j-5)*.017,-.036,.0),(.008,.009,.102),W if j%3 else K,.001)
                for a in [-1,1]:m.box((a*.116,-.009,.0),(.044,.062,.116),R,.009)
            for j in range(15):
                a=j*2*pi/15.
                m.tube((.171*sin(a),-.171*cos(a),.084),(.118*sin(a),-.118*cos(a),.366),.009,W if j%4 else R,6,.004)
        else:
            # Small carved pail and bail.
            m.band(.166,-.177,.33,.056,.137,'Tangerine',10,.077)
            for up,r in [(.288,.062),(.378,.076)]:m.band(.166,-.177,up,r,.013,BRASS,13)
            m.arc(.166,-.18,.385,.074,.081,0.,pi,.008,'Bronze',13,6)
BRASS='Bell metal'
def livestock(m,k):
    # Mix cattle with smaller white animals, indicated in C192948486.
    scale=.61 if k in (3,6,10)else 1.
    with basis(m,scale=(scale,)*3):
        cow(m,.0,.0,0.,0.,2 if scale<1. else k)
        with basis(m,scale=(.796,)*3):
            for s in (-1,1):
                sphere(m,.36,s*.106,.527,.044,.033,.018,'Roast' if scale==1. else 'Vellum',9,5)
                sphere(m,.508,s*.063,.438,.012,.011,.014,INK,8,4)
                if scale==1.:
                    sphere(m,-.108,.134*s,.384,.08,.029,.082,PAPER,11,6)
                    sphere(m,.037,.136*s,.369,.058,.027,.053,'Old oak',9,6)
                    sphere(m,-.198,.104*s,.411,.044,.029,.049,PAPER,9,6)
                else:
                    m.tube((.359,s*.065,.543),(.291,.107*s,.648),.017,STEEL,8,.003)
                m.tube((.291,.105*s,.503),(.279,s*.088,.337),.019,'West End door red',7)
                for x in [-.219,.216]:
                    m.band(x,s*.104,.086,.031,.071,PAPER,8,.035)
            m.tube((-.294,.0,.387),(-.313,.018,.196),.014,'Roast',7,.012)
            sphere(m,-.302,.018,.16,.014,.019,.061,INK,8,5)
            m.band(.284,.0,.294,.036,.077,'Old gilt',9,.024)
            m.band(.282,.0,.255,.047,.011,'Bell metal',11)
def procession():
    m=Module()
    m.band(.0,.0,.0,1.221,.041,INK,50)
    m.band(.0,.0,.017,1.241,.029,BRASS,72)
    m.band(.0,.0,.026,1.229,.016,'Old oak',72)
    for i in range(11):
        a=i*2*pi/11.
        with basis(m,1.074*sin(a),-1.074*cos(a),.034,a):
            if i in (0,2,4,7,9):
                person(m,0.,0.,0.,.669,i)
                jacket(m,i,.669)
            else:livestock(m,i)
    return m
def panorama(m):
    # Painted mountain ridge behind the parade at a radius of .79 m.
    # Segment every panel to keep the silhouette attached to the cylinder.
    for j in range(88):
        def pt(i,z):
            a=i*2*pi/88.
            return (.804*sin(a),-.804*cos(a),z)
        def peak(i):return 5.319+.183*abs(sin(.542*i))+.106*(.5+.5*cos(2.34*i))
        a,b=peak(j),peak((j+1)%88)
        for lo,hi,ma in [(.0,.82,'Limestone grey' if j%3 else 'Slate'),(.82,1.,PAPER)]:
            pts=[pt(j,5.023+(a-5.023)*lo),pt(j+1,5.023+(b-5.023)*lo),pt(j+1,5.023+(b-5.023)*hi),pt(j,5.023+(a-5.023)*hi)]
            m.poly(pts,np.array([[0,1,2],[0,2,3]]),ma)
    for j in range(4):
        a=pi*.25+j*pi*.5
        with basis(m,1.104*sin(a),-1.104*cos(a),5.974,a):jacket(m,j,.921)
        with basis(m,ang=pi*j*.5):
            for s in (-1,1):
                for h in [1.069,1.382]:
                    m.tube((s*.118,-.332,h),(s*.118,-.355,h),.007,BRASS,7)
            m.box((0.,-.313,.241),(.46,.047,.392),'PPC dark',.009)
            m.frame(0.,-.34,.24,.436,.373,.017,.031,'Mullion',.003)
            for i in range(7):m.box((.0,-.354,.182+i*.027),(.341,.027,.009),INK,.002)
            for k in range(21):
                u=-.816+k*.082
                m.tube((u,-.911,8.459),(u,-.939,8.459),.012,STEEL,7)
def build():
    q=read(BASE/'Survey/Population.json')
    old={e['part']:e for e in q['instances']if e.get('role')=='swiss'and e.get('part')in (4,5)}
    assert len(old)==2
    org=np.asarray(old[4]['at'][:3][::-1])
    origin=np.array([org[1]*.01,org[2]*.01,org[0]*.01-5.037])
    d=walls()['t'][40432]
    yaw=atan2(*d[::-1])-pi*.5
    assert domain().covers(Point(origin[:2]).buffer(1.72))
    src=[]
    for id in PHOTOS:
        info=read(BASE.parents[1]/('data/evidence/review/C%d.json'%id))
        src.append({k:info.get(k)for k in ('page','author','date','link','license')})
    for link in ['https://www.smithofderby.com/projects/swiss-glockenspiel/','https://www.myswitzerland.com/de/microsites/gb/swiss-anglo-connections/','https://en.wikipedia.org/wiki/Flags_and_arms_of_cantons_of_Switzerland']:
        src.append({'page':link})
    p=Package('Chimes',src);m=Module();panorama(m)
    p.block(m,origin,yaw,'Swiss Court',shadow=False)
    p.notes.append(dict(carvings=11,fixed=4,arms=27,interpretation='Figures, alpine ridge and small shield designs are interpreted. The order on the back is estimated. Swiss clock period, bells, hands and lift timing retained.'))
    p.save()
    out=LAYER/'Chimes.json'
    doc=read(out);edits=[]
    for part,mesh in [(4,procession()),(5,cylinder())]:
        q=mesh.block()
        bound=float(np.linalg.norm(q['p'][:,:2],axis=-1).max())
        assert bound<1.72
        top=float(q['p'][:,2].max())
        if part==4:
            underside=5.037+float(q['p'][:,2].min())
            assert 5.037+top<5.752
        else:
            assert 4.391-.83+top<underside
        mid=pk.binary(q,'Proto',False,False)
        assert mid and not any(pk.dropped.values()),pk.dropped
        doc['meshes'].append(pk.all_meshes[mid])
        edits.append(dict(dial=part,old=old[part]['id'],id=mid,origin=origin.tolist(),radius=bound))
        doc['crosswalk'].append(['Swiss dial '+str(part),mid,'','First / Chimes',old[part]['name'],'first/Chimes.json',0,1])
        print('Swiss',part,mid,round(bound,3),len(q['f']))
    doc['swissOverlays']=edits
    pk.write(out,doc)
if __name__=='__main__':build()
