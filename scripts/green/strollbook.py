import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""One human-height survey of all distinct public walk centres, incl. green edge.
The cameras are for review only. They place no restrictions on where players move.
"""
from core import *
from scout import geo
from collections import Counter

def walk():
    routes=read(FROZEN/'Survey/Survey.json')['routes']
    spots=[];frames=[];notes=[]
    for i in (1,11,9,8,10,7,4,6,12,13,2,3,14,5):
        r=routes[i-1]
        a=np.array(r['waypoints']);span=a[-1,0]/100.
        for d in np.linspace(2.,span-1.66,1+round(span/34)):
            j=np.searchsorted(a[:,0],d*100)
            p=a[j,[2,1,3]]*.01
            if any(np.linalg.norm((p-k)*[1,1,3.75])<19.5 for k in spots):continue
            v=a[min(j+19,len(a)-1),[2,1]]-a[max(0,j-19),[2,1]]
            yaw=math.degrees(math.atan2(v[0],v[1]))
            k=len(spots);spots.append(p)
            spin=[-32,34,-107,79,-14,0][k%6]
            if -198<p[0]<74 and p[1]<-245:spin=[-34,32,-23,119][k%4]
            key=5100+k
            angle=(yaw+spin+180)%360-180
            frames.append((1,key,p[1],p[0],p[2]+1.629,3.35 if k%3 else -.83,angle,82))
            notes.append(dict(idx=key,route=i,m=round(d),angle=round(angle),p=p.round(2).tolist(),geo=geo(p)))
    folder=ROOT/'build/fabric'
    for part in range(0,len(frames),55):
        csv_view(frames[part:part+55],'Rambling'+str(1+part//55))
    pk.write(ROOT/'build/green/stroll.json',notes,True)
    print(len(spots),Counter(x['route']for x in notes))
if __name__=='__main__':
    import math
    walk()
