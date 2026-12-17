import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Offline cartographic additions from existing licensed local street records.
The locations and bearings are in the survey coordinates, never screen pixels."""
from groundplan import *
from undercroft import BURGER,MIX,DOGS,COFFEE,HUNGER
from collections import defaultdict
from math import degrees
def names():
    by=defaultdict(list)
    kinds={'primary':1,'secondary':1,'tertiary':2,'residential':2,'unclassified':2,'pedestrian':3,'footway':3,'service':3,'living_street':2}
    special={"The Queen's Walk","Golden Jubilee Bridge","Westminster Bridge","Jubilee Walkway","Festival Terrace","Riverside Walk","Victoria Embankment","South Bank","Broad Sanctuary","Horse Guards Parade"}
    for _,t,v in lots()['ways']:
        key=t.get('highway','');name=t.get('name','')
        if key not in kinds or not name or len(v)<2 or t.get('tunnel')=='yes' or len(name)>32:continue
        if key=='footway' and (name not in special or name in ['Victoria Embankment','Broad Sanctuary','Westminster Bridge']):continue
        seg=sh.intersection(sh.LineString(v),domain())
        if seg.length>6:by[name,kinds[key]].extend([p for p in sh.get_parts(seg) if p.length>1])
    places=[]
    for name,k in sorted(by,key=lambda p:(p[1],p[0])):
        g=sh.line_merge(sh.union_all(by[name,k]))
        for part in sorted(sh.get_parts(g),key=lambda p:-p.length):
            size=part.length
            if size<16:continue
            count=max(1,round(size/57.))
            inds=sorted(range(count),key=lambda j:abs(j-(count-1)/2))
            for j in inds:
                dist=(j+.5)*size/count
                limit=min(17.,dist,size-dist)
                left=part.interpolate(dist-limit);right=part.interpolate(dist+limit)
                centre=part.interpolate(dist)
                if left.distance(right)<limit*1.851:continue
                if sh.LineString([left,right]).distance(centre)>1.26:continue
                x,y=centre.x,centre.y
                if any(name==el[0] and (el[1]-x)**2+(el[2]-y)**2<39.**2 for el in places):continue
                bearing=(degrees(atan2(left.y-right.y,right.x-left.x))+90.)%180.-90.
                # A thin diagonal label remains legible on a pedestrian route without touching the next turn.
                v=max(1.8 if k==1 else (2.92 if k==2 else 3.44),9.*len(name)/max(20.,min(size,72.)))
                places.append((name,x,y,bearing,k,v))
    return places
def corners(h,l,r,b,f):
    return [h.world(u,v)[:2].tolist() for u,v in [(l,f),(r,f),(r,b),(l,b)]]
def marks():
    # Object locations and safe arrival points need not be the same.
    sites=[(48.504,-50.947),(174.,14.),(168.331,116.82),(177.608,124.217),(197.,146.2),(-547.05,-551.348),
         (109.78,-234.85),(115.771,-165.529),(125.967,-94.948),(108.176,-57.765),(103.516,-307.348),(-352.423,35.77)]
    for h in [COFFEE,BURGER,MIX,DOGS]:sites.append(tuple(h.p[:2]))
    from riverhall import RF
    from liftwork import CAR
    sites+=[CAR.p[:2],RF.world(41.093,4.47)[:2],RF.world(57.461,-11.173)[:2],RF.world(26.14,-9.29)[:2]]
    from showman import POPS,COCKTAILS,MINT
    from ironbridge import J
    sites+=[POPS.p[:2],COCKTAILS.p[:2],J.world(326.32,.032)[:2],MINT.world(13.94,-5.337)[:2]]
    sites+=[J.world(x,y)[:2]for x,y in [(4.563,14.716),(-46.661,18.598),(-46.661,26.966),(-46.661,34.722)]]
    sites+=[J.world(x,y)[:2]for x,y in [(-1.508,3.783),(-40.704,8.081),(41.977,7.26),(41.208,-14.412)]]
    return sites
def draw(pen,xy,S):
    def p(e,n):return xy(e,-n)
    def poly(points,colour,edge):
        a=[p(x,y)for x,y in points]
        pen.polygon(a,colour)
        pen.line(a+[a[0]],edge,width=1,joint='curve')
    def picnic(k):
        h=HUNGER;x,y=k
        poly(corners(h,x-.941,x+.941,y-.372,y+.372),'#DED6CB','#D1CCBE')
    from riverhall import RF
    from liftwork import CAR
    poly(corners(RF,-3.331,81.47,-17.407,-1.89),'#F3F0EB','#DCD9D6')
    for x in [14.7,60.5]:
        poly(corners(RF,x-2.31,x+2.31,-17.461,-6.69),'#E2DFDB','#D2CECA')
        if S>1.72:
            for i in range(6):
                a=-7.36-i*1.757
                pen.line([p(*RF.world(u,a)[:2])for u in [x-2.31,x+2.31]],'#C9C4BE',width=1)
    poly(corners(RF,21.911,30.427,-12.371,-6.185),'#A5D8F5','#82C8F0')
    poly(corners(RF,40.611,50.361,-11.443,-7.364),'#F8DEC2','#E3C6AA')
    poly(corners(CAR,-1.412,1.412,-1.419,1.419),'#CCD8DE','#9DB7C0')
    from showman import POPS,COCKTAILS,MINT
    from ironbridge import J
    # Two sides of the railway passage. Keep the continuous road visible.
    poly([J.world(*k)[:2]for k in [(-34.42,7.877),(3.488,8.402),(4.637,10.713),(4.637,39.112),(3.122,40.146),(-34.42,42.417)]],'#EFECE8','#DBD6CC')
    poly(corners(J,-49.12,-46.65,7.938,38.651),'#EDEAE6','#D8D5CC')
    poly(corners(J,-46.694,-46.283,7.938,38.626),'#F2C9A9','#E8B495')
    if S>1.85:
        for d in [23.223,30.886]:
            pen.line([p(*J.world(u,d)[:2]) for u in [-49.13,-46.408]],'#C9C5BC',width=1)
    for h in [POPS,COCKTAILS]:poly(corners(h,-2.221,2.221,-1.046,1.046),'#F8DFC8','#D7BAAA')
    poly(corners(MINT,9.47,18.63,-2.58,3.47),'#C0E9C8','#ADE2BE')
    poly(corners(J,324.918,327.719,-1.368,1.431),'#C9D6DE','#9CB7BD')
    from summergate import GATE
    from cocinita import H as FOOD
    from courtlights import BAR
    poly([GATE.world(*k)[:2]for k in [(-2.7,.09),(-11.,.09),(-18.42,1.34),(-23.72,11.11),(-24.5,14.95),(-16.,18.),(.5,12.),(4.12,1.02)]],'#FBF1DF','#F3E2C8')
    for h in [COFFEE,BURGER,MIX,DOGS,BAR,FOOD]:
        w,d=(h.w*.5,1.21)if h.w else (4.133,1.28)if h is BAR else (2.793,1.331)
        poly(corners(h,-w,w,-d,d),'#F8E1C1','#D4BEA8')
    for x,y in [(323.591,13.08),(323.434,16.055),(323.371,19.072),(323.58,22.236)]:picnic((x,y))
    for e,n,r,c,b in [(168.331,116.82,5.411,'#F5E6CD','#DDC6A9'),(168.331,116.82,2.9,'#E8D6C3','#E9CDAB')]:
        x,y=p(e,n);s=r*S;pen.ellipse((x-s,y-s,x+s,y+s),c,b)
    # The London Eye wheel line in plan.js is already projected. End hubs are at (E, -N).
    for x,y in [(95.9,119.4),(108.7,-5.5)]:
        a,b=xy(x,y);r=S*1.74;pen.ellipse((a-r,b-r,a+r,b+r),'#EAC08E','#BB906D')
def main():
    signs=names();mark=marks()
    initial='#pragma once\n#include "CoreMinimal.h"\n// Data © OpenStreetMap contributors, ODbL. Generated by scripts/green/waybill.py\nnamespace ThamesStreets\n{\n    struct FLabel {const TCHAR* Name; double X,Y,Bearing; int32 Kind; double At;};\n    inline constexpr FLabel Labels[]={\n'
    out=initial+''.join('        {TEXT('+json.dumps(s,ensure_ascii=False)+'),%.3f,%.3f,%.3f,%i,%.3f},\n'%(x,y,angle,k,z) for s,x,y,angle,k,z in signs)+'    };\n'
    out+='    struct FPoint {double E,N;};\n    inline constexpr FPoint Marks[]={\n'
    out+=''.join('        {%.4f,%.4f},\n'%(e,n)for e,n in mark)
    out+='    };\n}\n'
    (ROOT/'Thames/Source/Thames/ThamesStreets.h').write_text(out,encoding='utf8')
    print(len(signs),sorted(set(s[0]for s in signs)))
if __name__=='__main__':main()
