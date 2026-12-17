"""Shop-specific relief prints, menu frames and joinery for the inner face of existing walls.
All graphics made with local lines, cut paper and live type. No outside image textures.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_shopbook import *
from film_fixtures import MODERN,FOOD
from film_survey import certified
import math
NAVY='Marine';RED='Lantern red';GREEN='Spruce';CHALK='Civic cream'
PALETTES=[(PAPER,NAVY,'Tarnished copper',GOLD),(INK,PAPER,'Clover','Sill chalk'),(PAPER,'Bordeaux','Teal','Dressed'),('Linen',GREEN,WINE,'Old gilt'),(NAVY,CHALK,'Seville','Verdigris'),('Black bronze','Rattan','Claret',PAPER),(CHALK,'Royal blue','Cayenne','Corn'),('Oak','Black bronze','Verde','Vellum')]
class Print:
    def __init__(self,m,index,r):
        self.m=m;self.paper,self.pen,self.a,self.b=PALETTES[index%len(PALETTES)]
        self.r=r
        self.std=.022
    def box(self,x,z,w,h,c=None,l=1,ang=0.):
        self.m.box((x,-self.std-l*.00187,z),(w,.003,h),c or self.pen,rot=rotate(ang,'y') if ang else None)
    def mark(self,x,z,rad,c=None,l=1,n=20):
        d=-self.std-l*.00187
        self.m.tube((x,d+.0016,z),(x,d-.0013,z),rad,c or self.pen,n)
    def ink(self,a,b,w,c=None,l=2):
        x,z=a;u,v=b
        self.box((x+u)*.5,(z+v)*.5,hypot(x-u,z-v)+w*.321,w,c,l,atan2(z-v,u-x))
    def type(self,s,x,z,w,h,c=None,font=1):
        print_line(self.m,s,x,-.047,z,w,h,c or self.pen,font,26)
    def slim(self,x,z,w,s,ma,l=2):
        self.box(x,z,w,s,ma,l)
    def landscape(self,tall=False):
        # A silhouette cut from overlapping bands, with a space left for the sky.
        self.mark(.134,.182,.099,self.b)
        for j in range(3):
            last=(-.243,.08)
            for i in range(1,12):
                x=-.243+i*.0442
                z=(.163-j*.081)+self.r.uniform(-.047,.062)
                if i>6:z-=.062
                l=1+j*2;c=[self.a,self.b,self.pen][j]
                h=min(last[1],z)+.149
                self.box(x-.022,.5*h-.149,.046,h,c,l+1)
                self.ink(last,(x,z),.038,c,l+1);last=x,z
        for i in range(6):
            self.box(self.r.uniform(-.11,.11),-.17-.012*i,self.r.uniform(.052,.263),.004,self.a,3)
        for x in [-.141,-.069,.168]:
            self.ink((x,.242),(x+.031,.218),.007,self.pen,6)
            self.ink((x+.031,.218),(x+.056,.244),.006,self.pen,6)
    def city(self):
        self.mark(-.101,.157,.109,self.a)
        for i in range(11):
            x=(i-5)*.044
            ht=self.r.uniform(.073,.174)
            self.box(x,ht/2-.172,.046,ht,self.pen,2)
            if i%3==1:self.box(x,ht-.168,.032,.055,self.pen,2)
            if i%2:
                for j in range(3):self.box(x,-.121+.025*j,.011,.013,self.paper,3)
        for s in range(3):
            self.box(-.189+.179*s,-.21,.12,.012,self.a,2)
        x=.078
        self.box(x,.068,.082,.352,self.pen,4)
        self.box(x,.21,.096,.097,self.pen,4)
        self.mark(x,.205,.035,self.paper,5)
        self.ink((x,.21),(x,.233),.004,self.pen,7)
        self.ink((x,.21),(x+.018,.21),.004,self.pen,7)
        for j in range(7):self.box(x,.262+.012*j,.079-.011*j,.013,self.pen,4)
        self.box(x,.34,.006,.033,self.pen,5)
        for s in (-1,0,1):self.box(x+s*.02,.058,.006,.152,self.b,6)
    def sail(self):
        self.mark(.112,.173,.124,self.a)
        self.box(-.032,.064,.011,.471)
        for i in range(10):
            w=.013+i*.017
            self.box(-.024+w*.5,.244-i*.035,w,.036,self.pen,2)
            self.box(-.042-w*.416,.196-i*.031,w*.831,.032,self.b,3)
        for i in range(5):self.box(-.024,-.12-.012*i,.446-i*.03,.014,self.pen,4)
        for i in range(6):self.box(self.r.uniform(-.09,.09),-.214-.015*i,self.r.uniform(.061,.291),.009,self.a,3)
    def cup(self):
        self.mark(.121,.031,.087,self.pen,2)
        self.mark(.122,.031,.06,self.paper,3)
        self.mark(-.042,.053,.139,self.pen,4)
        self.box(-.044,.164,.292,.163,self.paper,5)
        self.box(-.044,.054,.29,.032,self.b,6)
        self.box(-.021,-.107,.337,.011,self.a,4)
        for i in range(3):
            x=(i-1)*.063-.036
            self.ink((x,.139),(x+.021,.193),.009,self.a,6)
            self.ink((x+.021,.193),(x,.252),.009,self.a,6)
        self.type('COFFEE',0.,-.217,.394,.062)
    def menu(self,tag):
        self.type(tag,0.,.251,.431,.076)
        self.box(0.,.185,.448,.004,self.b)
        self.box(0.,.17,.259,.005,self.a)
        for j in range(3):
            z=.119-j*.155
            self.box(0.,z,.112,.018,self.a)
            for k in range(3):
                self.box(0.,z-.036-.021*k,self.r.uniform(.176,.397),.005,self.pen)
            self.mark(0.,z-.101,.008,self.b,1,8)
    def lantern(self):
        self.mark(.045,.086,.156,self.a)
        for s in (-1,1):
            for j in range(3):
                x=.045+(j+1)*s*.035
                self.box(x,.083,.007,.258-.023*j,self.pen,2)
        for z in [-.084,.25]:self.box(.045,z,.112,.041,self.pen,3)
        self.box(.045,.279,.008,.044,self.pen,3)
        for i in range(5):self.box(.045+(i-2)*.013,-.163,.007,.127,self.a,2)
        for j in range(3):
            self.box(-.195,.186-j*.119,.065,.064,self.b,3,pi/4)
    def abstract(self):
        self.mark(.062,.124,.147,self.a)
        self.mark(.062,.124,.113,self.paper,3)
        self.box(-.078,-.017,.105,.459,self.pen,4,.49)
        self.box(.096,-.154,.239,.096,self.b,3)
        for j in range(6):self.box(-.16+j*.044,-.207,.012,.093,self.a,4)
    def show(self,theme,title):
        m=self.m
        m.box((0,.003,0),(.634,.033,.809),self.pen,.008)
        m.box((0,-.015,0),(.599,.014,.776),self.paper,.004)
        if theme=='skyline':self.city()
        elif theme=='cup':self.cup()
        elif theme=='sail':self.sail()
        elif theme=='mountains':self.landscape()
        elif theme=='lantern':self.lantern()
        elif theme=='menu':self.menu(title);title=''
        else:self.abstract()
        if title and theme not in ('cup','sail'):self.type(title,0.,-.299,.411,.042)
        for s in (-1,1):
            self.box(s*.291,0.,.004,.755,self.pen,2)
            self.box(.0,s*.372,.579,.004,self.pen,2)
def motifs(h):
    key=h.kind;n=h.i
    if key in ('gift','pub','bar','wine'):return ['skyline','sail','abstract','mountains'],['LONDON','THAMES','WEST END']
    if key in ('coffee','cafe','bakery','cocoa','confectionery'):return ['cup','menu','abstract','sail'],['BAKERY','PASTRY']if key=='bakery'else['COFFEE','MENU']
    if n in (35,37,38,54,56,57,61,62,63,64,65,66,75,76,79,81,84,86,87,112,113,115,118,122,123)or key in ('sushi','wok','noodles'):
        return ['mountains','lantern','menu','abstract'],['MENU','TEA','KITCHEN']
    if key in FOOD:return ['menu','abstract','mountains','sail'],['MENU','KITCHEN','LONDON']
    return ['abstract','sail','mountains','skyline'],['','LONDON','']
def interior(p,h,stats):
    a,k=next(h.parts('Space'))
    typ=k[1];art,titles=motifs(h);r=h.r
    r.shuffle(art);j=0
    for sg in (-1,1):
        for yi in [.578,2.431]:
            m=Module()
            with h.frame(m,a):
                x=2.132 if typ in('oak','timber','brasserie')else 2.19
                with basis(m,x*sg,yi,1.847,-sg*pi/2):
                    deck=Print(m,h.i*3+(0 if j%2 else 5),r)
                    title=titles[j%len(titles)]
                    if art[j]=='menu':title='MENU'
                    deck.show(art[j],title)
                    # Rolled metal picture rail.
                    m.box((0.,.003,.426),(.789,.052,.026),GOLD if h.kind in ('pub','bar')else OAK,.003)
                    for s in (-1,1):
                        m.band(s*.299,-.011,.414,.013,.063,GOLD,6)
            if h.accept(p,m,'prints'):stats[art[j]]+=1
            j+=1
def build():
    p=Package('Prints',['Decorative artwork generated for the game, independent of the tenant record.'])
    stats=Counter();t=[]
    for h in outlets():
        interior(p,h,stats)
        if h.taken:t.append([h.i,h.taken['prints']])
    print('Reframed',len(t),dict(stats))
    p.notes.append(dict(parts=dict(stats),sites=t,distinction='Decor, not sourced images of interiors. Original occupants and storefront layouts are retained.'))
    p.save()
if __name__=='__main__':build()
