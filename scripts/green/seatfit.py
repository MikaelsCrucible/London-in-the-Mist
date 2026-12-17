import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from walkside import *
from collections import Counter
from streetview import anchor
def audit():
    u=read(STREET)
    c.B=ROOT/'build/meridian'
    tiles=c.init()
    xy=[(0,0),(-.65,0.),(.65,0),(.21,-.12),(.21,.17)]
    for cat in ['13','14']:
        heights=[]
        for j,row in enumerate(u[cat]):
            h=anchor(row,'QA')
            p=ori(h,*np.array(xy).T)
            a=p[:,[1,0,2]]
            r=c.trace(a+[0,0,1.44],a-[0,0,.73])
            hits=np.round(1.44-r[:,0]*2.17,2)
            code=tiles[int(r[0,4])]if r[0,0]>=0 else '-'
            heights.append((j,np.round(h.p,1),hits,code))
        print(cat,Counter(float(y[0])for j,x,y,g in heights))
        for j,x,y,g in heights:
            if j in [7,9,10,13,14,18,19,20,21,22,23,24,25,26,27,28,30,34,37,38]and cat=='14' or cat=='13'and j in [0,8,14,25]:
                print(j,x,y,g[:9])
if __name__=='__main__':audit()

import struct
from functools import lru_cache
from surgery import boxmask
@lru_cache(None)
def geo(g):
    with open(pk.dm/(g+'.bin'),'rb')as f:
        tag,n,k,ch=struct.unpack('<4sIII',f.read(16));assert tag==b'TMS4' and ch==0
        p=np.fromfile(f,'<f4',3*n).reshape(n,3)[:,[1,0,2]].astype('d')*.01
        ind=np.fromfile(f,'<i4',3*k).reshape(k,3)
    return p,ind
@lru_cache(None)
def plinths():
    return [(a['label'],c['mesh'],t)for a in rc.props()if a['tier']=='Walk'for c in a['components']for t in c['items']]
def nearfloor(h,d=2.2):
    for label,g,t in plinths():
        if np.linalg.norm(h.p[:2]-np.array(t[:2])[::-1]*.01)>87.+d:continue
        p,f=geo(g)
        points=h.local(position(t,p))
        touch=(np.max(abs(points),axis=1)<d)
        if not touch.any():continue
        take=np.flatnonzero(touch[f].any(1))
        yield label,g,t,points[f[take]],take
def wire(j,cat):
    h=anchor(read(STREET)[cat][j],'f')
    print(cat,j,h.a)
    for label,g,t,b,k in nearfloor(h):
        q=b[(np.max(abs(b[:,:,:2]),axis=2).min(1)<1.)&(b[:,:,2].min(1)<1.2)&(b[:,:,2].max(1)>.05)]
        for n in range(3):
            print(n,len(q),Counter(q[:,:,n].round(3).flatten().tolist()).most_common(12))

def anchors():
    s=read(STREET)
    return {(cat,i):anchor(row,cat+'_'+str(i))for cat in ['14','13']for i,row in enumerate(s[cat])}
def parts():
    # Recover only the old collision triangles repeated at the original furniture coordinates.
    # Matching in each object's local frame distinguishes a seat from a river rail crossing it.
    allh=anchors();evidence=defaultdict(list);samples=defaultdict(list)
    for key,h in allh.items():
        m=(.985,.405,1.165)if key[0]=='14'else (.436,.436,1.12)
        for label,g,t,q,k in nearfloor(h):
            ok=boxmask(q,(-m[0],-m[1],-.029),m).all(axis=1)
            if not ok.any():continue
            info=q[ok].reshape(-1,9)
            evidence[key].extend([(label,g,t,e)for e in k[ok]])
            samples[key].extend(info.tolist())
    result={}
    for cat in ['14','13']:
        keys=[k for k in allh if k[0]==cat]
        first=keys[22 if cat=='14'else 0]
        template=np.asarray(samples[first])
        agree=np.stack([(cKDTree(samples[k]).query(template)[0]<.0024)for k in keys])
        pattern=template[agree.mean(axis=0)>.813];tree=cKDTree(pattern)
        print('template',cat,len(pattern),pattern.reshape(-1,3).min(0).round(4),pattern.reshape(-1,3).max(0).round(4))
        for key in keys:
            take=tree.query(np.asarray(samples[key]))[0]<.0024
            keep=[v for v,t in zip(evidence[key],take)if t]
            if len(keep)!=len(pattern):print('deviation',key,len(keep))
            result[key]=keep
    return result

