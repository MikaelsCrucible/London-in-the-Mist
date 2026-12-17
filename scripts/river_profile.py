"""Deck and abutment survey in the local coordinate frames in span_schema.
The 6 longitudinal crowns follow the exported Blender beam endpoints. The
approach profiles are reconstructed to join OSM highway, cycle, underpass and
stair nodes to LondonUE5's *actual* ground. Distances are in metres.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from span_schema import BRIDGES,np
import levels as lv
import pack as pk
from math import *
INDEX={b.j:b for b in BRIDGES}
EVIDENCE=[
 'OpenStreetMap contributors via Geofabrik, street and bridge axes, lane counts, pedestrian routes and steps, December 2026',
 'Original Blender DSM profiles from 20c and pier centre chainages. Grade outside measured sections is reconstructed.',
 'https://tfl.gov.uk/cdn/static/cms/documents/south-side-of-the-lambeth-bridge-plans.pdf',
 'https://www.citybridgefoundation.org.uk/news-and-blog/major-restoration-programme-helps-preserve-historic-blackfriars-bridge',
 'https://www.citybridgefoundation.org.uk/news-and-blog/renovation-work-resumes-on-blackfriars-bridge',
 'Wikimedia Commons files, observations only. Attribution and links in data/evidence/review/C<id>.json',
 *['C'+str(i)for i in [203231348,203231302,173766932,201816129,201816037,197231102,197230491,198056518,196438376,202939095,202855868,194499065,192614453,203112513,184677903,179949100,179948935,200617025,199302110,192770327,182202853,182202852]]]
# Approach toes, centre bias and half-width where they meet the street.
# xmin, xmax (absolute), neutral end, west/north centre, half, opposite centre, half.
SHAPES={
 716:(-25.77,265.5,0.,.18,9.87,-1.2,9.54),
 720:(-122.7,634.45,520.,2.99,11.718,-.253,10.63),
 714:(-42.36,334.55,0.,-1.45,13.6,1.5,18.591),
 719:(-41.96,305.54,0.,-.33,11.83,1.12,12.472),
 718:(-63.65,354.1,267.,-.32,7.981,8.089,8.46),
 717:(-52.19,324.7,273.3,1.86,4.231,0.,4.68)}
# Width of pavement, width of reserved cycle track from kerb inward,
# for local left and right, independent of compass direction.
WALKS={
 716:((2.785,2.054),(2.79,2.094)),
 720:((3.166,1.778),(3.152,1.779)),
 714:((4.135,5.071),(4.237,0.)),
 719:((2.571,3.811),(2.617,0.)),
 718:((2.36,2.581),(2.41,2.524))}
def ramp(t):
    # Short smooth transitions and a long constant-slope central portion.
    t=np.clip(t,0.,1.)
    w=.085
    return (np.where(t<w,t*t/(2*w),np.where(t<=1.-w,t-.5*w,1.-w-(1.-t)**2/(2*w))))/(1-w)
class Section:
    def __init__(self,b):
        self.b=b;self.j=b.j
        self.lo,self.hi,hold,self.lean,self.start,self.bias,self.end=SHAPES[b.j]
        self.l=b.length;self.half=b.width*.5
        self.flat=max(hold,b.length) if b.j!=717 else hold
        self.tip=self.l if b.j!=717 else hold
    def centre(self,x):
        a=lv.smooth(x/self.lo)
        c=lv.smooth((x-self.tip)/(self.hi-self.tip))
        if self.j==718:
            t=np.clip((x-279.20)/(self.hi-279.2),0.,1.)
            c=t**1.369
        if self.j==717:a=lv.smooth(x/-26.)
        return a*self.lean+c*self.bias
    def width(self,x):
        a=lv.smooth(x/self.lo)
        c=lv.smooth((x-self.tip)/(self.hi-self.tip))
        if self.j==720:
            a=lv.smooth((x+8.)/-91.)
            return self.half+a*(self.start-self.half)+c*(self.end-self.half)-1.247*lv.smooth(-x/59.)*(1.-lv.smooth((-x-67.)/41.))
        if self.j==717:
            return self.half+(self.start-self.half)*a+3.766*lv.smooth((2.9-x)/5.5)*(1.-lv.smooth((-x-9.)/25.))
        return self.half+a*(self.start-self.half)+c*(self.end-self.half)
    def profile(self,x,y=0.):
        x,y=np.broadcast_arrays(np.asarray(x,dtype='d'),np.asarray(y,dtype='d'))
        # Never apply grade to the over-river portion. In particular the
        # southern end of Waterloo Bridge must clear BFI and Belvedere Road.
        value=self.b.top(x)
        a=ramp(x/self.lo)
        d=ramp((x-self.flat)/(self.hi-self.flat))
        if self.j==717:
            value=np.where(x>self.flat,self.b.top(self.flat),value)
            # South landing doubles back to Bankside via the centre ramp.
            pavement=5.166+lv.grade(self.b.origin(x,y))
            return value+(pavement-value)*a+d*(8.035-value)
        pavement=5.177+lv.grade(self.b.origin(x,y))
        return value+(a+d)*(pavement-value)
    def outside(self,x,s):
        return self.centre(x)+self.width(x)*s
    def side(self,s):return WALKS[self.j][int(s<0)]
    def flank(self,x,s):
        return self.outside(x,s)-s*self.side(s)[0]
    def trial(self,x,s):
        if self.j==717:
            return self.centre(x)+s*np.interp(x,[0.,273.3,276.78,324.7],[.797,.899,1.579,4.573])
        return self.outside(x,s)-s*(self.side(s)[0]*.534+.092)
    def lift(self,x):
        return .106*lv.smooth((np.minimum(x-self.lo,self.hi-x)-.66)/2.436)
    def projection(self,x,s):
        # offset to the main barrier, including the corner blocks on Lambeth.
        v=self.outside(x,s)-s*.157
        return v
    def knots(self,a=None,r=None,extras=(),step=2.901):
        a=self.lo if a is None else a
        r=self.hi if r is None else r
        pins=np.asarray([self.lo,self.lo+.66,self.lo+3.096,0.,self.l,self.flat,self.hi-3.096,self.hi-.66,self.hi,*self.b.steps,*extras])
        knot=np.unique(np.r_[a,pins[(pins>a+.0001)&(pins<r-.0001)],r])
        k=knot[np.r_[True,np.diff(knot)>.0001]]
        return np.r_[np.concatenate([np.linspace(u,v,max(1,int(ceil((v-u)/step))),endpoint=False)for u,v in zip(k,k[1:])]),r]
def public_spans(p,pad=.0,deck_only=False):
    """Reject surface decoration intruding on a bridge or stair. Subways
    with sufficient headroom remain eligible for district ground paths."""
    xy=np.asarray(p)[...,:2]
    hit=np.zeros(len(xy),bool)
    for b in BRIDGES:
        sec=Section(b)
        target=np.vstack((b.origin(sec.lo),b.origin(sec.hi)))
        radius=22.+pad
        ind=np.flatnonzero(np.all((xy>=target.min(0)-radius)&(xy<=target.max(0)+radius),1))
        if not len(ind):continue
        x,y=b.local(xy[ind]).T
        out=(x>=sec.lo-pad)&(x<=sec.hi+pad)&(abs(y-sec.centre(x))<sec.width(x)+pad)
        if b.j==717:out|=(x>-.3-pad)&(x<24.57+pad)&(abs(y-.81)<5.932+pad)
        if b.j==720:out|=(x>13.3-pad)&(x<29.67+pad)&(abs(y)<19.68+pad)
        if not deck_only:
            # Do not erase transverse roads and paths at grade under a bridge.
            # At Lambeth there is water immediately behind the stone gate.
            if b.j==716:out&=(x<4.7+pad)|(x>b.length-4.7-pad)
            elif b.j==717:out&=(x<-.3)|(x>308.)
            elif b.j==720:out&=(x<-.25)|(x>542.)
            else:out&=(x<-.15)|(x>b.length+.15)
        hit[ind[out]]=True
    return hit
def replace(j,raw):
    """The six 20c source objects are intact. Build a new UE rendition:
    keep masonry, steel arches, piers and DSM road geometry. Replace the
    stock lamp/rail, stripe, crude embankment ramp and steel deck of the
    Millennium where the mapped pedestrian routes split. No change to train
    tracks, the original edited bridge meshes or 20a/b."""
    b=INDEX[j]
    f=raw['f'];p=raw['p'];m=(raw['m']*512).astype('i')
    def idx(k):return pk.palette[k]['id']
    kill=np.isin(m,[idx(k)for k in ('Rail','Streetlamp','Stripe')])
    if j==717:
        assert np.all(m[120:168]==idx('Steel'))
        # Preserve the two pairs of Y-shaped steel legs.
        return pk.choose(raw,np.arange(120,168),np.zeros(3))
    if j!=716:
        assert np.array_equal(m[:120:12],[idx(k)for k in ('Granite','Portland','Slate','Stone','Stone')]*2)
        kill[:120]=True
    else:
        # Retain both pairs of obelisks. New landing walls stop at the lower
        # quay. Trim the cap of the massive granite footing to road level.
        for start in [0, next(i for i in range(95,600) if m[i]==idx('Granite')and m[i-1]==idx('Gold') and m[i+12]==idx('Portland'))]:
            used=np.unique(f[start:start+12]);p[used,2]=np.minimum(p[used,2],b.top(.0)-.028)
    xyz=p[f]
    x=b.local(xyz[...,:2])[:,:,0]
    vz=xyz[:,:,2]-b.top(x)
    upper=(vz.max(1)>.181)&(m==idx(b.edge))
    baluster=np.isin(f,np.unique(f[upper])).any(1)
    assert baluster.sum()==7680,(j,baluster.sum())
    kill|=baluster|(m==idx('Steel'))
    if j==720:
        mh=(m==idx('Marl'))
        top=mh&(vz.min(1)>-.018)
        for k,ii in [('Road',top),('Portland',mh&~top)]:
            tint=pk.palette[k]
            raw['m'][ii]=(tint['id']+.5)/512.
            raw['id'][ii]=pk.groups[tint['shader']]
    return pk.choose(raw,np.flatnonzero(~kill),np.zeros(3))
if __name__=='__main__':
    for j,b in INDEX.items():
        d=pk.prep(pk.objs[j],True)
        mod=replace(j,d)
        s=Section(b)
        x=s.knots(step=.26)
        z=s.profile(x,s.trial(x,1))
        print(b.label,len(d['f']),len(mod['f']),np.round([min(z),max(z),max(abs(np.diff(z)/np.diff(x)))],3))
