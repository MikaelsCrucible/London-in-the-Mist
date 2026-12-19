"""Blender-side scene assembly and street-height cameras."""
from collections import defaultdict
from math import floor, pi, atan2, hypot
import json
import sys

import bpy
from mathutils import Vector, Euler

from forms import tower, station, furniture, facade, exhibition


class Terrain:
    """Resolve contact heights against the final mesh, including road-edge vertices."""
    def __init__(self):
        self.cells = defaultdict(list)

    def add(self, mesh):
        vs = mesh['vertices']
        for (i,j,k),material in zip(mesh['faces'], mesh['materials']):
            a,b,c = vs[i],vs[j],vs[k]
            xs,ys,_ = zip(a,b,c)
            for u in range(floor(min(xs)/8),floor(max(xs)/8)+1):
                for v in range(floor(min(ys)/8),floor(max(ys)/8)+1):
                    self.cells[u,v].append((a,b,c,material))

    def __call__(self,x,y,*,surface=False):
        for (u,v,z),(p,q,h),(r,s,t),material in self.cells[floor(x/8),floor(y/8)]:
            d=(p-u)*(s-v)-(q-v)*(r-u)
            if abs(d)<1e-10:
                continue
            a=((x-u)*(s-v)-(y-v)*(r-u))/d
            b=((p-u)*(y-v)-(q-v)*(x-u))/d
            if a>=-1e-7 and b>=-1e-7 and a+b<=1.0000001:
                height=z+a*(h-z)+b*(t-z)
                return (height,material) if surface else height
        raise ValueError(f'No terrain for {x}, {y}')


def place(m, materials):
    key = 'SK_%d_%d' % tuple(floor(v/128) for v in m.xy)
    group=bpy.data.collections[key]
    mesh=bpy.data.meshes.new(m.name)
    mesh.from_pydata(m.v,[],m.f)
    if mesh.validate():
        raise ValueError(m.name)
    names=sorted(set(m.m))
    for name in names:
        mesh.materials.append(materials[name])
    mesh.polygons.foreach_set('material_index',[names.index(k) for k in m.m])
    mesh.update()
    obj=bpy.data.objects.new(m.name,mesh)
    obj.location=(*m.xy,m.z)
    obj.rotation_euler.z=m.angle
    group.objects.link(obj)
    for value,x,y,z,w,size,col,angle in m.labels:
        data=bpy.data.curves.new(value,'FONT')
        data.body=value
        data.align_x='CENTER'
        data.align_y='CENTER'
        data.size=min(size,w/max(1,len(value)*.73))
        data.extrude=.009
        data.materials.append(materials[col])
        # A station label must never claim the name of an inspection camera.
        text=bpy.data.objects.new('Sign • '+value,data)
        text.parent=obj
        text.location=(x,y,z)
        text.rotation_euler=Euler((pi/2,0,angle))
        group.objects.link(text)
    return obj


VIEWS = [
    ('Lawn',(-3913,-749,1.65),(-3855,-712,32),19),
    ('Campus',(-3996,-851,96),(-3856,-705,28),36),
    ('Library',(-3871,-721,1.66),(-3928,-727,9),26),
    ('Entrance',(-3664,-623,1.65),(-3689,-628,11),18),
    ('Station',(-3658,-1138,1.65),(-3655,-1155,3.6),25),
    ('Thurloe',(-3647,-1148,1.68),(-3613,-1137,3.35),29),
    ('Exhibition',(-3653,-802,1.68),(-3648,-736,8),23),
    ('Science',(-3644,-809,1.68),(-3663,-796,10),21),
    ('NaturalHistory',(-3803,-1031,1.65),(-3813,-978,21),18),
]


