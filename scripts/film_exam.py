"""Close camera probes for only the selected areas. All distances in metres."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

import numpy as np,math
from on_foot import save,view
def station(org,theta,cam,target,pitch=0,fov=72.):
    co,si=math.cos(theta),math.sin(theta)
    R=np.array([[co,-si],[si,co]])
    xy=R@cam[:2]+org[:2]
    ray=R@(np.array(target)-cam[:2])
    return (*xy[::-1],cam[2]+org[2],pitch,math.degrees(math.atan2(*ray)),fov)
def lion():
    from red_lion import ORIGIN,ANGLE
    def v(x,y,z,tx,ty,p,f):return station(ORIGIN,ANGLE,(x,y,z),(tx,ty),p,f)
    save('DoorName',[
        v(2.155,-5.54,1.69,0,0,14.1,76.),v(7.26,-4.4,1.719,2.,1.,20.4,77.),
        v(6.875,3.5,1.71,2.84,5.94,13.61,79.),
        v(6.08,12.44,1.713,2.84,9.473,12.1,83.),
        v(4.688,18.979,1.711,2.796,11.418,6.234,75.),
        v(-4.98,-3.249,1.687,-1.,0.,17.81,70.),
        v(3.843,-2.46,1.72,2.713,.5,35.,59.),
        v(9.815,1.6,1.72,2.814,5.,22.,78.),
        v(-.02,-2.6,1.74,0,0,11.,75.),
        v(10.819,-6.894,1.76,2.799,3.,24.,68.)],1050,[1051,1052,1054,1056,1058])
def mews():
    from film_sashes import index
    data={h.i:h for h in index()}
    probe=[
        (71565,3.28,5.712,3.421,14.,78.),(71565,.51,2.922,1.317,21.,52.),
        (71565,-2.139,4.122,3.857,14.,77.),(53846,6.122,4.317,5.182,14.,78.),
        (71569,4.23,3.547,4.236,12.,80.),(71565,.574,1.588,.599,45.1,47.),
        (68465,1.622,4.316,2.622,18.,79.),(68465,5.,3.921,1.36,16.,76.)]
    v=[view(i,a,-d,b,-.206,p,f,data[i].base+1.73)for i,a,d,b,p,f in probe]
    for i in [62747,66891,86520,13038,63085,88427,63191,68560,72536,88188,67920,70154,85948,86828,87870,93197]:
        h=data[i];c=h.door
        direction=1 if c<h.width/2 else -1
        v.append(view(i,c+direction*3.316,-4.611,c+direction*1.25,-.194,12.9,81.,h.base+1.743))
        v.append(view(i,c-direction*3.716,-7.156,c+direction*2.67,-.201,19.,76.17,h.base+1.751))
    save('DoorStep',[
        view(i,data[i].door-.294,-2.197,data[i].door,-.338,-23.1,78.,data[i].base+1.673)
        for i in [53846,71565,13038,66891,62747,86520,67920,88427,63191,87870]],1100,[1102,1104])
    save('HouseName',v,1060,[1060,1061,1066,1068,1070,1074,1078,1082,1084,1095])
if __name__=='__main__':
    lion();mews()
