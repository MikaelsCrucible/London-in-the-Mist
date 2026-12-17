"""Real player eye-height and gate sightlines from the street surface."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shops_review import *
import contacts as c, levels
def coord(u,d):
    return p[40818]+u*t[40818]+d*n[40818]
def view(k,u,d,target,offset,pitch,fov,eye=1.691):
    xy=coord(u,d)
    to=coord(target,offset)-xy
    pos=np.asarray([*xy[::-1],5.165+levels.grade(xy)])
    ok,dz,owner=c.ground(pos[None])
    if ok[0]:pos[2]+=dz[0]
    else:print('uncertain pavement',k)
    pos[2]+=eye
    if c.trace((pos-[0,0,eye-.16])[None],(pos+[0,0,.48])[None])[0,0]>=0:print('obstruction',k)
    yaw=math.degrees(math.atan2(*to))
    return [1,k,*pos,pitch,yaw,fov]
def run():
    c.init()
    check=[
      (7.885,7.55,27.2688,7.675,15.9,77),
      (47.7,6.16,27.2688,7.675,14.21,82),
      (27.32,2.42,50.4,1.45,10.63,81),
      (27.51,7.49,32.654,7.32,60.4,97),
      (39.732,11.524,42.78,0.,18.59,92),
      (53.33,12.36,55.29,0.,19.29,86),
      (77.3,7.41,57.24,1.4,11.07,76),
      (34.85,5.31,34.29,0.,9.51,78),
      (40.72,4.56,39.198,0.,7.71,74),
      (41.311,6.495,44.01,0.,8.53,81),
      (49.61,3.101,49.625,0.,6.48,72),
      (49.85,1.462,49.26,0.,-8.128,87),
      (57.77,6.171,54.51,0.,7.65,83),
      (60.19,5.791,61.73,0.,8.16,85),
      (65.435,5.301,67.94,0.,9.5,81),
      (46.421,2.481,56.723,.27,5.38,77),
      (62.,2.387,44.58,0.707,9.4,82),
      (34.,3.87,38.,14.4,11.75,92),
      (52.,3.68,50.,14.4,16.57,94),
      (70.,3.91,63.,14.3,15.3,94)]
    rows=[view(j+601,*s) for j,s in enumerate(check)]
    rows+=[[4,*row[1:]]for row in rows if row[1]in(601,603,605,607,610,611,613,615,616,617)]
    writeposes(rows,'WardourCheck')
    c.lib.th_end()
if __name__=='__main__':run()
