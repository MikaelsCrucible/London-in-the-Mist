import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from groundbook import *
def anchor(row,name):
    t=row['transform']
    return Facing(name,np.array(t[:3])[[1,0,2]]*.01,-2*atan2(t[5],t[6]))
def cameras():
    db=read(STREET)
    q=read(SURF)
    shots=[]
    def shot(h,v,w,f=74):
        shots.append(h.view(3770+len(shots),v,w,f))
    for i,ids,e,to in [
        ('13',[0,5,15,20,25],(.67,-1.671,1.394),(0,0,.655)),
        ('14',[7,15,22,30,38],(1.088,-2.616,1.588),(0,.0,.495)),
        ('26',[7,15,22,30],(-1.574,-4.551,1.654),(0,0,1.82)),
        ('27',[0,11,19],(.412,-1.317,1.55),(0,-.049,1.17)),
        ('16',[4,44],(1.711,-4.226,1.657),(0,.0,2.286)),
        ('12',[0,63,190,318],(.417,-.91,1.092),(0.,0,0))]:
        for j in ids:shot(anchor(db[i][j],i),e,to)
    for _,t,x,y,z,*_ in q['fire_hydrant']:shot(Facing('H',(x,y,z),.12),(.4,-1.644,1.646),(0,0,.26))
    for k in [0,4,8,10,12,15,19,22,24,26,29,31,34,35]:
        i,a,b,g=q['tactile'][k];x,y,z=g[3][:3];shot(Facing(str(i),(x,y,z),a),(.629,3.121,1.602),(-.493,-1.823,.293),83)
    for k in [0,2,4,5,14,22,34,53,58,61]:
        _,t,x,y,z,*_=q['bollard'][k]
        shot(Facing('Post',(x,y,z),.077),(-1.879,-2.547,1.604),(.712,.742,.784),81)
    for h,u in [(frame(1660),(4.74,-17.88,1.65,4.717,1.377,1.75)),(frame(1660),(11.833,-14.31,1.685,-11.815,-12.65,1.96)),(frame(1660),(-2.797,-20.197,1.717,-17.521,-7.11,2.277)), (frame(2950),(9.006,-5.299,1.64,-4.23,-7.96,1.48)), (frame(2950),(-3.65,-6.13,1.604,7.518,-9.711,2.16))]:
        shot(h,u[:3],u[3:],87)
    for h,u in [(TICKET,(3.38,-3.966,1.653,-1.533,.836,1.923)),(HATCH,(17.18,-9.031,1.628,-1.731,0.,1.77)),(COUNTY,(-10.33,141.67,1.679,1.711,127.294,1.857)),(COUNTY,(-5.72,131.27,1.683,3.471,129.05,1.688))]:
        shot(h,u[:3],u[3:],81)
    print(len(shots),shots[-1][1])
    csv_view(shots,'StreetFittings')
if __name__=='__main__':cameras()
