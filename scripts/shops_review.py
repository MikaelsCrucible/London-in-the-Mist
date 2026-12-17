"""Repeatable street photographs with the free-roam camera at eye height."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np,math
from address_book import *
q=dict(np.load(B/'frontages.npz'))
L,t,p,n=q['L'],q['t'],q['p'],q['norm']
def sight(ident,i,u,d,target,zangle=6.9,fov=79,weather=1,z=None):
    base=p[i]+u*t[i]+d*n[i]
    focus=p[i]+target*t[i];to=focus-base
    if z is None:z=np.median(q['road'][i])+1.68
    yaw=np.degrees(math.atan2(*to))
    return [weather,ident,float(base[1]),float(base[0]),float(z),float(zangle),float(yaw),float(fov)]
def writeposes(rows,tag):
    with (B/(tag+'.csv')).open('w',encoding='ascii')as fp:
        fp.write('# weather,plate,north,east,eye,pitch,yaw,HFOV\n')
        for v in rows:
            fp.write('%d,%d,%.5f,%.5f,%.5f,%.5f,%.5f,%.3f\n'%tuple(v))
    print(tag,len(rows),rows[0][1],rows[-1][1],flush=True)
def block():
    q=[(3729,8.,12.06,8.1,12.2,83),(3729,10.,3.71,13.397,11.62,76),(3729,7.42,2.2,7.031,7.97,79),(3729,1.76,2.57,2.13,12.51,84),
       (2978,3.337,4.828,3.166,8.26,74),(2978,.4,2.167,1.522,1.91,76),
       (4915,2.374,3.866,2.563,8.787,81),(4915,.271,2.274,2.525,5.237,78),(4915,1.171,1.645,.941,2.496,76),
       (3741,4.663,8.373,5.775,10.151,85),(3741,1.183,3.17,1.63,10.431,81),(3741,7.111,4.597,7.421,8.441,87),
       (3741,4.983,2.186,6.32,5.684,69),(2978,3.121,21.414,3.2,19.24,83),(3741,-3.326,21.492,5.52,24.,71),(3729,22.171,20.354,7.52,18.44,75),
       (3741,10.66,4.073,0.,11.01,77),(3729,2.,4.,12.71,9.46,79)]
    v=[sight(401+j,*args)for j,args in enumerate(q)]
    v+=[[4,*a[1:]]for a in v if a[1]in (401,404,405,407,411,412,413,414,417)]
    writeposes(v,'WhitehallQA')
if __name__=='__main__':block()
