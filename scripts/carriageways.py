"""Surface infill between surveyed road fragments. Retain the author's
central streets and all of the Blender top surfaces. Use the combined
network only for determining kerb / crossing relationships.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cross_section import *
from collections import Counter,defaultdict
from shapely import BufferJoinStyle as Join
import hashlib
from scipy.interpolate import interp1d
GRID=.005
def flat(q):
    if q.is_empty:return sh.Polygon()
    if q.geom_type in ('MultiPolygon','Polygon'):return q
    x=sh.get_parts(sh.get_parts(q))
    res=sh.MultiPolygon(x[sh.get_type_id(x)==3].tolist())
    if not res.is_valid:res=res.buffer(0.)
    return res
def outer(shape):
    return flat(sh.intersection(flat(shape),ACTIVE,grid_size=GRID))
def filter_area(shape,tiny=.5,precision=.025,voids=2.971):
    q=sh.get_parts(shape)
    q=q[(sh.get_type_id(q)==3)&(sh.area(q)>tiny)]
    if not len(q):return sh.Polygon()
    if voids:
        r,ix=sh.get_rings(q,return_index=True)
        keep=(sh.area(sh.polygons(r))>=voids)|np.r_[True,ix[1:]!=ix[:-1]]
        q=sh.polygons(r[keep],indices=ix[keep])
    if precision:q=sh.simplify(q,precision)
    q=q[~sh.is_empty(q)]
    res=sh.MultiPolygon(q.tolist())
    if not res.is_valid:res=sh.buffer(res,0.)
    return res
def split(shape,clip):
    return flat(sh.difference(flat(shape),flat(clip),grid_size=GRID))
def merge(a,b):
    return flat(sh.union(flat(a),flat(b),grid_size=GRID))
def hold(name,q):
    if not q.is_valid:q=q.buffer(0.)
    pk.log(name,round(q.area),sh.get_num_geometries(q),sh.get_num_coordinates(q))
    record(name,q)
    return q
def precincts(w):
    islands=[];exact=[];gardens=[];ped=[];court=[];greenways=[]
    for k,t,v in w:
        if len(v)<4 or v[0]!=v[-1]or t.get('layer','0')not in ('0','ground') or t.get('level','0') not in ('0','0.0','G'):continue
        if t.get('covered') in ('yes','arcade') or t.get('bridge','no')!='no':continue
        q=sh.Polygon(v)
        if not q.is_valid:q=q.buffer(0.)
        if q.is_empty or not q.intersects(ACTIVE):continue
        kind=t.get('area:highway','')
        if kind=='traffic_island':islands.append(q)
        elif kind in MOTORS:exact.append(q)
        elif kind in ('footway','pedestrian','sidewalk')or(t.get('area')=='yes'and t.get('highway')in ('footway','pedestrian')):
            ped.append(q)
        elif t.get('leisure')in('park','garden')or t.get('landuse')in ('grass','village_green'):
            # Park outlines overlap buildings, roads and offices; only small
            # green enclaves or actual grass polygons get a green inlay.
            if t.get('landuse')=='grass' or t.get('leisure')=='garden':gardens.append(q)
    return blocks(islands),blocks(exact),blocks(ped),blocks(gardens)
def compact(g,d=.323,p=.042):
    a=sh.get_parts(g);a=a[(sh.get_type_id(a)==3)&(sh.area(a)>.31)]
    if not len(a):return sh.Polygon()
    x=sh.buffer(a,d,quad_segs=3,join_style=Join.round)
    y=sh.union_all(x,grid_size=.006)
    # Remove spiky gradients at T junctions, with smaller radii on alleyways.
    return filter_area(sh.buffer(y,-d,quad_segs=3),.27,p,1.177)
def assemble():
    w=database()
    islands,measured,ped,green=precincts(w)
    existing=geometry('old')
    original=geometry('sett')
    water=geometry('water')
    plots=Plots()
    # Buffer buildings before clipping the new area. This keeps tarmac off
    # the doorstep in recesses, particularly within former coach entrances.
    if '--use-limits'in sys.argv:footprints=geometry('limits')
    else:
        retained=[q for q in plots.struct if not q.is_empty and q.intersects(ACTIVE)]
        footprints=blocks(sh.buffer(np.asarray(retained),.546,quad_segs=2,join_style=Join.bevel),.007)
    hold('limits',footprints)
    margins=sh.buffer(water,1.421,quad_segs=3)
    exclude=merge(margins,footprints)
    exclude=merge(exclude,ped)
    exclude=merge(exclude,islands)
    rs=geometry('routes_road')
    side=geometry('routes_yard')
    timber=geometry('routes_setts')
    new=merge(measured,rs)
    # Low-speed side yards still have a navigable surface. Keep them
    # contiguous with the carriageway but use a flush threshold.
    regions=merge(new,merge(side,timber))
    regions=outer(hold("before_corners",regions))
    regions=compact(regions,.918,.051)
    regions=split(hold("before_limiting",regions),exclude)
    regions=hold('combined',filter_area(regions,1.63,.041,1.563))
    # A 0.12 m overlap seals the floor at the existing model edge.
    # Never lay asphalt across a documented square or a tagged sett lane.
    inherited=sh.buffer(existing,-.121,quad_segs=3)
    cover=filter_area(split(regions,inherited),.384,.036,.458)
    stone=filter_area(sh.intersection(cover,timber,grid_size=GRID),.58,.023,.446)
    reserve=split(cover,stone)
    garage=filter_area(sh.intersection(reserve,side,grid_size=GRID),.68,.024,.61)
    road=filter_area(split(reserve,garage),.663,.027,.746)
    hold('blacktop',road)
    hold('stone_lanes',stone)
    hold('service',garage)
    # Do not repeat the established stone at the sides of the road.
    ped=filter_area(split(outer(ped),merge(merge(margins,footprints),merge(regions,existing))),.683,.027,0.)
    hold('pedestrian',ped)
    hold('pedestrian_residual',filter_area(split(ped,original),.422,.023,.36))
    carry=merge(existing,regions)
    carry=filter_area(split(compact(outer(carry),.621,.048),islands),1.17,.059,2.791)
    hold('motor',carry)
    hold('refuge',outer(islands))
    # Private gardens included only as an inner, planted region. Do not
    # paint over entrances or mapped paths through them.
    if not green.is_empty:
        forbidden=merge(merge(geometry('green'),carry),margins)
        forbidden=merge(forbidden,merge(footprints,merge(original,ped)))
        paths=[sh.LineString(v)for k,t,v in w if t.get('highway')in ('footway','path','cycleway','steps')and outside(t)]
        hit=sh.intersects(np.array(paths),green)
        paths=sh.buffer(np.array(paths)[hit],1.01,quad_segs=3)
        forbidden=merge(forbidden,blocks(paths,.008))
        newg=split(sh.buffer(outer(green),-.256,quad_segs=4),forbidden)
        hold('greens',filter_area(newg,4.96,.049,0.))
    pk.log('Street sections ready')

if __name__=='__main__':assemble()
