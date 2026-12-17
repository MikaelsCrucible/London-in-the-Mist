import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Convex cuts with attribute interpolation. Works on tiles, proxies and blocking
surfaces. Inputs read the preceding stage and are immutable. Saving a part
does not touch the packed map. Planes may be oblique for scope boundaries."""
from locality import *
from hashlib import sha256
from collections import defaultdict
def planes(lo,hi):
    return np.vstack([np.c_[np.eye(3),-np.array(lo)],np.c_[-np.eye(3),np.array(hi)]])
def split_cut(v,d,keep):
    # Each row is one corner: local position, barycentric coefficients in the source face.
    result=[]
    for j in range(len(v)):
        i=j-1
        if keep[i]!=keep[j]:
            t=float(d[i]/(d[i]-d[j]))
            if t>.0000001 and t<.9999999:result.append(v[i]*(1.-t)+v[j]*t)
            elif keep[i] and t>.5:result.append(v[j])
            elif keep[j] and t<.5:result.append(v[i])
        if keep[j]:result.append(v[j])
    return np.array(result)
def carve(q,lines,h=None):
    inside=np.column_stack([q,np.eye(3)])
    keep=[]
    for *n,c in lines:
        d=inside[:,:3]@n+c
        out=d<-.000001
        if out.all():return None
        if not out.any():continue
        v=split_cut(inside,d,out)
        for j in range(1,len(v)-1):keep.append(v[[0,j,j+1],3:])
        inside=split_cut(inside,d,~out)
        if len(inside)<3:return None
    if h is not None:
        a=inside[:,:3]@rotate(h.a,'z').T+h.p
        scope=sh.convex_hull(sh.MultiPoint(a[:,:2]))
        assert sh.covers(domain(),scope),(h.name,a.round(4))
    return keep
def build(g,s,pts,f,sid,attrs):
    # Preserve the raw vertex pool, mesh flags and half-float material selectors.
    from struct import pack
    nav=s['collision'];uv=s['uvsets']
    tr=len(f)
    order=np.concatenate([np.flatnonzero(sid==i) for i in range(len(s['materials']))])
    assert len(order)==tr and tr>0
    sections=[[name,int(np.sum(sid==i))]for i,(name,_) in enumerate(s['materials'])]
    sections=[(n,k)for n,k in sections if k]
    count=len(pts)
    stream=bytearray(pack('<4sIII',b'TMS4',count,tr,uv))
    raw=np.ascontiguousarray(pts[:,[1,0,2]]*100,dtype='<f4')
    with (pk.dm/(g+'.bin')).open('rb')as fp:
        fp.seek(16)
        original=np.fromfile(fp,'<f4',s['verts']*3).reshape(-1,3)
    assert np.allclose(raw[:len(original)],original,atol=.0002)
    raw[:len(original)]=original
    stream.extend(raw.tobytes());stream.extend(f[order].astype('<i4').tobytes())
    if not nav:
        for i,v in enumerate(attrs):
            if i==0:stream.extend(v[order][:,:,[1,0,2]].round().astype('<i2').tobytes())
            else:stream.extend(v[order].astype('<f4').tobytes())
    digest=sha256(stream+json.dumps([sections,s['nanite'],s['distance'],nav,s['proxy'],'v4'],separators=(',',':')).encode()).hexdigest()
    uid=g[:2]+digest[:22];dst=pk.dm/(uid+'.bin')
    assert len(stream)==16+12*count+tr*(12 if nav else 30+uv*24)
    if dst.exists():assert dst.read_bytes()==stream
    else:dst.write_bytes(stream)
    return dict(s,id=uid,dir=uid[2:4],hash=digest,materials=sections,verts=count,triangles=tr)
class Slice:
    def __init__(self,q):
        self.q=q;self.ops=defaultdict(list);self.parents={};self.results=[]
    def target(self,rec):
        actor,tier,j,k,g,proxy,n,t=rec
        assert n==1
        for uid in [g,proxy]:
            if uid:
                yield uid
    def cut(self,rec,h,lo,hi,reason,only=None,extra=None):
        lines=planes(lo,hi)
        if extra is not None:lines=np.vstack([lines,extra])
        for g in self.target(rec):
            self.parents[g]=rec
            self.ops[g].append((h,lines,reason,only))
    def transform(self,g):
        actor,tier,j,k,base,proxy,n,t=self.parents[g]
        d=buf(g);s=self.q.db[g]
        p=d['p'];f=d['f'];attrs=[d[i].astype('d')for i in ('n','uv','tint','motion')if i in d]
        flags=np.concatenate([np.full(cnt,i,'i')for i,(_,cnt)in enumerate(s['materials'])])
        seen=Counter()
        for h,lines,reason,only in self.ops[g]:
            local=h.local(position(t,p));x=local[f]
            use=np.ones(len(f),bool)
            for *a,b in lines:
                d0=np.einsum('ijk,k->ij',x,a)
                use&=(d0.max(axis=1)+b>=-.000001)
            if only is not None:use&=only(x,d,attrs)
            indices=np.flatnonzero(use)
            if not len(indices):continue
            replacements=[];oldid=[]
            for i in indices:
                r=carve(x[i],lines,h)
                if r is None:
                    use[i]=False;continue
                # Every cut vertex must be inside the agreed green polygon. A face
                # crossing our edge is split; its outside fragment is retained.
                seen[reason]+=1
                replacements+=r;oldid.extend([i]*len(r))
            if not use.any():continue
            if replacements:
                r=np.array(replacements)
                prev=np.array(oldid)
                newp=r@p[f[prev]]
                good=(np.linalg.norm(np.cross(newp[:,1]-newp[:,0],newp[:,2]-newp[:,0]),axis=1)>.000000007)
                r=r[good];prev=prev[good];newp=newp[good]
                newf=np.arange(len(newp)*3,dtype='i').reshape((-1,3))+len(p)
                p=np.vstack([p,newp.reshape(-1,3)])
                for idx,a in enumerate(attrs):
                    add=r@a[prev]
                    if idx==0:add*=32767./np.maximum(1.,np.linalg.norm(add,axis=-1,keepdims=True))
                    if idx==2:add[:,:,0]=a[prev,0,0][:,None]
                    attrs[idx]=np.concatenate([a[~use],add])
                flags=np.r_[flags[~use],flags[prev]]
                f=np.vstack([f[~use],newf])
            else:
                f=f[~use];flags=flags[~use]
                attrs=[a[~use] for a in attrs]
        if not seen:return
        new=build(g,s,p,f,flags,attrs)
        self.results.append(dict(actor=actor,original=g,new=new['id'],mesh=new,removed=int(s['triangles']-len(f)),retinted=0,reason=', '.join(seen)))
        print('cut',g[:10],dict(seen),s['triangles'],'to',len(f))
    def save(self,module):
        for g in self.ops:self.transform(g)
        f=LAYER/(module+'.json')
        if self.results:
            data=read(f)
            data['meshes'].extend([r['mesh']for r in self.results])
            data['afterCuts']=[{k:v for k,v in row.items() if k!='mesh'}for row in self.results]
            pk.write(f,data)
def apply(parts,tmp,docs,db,data,report):
    # These substitutions read the result of the preceding scope-safe terrain and
    # building changes so two independent modules can work on one street cell.
    import film_recut as recut
    for group in parts:
        if not group.get('afterCuts'):continue
        edits=group['afterCuts']
        pages=read(tmp/'pages.json')['pages']
        pending=dict.fromkeys(pages,True)
        recut.apply([dict(substitutions=edits)],tmp,pending,db,data,report)
        for f in pages:
            if f not in pending:docs.pop(f,None)
        report.setdefault('thresholds',[]).extend(edits)
