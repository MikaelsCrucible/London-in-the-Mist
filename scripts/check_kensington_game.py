"""Re-open the actual TMS4 buffers, then test arrivals and walks against a Blender BVH."""
import json
import math
from pathlib import Path
import struct
import sys

from mathutils.bvhtree import BVHTree
from mathutils import Vector
import numpy as np


def check(base):
    manifest = json.loads((base/'district.json').read_text(encoding='utf8'))
    meshes = json.loads((base/'geometry.json').read_text(encoding='utf8'))['meshes']
    cells = manifest['cells']
    assert len(set(c['tile'] for c in cells))==len(cells)==370
    assert sum(len(c['lamps']) for c in cells)==193
    assert all(len(lamp)==8 for c in cells for lamp in c['lamps'])
    origins = {'Foot'+c['id']:c['origin'] for c in cells}
    refs = set(origins)|{'View'+c['id'] for c in cells}
    for c in cells:
        refs.update(c['kits'])
        for kit,items in c['kits'].items():
            for row in items:
                assert len(row)==10 and abs(math.hypot(*row[3:7])-1)<.0001
    assert len(refs)==len(meshes) and refs=={m['id'] for m in meshes}
    for name,size in [('Normal',4096),('Finish',4096),('Chart',4096)]:
        assert (base/(name+'.bgra')).stat().st_size==size*size*4
    points,indices = [],[]
    for m in meshes:
        raw = (base/'mesh'/(m['id']+'.bin')).read_bytes()
        tag,n,t,ch = struct.unpack_from('<4sIII',raw)
        assert tag==b'TMS4' and t==m['triangles']==sum(s[1] for s in m['materials'])
        walk = m['id'] in origins
        assert walk==m['collision'] and ch==(0 if walk else 3)
        assert len(raw)==16+n*12+t*(12 if walk else 102)
        p = np.frombuffer(raw,'<f4',3*n,16).reshape(-1,3)
        f = np.frombuffer(raw,'<i4',3*t,16+12*n).reshape(-1,3)
        assert np.isfinite(p).all() and f.min()>=0 and f.max()<n
        if walk:
            indices.extend((f+len(points)).tolist())
            points.extend(((p+origins[m['id']])/100).tolist())
        else:
            assert all(s[0] in ('Street','Window') for s in m['materials'])
            uv = np.frombuffer(raw,'<f4',18*t,16+n*12+t*30)
            assert np.isfinite(uv).all()
    print('Checked',len(refs),'meshes,',len(indices),'collision triangles',flush=True)
    tree = BVHTree.FromPolygons(points,indices,all_triangles=True)
    del points,indices

    def floor(x,y,z):
        for dx,dy in ((0,0),(.089,0),(-.089,0),(0,.089),(0,-.089)):
            p,n,_,_ = tree.ray_cast((x+dx,y+dy,z+.284),(0,0,-1),.631)
            if p is not None and abs(n.z)>.591:
                if tree.ray_cast((x,y,p.z+.319),(0,0,1),1.56)[0] is not None:
                    raise ValueError(('headroom',x,y,p.z))
                return p.z
        raise ValueError(('gap',x,y,z))

    assert len(manifest['stops'])==9
    mandatory = []
    for x,y,z,_,_ in manifest['stops']:
        def distance(c):
            a,b,r,s = c['bounds']
            u,v = x-c['origin'][0],y-c['origin'][1]
            return math.hypot(max(0,a-u,u-r),max(0,b-v,v-s))
        assert any(distance(c)<1 for c in cells)
        mandatory.append(sum(distance(c)<11500 for c in cells))
        assert abs(floor(x/100,y/100,z/100)-z/100)<.02
    print('9 safe arrivals, mandatory cells by stop',mandatory)
    tests = json.loads((base/'kensington.json').read_text())['tests']
    assert len(tests)==9
    assert manifest['version']==2 and len(manifest['labels'])>10
    assert len(manifest['guides'])==len(tests)
    for guide,(name,route) in zip(manifest['guides'],tests.items()):
        assert guide['name']==name.replace('_',' ').title()
        line = np.asarray(guide['points'])/100.
        assert np.allclose(line[[0,-1]],np.asarray(route['points'])[[0,-1]],atol=.02)
        assert np.linalg.norm(np.diff(line[:,:2],axis=0),axis=1).max()<.101
        for a,b in zip(line,line[1:]):
            assert abs(floor(*b)-b[2])<.03
            mid = (a+b)*.5
            assert abs(floor(*mid)-mid[2])<.28
    # Continue straight from the Tube arrival, following the exit yaw.
    # Reserve room for the sprint, slide and a late interaction on the island.
    origin = tests['district_west']['points'][-1]
    yaw = math.radians(-88.035)
    end = [origin[0]+10*math.cos(yaw),origin[1]+10*math.sin(yaw),origin[2]]
    tests['Island_slide'] = {'points':[origin,end]}
    count,bad = 0,[]
    for name,route in tests.items():
        for sign in (1,-1):
            path = route['points'][::sign]
            z = floor(*path[0])
            try:
                for a,b in zip(path,path[1:]):
                    steps = math.ceil(math.dist(a[:2],b[:2])/.10)
                    for i in range(steps):
                        dx,dy = ((b[k]-a[k])/steps for k in (0,1))
                        x,y = a[0]+dx*i,a[1]+dy*i
                        d = Vector((dx,dy,0))
                        u = d.normalized()
                        for h in (.307,.709,1.077,1.682):
                            for side in (-.145,.145):
                                src = (x-side*u.y,y+side*u.x,z+h)
                                hit = tree.ray_cast(src,u,d.length+(.017 if h<.42 else .17))[0]
                                if hit is not None:
                                    raise ValueError(('wall',src,hit[:]))
                        # Approximate the upright capsule with a stack of radius-15 cm
                        # spheres. This cannot replace the engine's continuous sweep.
                        for level in range(13):
                            centre = (x,y,z+.45+level*(1.18/12))
                            if tree.find_nearest(centre,.15)[0] is not None:
                                raise ValueError(('body',centre))
                        ground = floor(x+dx,y+dy,z)
                        if abs(ground-z)>.2803:
                            raise ValueError(('step',x,y,z,ground))
                        z = ground
                        count += 1
                    if abs(z-b[2])>=.31:
                        raise ValueError(('level',b,z))
            except ValueError as error:
                bad.append((name,sign,str(error)))
    print('Steps',count,'failed traversals',len(bad),bad)
    if bad:
        raise ValueError('Inspect failed traversals')


if __name__=='__main__':
    check(Path(sys.argv[-1]))
