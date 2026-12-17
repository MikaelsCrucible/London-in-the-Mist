import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Reversible cuts through the 20 surveyed public thresholds in the green patch.
Everything is authored in each unit's jamb frame.  Render and walk polygons are
clipped together. New lintels, treads and returns live in a separate tile layer.
Never carve an instance prototype shared with another storefront.
"""
from threshold_survey import *
from doorframe import *
from instances import attach
from exterior import Package
from collections import defaultdict,Counter
import json,re,math
SOURCES=['Green 20 / measured doorways in the archived city. Fittings and interiors are interpretations, not retail floor surveys.']
def header(e):
    return e.s.name+' #'+str(e.i)

class Doorwork:
    def __init__(self,stage='skylark'):
        self.q=StreetBook(stage);self.c=Slice(self.q)
        self.p=Package('Doorways',SOURCES);self.moves={};self.ignored=Counter()
        self.ref=Counter()
        for r in self.q.raw:
            self.ref[r[10]]+=1
    def clear(self,e,lo,hi,func=None):
        assert np.all(np.subtract(hi,lo)>.0005)
        for rec,d,a,ii in visible_boxes(e.s,self.q,lo,hi):
            label,tier,j,k,g,proxy,n,t=rec
            if tier in ('Crowd','Foliage','Ground','Grass','Trees'):continue
            mid=g[2:7];token=(label,g,tuple(t))
            if token in self.moves:continue
            if func and not func(rec,d,a,ii):continue
            if e.i in (12,13,14) and tier=='Terraces':
                if mid in {'549c5','26ac1','715b8','aa952'}:
                    self.relocate(rec,e);continue
                if mid=='a2f9b' and e.i==13:
                    self.relocate(rec,e,.965*(1 if a[:,:,0].mean()>0 else -1),.122);continue
                if mid=='4c651' and e.i==14:
                    if abs(a[:,:,0].mean())<.59:self.relocate(rec,e)
                    continue
                continue
            if e.i==19 and n>1 and tier=='Blocks':
                self.relocate(rec,e);continue
            if n!=1 or self.ref[g]>1:
                self.ignored[(e.i,tier,mid)]+=1;continue
            self.c.cut(rec,e.h,lo,hi,header(e))
    def relocate(self,rec,e,dx=None,dy=0):
        label,tier,j,k,g,proxy,n,t=rec
        a=dict(actor=label,mesh=g,transform=t,reason=header(e))
        if dx is not None:
            dv=e.h.world(dx,dy)-e.h.p
            a['destination']=[float(t[0]+dv[1]*100),float(t[1]+dv[0]*100),*t[2:]]
        self.moves[label,g,tuple(t)]=a
    def open(self,e):
        z=e.level;i=e.i
        left=e.r+.008;start=min(e.approach,-.473);end=max(e.y+.433,.699)
        if i in (6,7,8,9,10,11):end=.905
        if i==16:end=.868
        if i==17:end=.761
        # Old pivot plate and original pane are part of static and walk tiles.
        # Keep the street intact below the riser and the existing overhead beam.
        self.clear(e,[-left,start,min(z,e.outside)+.016],[left,end,z+e.head+.003])
        if i in (0,5):
            # Make a narrow break in the magazine / checkout island. Keep both ends.
            self.clear(e,[-.614,.581,z+.035],[.64,2.666,z+2.204])
        if i in (6,7,8,9,10,11):
            self.clear(e,[-.557,.891,z+.018],[.557,2.84,z+2.18])
        if i in (12,13):
            self.clear(e,[-.573,.378,z+.032],[.573,min(e.s.depth-.82,2.369),z+2.22])
        if i==14:
            self.clear(e,[-.607,.411,z+.032],[.607,1.954,z+2.209])
        if i==16:
            self.clear(e,[-.712,.499,z+.025],[.561,2.466,z+2.182])
        if i in {15,18,19}:
            from vestibules import furnish
            furnish(self,e)
        threshold(e,self.p,'Dressed' if i in (6,7,8,9,10,11,12,13,15) else 'Portland')
        landing(self.p,e)
        self.p.notes.append(dict(unit=i,street=e.outside,sill=e.level,width=e.o,opening=e.mode,name=e.s.name))
    def save(self):
        print('ignored',self.ignored)
        print('moves',Counter(x['mesh'][2:7]for x in self.moves.values()))
        self.p.save()
        self.c.save(self.p.name)
        attach(self.p.name,list(self.moves.values()))

def landing(p,e):
    # Walkable floor behind the cut, avoiding projecting a slab under neighbouring businesses.
    n=Module()
    i=e.i;z=e.level
    a=max(-e.s.h.w*.5-e.s.x+.119,-4.855);b=min(e.s.h.w*.5-e.s.x-.119,4.855)
    y0=e.y+.261;y1=e.s.depth-.134
    if i in (15,18,19):return
    if i==14:y1=2.361
    if i==16:a=-2.381;b=.756
    if i==17:y1=2.642
    def wall(x,y,w,d,h=2.446):
        n.box((x,y,z+h*.5-.019),(w,d,h+.038),'Portland')
    n.box(((a+b)*.5,(y0+y1)*.5,z-.067),(b-a,y1-y0,.137),'Portland')
    # Backstop behind the visible shelving / service run. The display is not a passage.
    if i in range(6,12):
        wall(0.,7.419,min(13.528,e.s.h.w-.12),.159)
        if i!=9:wall(-1.74,5.642,4.567,.61,1.052)
    if i in (12,13):
        wall(0,y1-.31,b-a,.361,2.211)
        for s in (-1,1):
            wall(1.65*s,.809,1.036,.576,1.32)
            wall((1.842 if i==13 else .87)*s,(1.74 if i==13 else 3.182),1.574,.706,1.226)
    if i==14:
        wall(0.,2.373,4.69,.188,1.326)
    if i==17:wall(.075,2.693,b-a,.272)
    collision(p,n,e.h.p,e.h.a,e.s.name)

if __name__=='__main__':
    work=Doorwork()
    for e in profiles():
        if len(sys.argv)>1 and str(e.i) not in sys.argv[1:]:continue
        print('doorway',header(e),flush=True);work.open(e)
    work.save()
