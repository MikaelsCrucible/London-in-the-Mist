import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Place card re-shoots and street-level controls. All screenshots from the playable map."""
from doorframe import profiles
from scout import frame
from groundplan import sample
def choose():
    shots=[]
    checks=[]
    for i,e in enumerate(profiles()):
        if i not in [6,7,8,9,10,11,15,19]:continue
        d=[10.2,9.8,9.8,7.3,8.9,7.47,5.651,6.421][[6,7,8,9,10,11,15,19].index(i)]
        x=[-3.7,3.11,-4.43,2.345,-3.343,3.65,-1.9,-2.321][[6,7,8,9,10,11,15,19].index(i)]
        for k,(u,t,z,h,angle,sky) in enumerate([(x,d,1.79,2.071,72,1),(-x*.819,d-.55,1.631,2.018,71,3),(.11,3.139,1.558,1.611,87,1)]):
            shots.append(e.h.view(6800+3*i+k,(u,-t,e.outside+z),(-e.s.x*.31,.22,e.level+h),angle,sky))
    csv_view(shots,'Promenade')
    # Two wider views of the approach and a high look over the road crossing.
    for i,(x,y,ax,ay,z,v,ang) in enumerate([
        (-536.,-545.,-519.,-552.,1.645,4.042,83),(-537.,-552.,-543.,-540.,1.733,3.905,83),(-540.,-561.,-552.,-522.,1.671,6.6,73),(-524.,-559.,-535.,-550.,1.654,4.24,72),
        (-542.,-508.,-561.,-518.,1.637,7.7,82),(-549.9,-530.,-560.,-537.,1.664,4.337,78),(-555.,-494.,-557.,-525.,1.638,11.,78),
        (-338.,-34.,-319.,15.,1.617,8.223,65),(-338.,4.,-329.,13.,1.635,4.556,82),(-346.,24.,-332.,23.,1.616,6.8,88),
        (-347.,49.,-331.,51.,1.717,8.555,80),(-335.,-66.,-306.,-42.,1.639,7.32,72),(-324.,-28.,-313.,-20.,1.614,5.42,82),
        (-355.,6.,-328.,-66.,1.667,6.612,72),(-358.,-23.,-368.,-37.,1.657,4.44,86),(-394.,97.,-406.,93.,1.656,2.5,80),(-439.,85.,-421.,90.,1.639,4.774,80),
        (-296.,-261.,-293.,-242.,1.664,5.81,86),(-294.,-232.,-287.,-246.,1.661,4.532,81),
        (-407.,-427.,-398.,-452.,1.634,7.322,76),(-400.,-434.,-412.,-462.,1.662,7.37,76)]):
        a=sample([x,y],'height')
        h=Facing(str(i),[x,y,a or 4.32],0.)
        checks.append(h.view(6900+i,(0.,0.,z),(ax-x,ay-y,v),ang))
    csv_view(checks,'Stones')
if __name__=='__main__':choose()