def assemble(directory,scene,materials,grade):
    studio='--studio' in sys.argv
    if studio:
        import boulevard, imperial, campus, planting, fittings, arcade, thurloe, metro
        VIEWS[:0]=[
            ('Arrival',(-3665.2,-646,1.65),(-3689,-628,10.7),23),
            ('Portico',(-3674.2,-627.1,1.62),(-3689,-627,3.5),24),
            ('Atrium',(-3669.7,-598,1.66),(-3690,-612,8.1),22),
            ('Frames',(-3674,-648,1.43),(-3685,-633,3.15),28),
            ('ReadingRoom',(-3882,-729,1.58),(-3920,-722,6.78),28),
            ('Quad',(-3888,-742,1.67),(-3910,-699,6.12),24),
            ('TowerSteps',(-3867,-741,1.6),(-3855,-714,9.6),27),
            ('Northbound',(-3663,-670,1.67),(-3684,-608,7.85),32),
        ]
        VIEWS.extend([
            ('Pelham',(-3655.66,-1205.2,1.68),(-3655.66,-1192,3.68),26),
            ('Faience',(-3651.97,-1200.35,1.67),(-3642.63,-1195.58,4.12),23),
            ('Ironwork',(-3657.63,-1145.8,1.64),(-3655.11,-1154.77,3.44),23),
            ('Arcade',(-3655.22,-1161,1.65),(-3655.61,-1185,3.37),23),
            ('Crescent',(-3655.46,-1143.35,1.7),(-3664.68,-1158.18,3.48),26),
            ('Books',(-3617.88,-1131.7,1.67),(-3610.73,-1141.22,2.95),30),
            ('Westbound',(-3621.81,-1137.92,1.58),(-3655,-1152,3.78),32),
        ])
    data=json.loads((directory/'streets.json').read_text('utf-8'))
    for m in tower(data['tower'],grade(*data['tower'])):
        place(m,materials)
    station_models=arcade.arcade(data,grade) if studio else station(
        data['doors'],grade(*data['doors'][0]['xy']),data['arcade'])
    for m in station_models:
        place(m,materials)
    if studio:
        import rail_paths
        VIEWS.extend(rail_paths.views(grade))
        for m in metro.models(grade):
            place(m,materials)
        for m in campus.stonework(data['tower'],grade):
            place(m,materials)
        for m in imperial.entrance(data['walls'],grade):
            place(m,materials)
    for row in data['walls']:
        if studio:
            if row['style'] in ('gate','business') or row['id'] in ('w101322161','w867652117'):
                continue
            custom=campus.frontage(row,grade)
            if custom:
                place(custom,materials)
                continue
            x,y=row['xy']
            if row['style']=='terrace' and row['length']>4.6 and -1166<y<-1060 and -3686<x<-3580:
                place(thurloe.parade(row,grade),materials)
                continue
            if -677<y<-527 and -3682<x<-3647 and row['angle']<-1 and row['angle']>-1.8:
                place(boulevard.terrace(row,grade),materials)
                continue
        if row['style'] in ('gate','terrace','natural','science','va','library','sherfield'):
            row['base'] = grade(*row['xy'])
        m=facade(row)
        if m:
            place(m,materials)
    for f in data['fixtures']:
        if not studio or f['kind']!='tree':
            place(furniture(f,grade),materials)
    if studio:
        trees=data['fixtures']
        if '--bayswater' in sys.argv:
            north=json.loads((directory/'north.json').read_text())
            trees=trees+north['fixtures']
        planting.populate(trees,grade,materials,place)
        for m in thurloe.pavement(grade):
            place(m,materials)
        for m in fittings.street(grade):
            place(m,materials)
    for m in (boulevard.ground(grade) if studio else exhibition(grade)):
        place(m,materials)
    if '--gardens' in sys.argv or '--studio' in sys.argv:
        import park_models
        park_models.populate(json.loads((directory/'park.json').read_text()),grade,materials,place,studio)
        VIEWS.extend(park_models.VIEWS)
        if studio:
            from lakes import VIEWS as park_views
            from park_edge import gardens_view
            VIEWS.extend(park_views)
            VIEWS.extend(gardens_view())
            if '--bayswater' in sys.argv:
                import queensway
                queensway.populate(north,grade,materials,place)
                VIEWS.extend(queensway.VIEWS)
    # Keep a light blue skyline while retaining a neutral environment for shadows.
    nodes=scene.world.node_tree.nodes
    links=scene.world.node_tree.links
    bg=nodes.get('Background')
    bg.inputs[1].default_value=.79
    coords=nodes.new('ShaderNodeTexCoord')
    separate=nodes.new('ShaderNodeSeparateXYZ')
    links.new(coords.outputs['Normal'],separate.inputs[0])
    gradient=nodes.new('ShaderNodeValToRGB')
    invert=nodes.new('ShaderNodeMath')
    invert.operation='ABSOLUTE'
    links.new(separate.outputs['Z'],invert.inputs[0])
    links.new(invert.outputs[0],gradient.inputs[0])
    gradient.color_ramp.elements[0].color=(1.25,1.32,1.43,1)
    gradient.color_ramp.elements[1].color=(.18,.46,.92,1)
    gradient.color_ramp.elements[1].position=.74
    sky=nodes.new('ShaderNodeTexSky')
    sky.sky_type='HOSEK_WILKIE'
    sky.sun_direction=(.45,-.64,.63)
    sky.turbidity=3.4
    mix=nodes.new('ShaderNodeMixRGB')
    mix.inputs[0].default_value=.16
    links.new(gradient.outputs[0],mix.inputs[1])
    links.new(sky.outputs[0],mix.inputs[2])
    links.new(mix.outputs[0],bg.inputs[0])
    # Subtle mineral grain in world metres, continuous across the tile origins.
    for key in ('portland','ivory','sand','concrete','buff','paving','brick','band','green','plaza','ground','terra','ochre'):
        tree=materials[key].node_tree
        geom=tree.nodes.new('ShaderNodeNewGeometry')
        noise=tree.nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value=4 if key!='green' else 14
        noise.inputs['Detail'].default_value=5
        tree.links.new(geom.outputs['Position'],noise.inputs['Vector'])
        ramp=tree.nodes.new('ShaderNodeValToRGB')
        for element,k in zip(ramp.color_ramp.elements,(.44,1.43)):
            element.color=[k*v for v in materials[key].diffuse_color[:3]]+[1]
        tree.links.new(noise.outputs[0],ramp.inputs[0])
        shader=tree.nodes.get('Principled BSDF')
        tree.links.new(ramp.outputs[0],shader.inputs['Base Color'])
        bump=tree.nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value=.32
        bump.inputs['Distance'].default_value=.032
        tree.links.new(noise.outputs[0],bump.inputs['Height'])
        tree.links.new(bump.outputs[0],shader.inputs['Normal'])
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    scene.render.resolution_x=1560
    scene.render.resolution_y=1000
    scene.cycles.samples=8
    scene.cycles.max_bounces=3
    water=materials['water'].node_tree.nodes.get('Principled BSDF')
    water.inputs['Roughness'].default_value=.2
    water.inputs['Metallic'].default_value=.22
    for i,(name,eye,target,lens) in enumerate(VIEWS):
        camera=bpy.data.cameras.new(name)
        camera.lens=lens
        camera.clip_end=6000
        obj=bpy.data.objects.new(name,camera)
        scene.collection.objects.link(obj)
        x,y,dz=eye
        obj.location=(x,y,grade(x,y)+dz)
        u,v,h=target
        obj.rotation_euler=(Vector((u,v,grade(u,v)+h))-obj.location).to_track_quat('-Z','Y').to_euler()
        scene.timeline_markers.new(name,frame=1+i*24).camera=obj
    route(scene,grade,directory)
    scene.frame_set(1)
    scene.camera=bpy.data.objects[VIEWS[0][0]]
    bpy.data.objects['Afternoon'].rotation_euler=Euler((.84,-.54,-.05))
    bpy.data.objects['Afternoon'].data.energy=3.85
    for key in ('glass','gold'):
        shader=materials[key].node_tree.nodes.get('Principled BSDF')
        shader.inputs['Emission Color'].default_value=materials[key].diffuse_color
        shader.inputs['Emission Strength'].default_value=.55 if key=='glass' else .19
    for key in ('pane','sky','glass','smoke'):
        shader=materials[key].node_tree.nodes.get('Principled BSDF')
        shader.inputs['Roughness'].default_value=.23
        shader.inputs['Metallic'].default_value=.37