FITSEATS=ROOT/'build/green/benches.json'
def no_seats(parts):
    mask=defaultdict(list)
    for k,w in parts.items():
        for label,g,t,j in w:mask[g].append(j)
    c.B=ROOT/'build/meridian';c.check(c.lib.th_start(5,6))
    for a in c.districts():
        if a['tier']!='Walk':continue
        for link in a['components']:
            g=link['mesh'];p,f=geo(g)
            if g in mask:
                arr=mask.pop(g);assert len(np.unique(arr))==len(arr)
                f=np.delete(f,arr,axis=0)
            for t in link['items']:
                v=np.ascontiguousarray(position(t,p),'<f4')
                flat=np.ascontiguousarray(f,'<i4')
                c.check(c.lib.th_add(c.fp(v),len(v),c.fp(flat),len(f)))
    assert not mask,mask.keys()
    c.check(c.lib.th_commit())
def choices(h,isSeat):
    # Local sampling. A candidate must support all feet and backrest, plus access in front.
    xx=np.linspace(-.951,.951,12) if isSeat else np.linspace(-.293,.293,5)
    yy=np.linspace(-.29,.317,5)
    if h.name=='14_27':
        dx,dy=np.meshgrid(np.arange(-27,28)*.364,np.arange(0,62)*.306)
    elif h.name in ['14_10','14_24','14_25','14_26','13_13']:
        dx,dy=np.meshgrid(np.arange(-19,20)*.419,np.arange(-39,40)*.316)
    else:
        dx,dy=np.meshgrid(np.arange(-3,4)*.37,np.arange(-18,19)*.245)
    u,v=dx.flatten(),dy.flatten()
    x,y=np.meshgrid(xx,yy)
    p=ori(h,u[:,None]+x.ravel(),v[:,None]+y.ravel())
    outer=p.copy()
    outer[:,:,:2]+=np.array([sin(h.a),-cos(h.a)])[None,None,:]*.849
    a=p.reshape(-1,3);w=outer.reshape(-1,3)
    def zcast(sample):
        hit=c.trace(sample+[0,0,1.22],sample-[0,0,.63])[:,0]
        return np.where(hit>=0,1.22-1.85*hit,np.nan).reshape(p.shape[:2])
    z=zcast(a);access=zcast(w)
    k=np.median(z,axis=1)
    spread=np.max(abs(z-k[:,None]),axis=1)
    mask=(abs(k)<.235)&(spread<.051)
    if isSeat:mask&=np.mean(abs(access-k[:,None])<.14,axis=1)>.76
    else:mask&=np.mean(abs(access-k[:,None])<.26,axis=1)>.4
    if not mask.any():return []
    # Reject low bars and thin vertical railings which a grid of down rays can miss.
    offsets=np.array([.17,.61,.899,1.19])
    chain=np.repeat(np.arange(len(v)),len(offsets))
    px=u[chain];py=v[chain];zz=k[chain]+np.tile(offsets,len(v))
    cx=.999 if isSeat else .346
    def connect(x,y,w,l):
        a=ori(h,px+x,py+y)+np.column_stack([px*0,px*0,np.nan_to_num(zz)])
        b=ori(h,px+w,py+l)+np.column_stack([px*0,px*0,np.nan_to_num(zz)])
        return (c.trace(a,b)[:,0]>=0).reshape(-1,len(offsets)).any(1)
    for y in [-.285,.0,.329]:
        mask&=~connect(-cx,y,cx,y)
    for x in [-cx,0,cx]:
        mask&=~connect(x,-.312,x,.352)
    order=np.argsort(np.hypot(1.27*u,v)+.84*spread+np.abs(k))
    return [(round(float(u[j]),4),round(float(v[j]),4),round(float(k[j]),5))for j in order if mask[j]]
