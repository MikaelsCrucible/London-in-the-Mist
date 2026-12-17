import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Small independent correction for two foreground tree wells and two oak seats.
Screened against neighbourhood kerbs, routes and camera lines. No additional user installs."""
from streets import Collection,transform
from canopy import cluster
from seats import slats,chair
from groundplan import sample,centreline
from ornament import *
import shapely as sh

def well(i):
    # Radial slotted ductile iron grilles on cast frames. Dipped centre, interrupted expansion slots.
    m=Surface()
    r=Random(133+i)
    J='Tarred iron';E='Black bronze';G='Limestone grey'
    with m.coat('524439'):m.band(0.,0.,-.011,.907,.043,'Granite',40)
    for j in range(4):
        with basis(m,0,0,0,j*pi*.5):
            m.box((0.,.912,-.021),(1.927,.108,.08),G,.006,shade=.017)
            m.box((0.,.853,.005),(1.693,.038,.034),E,.004)
            m.box((0.,.845,.009),(.023,.082,.021),J)
            for s in (-1.,1.):
                m.band(s*.754,.838,.024,.016,.006,E,7)
                for k in range(5):
                    u=.344+k*.104
                    y=sqrt(max(.0,.847**2-u*u))
                    m.box((s*u,(y+.85)*.5,.01),(.089,.85-y,.02),J,.004)
    for j in range(72):
        with basis(m,0,0,0,j*tau/72):
            m.box((0,.665,.012),(.029,.352,.021),J,.003)
            if j%18==0:m.box((0,.659,.006),(.057,.428,.02),E)
    for s in (.48,.508,.63,.73,.836):
        lathe(m,0,0,[(s-.009,.007),(s-.009,.024),(s+.009,.024),(s+.009,.007)],E,54)
    # Handfuls of individual autumn leaves around the centre ring.
    for j in range(17):
        a=r.uniform(0,tau);w=r.uniform(.3,.83)
        with basis(m,w*cos(a),w*sin(a),.027,r.uniform(0,tau)):
            m.poly([(-.02,.039,0.),(-.03,.009,.002),(0,-.053,.007),(.03,.005,0.),(.021,.028,.006),(0,.043,.01),(0,0.,.005)],np.array([(6,j,(j+1)%6) for j in range(6)],'i'),'Old oak' if j%3 else 'Teak',r.uniform(.0,.166))
    return m

def build():
    p=Collection('WestGarden',['Original project plane trees using registered Blender wind fields. Scaled at two gaps on Whitehall. Approximate positions, no invented tree inventory numbers.'])
    for i,(x,y,s,t,rot)in enumerate([(-332.78,-32.86,1.101,1.14,-1.671),(-330.7,-54.71,.924,1.062,.571)]):
        assert sample([x,y])==5 and sh.distance(centreline(),sh.Point(x,y))>2.31
        h=Facing('Plane '+str(i),[x,y,float(sample([x,y],'height'))],rot)
        k=[2,4][i]
        # Reuse the binary of the original crown when available.
        b=pk.prep(pk.fields[f'Platanus {k} • LOD 0'],False)
        v=b['p'][b['f']];good=np.sum(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])**2,axis=1)>1.e-20
        if not good.all():b=pk.choose(b,np.where(good)[0],np.zeros(3))
        p.add(h.name,b,'Foliage')
        p.add(h.name+' May',cluster(k,0),'Foliage')
        m=Module();m.band(0,0,1.342,.297,2.857,'Granite',8,.184)
        p.add(h.name+' collision',m,'Walk')
        assert p.fit_all([h.name,h.name+' May',h.name+' collision'],transform(h,(s,.965*s,t)))
        p.add(h.name+' well',well(i),'Street')
        p.place(h.name+' well',transform(h.child('Cover',angle=.064-rot)))
    p.add('Backed garden seat',slats.finish(chair('oak'),'oak'),'Street')
    m=Module();m.box((0,0,.193),(1.859,.484,.455),'Granite')
    m.box((0,.261,.663),(1.845,.079,.587),'Granite')
    p.add('Seat volume',m,'Walk')
    for x,y in [(-331.114,-26.687),(-328.91,-50.577)]:
        assert sample([x,y])==5 and sh.distance(centreline(),sh.Point(x,y))>2.11
        h=Facing('Whitehall oak',[x,y,float(sample([x,y],'height'))],.06-pi/2)
        assert p.fit_all(['Backed garden seat','Seat volume'],transform(h))
    p.notes.append('Tree wells and seats have separate walk volumes. Locations inferred to match street elevation and spacing.')
    p.write()
if __name__=='__main__':build()