def plates(directory,scene):
    for i,(name,*_) in enumerate(VIEWS):
        if '--only' in sys.argv and name not in sys.argv:
            continue
        scene.frame_set(1+i*24)
        scene.camera=bpy.data.objects[name]
        scene.render.filepath=str(directory/(name+'.png'))
        if '--proof' in sys.argv:
            scene.render.resolution_percentage=44
            scene.cycles.samples=3
        bpy.ops.render.render(write_still=True)



def route(scene,grade,directory):
    """A virtual camera move, sampled every half metre. Distances are in world metres."""
    path=[(-3655.5,-1188),(-3655.11,-1154.77),(-3655.5,-1148.4),(-3606,-1133),(-3611,-1080),(-3617,-1020),(-3628.3,-985.5),(-3646.1,-878.3),(-3660,-784),(-3665,-738),(-3667,-728.1),(-3720.3,-735.2),(-3824.6,-750.4),(-3845.9,-753.7),(-3889,-723.5),(-3886,-709)]
    start=1+len(VIEWS)*24
    result=track(scene,grade,path,start,'Station to Queen’s Lawn',(-3854.5,-712.37,47))
    result['views']=[dict(name=n,xy=p[:2],frame=i*24+1) for i,(n,p,_,_) in enumerate(VIEWS)]
    if '--gardens' in sys.argv or '--studio' in sys.argv:
        from park_models import CROSSING
        result['park']=track(scene,grade,CROSSING,result['last']+1,'Broad Walk to Albert Memorial',(-3921,-261,46))
    if '--studio' in sys.argv:
        path=[(-3667,-728.1),(-3666.5,-721),(-3668.6,-702),(-3672.9,-674),
              (-3675,-655.2),(-3678.2,-635),(-3679.6,-626.3),(-3682.1,-626.64)]
        result['imperial']=track(scene,grade,path,result['park']['last']+1,
                                 'College Road to Imperial',(-3689,-627.56,grade(-3689,-627.56)+3.9))
        if '--bayswater' in sys.argv:
            import queensway
            road=queensway.route(json.loads((directory/'north.json').read_text()))
            result['bayswater']=track(scene,grade,road,result['imperial']['last']+1,
                'Broad Walk to Bayswater',(-4685,1123,grade(-4685,1123)+12))
        from rail_paths import append_tracks
        result['rail']=append_tracks(scene,directory,grade)
    (directory/'route.json').write_text(json.dumps(result), 'utf-8')


