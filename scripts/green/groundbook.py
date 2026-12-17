import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Terrain samples for street clutter, one pass over the collision mesh database."""
from streets import *
from film_grade import terrain
import contacts as c
from scipy.spatial import cKDTree
from exterior import frame
STREET=ROOT/'build/green/furnish.json'
SURF=ROOT/'build/green/groundbook.json'
def cast(points):
    v=np.asarray(points,float)
    a=v[:,[1,0,2]]
    t=c.trace(a+[0,0,.399],a-[0,0,.745])
    return np.where((t[:,0]>=0)&(np.abs(t[:,3])>.74),v[:,2]+.399-1.144*t[:,0],np.nan)
def patch(xy,guess,s=.34):
    grid=np.array([(0,0),(s,0),(-s,0),(0,s),(0,-s),(.71*s,.71*s),(.71*s,-.71*s),(-.71*s,.71*s),(-.71*s,-.71*s)])
    p=np.column_stack((grid+xy,np.repeat(guess,len(grid))))
    z=cast(p)
    if not np.isfinite(z).all():return None
    x,y,w=np.linalg.lstsq(np.column_stack([grid,np.ones(len(grid))]),z,rcond=None)[0]
    err=np.max(np.abs(w+grid@[x,y]-z))
    return np.round((w,x,y,err),5).tolist()
def main():
    c.B=ROOT/'build/victoria'
    c.init()
    src=read(STREET);out=defaultdict(list)
    crossings=[(i,t,*xy)for i,t,*xy in src['nodes'] if t.get('highway')=='crossing']
    index=cKDTree([r[2:]for r in crossings])
    for i,t,*v in src['nodes']:
        xy=np.array(v)
        dz=terrain(xy)
        g=5.137+float(dz)
        if t.get('natural')=='tree':continue
        hit=patch(xy,g,.221)
        name=t.get('amenity')or t.get('barrier') or t.get('emergency')or t.get('highway')
        if name!='kerb':
            if hit and hit[3]<.045:out[name].append([i,t,*v,*hit])
            continue
        if t.get('tactile_paving')!='yes':continue
        d,j=index.query(xy)
        if d<1.09 or d>12.:continue
        direction=(xy-crossings[j][2:])/d
        # Positive Y points towards the footway. Fit real local height, not the tagged coord alone.
        right=np.array([direction[1],-direction[0]])
        u=np.arange(-1.92,2.13,.085)
        points=xy+np.outer(u,direction)
        v0=cast(np.column_stack((points,np.full(len(u),g))))-terrain(points)
        if not np.isfinite(v0).any():continue
        diff=v0[3:]-v0[:-3]
        potential=(diff>.035)&(diff<.22)
        back=0
        if potential.any():back=float(u[np.nanargmax(np.where(potential,diff-np.abs(u[1:-2])*.020,-1000.))+3])
        controlled=crossings[j][1].get('crossing')=='traffic_signals'
        groups=[]
        for y in [.28,.68]:
            for x in (-1.,-.6,-.2,.2,.6,1.):
                loc=xy+direction*(y+back)+right*x
                cand=patch(loc,g,.263)
                if not cand or cand[3]>.021 or max(abs(cand[1]),abs(cand[2]))>.126:continue
                if abs(cand[0]-g)>.273:continue
                groups.append([*loc.round(5).tolist(),*cand])
        if len(groups)>=8:out['tactile'].append([i,round(float(np.arctan2(right[1],right[0])),5),controlled,groups])
    # Reuse genuine placements for anchored supplementary details.
    for j in [12,13,14,16,26,27,10,23]:
        for k,o in enumerate(src[str(j)]):
            t=o['transform']
            x,y,z=np.array(t[:3])[ [1,0,2] ]*.01
            w=patch([x,y],z,.322)
            if not w:continue
            out[str(j)].append([k,x,y,z,*w])
    print({k:len(v)for k,v in out.items()})
    print(out['fire_hydrant'])
    pk.write(SURF,out)
if __name__=='__main__':main()
