"""Station links and camera paths. World Z follows the model, not a measured rail profile."""
from math import dist,hypot,atan2,pi,ceil
import json
from rail_layout import world,HALL,UPPER,DEEP,NORTH,PLATFORMS


def routes(grade):
    def entry(y):
        top=grade(*world(0,y))+.071
        mid=(top+HALL)/2
        return [(0,y,top),(4.53,y,top),(8.27,y,mid),(9.65,y,mid),(13.39,y,HALL),(15.5,y,HALL)]
    gate=[(18.3,.58,HALL),(22.8,.58,HALL)]
    surface=[(27,0,HALL),(31.87,0,HALL),(40.19,0,UPPER),(43.25,0,UPPER)]
    deep=[(25.55,-2.4,HALL),(25.55,-14.8,HALL),(27.4,-15.71,HALL),
          (31.91,-15.71,HALL),(67.41,-15.71,DEEP),(71.19,-15.71,DEEP)]
    return {
        'District west':entry(0)+gate+surface+[(43.39,-2.94,UPPER),(67,-2.94,UPPER)],
        'Circle east':entry(NORTH)+[(15.78,3.34,HALL)]+gate+surface+[(43.39,2.94,UPPER),(67,2.94,UPPER)],
        'Piccadilly west':entry(0)+gate+deep+[(71.19,-22.58,DEEP),(95,-22.58,DEEP)],
        'Piccadilly east':entry(0)+gate+deep+[(71.19,-11.32,DEEP),(95,-11.32,DEEP)],
        'Museum connection':entry(NORTH)+[(16.98,9.6,HALL),(16.98,15.83,HALL)]
    }


def xyz(p):
    return (*world(*p[:2]),p[2])


def ue(p):
    return [round(100*a,2) for a in (p[1],p[0],p[2])]


def sample(points,step=.36):
    for a,b in zip(points,points[1:]):
        n=ceil(dist(a,b)/step)
        for j in range(n):
            yield tuple(x+(y-x)*j/n for x,y in zip(a,b))
    yield points[-1]


def save(folder,grade):
    data=dict(origin_bng_m=[530500,180000],axes='east north up metres, UE north east up cm',
              source='© OpenStreetMap contributors • ODbL 1.0, interpreted geometry and elevations',
              status='Static game study. Not a station survey. No trains or live services.',
              platforms={},paths={})
    for code,(line,direction,z,edge,track,start,end,way) in PLATFORMS.items():
        stops=[xyz((x,track,z-.938)) for x in (start,end)]
        if direction=='Westbound':
            stops.reverse()
        data['platforms'][code]=dict(line=line,direction=direction,source=way,
            track_m=stops,track_ue_cm=[ue(p) for p in stops],
            platform_edge_m=[xyz((x,edge,z)) for x in (start,end)])
    for name,pts in routes(grade).items():
        path=[xyz(p) for p in pts]
        data['paths'][name]=dict(points_m=path,points_ue_cm=[ue(p) for p in path],
            length_m=round(sum(dist(p,q) for p,q in zip(path,path[1:])),3))
    (folder/'transit.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    return data


def views(grade):
    for name,eye,target,lens in [
            ('ToTrains',(1.07,0,8.58),(10.2,0,6.16),21),
            ('TicketHall',(15.42,2.51,HALL+1.63),(21.49,.2,HALL+1.42),23),
            ('Barriers',(17.87,-3.16,HALL+1.49),(21.28,2.8,HALL+1.26),24),
            ('Island',(44.5,3.21,UPPER+1.58),(83,3.27,UPPER+2.48),27),
            ('Canopy',(67,-3.83,UPPER+1.66),(42,-2.26,UPPER+2.95),26),
            ('Subsurface',(38,0,2.53),(64,0,UPPER+2.17),25),
            ('Escalator',(30.11,-15.71,HALL+1.63),(45,-16.24,-2.46),20),
            ('LowerHall',(68.03,-15.68,DEEP+1.55),(73.38,-16.47,DEEP+1.69),21),
            ('Piccadilly',(58.8,-22.35,DEEP+1.55),(82,-23.95,DEEP+2.02),25),
            ('Platform4',(91,-11.73,DEEP+1.5),(69,-10.1,DEEP+1.95),23)]:
        def relative(p):
            x,y,z=xyz(p)
            return x,y,z-grade(x,y)
        yield name,relative(eye),relative(target),lens


def append_tracks(scene,folder,grade):
    import bpy
    data=save(folder,grade)
    tracks=[]
    for key in ('District west','Piccadilly east'):
        camera=bpy.data.cameras.new('Arcade to '+key)
        camera.lens=21
        obj=bpy.data.objects.new(camera.name,camera)
        scene.collection.objects.link(obj)
        first=scene.frame_end+1
        scene.timeline_markers.new(camera.name,frame=first).camera=obj
        pts=list(sample(data['paths'][key]['points_m']))
        distance=0
        heading=0
        for i,p in enumerate(pts):
            if i:
                distance+=dist(p,pts[i-1])
            a=pts[max(0,i-3)]
            b=pts[min(len(pts)-1,i+9)]
            angle=atan2(a[0]-b[0],b[1]-a[1])
            heading=angle+round((heading-angle)/(2*pi))*2*pi
            slope=atan2(b[2]-a[2],hypot(b[0]-a[0],b[1]-a[1]))
            obj.rotation_euler=(pi/2+slope*.9,0,heading)
            obj.location=(*p[:2],p[2]+1.59)
            frame=first+round(distance*scene.render.fps/1.46)
            obj.keyframe_insert(data_path='location',frame=frame)
            obj.keyframe_insert(data_path='rotation_euler',frame=frame)
        scene.frame_end=frame
        tracks.append(dict(name=camera.name,path=key,first=first,last=frame))
    return tracks
