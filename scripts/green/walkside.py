import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Measure the visible layers of the city's road mesh, including markings. Coordinates in metres.
A separate copy of the geometric queries, never a rewrite of the original city / gameplay collision."""
from groundbook import *
from streetview import anchor
from surgery import LUT,material,rc,position,refs
TAG=('Road','Cladding','Stone','Concrete flags','Pavement','Granite','Grass','Setts','Track','Signal','Stripe','Light grey','Yellow kerb','Puddle','Mastic','Inspection cover','Crosswalk white')
FLAG={'Pavement','Concrete flags','Granite','Setts','Light grey','Stone'}
SIGNS={'Signal','Stripe','Crosswalk white','Yellow kerb'}
MAT=['none']+list(TAG)
street=lambda *s:np.array([MAT.index(a)for a in s])
HOMEFILE=ROOT/'build/green/walkside.npz'
def bvh(make=False):
    if make or not HOMEFILE.exists():
        piles=defaultdict(list);qty=Counter()
        wanted={g for g,rows in refs().items()if g[:2]=='T_'and any(a[3][:3]in ('11a','11b','11d','11h','11c','21 ')for a in rows) and g in rc.shelf() and rc.shelf()[g]['uvsets']==2}
        mtable=np.array([MAT.index(LUT.get(i,'')) if LUT.get(i,'') in TAG else 0 for i in range(512)])
        for a in rc.props():
            if a['tier']in ('Walk','Petals'):continue
            for comp in a['components']:
                g=comp['mesh']
                if g not in wanted:continue
                b=rc.mesh(g)
                ids=mtable[(b['m']*512).astype('i')]
                for tr in comp['items']:
                    p=position(tr,b['p']);x,y,z=p.T
                    if x.min()>396 or x.max()<-746 or y.min()>567 or y.max()<-751 or z.min()>13.9:continue
                    q=p[b['f']]
                    normal=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
                    ok=(np.abs(normal[:,2])>.65*np.linalg.norm(normal,axis=1))&(ids>0)&(q[:,:,2].max(1)>1.51)&(q[:,:,2].min(1)<13.)
                    for k in np.unique(ids[ok]):
                        keep=q[ok&(ids==k)].astype('f')
                        piles[str(k)].append(keep)
                        qty[MAT[k]]+=len(keep)
        print(qty)
        np.savez(HOMEFILE,**{k:np.vstack(v) for k,v in piles.items()})
    c.check(c.lib.th_start(5,6))
    table=[]
    with np.load(HOMEFILE)as d:
        for k in d.files:
            v=np.ascontiguousarray(d[k].reshape(-1,3),'f')
            if not len(v):continue
            f=np.arange(len(v),dtype='<i4').reshape(-1,3)
            c.check(c.lib.th_add(c.fp(v),len(v),c.fp(f),len(f)))
            table.append(int(k))
    c.check(c.lib.th_commit())
    lut=np.array(table)
    def sample(A,h=.27,b=.49):
        a=np.array(A,dtype='d');shape=a.shape[:-1]
        p=a.reshape(-1,3);q=c.trace(p+[0.,0.,h],p-[0.,0.,b])
        z=p[:,2]+h-q[:,0]*(h+b)
        ok=q[:,0]>=0
        z[~ok]=np.nan
        code=np.zeros(len(p),int)
        code[ok]=lut[q[ok,4].astype(int)]
        return code.reshape(shape),z.reshape(shape)
    return sample
def ori(h,u,v):
    x,y=np.broadcast_arrays(u,v)
    a=np.stack([x,y,np.zeros_like(x)],-1)
    return a@rotate(h.a,'z').T+h.p
def plot(f,h,w,d,sy=.14,bias=0.,spacing=.14):
    x,y=np.meshgrid(np.arange(-w,w+.001,spacing),np.arange(d,-d-.001,-sy)+bias)
    a,z=f(ori(h,x,y))
    print(h.name,h.p.round(3),h.a)
    for v,m in zip(y[:,0],a):
        print('%5.2f'%v,''.join(' _cSfpKgtbYWeywmI*'[k]for k in m))
def getkerb(g):
    i,a,ctl,tiles=g
    return Facing(str(i),np.mean(np.array(tiles)[:,:3],0),a)
if __name__=='__main__':
    q=read(SURF);f=bvh()
    for k in [4,10,12,34]:plot(f,getkerb(q['tactile'][k]),1.6,2.76,.31,0,.22)

FIT=ROOT/'build/green/tilefit.json'
def optimise():
    f=bvh()
    q=read(SURF);streetdata=read(STREET)
    possible=[];audit=[]
    for j,g in enumerate(q['tactile']):
        base=getkerb(g);i,a,ctl,old=g
        survey=[]
        # Candidate contact lines in front of the original tagged point.
        offset=np.arange(-6.51,6.52,.065)
        code,z=f(ori(base,0.,offset),.62,.62)
        walk=np.isin(code,street(*FLAG))
        edge=np.isin(code,street('Road','Signal','Stripe','Puddle','Track','Mastic'))
        for start in np.flatnonzero(walk&~np.r_[False,walk[:-1]]):
            if not edge[max(0,start-10):start].any():continue
            if not walk[start:start+5].all():continue
            survey.append(offset[start])
        options=[]
        if not survey:
            audit.append((j,'No road contact'));continue
        xy,yy=np.meshgrid(np.arange(-1.14,1.151,.114),np.arange(-.375,.396,.094))
        xy=xy.reshape(-1);yy=yy.reshape(-1)
        for width in [6,5,4]:
          if options:break
          xy,yy=np.meshgrid(np.linspace(-width*.20+.018,width*.20-.018,width*4),np.arange(-.384,.391,.091))
          xy=xy.ravel();yy=yy.ravel()
          for gap in survey:
            opts=np.array([[u,gap+d,ang]for u in [0,-.32,.32,-.73,.73,-1.17,1.17]for d in (.52,.679,.86,1.097)for ang in np.arange(-.62,.63,.124)])
            x,y,theta=[u[:,None]for u in opts.T]
            def pts(along,across):
                return ori(base,x+np.cos(theta)*along-np.sin(theta)*across,y+np.sin(theta)*along+np.cos(theta)*across)
            k,z=f(pts(xy,yy),.63,.65)
            kr,zr=f(pts(np.linspace(-width*.177,width*.177,9),-1.019),.665,.794)
            kf,zf=f(pts(np.linspace(-width*.177,width*.177,9),-1.496),.69,.8)
            ok=np.isin(k,street(*FLAG)).all(1)
            near=np.isin(kr,street('Road','Signal','Stripe','Puddle','Track','Mastic','Granite')).mean(1)
            far=np.isin(kf,street('Road','Signal','Stripe','Puddle','Track','Mastic')).mean(1)
            ok&=(near>.22)&(far>.51)
            plane=np.stack([xy,yy,np.ones_like(xy)],1)
            coef=z@np.linalg.pinv(plane).T
            err=np.max(abs(z-coef@plane.T),axis=1)
            ok&=(err<.013)&(np.linalg.norm(coef[:,:2],axis=1)<.099)
            for l in np.flatnonzero(ok):
                dx,dy,b=opts[l]
                cost=abs(dx)+.24*abs(dy)+.733*abs(b)+(dy-gap)*.44+(1.-near[l])*1.61+(1.-far[l])*.62+err[l]*53.
                site=base.child(str(i),dx,dy,coef[l,2]-base.p[2],b)
                local=[(x0,y0) for y0 in [-.2,.2] for x0 in np.linspace(-.2*(width-1),.2*(width-1),width)]
                blocks=[]
                for x0,y0 in local:
                    x1,y1,z1=site.world(x0,y0,coef[l,0]*x0+coef[l,1]*y0)
                    if not sh.contains_xy(domain(),x1,y1):break
                    gx,gy=(rotate(site.a,'z')[:2,:2]@coef[l,:2])
                    blocks.append([x1,y1,z1,gx,gy,err[l]])
                if len(blocks)==width*2:options.append((cost,(i,float(site.a),ctl,blocks)))
        if not options:audit.append((j,'No unobstructed paving'));continue
        options.sort(key=lambda u:u[0])
        possible.append([j,[v for k,v in options[:17]]])
    c.lib.th_end()
    # Check the final visual plane against the game's collision, including walls, trees and utilities.
    c.B=ROOT/'build/meridian';c.init()
    passed=[];used=[]
    for j,opts in possible:
        for v in opts:
            i,a,ctl,blocks=v
            xyz=np.array(blocks)[:,:3]
            if used and cKDTree(used).query(xyz[:,:2])[0].min()<.43:continue
            collision=cast(xyz)
            if not np.isfinite(collision).all()or np.max(abs(collision-xyz[:,2]))>.053:continue
            b=xyz[:,[1,0,2]]
            if np.any(c.trace(b+[0.,0.,.086],b+[0.,0.,1.37])[:,0]>=0):continue
            used.extend(xyz[:,:2].tolist())
            passed.append((j,v));break
        else:audit.append((j,'Clash'))
    result=dict(groups=passed,removed=audit)
    print('fit',len(passed),len(used),'rejected',Counter(t for j,t in audit))
    pk.write(FIT,result)
    shots=[getkerb(g).view(4000+j,(.58,2.218,1.656),(-.21,-1.389,.1),81) for j,g in passed]
    csv_view(shots,'Tilefit')
    return result
