import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Independent landing-layer build, merged on top of the stable base at staging."""
from handwork import *
from importlib import import_module
from ridecheck import DE
def run(names):
    w=Repair('Wake')
    for name in names:
        print(name,flush=True);import_module(name).build(w)
    for i,(p,t,a) in enumerate([
        ((-1.,-40.,1.61),(-.12,-15.,3.36),81),
        ((-1.848,-27.317,1.63),(.711,-18.,2.913),77),
        ((-1.334,-6.391,1.61),(1.318,-22.,3.22),78),
        ((1.782,24.064,1.64),(-.228,8.177,3.175),77),
        ((1.48,19.723,1.691),(-3.3,12.431,3.181),81),
        ((-2.524,4.21,1.603),(2.174,1.09,1.2),78),
        ((-1.22,-18.713,1.637),(1.16,-21.607,1.83),73),
        ((-1.196,-13.241,1.607),(1.187,-10.518,1.372),61),
        ((-1.956,6.141,1.619),(1.711,11.342,1.61),73),
        ((-3.963,-10.788,1.652),(-12.,-10.781,1.754),92),
        ((-29.43,-37.20,1.441),(3.,-9.41,2.845),71),
        ((-24.318,19.81,2.422),(-.694,-18.418,2.614),68),
        ((14.553,29.62,2.1),(-.913,23.291,2.461),78),
        ((27.219,-37.821,2.8),(-1.,-27.317,3.994),76),
        ((3.8,-41.219,1.651),(-1.98,-46.,3.842),83),
        ((-1.722,-18.84,1.77),(.6,-16.,3.71),86)]):
        for sky in ([1,3,5] if i in (1,7,10,12,15)else [1]):
            w.cameras.append(DE.view(7000+i,p,t,a,sky))
    w.save('Landings')
if __name__=='__main__':run(sys.argv[1:] or ['rigging'])
