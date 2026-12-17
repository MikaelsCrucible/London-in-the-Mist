"""Pin inserts to the original projected lease lines, also on corner lots.
The general camera case takes the tangent of the measured return, never an
axis-aligned approximation of the lot. This module makes no edits on import."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_add import Package,BASE,read
from craft import *
from mixed_type import print_line,LUT
for face,items in read(BASE.parent/'first/type_extra.json').items():
    for glyph,brief in items.items():LUT[face].setdefault(glyph,brief)
from dataclasses import dataclass
from collections import Counter
from math import atan2
from equipment import sphere
IRON='Tarred iron';INK='Black bronze';OAK='Old oak';C='Civic cream'
MILK='Porcelain';WINE='Bordeaux';GOLD='Old gilt';CLAY='Roast';LEAF='Privet'
STEEL='Nickel';PAPER='Vellum';BONE='Bone china';PAINT='Ivory lacquer'
def catalogue():return read(BASE/'photographed.json')['sites']
@dataclass
class Unit:
    index:int
    row:dict
    def __post_init__(self):
        j=self.row
        self.w=j['end']-j['start'];self.x=self.w*.5
        self.name=j['place']
        self.d=j['depth'];self.t=j['frontLimit'];self.z=j['base']
        self.doors=j['entrances'];self.m=Module()
        self.p=np.array([*j['centreline'],self.z])
        self.a=float(j['bearing'])
        self.r=Random(117869+self.index*733)
    def commit(self,pack):
        pack.block(self.m,self.p,self.a,self.name,'Street',False)
    def frontage(self,index):
        s=self.row['fronts'][index]
        return np.r_[s['o'],self.z],atan2(*s['t'][::-1]),s['l']
    def corner(self,pack,k,detail):
        p,a,w=self.frontage(k)
        m=Module()
        detail(m,w)
        pack.block(m,p,a,self.name,'Street',False)
def shops(first,last):
    sites=catalogue()
    return [Unit(i,sites[i])for i in range(first,last+1)]
def begin(name,homes,links=()):
    sources={}
    for h in homes:
        for id in h.row['photos']:
            fn=BASE.parents[1]/'data/evidence/review'/('C'+str(id)+'.json')
            if not fn.exists():continue
            row=read(fn)
            sources[str(id)]={k:row.get(k)for k in ('page','link','author','date','license')}
    return Package(name,list(sources.values())+[dict(page=url)for url in sorted(set(links)|{a for h in homes for a in h.row['references']})])
def trim_card(m,x,y,z,w,h,c,lines,trim=INK,paper=PAPER,face=1,v=.009):
    # Print on the face of a slightly returned frame. Lines are included only
    # for businesses and menu families identified by the operator.
    m.box((x,y+v,z),(w,v*2,h),paper,.002)
    if trim:
        m.frame(x,y-.002,z,w+.007,h+.007,min(.013,w*.027),.018,trim,.001)
    n=len(lines)
    step=h*.847/n
    for j,line in enumerate(lines):
        font=8 if any(ord(g)>0x2ff for g in line)else face
        print_line(m,line,x,y-.0034,z+step*((n-1)*.5-j),w*.853,step*(.739 if not j else .603),c if j else trim or c,font,46)
def low_vent(m,x,y,z,w,colour=INK):
    m.box((x,y+.007,z),(w,.085,.176),INK,.009)
    for k in range(8):m.box((x,y-.046,z+.019*(k-3.5)),(w-.026,.023,.012),colour,rot=rotate(.387,'x'))
    for xx in [-w*.44,0.,w*.44]:m.box((x+xx,y-.06,z),(.009,.017,.155),colour,.002)
def catch(m,x,y,z,shade=STEEL):
    m.box((x,y,z),(.083,.084,.147),shade,.007)
    m.box((x,y-.046,z+.011),(.04,.012,.05),INK,.004)
    m.tube((x,y-.038,z-.042),(x,y-.069,z-.042),.013,shade,10)
def entry(m,x,metal=STEEL,d=.925,at=.0):
    # Mat and brushed aluminium runners sit within the existing door recess.
    m.box((x,at-.027,.087),(d-.072,.263,.012),IRON,.003)
    for j in range(8):
        m.box((x,at+.084-.032*j,.095),(d-.11,.012,.006),INK if j%3 else metal,.001)
    for s in [-1,1]:
        xx=x+s*(d*.5+.044)
        m.box((xx,at-.168,.224),(.077,.059,.331),metal,.006)
        for z in [.095,.368]:
            m.tube((xx,at-.193,z),(xx,at-.202,z),.008,INK,7)
            m.box((xx,at-.204,z),(.011,.004,.002),metal)
    catch(m,x+d*.5+.043,at-.169,1.316,metal)
def filigree(m,x,y,z,metal=GOLD,height=.563):
    for j in (-1,1):
        u=x+.05*j
        m.tube((u,y,z-height*.5),(u,y,z+height*.5),.009,metal,7)
    for j in range(-2,3):
        m.tube((x-.046,y,z+j*.104),(x,y,z+j*.104+.044),.006,metal,5)
        m.tube((x+.046,y,z+j*.104),(x,y,z+j*.104+.044),.006,metal,5)
    for j in (-1,1):m.band(x,y,z+j*.278,.021,.047,metal,7,.012)
def lightbox(m,x,y,z,w,h,letters,ink=INK,back='Lamp globe',frame=INK):
    m.box((x,y+.035,z),(w,.07,h),back,.006)
    m.frame(x,y-.011,z,w,h,.021,.082,frame,.005)
    print_line(m,letters,x,y-.01,z,w*.816,h*.47,ink,1,53)
def price(m,x,y,z,w,phrase,ma=IRON):
    m.box((x,y+.012,z),(w,.023,.073),C,.002)
    print_line(m,phrase,x,y-.004,z,w*.91,.037,ma,1,48)
def cord(m,a,b,r,c):
    m.tube(a,b,r,c,6)
