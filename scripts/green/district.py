import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Small additive bundles for independent parts of the green project. No mutating other survey layers."""
from handwork import *
from importlib import import_module
class Estate:
    def __init__(self,name):
        self.p=Package(name,['Local 25 cm surface survey, selected OSM paths and building outlines. © OpenStreetMap contributors, https://www.openstreetmap.org/copyright'])
        self.cameras=[]
    def add(self,h,m,n=None,tier='Street',shadow=True):
        h.add(self.p,m,tier,shadow)
        if n is not None:collision(self.p,n,h.p,h.a,h.name)
    def save(self,deck):
        self.p.save()
        if self.cameras:csv_view(self.cameras,deck)
        print(deck,len(self.cameras))
def build(name,deck,*jobs):
    assert jobs
    w=Estate(name)
    for job in jobs:
        print(job,flush=True);import_module(job).build(w)
    w.save(deck)
if __name__=="__main__":build(*sys.argv[1:])
