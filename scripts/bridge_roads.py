"""Deck, footways, segregated cycles, markings and retaining walls.
Traffic split from contemporary mapped lane tags, inferred lateral widths."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from bridge_draw import *
from math import *
def slopes(d):
    for a,r in [(d.lo,0.),(d.l,d.hi)]:
        x=d.knots(a,r,step=1.8)
        p,q=(d.at(x,d.outside(x,s))for s in (-1,1))
        # Beams carry the deck over the BFI slab. Both ends at street
        # level seat on stone abutments rather than a hollow wedge.
        d.slab(p,q,'Road','Portland'if d.j==720 else 'Granite',thick=.886)
        start,end=(a,r)
        if d.j==720 and a>0:start=546.2
        if d.j==718 and a>0:start=259.
        x=d.knots(start,end,step=2.71)
        p,q=(d.at(x,d.outside(x,s)-s*.123)for s in (-1,1))
        shallow=[p.copy(),q.copy()]
        for i,v in enumerate((p,q)):
            low=shallow[i];low[:,2]=np.minimum(4.0+lv.grade(d.b.origin(x,v[:,1])),v[:,2]-1.986)
            d.band(translate(v,-.66),low,'Ashlar',flip=(i==0))
        t=-1 if a<0 else 0
        side=np.stack([p[t],q[t]])
        d.band(side,np.stack([shallow[0][t],shallow[1][t]]),'Granite',flip=a>0)
    # Paired bearings and edge beams in the span over Belvedere Road.
    if d.j==720:
        for x in (520.3,544.52):
            for y in (-9.42,9.42):
                h=d.profile(x,y)-.79
                for m in (d.vis,d.barrier):m.box((x,y,(h+4.7)*.5),(1.44,2.74,h-4.7),'Portland')
                d.vis.box((x,y,h-.367),(2.142,3.83,.755),'Stone',.055)
    if d.j==718:
        for y in (-6.53,6.53):
            for m in (d.vis,d.barrier):m.box((254.,y,6.8),(1.02,1.333,5.96),'Granite')
def stripes(d,a,b,fn,width=.101,period=None,run=None,col='Stripe',lift=.007):
    if b<=a:return
    if period is None:
        x=d.knots(a,b,step=2.679)
        off=fn(x)
        d.lane(x,off-width*.5,off+width*.5,lift,col,'Street',False)
        return
    for u in np.arange(a,b,period):
        v=min(b,u+run)
        if v-u<.043:continue
        x=d.knots(u,v,step=1.81)
        off=fn(x)
        d.lane(x,off-width*.5,off+width*.5,lift,col,'Street',False)
def island(d,x,lo,hi,h,mat):
    a=d.at(x,lo,h);b=d.at(x,hi,h)
    d.band(a,b,mat)
    d.band(translate(a,-h-.032),a,'Granite')
    d.band(b,translate(b,-h-.032),'Granite')
    for j in (0,-1):
        e=np.stack([a[j],b[j]])
        d.band(e,e-np.array([0,0,h[j]+.03]),'Granite',flip=j<0)
def bicycle(d,x,y,g,scale=1.):
    # Real geometry for the two wheels and frame, offset above the wet track.
    def v(i,j):
        a=x+i*g*scale;b=y+j*g*scale
        return (a,b,float(d.profile(a,b))+.011)
    def bar(a,b,w=.039):
        beam(d.close,v(*a),v(*b),w*scale,.006,'Crosswalk white')
    for u in (-.683,.681):
        points=[(u+.427*cos(r),.291*sin(r))for r in np.linspace(0,2*pi,21)]
        for l,r in zip(points,points[1:]):bar(l,r,.057)
    for a,b in [((-.678,0.),(-.207,-.41)),((-.678,0.),(-.118,0.)),((-.118,0.),(.272,-.393)),((.269,-.376),(-.195,-.375)),((-.119,.0),(-.247,-.478)),((-.4,-.478),(-.09,-.478)),((.677,0.),(.21,-.51)),((.211,-.51),(.426,-.51))]:bar(a,b,.066)
    d.notes['cycleSymbols']+=1
def roadway(d):
    slopes(d)
    x=d.knots(step=1.838)
    # The six road plates in the Blender export were distant visual scenery.
    # Their UE walking contact surface follows every interpolated beam joint.
    mid=d.b.steps
    d.band(d.at(mid,-d.half),d.at(mid,d.half),mode='')
    for s in [-1,1]:
        y=d.flank(x,s);edge=d.outside(x,s)
        w,cyc=d.side(s)
        z=d.lift(x)+.012
        p=d.at(x,y,z);kerb=d.at(x,y+s*.271,z+.003)
        far=d.at(x,edge,z+.011)
        d.band(p,kerb,'Granite',flip=s<0)
        d.band(kerb,far,'Concrete flags',flip=s<0)
        d.band(p,translate(p,-z-.106),'Granite',flip=s>0)
        d.band(far,translate(far,-z-.177),'Granite',flip=s<0)
        for q in [0,-1]:
            e=np.stack([p[q],far[q]])
            d.band(e,translate(e,-z[q]-.072),'Granite',flip=(s>0)==(q==0))
        # Kerb joints, gratings, linear edge paint.
        for u in np.arange(d.lo+2.,d.hi-1.,1.515):
            l=d.flank(u,s);v=float(d.profile(u,l)+d.lift(u)+.016)
            d.close.box((u,l+s*.137,v),(.011,.269,.006),'Recess',shade=.6)
        for u in np.arange(d.lo+6.,d.hi-5.,17.926):
            if abs(u)<1.5:continue
            l=d.flank(u,s)-s*.192;v=float(d.profile(u,l))+.017
            rot=rotate(-atan2(d.profile(u+.28,l)-d.profile(u-.28,l),.56),'y')
            d.close.box((u,l,v),(.552,.312,.019),'Cast',rot=rot)
            for i in range(-4,5):d.close.box((u+i*.052,l,d.profile(u+i*.052,l)+.027),(.022,.203,.006),'Recess dark',rot=rot)
        y1=lambda u:d.flank(u,s)-s*.165
        if not cyc:
            stripes(d,d.lo+.575,d.hi-.24,y1,.082,col='Stripe')
        else:
            # Separate the cycle track from motor lanes with a tapered upstand.
            xk=d.knots(d.lo+4.62,d.hi-5.0,step=2.047)
            o=d.flank(xk,s)-s*cyc
            t=lv.smooth(np.minimum(xk-xk[0],xk[-1]-xk)/1.497)
            island(d,xk,o-.183*t-.031,o+.183*t+.031,.012+.111*t,'Granite')
            stripes(d,d.lo+1.,d.hi-1.,lambda u:d.flank(u,s)-s*(cyc+.317),.094)
            dual=cyc>3.35
            if dual:stripes(d,d.lo+3.4,d.hi-2.6,lambda u:d.flank(u,s)-s*cyc*.5,.086,3.,1.19)
            for u in np.arange(d.lo+14.7,d.hi-6.3,41.998):
                if dual:
                    for direction in [-1,1]:
                        bicycle(d,u,d.flank(u,s)-s*cyc*(.25 if direction==s else .712),direction)
                else:bicycle(d,u,d.flank(u,s)-s*cyc*.46,s,.92)
    # Lane divisions and direction switch follow the original way segmentation.
    a=d.lo+1.8;b=d.hi-1.8
    def road(x,t=0.):
        left=d.flank(x,1)-d.side(1)[1]
        right=d.flank(x,-1)+d.side(-1)[1]
        return left*(.5+t)+right*(.5-t)
    if d.j==716:
        centre=lambda u:road(u,np.interp(u,[-28.,38.9,76.8,266.],[1/6,1/6,-1/6,-1/6]))
        stripes(d,a,b,centre,.124,6.,4.47)
        stripes(d,a,36.5,lambda u:road(u,-1/6),.094,6.,1.97)
        stripes(d,84.4,b,lambda u:road(u,1/6),.094,6.,1.97)
    elif d.j==719:
        for k in (-.3,-.1,.1,.3):
            stripes(d,a,b,lambda u:road(u,k),.119 if k==.1 else .097,6.,4.91 if k==.1 else 2.08)
    else:
        stripes(d,a,b,road,.118,6.,4.074)
        if d.j==714:
            for t in (-.25,.25):stripes(d,a,b,lambda u:road(u,t),.103,6.,1.97)
        elif d.j==720:
            for s in (-1,1):
                for f,g in ((a,138.),(484.,b)):
                    stripes(d,f,g,lambda u:road(u,.248*s),.1,6.,1.982)
    # Original obelisk and raised cutwater blocks.
    if d.j==716:
        for t in [1.50,d.l-1.50]:
            for s in [-1,1]:
                d.barrier.box((t,s*(d.half+.731),d.b.z(t)+1.673),(2.541,2.691,3.5),'Granite')
        for t in d.b.supports:
            for s in [-1,1]:
                d.barrier.box((t,s*d.half,d.b.z(t)-.794),(3.188,2.512,3.33),'Granite')
    for s in (-1,1):
        t=d.knots(step=3.)
        ty=d.trial(t,s);pose=d.at(t,ty,d.lift(t)+.021)
        d.ledger('left'if s==1 else 'right',pose)