def generate():
    matches=parts()
    no_seats(matches)
    u=anchors()
    possible={key:choices(h,key[0]=='14')for key,h in u.items()}
    c.lib.th_end()
    paint=bvh()
    # Keep places which already fit. Move only those whose placement intersects a wall,
    # railing, water, steps, the backs of other benches, or the kerb.
    used=[];chosen={};changed=[]
    for key in sorted(possible,key=lambda k:(not possible[k]or possible[k][0][:2]!=(0.,0.),len(possible[k]),0 if k[0]=='14'else 1)):
        h=u[key]
        seat=key[0]=='14';cx=1.02 if seat else .367
        found=None
        for dx,dy,dz in possible[key]:
            q=h.child(h.name,dx,dy,dz)
            xy=ori(q,np.array([-cx,cx,cx,-cx]),np.array([-.36,-.36,.36,.36]))
            box=sh.Polygon(xy[:,:2])
            if not sh.covers(domain(),box.buffer(.08))or any(sh.intersects(box,b)for b in used):continue
            ids,heights=paint(np.vstack([xy,q.p]))
            if np.isin(ids,street('Road','Stripe','Signal','Track')).any():continue
            if not np.isfinite(heights).any():continue
            if np.nanmax(abs(heights-q.p[2]))>.061:continue
            used.append(box)
            found=[dx,dy,dz]
            break
        if found is None:print('no fit',key,'possible',len(possible[key]),h.p.round(2));continue
        if abs(dx)+abs(dy)>.04:changed.append((key[0],key[1],dx,dy,dz))
        chosen[h.name]=found
    pk.write(FITSEATS,dict(result=chosen,changed=changed))
    print(len(chosen),'fitted,',len(changed),'moved horizontally',changed[:8])

def amend(part,destinations):
    from streets import transform
    pairs=parts()
    d=defaultdict(lambda:defaultdict(list));notes={};views=[]
    for key,h in anchors().items():
        dst=destinations[key]
        delta=dst.p-h.p
        if np.linalg.norm(delta)<.0008:continue
        for label,g,t,e in pairs[key]:
            assert t[3:]==[0.,0.,0.,1.,1.,1.,1.],t
            d[g][key].append(int(e));notes[g]=(label,t)
        if np.linalg.norm(delta)>.1:
            m=4100+int(key[0])*100-1300+key[1]
            views.append(dst.view(m,(.688,-2.183,1.57),(.03,0,.58),80))
            if key[0]=='14':
                views.append(dst.view(m+50,(2.6,2.31,3.341),(0,0,.061),81))
    ops=[]
    for g,w in sorted(d.items()):
        label,t=notes[g]
        base,f=geo(g)
        # Copy the recovered faces to their new location. Leave every wall and step as authored.
        faces=f.copy();pool=[base];index=len(base)
        for key,take in w.items():
            h=anchors()[key]
            sel,ind=np.unique(f[take].flatten(),return_inverse=True)
            src=base[sel];dst=src+destinations[key].p-h.p
            assert permitted(position(t,src)).all() and permitted(position(t,dst)).all()
            pool.append(dst)
            faces[take]=index+ind.reshape(-1,3)
            index+=len(dst)
        assert len(faces)==len(f)
        b=dict(nav=True,p=np.vstack(pool),f=faces,id=np.full(len(faces),pk.groups['Walk'],'u1'))
        tag=pk.binary(b,'LocalStreet',False,False)
        assert pk.all_meshes[tag]['triangles']==len(faces) and tag!=g
        ops.append(dict(actor=label,original=g,new=tag,mesh=pk.all_meshes[tag],removed=0,retinted=0,reason='Ground original riverside furniture and keep the original collision with it'))
    rc.attach(LAYER/(part+'.json'),ops)
    csv_view(views,'BenchChecks')
    print(len(ops),'walk patches',len(views),'views')
