"""QA lenses at pedestrian eye level. Use the local measured wall as x-axis,
the street as negative y and the building as positive y. High or water
viewpoints have an explicit camera altitude instead.
"""
from pathlib import Path
import sys,math
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
R=Path(__file__).resolve().parents[1]
B=R/'build'/'fabric'
F=np.load(R/'build/tenements/frontages.npz')
Q=F['w']
def point(i,u,v):
    return F['p'][i]+u*F['t'][i]-v*F['norm'][i]
def view(i,u,v,tu,tv,pitch=10.,hfov=78.,eye=None):
    xy=point(i,u,v)
    delta=point(i,tu,tv)-xy
    if eye is None:
        import levels
        eye=5.149+levels.grade(xy)+1.691
    return (*xy[::-1],eye,pitch,math.degrees(math.atan2(*delta)),hfov)
def save(name,views,start,evening=(),combine=''):
    data=['# weather,plate,north,east,eye,pitch,yaw,HFOV']
    if combine:data+=(B/(combine+'.csv')).read_text('utf8').splitlines()[1:]
    for weather,subset in [(1,list(range(start,start+len(views)))),(4,evening)]:
        data +=[f'{weather},{k},'+','.join('%.5f'%v for v in views[k-start])for k in subset]
    (B/(name+'.csv')).write_text('\n'.join(data)+'\n',encoding='utf8')
    print('lenses',name,len(data)-1)
def wards():
    g=[
      (80000,5.421,-5.984,5.678,0.,10.1,73.),
      (80000,6.229,-3.219,5.561,.431,5.831,84.),
      (80000,4.331,-8.432,1.432,-.115,28.,92.),
      (79995,-.972,-10.341,.131,-.11,31.,91.),
      (79995,-1.327,-9.841,-.103,.083,11.4,81.4),
      (79996,3.457,-5.511,2.811,-.31,11.4,82.),
      (80074,3.173,-3.372,2.559,0.,7.4,81.7),
      (80070,2.51,-3.893,1.935,0.,7.3,80.),
      (80066,.951,-3.226,2.686,.131,6.49,77.),
      (42863,4.441,-6.844,4.143,.058,8.43,85.),
      (80062,.568,-4.673,.729,-.038,16.42,83.),
      (80063,6.423,-4.926,4.684,-.258,10.16,83.),
      (80000,3.544,-13.85,2.911,.188,-13.,79.2,22.63)]
    save('CornerViews',[view(*a)for a in g],721,(721,725,730,731),'WardourOppo')
if __name__=='__main__':wards()
