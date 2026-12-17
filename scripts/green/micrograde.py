import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Generate a height field, verge proximity, rainfall capacity and tree contact from measured surfaces.
All operations use the projected metre grid in catchment.py. A 0.25 m texel is shared by wetness and geometry."""
from catchment import *
import gc
from scipy.ndimage import zoom
from scipy.interpolate import RegularGridInterpolator
def fade(x):
    t=np.clip(x,0.,1.)
    return t*t*(3.-2.*t)
def noise(k,seed):
    # Quintic-like smooth swells from interpolated, uncorrelated metre-scale control points.
    a=np.random.default_rng(seed).standard_normal((k,k),dtype=np.float32)
    return zoom(a,SIDE/k,order=3,grid_mode=True,mode='reflect')
def dist(t):
    return distance_transform_edt(t).astype('f')*STEP
def rainbed():
    d=np.load(GRID)
    area=d['area'];h=d['height'];top=d['top'];land=d['ground']
    # Distance from the green region, the visible edge of carriageway, and the back of kerb.
    rim=dist(area)
    mask=fade((rim-.731)/2.74)
    road=land==MAT.index('Road')
    grass=land==MAT.index('Grass')
    lane=dist(road)
    print('Measured green',area.sum(),'road',road.sum(),'grass',grass.sum(),flush=True)
    # Crown influence and local root flare measured per established stem, not off a generic park outline.
    basin=np.zeros_like(h);penumbra=np.zeros_like(h);buffer=np.zeros_like(h)
    stems=[]
    for rec in read(ROOT/'build/green/arbor.json'):
        t=rec['t'];x=t[1]*.01;y=t[0]*.01
        col,row=int(key(x)),int(key(y));near=np.s_[row-48:row+49,col-48:col+49]
        z=h[row,col]
        if abs(z-t[2]*.01)>.32:continue
        u=AX[col-48:col+49][None,:]-x;v=AX[row-48:row+49][:,None]-y
        radius=np.sqrt(u*u+v*v)
        yaw=2.*np.arctan2(t[5],t[6]);a=np.arctan2(u,v)+yaw
        size=np.sqrt(t[7]*t[8])
        w=size*(1+.101*np.sin(5*a)+.051*np.cos(a*9+1.2)+.092*np.cos(a*3+2.09))
        lum=fade((.326-np.abs(h[near]-z))/.26)
        hole=.887*size if grass[row,col] else .672*size
        b=fade((1.37-radius/np.maximum(.207,w*.78))/.76)*lum
        basin[near]=np.maximum(basin[near],b)
        dark=(.432*fade(1.-radius/np.maximum(.14,w*5.22))+.44*b+.13*fade(1.-radius/np.maximum(.3,w*.7)))*lum
        penumbra[near]=1-(1-penumbra[near])*(1.-dark)
        buffer[near]=np.maximum(buffer[near],fade((1.29-radius)/.66))
        stems.append(dict(t=t,top=float(z),yard=bool(grass[row,col]),paved=bool(road[row,col]),radius=float(hole),species=rec['species'],id=rec['id']))
    # Keep all the established bench / bin feet and utility patch elevations.
    dct=read(ROOT/'build/green/benches.json')['result']
    from seatfit import anchors
    for tag,anchor in anchors().items():
        tag=tag[0]+'_'+str(tag[1])
        if tag not in dct:continue
        dest=anchor.child('fitting',*dct[tag])
        x,y,z=dest.p;cx,cy=int(key(x)),int(key(y))
        yi,xi=np.mgrid[cy-12:cy+13,cx-12:cx+13]
        u=AX[xi]-x;v=AX[yi]-y
        cc=cos(dest.a);ss=sin(dest.a)
        sx=cc*u+ss*v;sy=cc*v-ss*u
        if tag.startswith('14'):
            r=np.hypot(np.maximum(0,abs(sx)-.931),np.maximum(0,abs(sy)-.334))
            shoes=np.hypot(abs(sx)-.855,abs(sy)-.211)
        else:
            r=np.maximum(np.hypot(u,v)-.357,0);shoes=np.maximum(0,np.hypot(u,v)-.264)
        buffer[yi,xi]=np.maximum(buffer[yi,xi],fade((1.09-r)/.87))
        penumbra[yi,xi]=np.maximum(penumbra[yi,xi],.381*fade((.351-shoes)/.34)+.28*fade((.796-r)/.76))
    pk.write(ROOT/'build/green/flared.json',stems,True)
    print(len(stems),'tree contact sites',flush=True)
    # Low parts are tied to the very same surface that is triangulated below.
    stone=~(road|grass)
    grain=noise(881,3308)*.53+noise(228,4443)*.522+noise(1577,6637)*.39
    curb=np.exp(-((lane-.551)/.435)**2)*road
    ruts=(np.exp(-((lane-.978)/.234)**2)+np.exp(-((lane-2.549)/.241)**2))*road
    crown=fade((lane-.025)/3.08)
    # Semi-crowned roadway with shallow traffic tracks. Tapers to the exact original level at the paint edges.
    mm=10.6*crown-2.93*ruts-3.2*curb-grain*3.8
    mm=np.clip(mm,-10.,14.8)*fade((lane-.224)/.821)*mask
    mm*=1-fade((h-7.45)/1.99)*.72 # very small movement on bridges
    mm=gaussian_filter(mm,.66,mode='nearest')*mask
    mm[~road]=0.
    low=(.263+.199*grain+.172*ruts+.209*curb-.079*crown)
    low=np.where(stone,.228+grain*.212,low)
    low*=1.-.497*basin
    # Avoid standing water on steep ramps or steps and in the river.
    change=maximum_filter(h,3)-minimum_filter(h,3)
    low*=1.-.932*fade((change-.045)/.12)
    low*=np.where(grass,.18,1.)
    low=np.maximum(np.where(top==MAT.index('Puddle'),.66,0.),low)*mask
    low=np.clip(low,0,1)
    # Horse Guards Parade is a compacted buff parade surface, not the pedestrian paving used on the original.
    polys=[sh.Polygon(v)for i,t,v in read(ROOT/'build/green/registry.json')['ways']if i==4256958]
    p=sh.make_valid(polys[0])
    parade=sh.contains_xy(p,AX[None,:],AX[:,None])&area&np.isin(land,street('Pavement','Setts','Concrete flags'))
    edge=dist(grass)
    gLow=noise(85,9177)
    rump=noise(329,7242)
    amplit=np.clip(.049+.0178*gLow+.0131*rump+.0067*noise(1133,7742)+.00251*grain,.012,.119)
    # Hard retaining boundaries have zero lift. The edge blades cover sub-texel transitions in the pitch.
    mound=amplit*fade((edge-.12)/1.546)*mask*(1.-buffer)
    gravel=dist(parade)
    incline=np.clip(.023+.004*gLow+.005*rump+.003*grain,.006,.047)
    mound+=incline*fade((gravel-.15)/1.084)*mask*(1.-buffer)
    mound[change>.095]=0.
    np.savez(HILLS,mm=mm.astype('f'),rise=mound.astype('f'),garden=grass,parade=parade,border=rim.astype('f'),penumbra=penumbra.astype('f'),depth=low.astype('f'),limit=buffer.astype('f'))
    # BGRA: hydraulic capacity, bare tree earth or parade, shoulder distance, and penumbra.
    out=np.zeros((SIDE,SIDE,4),'u1')
    def byte(x):return np.rint(np.clip(x,0.,1.)*255).astype('u1')
    out[:,:,0]=byte(low)
    out[:,:,1]=byte((.489*basin+.999*parade)*mask)
    out[:,:,2]=byte(np.minimum(1.,lane/5)*mask)
    out[:,:,3]=byte(penumbra*mask)
    assert np.count_nonzero(out[~area])==0
    n='T_Sward_Site'
    path=ROOT/'build/textures'/(n+'.bin')
    out.tofile(path)
    db={n:dict(file=str(path),width=SIDE,height=SIDE,mode='Site',slices=1,sha=hashlib.sha256(memoryview(out)).hexdigest())}
    pk.write(ROOT/'build/green/SurveySite.json',db)
    stats={'spacing_m':STEP,'stems':len(stems),'drainage_cells':int((low>.634).sum())}
    for title,q in [('road',road),('grass',grass),('gravel',parade)]:
        z=mm[q] if title=='road' else mound[q]*1000
        stats[title]={'sampled_sqm':round(int(q.sum())*STEP**2,2),'p01_p50_p99_mm':np.round(np.percentile(z,[1,50,99]),2).tolist(),
                      'high_mm':round(float(z.max()),2),'low_mm':round(float(z.min()),2)}
    print(stats)
    pk.write(ROOT/'build/green/surface_measures.json',stats,True)
if __name__=='__main__':rainbed()
