import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Entrance compositions for the place cards and a pedestrian look at interior returns."""
from doorframe import profiles
def fronts():
    table=[]
    for e in profiles():
        for k in range(2):
            i=e.i
            if i<6:
                dx=(-.24,.56)[k]*(-1 if i in (0,3,5)else 1)
                d=(3.65,3.22)[k]
                h=(2.14,2.26)[k]
                f=(87,95)[k]
            elif i<12:
                dx=[-1.39,1.4,-.41,1.29,-.33,-1.26][i-6]*(-1 if k else 1)
                d=(4.66,3.46)[k];h=(2.19,2.27)[k];f=(84,95)[k]
            else:
                if k:continue
                dx=[-2.14,-1.36,-.91,1.2,-2.17,1.27,1.63,1.61][i-12]
                d=[4.95,4.47,4.15,4.53,6.5,5.33,5.66,5.8][i-12]
                h=[1.71,1.79,1.74,1.91,2.21,2.05,2.28,1.95][i-12];f=79
            table.append(e.h.view(6250+i+25*k,(dx,-d,e.outside+1.604),(-e.s.x*.59,.22,e.level+h),f))
    csv_view(table,'CardsSecond')
def gaze():
    table=[]
    for e in profiles():
        i=e.i
        for n,(y,x,z,p,q) in enumerate([(1.3,.29,1.58,-1.8,2.78),(1.47,-.21,1.65,1.88,2.68),(min(2.17,e.inside-.66),.093,1.51,.6,-1.8)]):
            table.append(e.frame.view(6300+i*3+n,(x,y,z),(p,q,1.43),89))
    csv_view(table,'InteriorGaze')
if __name__=='__main__':fronts();gaze()
