import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Fixed viewpoints for the Queen's Walk, all coordinates in the game's survey frame."""
from doorframe import profiles
def pavilion(i):
    return COUNTY.child(['Bridgehead','SEA LIFE','North admissions','London Eye end'][i],-1.32 if i in (0,3) else -5.179,[5.89,78.11,148.03,219.58][i],angle=-pi/2,w=12.82)
def run():
    deck=[]
    def eye(h,p,q,w=81,sky=1):deck.append(h.view(6600+len(deck),p,q,w,sky))
    for i in range(4):
        h=pavilion(i)
        eye(h,(.32,-7.13,1.66),(0,0.,2.46),85)
        eye(h,(-5.497,-5.55,1.61),(1.539,-.25,2.411),79)
        eye(h,(4.792,-3.769,1.667),(-1.581,-.92,2.021),86)
        eye(h,(-.863,-3.489,1.644),(.183,-.167,2.034),85)
    for v in (18.,35.,59.,94.,112.,131.,166.,184.,207.):
        h=COUNTY.child('Riverside',0,v,angle=-pi/2)
        eye(h,(-6.377,-13.522,1.648),(3.816,-.697,2.54))
    eye(COUNTY,(-10.18,86.936,1.676),(-5.179,78.474,2.594),82)
    eye(COUNTY,(-11.723,96.24,1.66),(-11.749,78.12,1.82),89)
    eye(COUNTY,(-13.8,107.3,1.66),(-8.47,108.8,2.615),89)
    eye(COUNTY,(-10.301,74.,1.643),(-10.465,55.,1.787),84)
    eye(COUNTY,(-10.37,141.7,1.667),(2.04,118.,3.3),85)
    csv_view(deck,'CountyWalk')
if __name__=='__main__':run()
