"""Fit a standalone game station to the OSM street and District platform axes."""
from math import atan2,cos,sin,hypot

# Local +X goes east along the island platform, +Y north. Height values are
# game clearances in metres AOD. OSM layer values are not physical depths.
START=(-3655.28,-1174.91)
ISLAND=[(-3622.94,-1175.82),(-3536.09,-1178.8)]
ANGLE=atan2(ISLAND[1][1]-ISLAND[0][1], ISLAND[1][0]-ISLAND[0][0])
HALL, UPPER, DEEP=3.49,-.21,-17.43
NORTH=8.1
UPPER_END=119.
DEEP_END=138.
# The deep lines are spread apart to keep the playable tunnel envelopes separate.
PLATFORMS={
    '1':('District / Circle','Westbound',UPPER,-5.22,-7.06,32.42,UPPER_END,'w164313014'),
    '2':('District / Circle','Eastbound',UPPER,5.22,7.06,32.42,UPPER_END,'w154293373'),
    '3':('Piccadilly','Westbound',DEEP,-24.2,-25.92,35.,DEEP_END,'w687161522'),
    '4':('Piccadilly','Eastbound',DEEP,-9.8,-8.08,35.,DEEP_END,'w687161523')
}


def world(x,y):
    return (START[0]+x*cos(ANGLE)-y*sin(ANGLE),START[1]+x*sin(ANGLE)+y*cos(ANGLE))


def local(x,y):
    u,v=x-START[0],y-START[1]
    return u*cos(ANGLE)+v*sin(ANGLE),-u*sin(ANGLE)+v*cos(ANGLE)


def cut_ground(out):
    """Cut the public stairs and open railway cutting from the *studio copy* only.
    The uncut ground is retained for terrain placement before the Blender substitution.
    """
    import json
    import shapely as sh
    from build import dump
    cuts=[(4.06,y-1.8,14.36,y+1.8) for y in (0,NORTH)]
    cuts.extend([(13.84,-18.98,31.76,12.22),(31.55,-10.23,123.14,10.23),(31.51,-19.06,46.38,-14.35),(14.95,12,18.97,17.89)])
    hole=sh.union_all([sh.Polygon([world(a,b),world(c,b),world(c,d),world(a,d)]) for a,b,c,d in cuts])
    manifest=json.loads((out/'manifest.json').read_text())
    result={}
    removed=0
    for row in manifest['tiles']:
        if not hole.intersects(sh.box(*row['bounds'])):
            continue
        tile=json.loads((out/(row['tile']+'.json')).read_text())
        base=tile['ground']
        edited=dict(vertices=[],faces=[],materials=[])
        for face,mat in zip(base['faces'],base['materials']):
            points=[base['vertices'][i] for i in face]
            # GEOS linearly interpolates vertex Z on clipped 3D edges, but new
            # corners of an entirely internal hole require the original plane.
            poly=sh.Polygon([v[:2] for v in points])
            if hole.intersects(poly):
                kept=poly.difference(hole)
                removed+=poly.area-kept.area
                triangles=sh.get_parts(sh.constrained_delaunay_triangles(kept))
                (x,y,z),(u,v,h),(p,q,r)=points
                det=(u-x)*(q-y)-(p-x)*(v-y)
                def elevation(a,b):
                    l=((a-x)*(q-y)-(b-y)*(p-x))/det
                    k=((u-x)*(b-y)-(v-y)*(a-x))/det
                    return z+l*(h-z)+k*(r-z)
                pieces=[[(a,b,elevation(a,b)) for a,b in sh.orient_polygons(t).exterior.coords[:3]]
                        for t in triangles if t.area>1e-8]
            else:
                pieces=[points]
            for tri in pieces:
                i=len(edited['vertices'])
                edited['vertices'].extend(tri)
                edited['faces'].append([i,i+1,i+2])
                edited['materials'].append(mat)
        result[row['tile']]=edited
    if abs(removed-hole.area)>.015:
        raise ValueError(f'Incomplete terrain opening: {removed} vs {hole.area}')
    dump(out/'excavation.json',dict(area=removed,tiles=result))
    print(f'Studio terrain openings: {len(result)} tiles, {removed:.2f} m²')


def check_survey(folder,out):
    """Confirm the revision of the local public ways before placing level geometry."""
    import osmium as osm
    import pyproj
    from source import GRID, ORIGIN, PBF
    from build import dump
    anchors={25449047,200447623,104640170,25449051,25449052,25449050,25818535,
             164313014,154293373,687161522,687161523,700857861,745968010}
    pyproj.datadir.append_data_dir(str(folder.resolve()))
    proj=pyproj.Transformer.from_crs(4326,27700,always_xy=True,only_best=True)
    proj.transform(-.175,51.493)
    if GRID not in proj.get_last_used_operation().definition:
        raise ValueError('OSTN15 is required')
    ways={}
    for w in osm.FileProcessor(str(folder/PBF),osm.osm.WAY|osm.osm.NODE).with_locations().with_filter(osm.filter.IdFilter(list(anchors))):
        if not w.is_way() or w.id not in anchors:
            continue
        line=[]
        for n in w.nodes:
            x,y=proj.transform(n.lon,n.lat)
            line.append([round(x-ORIGIN[0],2),round(y-ORIGIN[1],2)])
        ways['w'+str(w.id)]=line
    if len(ways)!=len(anchors):
        raise ValueError('OSM station ways changed. Check station placement.')
    for actual,expected in zip([ways['w25449047'][0],*ways['w164313014'][:2]],[START,*ISLAND]):
        if hypot(actual[0]-expected[0],actual[1]-expected[1])>.2:
            raise ValueError('Station alignment no longer matches survey')
    dump(out/'railways.json',dict(credit='© OpenStreetMap contributors, ODbL 1.0',ways=ways))


if __name__=='__main__':
    from build import OUT
    check_survey(OUT/'source',OUT/'studio')
    cut_ground(OUT/'studio')
