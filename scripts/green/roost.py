import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from groundbook import *
# reference point and approximate pavement AOD. Avoid the active carriageways.
sites=[
    ('Queens Walk',157.,106.8,5.11,6),
    ('Golden Jubilee',159.3,121.09,5.14,5),
    ('Eye plaza',132.6,-61.05,5.11,5),
    ('County Hall',97.23,-213.9,5.11,6),
    ('North of ticket office',102.72,-159.81,5.11,4),
    ('Horse Guards',-552.2,51.35,2.821,7),
    ('Clive Steps',-551.97,-191.29,3.649,5),
    ('Festival Hall',*terrace[3].world(2.24,-5.8,0),4),
    ('Embankment',-143.,317.6,5.11,5),
    ('Between trees',147.9,11.3,5.11,6)]
def main():
    c.B=ROOT/'build/meridian'
    c.init()
    allspots=[];out=[];views=[]
    for j,(name,x,y,h,n)in enumerate(sites):
        rng=Random(1129+j)
        here=[]
        for k in range(140):
            p=Facing(name,[x+rng.uniform(-1.54,1.54),y+rng.uniform(-1.62,1.62),h],rng.uniform(-pi,pi))
            span=rng.uniform(1.32,2.45)
            line=np.stack([p.world(0,d,0)for d in np.linspace(0,span,17)])
            path=sh.LineString(line[:,:2])
            if not sh.covers(domain(),path.buffer(.42))or any(path.distance(b)<.462 for b in allspots):continue
            buf=np.vstack([line,line+(p.world(.21)-p.p),line+(p.world(-.21)-p.p)])
            z=cast(buf).reshape(3,-1)
            if not np.isfinite(z).all():continue
            err=np.max(np.abs(z-np.linspace(z[0,0],z[0,-1],17)))
            if err>.014 or abs(z[0,0]-z[0,-1])>.042:continue
            base=line[0];base[2]=z[0,0]
            end=line[-1];end[2]=z[0,-1]
            q=np.stack([p.world(d,0,e)for d in (-.18,0,.18)for e in (.124,.282)])
            q[:,2]+=base[2]-h
            if (c.trace(q[:,[1,0,2]],(q+end-base)[:,[1,0,2]])[:,0]>=0).any():continue
            allspots.append(path)
            here.append(dict(title=name,at=base.tolist(),angle=p.a,escape=end.tolist(),scale=rng.uniform(.92,1.14),maxErr=float(err)))
            if len(here)>=n:break
        if here:
            a=Facing(name,here[0]['at'],here[0]['angle']+pi)
            views+=[a.view(3850+j,(.513,-.807,.289),(0,.027,.137),61),a.view(3860+j,(.371,-2.84,1.571),(.24,.1,.11),80)]
        out+=here
        print(name,len(here))
    pk.write(ROOT/'build/green/roost.json',out)
    csv_view(views,'Roost')
if __name__=='__main__':main()
