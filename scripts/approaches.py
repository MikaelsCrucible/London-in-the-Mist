"""Independent access cases. Plot a detour around the Parliament Street railings,
then cross the Whitehall and bridge traffic with real-game collision enabled.
All positions are north/east/elevation in metres. No change to playable streets.
"""
import sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
os.environ['OPENBLAS_NUM_THREADS']='1'
import access as trial
import contacts as c
import numpy as np
tiles=c.init()
from scipy.ndimage import label,distance_transform_edt
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
n,e=np.mgrid[-232:-191:.1,-306:-279:.1];grid=n.shape
p=np.c_[n.ravel(),e.ravel(),n.ravel()*0+4.97];J=np.arange(len(p)).reshape(grid)
h=c.trace(p,p-[0.,0.,1.87]);P=p.copy();P[:,2]=p[:,2]-1.87*h[:,0];ok=h[:,0]>=0
for w in np.arange(-.196,.210,.014):
 a=P+[w,-.204,1.02]
 ok&=c.trace(a,a+[0,.408,0])[:,0]<0
 a=P+[-.204,w,1.02]
 ok&=c.trace(a,a+[.408,0,0])[:,0]<0
for dz in (1.01,.464,1.49):
 a=P+[0,0,dz]
 for v in ([0,.216,0],[.216,0,0],[.161,.161,0],[.161,-.161,0]):
  ok&=c.trace(a-v,a+v)[:,0]<0
ok&=c.trace(P+[0,0,.3],P+[0,0,1.806])[:,0]<0
D=distance_transform_edt(ok.reshape(grid)).ravel()
starts=[];ends=[];cost=[]
for x,y in [(1,0),(0,1),(1,1),(-1,1)]:
 A=J.ravel();B=np.roll(J,[x,y],axis=(0,1)).ravel()
 length=np.linalg.norm(P[A]-P[B],axis=1)
 m=ok[A]&ok[B]&(length<.266)
 starts.append(A[m]);ends.append(B[m]);cost.append(length[m]*(1+1.6/np.sqrt(D[A[m]])))
C=csr_matrix((np.concatenate(cost),(np.concatenate(starts),np.concatenate(ends))),shape=(len(p),len(p)))
def ID(x,y):return J[round((x+232)*10),round((y+306)*10)]
a=ID(-214.4,-296.7); b=ID(-214.13,-291.15)
dist,prev=dijkstra(C,directed=False,indices=a,return_predecessors=True)

out=c.R/'analysis'/'pedestrian.json'
db=c.rd(out)
def add(tag,points,speed,hold=0):
    points=np.array(points,dtype='f8')
    length=float(np.linalg.norm(np.diff(points[:,:2],axis=0),axis=1).sum())
    guide=trial.guides.query(points[:,:2])[0]
    db['tests'][tag]=dict(points=points.round(4).tolist(),velocity=speed,barrier=False,metres=round(length,2),
        wait=hold,farthest_target_m=round(float(guide.max()),2),nearest_target_m=round(float(guide.min()),2))
    print(tag,len(points),round(length,3),round(float(guide.max()),2))
assert np.isfinite(dist[b])
way=[b]
while way[-1]!=a:way.append(prev[way[-1]])
path=P[way[::-1]]
# Retain metres-long runs but stop at every significant change of direction.
def reduce_path(p,tol):
    if len(p)<3:return p
    v=p[-1]-p[0]
    u=np.clip((p-p[0])@v/max(1e-12,v@v),0,1)
    res=np.linalg.norm(p-p[0]-u[:,None]*v,axis=1)
    i=int(np.argmax(res))
    if res[i]<tol:return p[[0,-1]]
    return np.concatenate((reduce_path(p[:i+1],tol)[:-1],reduce_path(p[i:],tol)))
q=reduce_path(path,.108)
print('detour',q.round(2))
# Same initial path and destination as the iron gate regression.
steps=np.array([[-244.1631,-331.0035,4.9721],[-215.1958,-321.5915,4.6506]])
add('Around244',np.vstack((steps,q)),221)
# Pass over both kerbs and return in the opposite direction.
for tag,a,b,speed in [
    ('CrossBridge',[-349.,-73.,10.55],[-326.2,-73.,10.55],176),
    ('CrossParliament',[-206.,-356.,4.63],[-206.,-326.5,4.70],186),
    ('CrossWhitehall',[-33.,-365.,4.25],[-33.,-337.,4.25],164)]:
    ps=np.array([a,b,a],dtype='f8')
    ps[:,2],ok=trial.flr(ps,.39,.43)
    assert np.all(ok),tag
    add(tag,ps,speed)
# Approach the centre of a lane on foot. Wait long enough for a vehicle
# to brake, yield and build up a queue. Then clear the lane and turn back.
pause=np.array([[-349.,-73.,10.55],[-342.56,-73.,10.42],[-326.2,-73.,10.55]])
pause[:,2],ok=trial.flr(pause,.39,.43)
assert np.all(ok)
add('QueueBridge',pause,159,14)
c.lib.th_end()
out.write_text(json.dumps(db,ensure_ascii=False,indent=1),encoding='utf8')