def track(scene,grade,path,start,name,look_at):
    cam=bpy.data.cameras.new(name)
    cam.lens=21
    cam.clip_end=4000
    obj=bpy.data.objects.new(cam.name,cam)
    scene.collection.objects.link(obj)
    scene.timeline_markers.new(name,frame=start).camera=obj
    total=0
    samples=[]
    for (x,y),(u,v) in zip(path,path[1:]):
        length=hypot(u-x,v-y)
        count=round(length*2)
        for j in range(count):
            s,t=x+(u-x)*j/count,y+(v-y)*j/count
            samples.append((s,t,grade(s,t)+1.7,total+length*j/count))
        total+=length
    samples.append((*path[-1],grade(*path[-1])+1.7,total))
    last=0
    for i,(x,y,z,d) in enumerate(samples):
        frame=start+round(d*scene.render.fps/1.65)
        near=samples[max(0,i-4):i+5]
        obj.location=(x,y,sum(q[2] for q in near)/len(near))
        a,b=samples[max(i-5,0)],samples[min(i+12,len(samples)-1)]
        heading=atan2(a[0]-b[0],b[1]-a[1])
        heading+=round((last-heading)/(2*pi))*2*pi
        last=heading
        obj.rotation_euler=(pi/2+.07,0,heading)
        obj.keyframe_insert(data_path='location',frame=frame)
        obj.keyframe_insert(data_path='rotation_euler',frame=frame)
    end=frame+96
    target=Vector(look_at)
    obj.rotation_euler=(target-obj.location).to_track_quat('-Z','Y').to_euler('XYZ',obj.rotation_euler)
    obj.keyframe_insert(data_path='rotation_euler',frame=end)
    scene.frame_end=end
    return dict(name=name,path=path,length=total,first=start,last=end)
