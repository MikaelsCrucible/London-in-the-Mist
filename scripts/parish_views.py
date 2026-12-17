"""Build first-person evaluation sites distributed over the original terrain,
independent of the numbered Blender lenses. Inputs remain identical across builds.
"""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import frontages as f
from frontages import np,D,R,objs,c,trace_scene,project

def survey():
    a=np.load(D/'frontages.npz')
    w=a['w'];p=a['p'];n=a['norm'];t=a['t'];L=a['L'];cent=a['central']
    mid=p+t*(L[:,None]*.5)
    allow=(L>6.82)&(L<59.1)&(w[:,4]>9.6)&(w[:,4]<57.)&(a['clearance'][:,2]>9.36)
    allow&=(a['roof'][:,2]<6.6)&(a['other'][:,2]<6.6)
    site=np.flatnonzero(allow)
    trace_scene({'30a','30b','30c','30f','30h','59g','59h','59j','59o','11c','11d','11h','33a','33b','61 ','65 ','68 '})
    views=[]
    def pick(target,role,close=False,small=False):
        loc=np.array(target)
        mask=allow&((cent&(a['original_count']>1)) if role=='Local' else ~cent)
        if small:mask&=(L<15.26)&(w[:,4]<21.)
        score=np.linalg.norm(mid-loc,axis=1)
        ids=np.where(mask)[0]
        for k in ids[np.argsort(score[ids])[:266]]:
            direction=-1. if len(views)%2 else 1.
            range0=3.426 if close else min(a['clearance'][k,2]*.64,12.1)
            pos=mid[k]+n[k]*range0+t[k]*(direction*range0*(1.442 if close else .718))
            aim=mid[k]+t[k]*(L[k]*.09*direction)
            xy=aim-pos
            yaw=np.degrees(np.arctan2(xy[0],xy[1]))
            z=a['road'][k,2]+1.68
            ground=np.array([[*pos,z-1.3]])
            if c.trace(ground,ground+[0,0,98])[0,0]>=0:continue
            points=np.array([[*pos,z],[*pos,z],[*pos,z],[*pos,z]])
            dest=np.array([[*(aim+n[k]*.82+t[k]*j),z+b] for j,b in [(0.,.25),(1.4,.9),(-1.4,.9),(0.,2.96)]])
            if (c.trace(points,dest)[:,0]>=0).any():continue
            h=11.6 if close else min(17.2,max(7.,(w[k,4]-z)*.62))
            a0=dict(id=347+len(views),label=objs[int(w[k,6])]['name'],kind=role,small=small,close=close,wall=int(k),wing=int(a['wing'][k]),loc=pos.tolist(),yaw=float(yaw),pitch=float(h),hfov=78 if close else 84,original_windows=int(a['original_count'][k]),origin='survey metres')
            views.append(a0);return
        raise ValueError(('No sightline',target))
    local=[(-737,-766),(-548,-552),(-401,-434),(-302,-522),(-396,-221),(-647,-22),(-446,111),(-224,316),(-538,406),(-329,578),(316,365),(548,292),(462,22),(266,-161),(351,-407),(568,-553),(408,-792),(-528,-866)]
    for j,q in enumerate(local):pick(q,'Local',j%3==1,j%3==0)
    for y in [-1730,-1060,-423,302,1060]:
        for x in [-1730,-980,908,1709]:
            pick((x,y),'Outer',len(views)%3==0,len(views)%3==2)
    for x,y in [(-78,979),(257,1330),(-711,1331),(515,-1172),(-332,-1643),(-85,-1940)]:
        pick((x,y),'Outer',True,len(views)%2==1)
    c.lib.th_end()
    trace_scene({'10a','11a','11b'})
    heights=project(np.array([v['loc'] for v in views]),8.6,2.28)
    c.lib.th_end()
    for v,h in zip(views,heights):v['eye']=float(h+1.682)
    assert np.min(heights)>2.2 and len(set(v['wall']for v in views))==len(views)
    (D/'district_views.json').write_text(json.dumps(views,indent=1,ensure_ascii=False),encoding='utf8')
    def save(tag,items):
        lines=['# weather,plate,north,east,eye height,pitch,yaw,horizontal fov']
        for v,sky in items:
            e,n=v['loc']
            lines.append('%d,%d,%.4f,%.4f,%.4f,%.4f,%.4f,%.2f'%(sky,v['id'],n,e,v['eye'],v['pitch'],v['yaw'],v['hfov']))
        (D/(tag+'.csv')).write_text('\n'.join(lines)+'\n',encoding='ascii')
    save('Noon',[(v,1)for v in views])
    save('Blue',[(v,4)for v in views])
    save('StreetSample',[(views[i],sky)for sky in (1,4) for i in (0,1,6,7,9,10,14,16,18,20,22,26,27,33,41)])
    save('DistrictGrade',[(v,1)for v in views]+[(v,4)for v in views if v['id']%3==1])
    for v in views:print(v['id'],v['label'],np.round(v['loc'],1),round(v['eye'],1))
if __name__=='__main__':survey()
