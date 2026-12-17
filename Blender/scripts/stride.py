"""Re-run the walk controller in both directions with continuous feet, stairs and shoulder probes.
Each successful step starts from the returned floor of the previous one, including at changes of grade.
"""
from pathlib import Path
from mathutils import Vector
import bpy,math,json,time,sys
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
source=(ROOT/'scripts/panel.py').read_text(encoding='utf-8-sig') if '--source' in sys.argv else B.texts['London.py'].as_string()
exec(compile(source,'London.py','exec'),{'__name__':'__main__'})
api=bpy.app.driver_namespace['thames_tools']
bvh=api['collider']()
paths=api['paths']()
def trace(pts,limit=.069):
    first=pts[0].copy();spot=api['floor'](bvh,first,True)
    if spot is None:spot=first
    errors=[];total=0;highest=0;floor_gap=0
    for j,q in enumerate(pts[1:]):
        delta=q-spot;delta.z=0
        count=max(1,math.ceil(delta.length/limit))
        if delta.length<.00001:continue
        step=delta/count
        for i in range(count):
            goal=spot+step
            new=api['step'](bvh,spot,step)
            total+=1
            if (goal.xy-new.xy).length>.0004 or abs(new.z-spot.z)>.2801:
                errors.append([j,i,tuple(round(x,4) for x in spot),tuple(round(x,4) for x in step)])
                spot=q.copy()
                break
            highest=max(highest,abs(new.z-spot.z));spot=new
        floor_gap=max(floor_gap,abs(spot.z-q.z))
    return dict(steps=total,blocked=len(errors),max_step=round(highest,4),max_floor_delta=round(floor_gap,4),errors=errors)
report=dict(routes={},stations={},interval=.069)
t=time.perf_counter()
for n,(ds,pts) in enumerate(paths,1):
    both=report['routes'][n]={}
    for direction,points in [('forward',pts),('reverse',pts[::-1])]:
        r=both[direction]=trace(points,report['interval'])
        print('STEP',n,direction,r['steps'],r['blocked'],r['max_step'],r['max_floor_delta'],r['errors'][:1],flush=True)
for cam_id,path_id in [('01',3),('02',1),('03',1)]:
    cm=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith(cam_id+' |'))
    eye=cm.matrix_world.translation.copy()
    floor=api['floor'](bvh,eye-Vector((0,0,1.682)),True)
    assert floor is not None,cam_id
    d,p=paths[path_id-1]
    j=min(range(len(p)),key=lambda k:(p[k]-floor).length)
    walk=trace([p[j],floor,p[j]],.037)
    rd=dict(camera=cam_id,position=tuple(round(x,4) for x in eye),standing=round(eye.z-floor.z,4),source=path_id,d=round(d[j],3),gap=round((p[j]-floor).length,5),**walk)
    if len(paths)>13:
        u,v=paths[13]
        k=min(range(len(v)),key=lambda n:(v[n]-floor).length)
        rd.update(link_m=round(u[k],2),link_gap=round((v[k]-floor).length,5))
    report['stations'][cam_id]=rd
    print('STATION',cam_id,rd,flush=True)
print('TIME',round(time.perf_counter()-t,2))
report['failures']=sum(v['blocked'] for r in report['routes'].values() for v in r.values())+sum(v['blocked'] for v in report['stations'].values())
report['total']=sum(v['steps'] for r in report['routes'].values() for v in r.values())+sum(v['steps'] for v in report['stations'].values())
(ROOT/'docs/walk/stride.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('SUM',report['total'],report['failures'],flush=True)

