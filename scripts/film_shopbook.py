"""Interface for fitting the existing 113 small commercial frontages.
All facade offsets in metres, origin at left jamb. +Y into the establishment.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from film_survey import book,assignments,wallframes,fits,view,csv_view
from film_trade import *
from film_zone import permitted,LAYER
from film_tracklight import spot
from math import hypot,pi,sin,cos,tau
import pack as pk
class Outlet:
    def __init__(self,r):
        self.row=r;self.i=r['seq'];self.wall=int(r['wall'])
        left=float(r['start']);right=float(r['end'])
        self.left=left;self.w=right-left;self.d=float(r['room depth']);self.x=.5*self.w
        self.kind=r['fit-out class'];self.name=r['name displayed']or r['address']or r['location']or 'Unmarked'
        self.desc='%03d | '%self.i+self.name
        self.r=Random(972151+1267*self.i)
        f=wallframes()
        self.a=atan2(*f['t'][self.wall][::-1])
        self.items=[(a,k)for a,k in assignments(r)if left-.001<a[1]<right+.001]
        floor=[a for a,k in self.items if k[0]=='Space']
        assert len(floor)==1
        v=floor[0];self.base=v[2];self.sy=v[6]
        self.p=np.r_[f['p'][self.wall]+left*f['t'][self.wall],self.base]
        self.door=[(a[1],a,k)for a,k in self.parts('Business')]
        self.fascia=next(k[1]for a,k in self.parts('Fascia'))
        assert np.dot(rotate(self.a,'z')[:2,1],f['norm'][self.wall])<-.999
        self.taken=Counter()
    def parts(self,code):
        for a,k in self.items:
            if k[0]==code:
                v=a.copy();v[1]-=self.left;v[2]-=self.base;v[3]=-v[3]
                yield v,k
    def frame(self,m,v):return basis(m,*v[1:4][[0,2,1]],scale=v[4:7])
    def accept(self,p,m,group,cast=False):
        if m.p and fits(m,self.a,self.p):
            p.block(m,self.p,self.a,self.desc,'Street',cast)
            self.taken[group]+=1
            return True
        return False
    def include(self,x,y):
        a=rotate(self.a,'z')[:2,:2]
        return bool(permitted(self.p[:2]+a@np.array([x,y])))
    def shot(self,ident=None,angle=.0,d=4.78,fov=76.,close=False):
        x=self.x if not close else (self.door[0][0] if self.door else self.x)
        if close:d=2.19
        return view(self.p,self.a,(x+angle,-d,1.68),(x,.068,1.273 if close else self.sy*1.75),
                    ident or 1300+self.i,fov)
def outlets():
    for r in book()['shops'][16:]:yield Outlet(r)
def cameras():
    shots=[];near=[]
    for h in outlets():
        d=min(5.12,max(2.74,h.w*.63))
        shots.append(h.shot(angle=h.r.uniform(-.41,.41)*d,d=d,fov=81))
        if h.i in (18,24,25,33,38,39,43,46,51,59,62,67,71,75,79,83,89,95,98,105,107,113,116,119,121,126):near.append(h.shot(1500+h.i,-.48,close=True))
    csv_view(shots,'EveryShop');csv_view(near,'EveryJamb')
    csv_view([s for s in shots if s[1]-1300 in (17,18,19,20,21,25,26,27,29,31,34,35,37,39,42,45,46,49,52,55,56,59,60,61,62,63,64,67,69,71,75,76,79,83,85,89,90,92,93,95,98,104,105,106,110,112,117,119,121,122,124,126,128)],'EveryStreet')
    print('intervals',len(shots),len(near))
if __name__=='__main__':cameras()
