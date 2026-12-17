import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Green ground-floor alterations. Independent jobs share one set of convex cuts.
No changes to the Blender survey, v30 or previously staged mesh buffers.
"""
from parcelcheck import *
from kit import *
from instances import attach
from film_courts import collision
from collections import Counter
from pathlib import Path

SOURCES=[
    'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.502319%2C-0.1196403&heading=132',
    'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5029842%2C-0.119542&heading=84',
    'https://support.londoneye.com/hc/en-us/articles/212636869-Where-is-the-London-Eye-located',
    'In-game return checks Return45B, Cards45B and Inside45B.',
    'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5018189%2C-0.1197357&heading=145',
    'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5020072%2C-0.1197546&heading=69',
    'https://www.visitsealife.com/london/plan-your-visit/before-you-visit/directions-parking/',
    'https://www.shreksadventure.com/london/plan-your-visit/',
    'https://www.thedungeons.com/london/plan-your-visit/information/faqs/',
    'https://www.southbankcentre.co.uk/food-and-drink/restaurants/',
    'https://www.treatsfoods.co.uk/our-stores.html',
    'https://www.foyles.co.uk/shops/london-royal-festival-hall',
    'https://www.lolas.co.uk/pages/store-location/westminster-underground-station'
]
class Repair:
    def __init__(self,name='Handwork',stage='greenlane'):
        self.q=StreetBook(stage);self.p=Package(name,SOURCES.copy());self.c=Slice(self.q)
        self.moves={};self.n=Counter();self.E=list(profiles());self.cameras=[]
    def each(self,h,lo,hi,tiers=None):
        for rec,d,a,ii in field(h,self.q,lo,hi,tiers):
            if (rec[0],rec[4],tuple(rec[-1])) in self.moves:continue
            yield rec,d,a,ii
    def remove(self,rec,reason):
        actor,tier,j,k,g,proxy,n,t=rec
        assert g not in self.c.ops,(g,reason)
        p=position(t,buf(g)['p'])
        assert permitted(p[:,:2]).all(),(g,reason)
        key=(actor,g,tuple(t))
        if key not in self.moves:
            self.moves[key]=dict(actor=actor,mesh=g,transform=t,reason=reason)
            self.n[reason]+=1
    def isolate(self,h,lo,hi,reason,remove=(),clip=(),tiers=None,only=None):
        count=0
        for rec,d,a,ii in self.each(h,lo,hi,tiers):
            g=rec[4];mid=g[2:8]
            if mid in remove:
                self.remove(rec,reason);count+=1
            elif mid in clip or (clip=='all'and refs(self.q)[g]==1):
                assert refs(self.q)[g]==1,(g,refs(self.q)[g])
                self.c.cut(rec,h,lo,hi,reason,only=only);count+=1
        return count
    def add(self,h,m,n=None,tier='Street',shadow=True):
        h.add(self.p,m,tier,shadow)
        if n is not None:collision(self.p,n,h.p,h.a,h.name)
    def save(self,cam='CloseDoors'):
        self.p.notes.append(dict(withdrawn=dict(self.n),stage=self.q.src.name))
        self.p.save()
        self.c.save(self.p.name)
        if self.moves:attach(self.p.name,list(self.moves.values()))
        if self.cameras:csv_view(self.cameras,cam)
        print('verified',self.p.name,len(self.moves),len(self.c.results),len(self.cameras))
def build(names=None):
    from importlib import import_module
    w=Repair()
    for name in names or ["passages","dairy","stationers","estuary","pavilions","glaziers"]:
        print(name,flush=True);import_module(name).build(w)
    w.save()
if __name__=='__main__':build(sys.argv[1:])
