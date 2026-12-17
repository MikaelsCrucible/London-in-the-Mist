import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Visible and moving parts of public thresholds. Local +Y is the interior.
Signed height and setback are measured relative to the original room, not a common street level."""
from outlets import *
from kit import *
from moving import MotionPack
from film_courts import collision
from exterior import Surface
from streets import transform
from dataclasses import dataclass
from math import ceil
@dataclass
class Entry:
    s:Shop
    level:float
    y:float
    head:float
    outside:float
    mode:str
    surround:str
    metal:str
    @property
    def o(self):return self.s.opening
    @property
    def h(self):return self.s.door
    @property
    def i(self):return self.s.idx
    @property
    def frame(self):return self.h.child(self.s.name,0,self.y,self.level,w=self.o)
    @property
    def r(self):return self.o*.5
    @property
    def approach(self):return self.y-.206-.271*max(0,ceil((self.level-self.outside)/.181)-1)
    @property
    def inside(self):return self.s.depth-self.y
    @property
    def commercial(self):return self.i not in (14,19)
    def encode(self):
        return dict(id=self.i,name=self.s.name,category=self.s.title,at=transform(self.frame),width=round(100.*self.o,3),height=self.head*100,
            run=100*self.inside,action=self.mode,street=self.outside*100-self.level*100)
def profiles():
    for s in green_shops():
        i=s.idx
        if i<6:
            v=(.076,.081,2.258,0.,'slide' if i in (0,1,3)else 'swing',['Steel','Black bronze','Steel','Tarred iron','Nickel','Steel'][i],'Nickel')
        elif i<12:
            v=(.133,.031,2.447,.011,'swing' if i!=8 else 'slide','Black bronze','Nickel')
        elif i<14:v=(.101,.042,2.369,0.,'swing','Tarred iron','Nickel')
        elif i==14:v=(.128,-.136,2.254,-.034,'single','English green','Old gilt')
        elif i==15:v=(.093,-.008,2.328,0.,'swing','Tarred iron','Steel')
        elif i==16:v=(.056,-.023,2.549,-.556,'swing','Black bronze','Old gilt')
        elif i==17:v=(.218,.132,2.491,.018,'swing','Walnut','Old gilt')
        elif i==18:v=(.063,.317,2.528,-.069,'slide','Black bronze','Old gilt')
        else:v=(.12,.122,2.491,-.625,'single','Walnut','Old gilt')
        yield Entry(s,*v)
def threshold(e,p,stone):
    """Shallow steps overlap sufficiently to preserve contact as the player changes mesh tiles."""
    m=Surface();nav=Module();w=e.o;R=e.r
    metal=e.metal;frame=e.surround;z=e.level;t=e.head
    base=e.outside
    count=max(1,ceil((z-base)/.181))
    for j in range(count):
        y=e.approach+.271*j
        dy=.274 if j<count-1 else .749
        lift=(z-base)*(j+1)/count
        wt=w+.188+.039*(count-j)
        pos=(0.,y+dy*.5,base+(lift-.057)*.5)
        size=(wt,dy,lift+.057)
        m.box(pos,size,stone,.004)
        nav.box(pos,size,stone)
        m.box((0.,y+.022,base+lift-.005),(wt+.006,.049,.021),metal if count==1 else 'Dressed',.004)
        for delta in (.064,.079,.094):
            m.box((0.,y+delta,base+lift+.001),(wt-.095,.005,.0025),'Tarred iron')
    for s in (-1,1):
        x=(R+.029)*s
        # Return casing through the full depth of the original door opening.
        m.box((x,e.y+.049,z+t*.5),(.076,.274,t+.124),frame,.007)
        m.box((x,e.y-.108,z+t*.5),(.098,.041,t+.109),frame,.008)
        m.box((x-.033*s,e.y-.131,z+t*.5),(.011,.011,t+.054),metal,.003)
        m.box((x,e.y-.091,z+.106),(.127,.128,.224),metal,.005)
        nav.box((s*(R+.078),e.y+.012,z+t*.5),(.158,.366,t+.147),frame)
    m.box((0.,e.y+.027,z+t+.057),(w+.241,.307,.137),frame,.009)
    m.box((0.,e.y-.126,z+t+.014),(w+.154,.019,.016),metal,.003)
    nav.box((0.,e.y+.077,z+t+.129),(w+.169,.359,.25),frame)
    if e.mode=='slide':
        m.box((0.,e.y-.007,z+t-.041),(w+.051,.182,.081),'Black bronze',.013)
        m.box((0.,e.y-.127,z+t+.028),(.184,.081,.076),'Rubber',.019)
        m.box((0.,e.y-.169,z+t+.039),(.038,.008,.01),'Clover',.002)
        m.box((0.,e.y-.005,z+.003),(w+.024,.108,.011),'Steel band',.002)
    # Insert coir runner and narrow contrasting edge. Mat has a flush, non-blocking lip.
    mat=min(1.729,w-.124)
    m.box((0.,e.y+.637,z+.008),(mat,.887,.016),'Rubber',.004)
    for j in range(19):
        m.box((0.,e.y+.244+j*.043,z+.017),(mat-.063,.028,.009),'Rattan'if e.i>=16 else 'Dull lead',.002)
    e.h.add(p,m,'Street')
    collision(p,nav,e.h.p,e.h.a,e.s.name)
def leaf(e,side):
    m=Surface()
    width=e.o if e.mode=='single' else e.r
    x=-width*side*.5
    frame=e.surround;metal=e.metal
    high=e.head-.018-(.082 if e.mode=='slide' else 0.)
    stile=.079 if e.i in (14,16,17,19)else .045
    w=width-.018
    rim(m,x,0,high*.5,w,high,stile,.067,frame)
    shoe=.766 if e.i in (14,16,17,19)else .172
    m.box((x,.0,shoe*.5),(w-stile*1.72,.048,shoe),frame,.006)
    if shoe>.45:
        for n in (-1,1):
            u=x+width*.202*n
            rim(m,u,-.027,shoe*.5,width*.355,shoe-.135,.027,.027,frame)
            m.box((u,-.031,shoe*.5),(width*.264,.019,shoe-.242),frame,.006)
    m.box((x,-.027,.088),(w-.104,.021,.128),metal,.004)
    m.box((x,.024,.088),(w-.104,.018,.128),metal,.004)
    m.box((x,0.,shoe-.012),(w,.077,.041),metal,.005)
    pane(m,x,0,(high-stile+shoe)*.5,w-1.7*stile,high-stile-shoe+.004)
    if e.i in (14,16,17,19):
        fan=high-.439
        m.box((x,0,fan),(w-.064,.069,.062),frame,.005)
        for j in (-1,0,1):
            m.box((x+.215*width*j,.002,(high+fan)*.5),(.017,.041,high-fan),metal,.004)
        if e.i==19:
            for j in range(35):
                m.box((x,.01,.823+j*.032),(w-stile*2,.006,.021),'Vellum')
        elif e.i==14:
            m.box((x,0,(shoe+fan)*.5),(.037,.046,fan-shoe),frame,.002)
            m.box((x,0,(shoe+fan)*.5),(w,.046,.035),frame,.002)
        else:
            # Brass lower glazing bars and leaded fanlights.
            for j in (-1,1):
                m.box((x+j*.189*width,.0,1.178),(.017,.018,.763),metal,.003)
            m.box((x,.0,1.554),(w,.019,.017),metal,.002)
    else:
        for z in (.922,1.465):
            for j in range(8):
                u=x+(j-3.5)*(width-.14)/8
                m.box((u,0,z),(.033,.009,.024),'Ivory',.002)
    if e.mode!='slide':
        u=-side*(width-.128)
        for n in (-1,1):
            z=.999
            m.band(u,n*.103,z,.015,.463,metal,12)
            for a in (z-.181,z+.181):
                m.tube((u,n*.024,a),(u,n*.103,a),.014,metal,10)
                m.tube((u,n*.025,a),(u,n*.048,a),.027,frame,12)
        m.box((x,.063,high-.084),(.26,.08,.091),metal,.009)
        for z in [.189,high*.48,high-.197]:
            m.band(0.,.011,z,.019,.132,metal,9)
        if width>.734:
            m.box((x,-.011,1.352),(.194,.034,.082),frame,.005)
            words(m,'PUSH',x,-.031,1.352,.129,.032,'Ivory')
            with basis(m,x,.012,1.352,pi):
                words(m,'PULL',0,-.017,.0,.122,.032,'Ivory')
    return m
def shutters(pack,e):
    for side in ([-1]if e.mode=='single'else [-1,1]):
        key=e.s.name+(' left' if side<0 else ' right')
        pack.define(key,leaf(e,side))
        t=e.frame.child(e.s.name,e.r*side,0,.012)
        pack.place(key,t,800+2*e.i+(1 if side>0 else 0),177,pivot=e.frame.p)
def moving_doors():
    v=MotionPack('Portals',['Green public entrances. Widths and anchor frames from the stage survey. Hinge and slider movement authored for play.'])
    for e in profiles():shutters(v,e)
    v.notes.append('19 shopfronts or period premises plus Derby Gate lobby. Interactive clearances are playable approximations.')
    v.write()
    f=LAYER/'Portals.json'
    from directory import add_directory
    data=read(f);data['premises']=add_directory([e.encode() for e in profiles()])
    pk.write(f,data)
    print(len(data['premises']),len(v.protos),len(data['live']))
if __name__=='__main__':moving_doors()
