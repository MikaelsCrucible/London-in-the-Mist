"""South Bank and Westminster. Survey metres, OS east / north / AOD.
The City_30 layer stays read-only. Import this module before fittings."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
os.environ['OPENBLAS_NUM_THREADS']='1'
import film_zone as z
@z.lru_cache(None)
def green_domain():
    routes=z.read(z.ROOT/'build/waterloo/Survey/Survey.json')['routes']
    assert len(routes)==14
    shape=z.sh.union_all(z.sh.buffer([z.sh.LineString(z.np.asarray(r['waypoints'])[:,[2,1]]*.01)for r in routes],48.,quad_segs=6))
    z.sh.prepare(shape)
    assert 342290<shape.area<342293,shape.area
    return shape
z.domain=green_domain
z.LAYER=z.ROOT/'build/green/parts'
z.LAYER.mkdir(parents=True,exist_ok=True)
from film_zone import *
from film_shopbook import *
from film_survey import view,csv_view
from dataclasses import dataclass
from random import Random
from math import sin,cos,atan2,pi,tau,radians,sqrt
from film_tracklight import spot
import pack as pk
FROZEN=ROOT/'build/waterloo'
@dataclass
class Facing:
    name:str
    p:object
    a:float
    w:float=0
    def __post_init__(self):
        self.p=np.array(self.p,dtype='d')
    def world(self,x=0.,y=0.,z=0.):
        return self.p+rotate(self.a,'z')@np.array([x,y,z])
    def local(self,v):
        return (v-self.p)@rotate(self.a,'z')
    def child(self,name,x=0.,y=0.,z=0.,angle=0.,w=0.):
        return Facing(name,self.world(x,y,z),self.a+angle,w)
    def view(self,i,eye,to=(0,0,1.55),fov=72.,weather=1):
        return view(self.p,self.a,eye,to,i,fov,weather)
    def add(self,p,m,tier='Street',shadow=True):
        p.block(m,self.p,self.a,self.name,tier,shadow)
def within(h,pts):
    return permitted(np.array([h.world(*pt)[:2]for pt in pts])).all()
def limits(h):
    return round(float(sh.distance(sh.Point(h.p[:2]),domain().boundary)),2)
RFA=atan2(211.783-275.277,243.688-284.83)
HALL=Facing('Festival Hall',[284.83,275.277,0],RFA)
terrace=[HALL.child(n,(l+r)*.5,-16.68,4.035,w=r-l)for l,r,n in [
 (-7.83,11.921,'giraffe'),(17.215,28.712,'La Gamba'),(28.812,45.791,'Pret Southbank'),
 (45.915,57.95,'Riverside Kitchen'),(63.009,75.126,'Strada'),(75.21,81.32,'wagamama')]]
DERBY=Facing('Derby Gate shop',[-320.593,-209.934,5.12],-1.598).child('Derby Gate',-8.301,.011,w=10.939)
CASTLE=Facing('PS Tattershall Castle',[-101.29,65.77,1.22],-1.7102)
TICKET=Facing('River ticket kiosk',[102.797,-170.862,5.108],-.09185)

COUNTY=Facing('County Hall',[105.,-313.5,5.1],-.1042)
RECEPTION=COUNTY.child('County Hall Reception',-1.926,35.521,angle=-pi/2,w=8.24)
HATCH=COUNTY.child('County Hall Tickets',-9.59+1.068,112.455,angle=-pi/2,w=18.876)
def foyers():
    for j in [124,125,126]:
        h=Outlet(book()['shops'][j])
        yield Facing('Walk '+str(j),h.p,h.a).child('Foyer '+str(j),h.w*.5,0,0,w=h.w)
def ramps():
    for j,x,y in [(-1,-128.581,82.5),(1,-131.216,62.859)]:
        p=np.array((x-.146,y,5.212))
        q=CASTLE.world(-12.26 if j<0 else 7.54,-7.619,3.67)-p
        yield Facing('Gangway '+str(j),p,atan2(-q[0],q[1]),2.595),np.linalg.norm(q[:2]),q[2]
