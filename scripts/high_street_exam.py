"""Repeatable user-height lenses. Test the entire set of entrances for
physical pavement, approach and headroom using the actual UE collision soup.
"""
import sys,math,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from shops_review import *
import contacts as c
R=B.parents[1]
def stations(edges,hh=1.691):
    xy=np.stack((edges[:,1],edges[:,0],edges[:,2]),axis=-1)
    xy[:,2]+=hh
    return xy
def examine():
    global q,n,t,p,L
    folder=c.B
    from boroughs import has_infill
    if has_infill(folder.name)and (R/'build/tenements/frontages.npz').is_file():
        q=dict(np.load(R/'build/tenements/frontages.npz'))
        L,t,p,n=q['L'],q['t'],q['p'],q['norm']
    doors=list(csv.DictReader((folder/'entrances.csv').open(encoding='utf-8-sig')))
    ts=c.init()
    print('Approach',len(doors),len(ts))
    id0=np.array([int(row['wall'])for row in doors])
    feet=np.array([[float(v[j])for j in ('east','north','level')]for v in doors])
    normal=n[id0];tangent=t[id0]
    ground=np.zeros((len(doors),6),bool)
    height=ground.copy();blocked=height.copy()
    ranges=(.731,.926,1.114,1.48,1.926,2.416)
    for j,d in enumerate(ranges):
        b=stations(feet,0.)
        b[:,0]+=d*normal[:,1];b[:,1]+=d*normal[:,0]
        ok,shift,owner=c.ground(b)
        ground[:,j]=ok
        b[:,2]+=shift
        height[:,j]=c.trace(b+[0,0,.143],b+[0,0,1.932])[:,0]<0
        goal=stations(feet,1.489)
        goal[:,0]+=.489*normal[:,1];goal[:,1]+=.489*normal[:,0]
        blocked[:,j]=c.trace(b+[0,0,1.489],goal)[:,0]>=0
    clear=ground&height&~blocked
    access=clear.any(1)
    out=dict(n=len(doors),level=int(ground.any(1).sum()),head=int(height.any(1).sum()),approach=int(access.sum()),
        halfmetreToTwoMetres=int((clear.sum(1)>=3).sum()),noFloor=np.flatnonzero(~ground.any(1)).tolist(),
        obstructed=np.flatnonzero(~access).tolist())
    folderOut=R/'reports';save(folderOut/('shop_audit_'+folder.name+'.json'),out)
    with (folderOut/('street_approach_'+folder.name+'.csv')).open('w',encoding='utf-8-sig',newline='')as fp:
        csv0=csv.writer(fp);csv0.writerow(('idx','i','street','identifier','use','available','ground pattern','headroom pattern','clear pattern'))
        mask=lambda s:''.join(str(int(v))for v in s)
        for k,row in enumerate(doors):csv0.writerow((k,id0[k],row['street'],row['record'],row['door use'],int(access[k]),mask(ground[k]),mask(height[k]),mask(clear[k])))
    print('Door tests', {k:v if type(v)==int else len(v)for k,v in out.items()})
    level_file=folder/'public_levels.npz'
    road0=np.load(level_file)['before'] if level_file.is_file() else q['road']
    if level_file.is_file():
        import levels
        h0=levels.grade
    else:h0=lambda p:0.
    def photo(index,wall,focus,back,distance,pitch,hfov,weather=1):
        position=None
        best=None
        u=np.array(p[wall])+t[wall]*focus
        z0=np.interp(focus/q['L'][wall],(.095,.293,.50,.707,.905),road0[wall])+h0(u)
        for offset in (0.,.427,-.427,.824,-.824,-1.424,1.424):
            for scale in (1.,.861,1.138,.681,.461,.357):
                b=p[wall]+t[wall]*(back+offset)+n[wall]*distance*scale
                length=np.linalg.norm(b-u)
                eye=np.array([b[1],b[0],z0+1.691+h0(b)-h0(u)])
                ok,delta,o=c.ground((eye-[0,0,1.691])[None])
                if not ok[0]:continue
                eye[2]+=delta[0]
                if c.trace((eye-[0,0,1.535])[None],(eye+[0,0,.394])[None])[0,0]>=0:continue
                right=np.array(t[wall][::-1])
                v=np.array([u[1],u[0],z0+1.628])
                v[:2]+=.473*n[wall][::-1]
                to=np.tile(v,(3,1))
                to[:,:2]+=np.array([0.,.532,-.532])[:,None]*right
                hits=c.trace(np.tile(eye,(3,1)),to)[:,0]
                score=int(np.sum(hits>=0))+abs(1-scale)*.827+abs(offset)*.136
                if best is None or score<best:
                    best=score
                    position=sight(index,wall,back+offset,distance*scale,focus,pitch,min(99.,hfov+max(0.,1.-scale)*26),weather,float(eye[2]))
                if score==0:return position
        if position is None:position=sight(index,wall,back,distance,focus,pitch,hfov,weather,z0+1.69)
        return position
    sites=[
    (2471,'Starbucks'),(2471,'Neds'),(1343,'Honest'),(1923,'Locale'),(2486,'All Bar'),(2835,'Amorino'),
    (4279,'Walkers'),(4881,'Clarence'),(4901,'Horse and'),(3737,'Gift Box'),(3404,'Kalo'),
    (40818,'唐人'),(41980,'光華'),(40818,'Misato'),(34604,'Fabrique'),(34696,'Stanfords'),
    (34183,'Waterstones'),(33647,'Superga'),(34529,'Karine'),(36506,'Cyclefit'),(14885,'Ozone'),
    (29476,'Tyrwhitt'),(29476,'Boots'),(22975,'Clulow'),(29895,'Moss'),(8406,'Franco'),
    (60446,'Wild Thing'),(43468,'Samsonite'),(60056,'Richard'),(52849,'Pandora'),(43119,'Sainsbury'),
    (47014,'Wine Rack'),(45343,'Star Dry'),(12546,'Ilili'),(21493,'JSK'),(22188,'Black Sheep'),
    (508,'Crown'),(711,'Hercules'),(2471,'Elegance'),(34537,''),(41453,'Simmons'),(39971,'Amorino')]
    data=load(folder/'architecture.json')['sales']
    rows=[];ledger=[]
    for idx,(wall0,label) in enumerate(sites):
        match=next((v for v in data if v['i']==wall0 and label.casefold()in v['sign'].casefold()),None)
        if match is None:print('unmatched',wall0,label);continue
        centre=(match['s']+match['e'])*.5
        distance=min(7.95,max(3.317,(match['e']-match['s'])*.736))
        k=idx+451
        cam=photo(k,wall0,centre,centre+(-.121,.571,-.659,.293)[idx%4]*distance,distance,8.02+1.114*(idx%4),84)
        rows.append(cam)
        ledger.append((k,wall0,match['sign'],match['address'],match['type'],match['id']))
    writeposes(rows,'HighSt')
    writeposes([a for a in rows if a[1]in(452,453,458,459,462,463,464,465,468,469,472,473,477,480,482,484,486,492)],'StreetSubset')
    writeposes([[4,*a[1:]]for a in rows if a[1]in(451,452,453,458,459,462,463,464,465,468,472,479,480,482,484,486)],'NightSubset')
    # Real street approach, not a spline or a location trigger.
    doors0=[(j,v)for j,v in enumerate(doors)if v['door use']in('house','office')and v['house number']and access[j]and v['street']]
    seen=set()
    selected=[]
    for j,row in doors0:
        i=int(row['wall']);u=float(row['offset'])
        cell=tuple(np.floor(p[i]/600).astype('i'))
        if cell in seen:continue
        if q['clearance'][i,2]<4.87:continue
        k=511+len(selected)
        selected.append(photo(k,i,u,u+1.52,6.159,6.73,77.1))
        ledger.append((k,i,row['house number'],row['street'],row['basis'],row['record']))
        seen.add(cell)
        if len(selected)>=33:break
    writeposes(selected,'Domestic')
    with (B/'local_inspection.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        w=csv.writer(fp);w.writerow(('camera','wall','label','address','use','source'));w.writerows(ledger)
    c.lib.th_end()
if __name__=='__main__':examine()
