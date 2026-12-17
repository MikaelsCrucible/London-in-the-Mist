import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Inspect collision geometry without loading the editor. X right (toward land), Y along berth."""
from groundbook import *
DE=Facing('London Eye Pier',[51.28,-48.16,2.659],-.1044)
HOME=DE.child('Excursion',-9.589,-11.66,-1.439)
WHEEL=Facing('Wheel',[102.332,-57.31,73.60],-.1023)
def land(m,u,v,top=14.,bottom=1.):
    a=np.asarray(u)*np.cos(m.a)-np.asarray(v)*np.sin(m.a)+m.p[0]
    b=np.asarray(u)*np.sin(m.a)+np.asarray(v)*np.cos(m.a)+m.p[1]
    e=np.stack([b.ravel(),a.ravel(),np.full(a.size,top)],axis=1)
    t=c.trace(e,e-[0,0,top-bottom])
    return np.where(t[:,0]>=0,top-(top-bottom)*t[:,0],np.nan).reshape(a.shape)
def cameras():
    shots=[]
    for h,base,views in [
      (WHEEL,3900,[(20,0,14,6,0,7),(25,12,6.75,8,0,8),(18,6,6.75,8,0,7.5),(18,0,6.75,8,0,7.5),(12,0,8.4,4,0,7.7),(7,0,8.74,0,0,8),(5.1,-3.1,8.7,3,0,8),(6,-15,8.76,4,1,8),(21,-16,6.71,7,0,7.61),(30,-33,10.23,15,-22,6.31),(5,0,29,12,0,6.2)]),
      (DE,3920,[(-2.4,-3.1,4.312,-9,-2.6,4.2),(-1.1,-6.9,4.29,-5,-3.7,3.7),(-1,3.7,4.31,-9,-7.6,5.),(-4.,-3.08,4.29,-9,-3.,4.29),(-24,-33.,19,-6,-9,4),(-25,10.,18.,-8,-8,4),(-9.1,-13.7,6.983,-9,-1,6.7),(-9.589,-6.79,7.009,-9.,-36,6.5),(-9.59,-6.82,7.03,120.,-12,61),(-9.58,-20.2,7.1,-45.,-62.,7),(-9.55,-17.4,16,-9.57,-17,5)]),
      (Facing('Fairway',[0,0,0],0),3940,[(19,93,12,23,41,2),(8,-176,16,18,-131,2),(7,-25,103,6,-26,1.2)])]:
        for i,(x,y,z,a,b,d)in enumerate(views):
            shots.append(h.view(base+i,(x,y,z-h.p[2]),(a,b,d-h.p[2]),79.))
    csv_view(shots,'Landings')
def survey():
    c.B=ROOT/'build/meridian'
    c.init()
    for label,h,lo,hi,r in [('Eye',WHEEL,-7,35,38),('Pier',DE,-21,10,41)]:
        v=np.arange(-r,r+.01,.125);u=np.arange(lo,hi+.01,.125)
        X,Y=np.meshgrid(u,v)
        heights=[land(h,X,Y,z)for z in [16.,10.8,8.3,6.21,3.15]]
        np.savez_compressed(ROOT/('build/green/scan'+label+'.npz'),x=u,y=v,H=heights)
    a=np.arange(-85.,77.,.4);b=np.arange(-285.,180.,.4);X,Y=np.meshgrid(a,b)
    np.savez_compressed(ROOT/'build/green/channel.npz',x=a,y=b,z=land(Facing('Tide',[0,0,0],0),X,Y,10.,.21))
    print('Landing scan saved')
if __name__=='__main__':cameras();survey()
