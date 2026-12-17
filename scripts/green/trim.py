import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Surgically omit confirmed survey errors. Preserve vertex pool, LOD, AO,
wind, tangent normals, UVs and section order of everything that remains."""
from surgery import *
import hashlib,struct
def pair(prefix):
    a,c=next((a,c)for a in rc.props()for c in a['components'] if c['mesh'].startswith(prefix))
    for g in (c['mesh'],c.get('proxy')):
        if not g:continue
        assert sum(g in (x['mesh'],x.get('proxy'))for b in rc.props()for x in b['components'])==1
        assert len(c['items'])==1
        yield a['label'],c['items'][0],g

def clipping(h,prefix,lo,hi,why,count,filter_faces=None):
    for label,t,g in pair(prefix):
        src=rc.shelf()[g]
        old=(pk.dm/(g+'.bin')).read_bytes()
        head,n,k,uv=struct.unpack('<4sIII',old[:16])
        assert (head,n,k,uv)==(b'TMS4',src['verts'],src['triangles'],src['uvsets'])
        assert not src['collision'] and uv in (2,3)
        end=16+n*12
        p=position(t,np.frombuffer(old,'<f4',3*n,offset=16).reshape(n,3)[:,[1,0,2]].astype('d')*.01)
        q=h.local(p)
        f=np.frombuffer(old,'<i4',3*k,offset=end).reshape(k,3)
        cut=boxmask(q,lo,hi)[f].all(1)
        if filter_faces:cut&=filter_faces(g,q[f])
        gone=int(cut.sum());left=k-gone
        assert 0<gone<k and (count is None or gone==count),(g,gone,count)
        assert permitted(p[f[cut]]).all()
        buf=[struct.pack('<4sIII',head,n,left,uv),old[16:end]]
        for stride in [12,18,24,24]+([24]if uv==3 else []):
            arr=np.frombuffer(old,'u1',stride*k,offset=end).reshape(k,stride)
            buf.append(arr[~cut].tobytes())
            end+=stride*k
        assert end==len(old)
        blob=b''.join(buf);offset=0;sections=[]
        for name,size in src['materials']:
            chosen=int((~cut[offset:offset+size]).sum());offset+=size
            if chosen:sections.append([name,chosen])
        assert offset==k and sum(n for _,n in sections)==left
        info=[sections,src['nanite'],src['distance'],src['collision'],src['proxy'],'leaf_area_1' if src['leaves'] else 'v4']
        digest=hashlib.sha256(blob+json.dumps(info,separators=(',',':')).encode()).hexdigest()
        fresh=g[:2]+digest[:22]
        file=pk.dm/(fresh+'.bin')
        if file.exists():assert file.read_bytes()==blob
        else:file.write_bytes(blob)
        meta=dict(src,id=fresh,dir=fresh[2:4],hash=digest,materials=sections,triangles=left)
        print(why,g[:9],gone,'removed of',k,q[f[cut]].min((0,1)).round(2),q[f[cut]].max((0,1)).round(2))
        yield dict(actor=label,original=g,new=fresh,mesh=meta,removed=gone,retinted=0,reason=why)
def retire(h,box,labels,why,total):
    out=[]
    for a,c,t,v,tags in placed(h,*box):
        if not any(s.startswith(labels)for s in tags):continue
        out.append(dict(actor=a['label'],mesh=c['mesh'],transform=t,reason=why))
    assert total is None or len(out)==total,(why,len(out))
    return out

def monuments():
    from scout import frame
    cut=[];gone=[]
    for key,code,y,mx,kind,num,n in [(2348,'T_8f5ff6',4.77,5.4,'South Bank Lion',28,5),(4957,'T_d879d6',2.20,2.76,'Whitehall bronze',12,2)]:
        h=frame(key)
        cut.extend(clipping(h,code,[-3.02,-.21,-8],[3.02,y,8],kind,num))
        gone+=retire(h,([-3.6,-.51,-1],[3.6,mx,7.24]),('Fenestration','Entry / residential'),kind,n)
    return cut,gone
if __name__=='__main__':monuments()

def horizontal_cut(h,prefix,limits,depth,why):
    """Cut back the erroneous high extrusion of an entrance concourse.
    Interpolate at the setback on triangles shared with the rest of a block.
    Unaffected triangles use the exact original vertex numbers and attributes.
    """
    for label,t,g in pair(prefix):
        src=rc.shelf()[g]
        old=(pk.dm/(g+'.bin')).read_bytes()
        tag,n,k,uv=struct.unpack_from('<4sIII',old)
        assert not src['collision'] and uv in (2,3)
        xyz=np.frombuffer(old,'<f4',n*3,offset=16).reshape(n,3)
        p=position(t,xyz[:,[1,0,2]].astype('d')*.01)
        q=h.local(p)
        off=16+n*12;arrays=[]
        for ty,ct in [('<i4',1),('<i2',3),('<f4',2),('<f4',2)]+([('<f4',2)]if uv==3 else []):
            arr=np.frombuffer(old,ty,k*3*ct,offset=off).reshape(k,3,ct)
            arrays.append(arr)
            off+=arr.nbytes
        assert off==len(old)
        f=arrays[0][:,:,0]
        inside=boxmask(q,*limits)&(q[:,1]<depth)
        touch=inside[f].any(1)
        allin=inside[f].all(1)
        edge=np.flatnonzero(touch&~allin)
        assert len(edge) and np.any(allin)
        assert permitted(p[inside]).all()
        extra=[];records=[];parent=[]
        for j in edge:
            pts=f[j]
            assert np.array_equal(inside[pts],q[pts,1]<depth),(g,j,q[pts])
            v=[]
            for a in range(3):
                b=(a+1)%3
                if not inside[pts[a]]:v.append((pts[a],np.eye(3)[a]))
                if inside[pts[a]]!=inside[pts[b]]:
                    d=(depth-q[pts[a],1])/(q[pts[b],1]-q[pts[a],1])
                    weight=np.eye(3)[a]*(1.-d)+np.eye(3)[b]*d
                    v.append((len(extra)+n,weight))
                    extra.append(weight@xyz[pts])
            for i in range(1,len(v)-1):
                vt=[v[0],v[i],v[i+1]]
                ix=np.array([a for a,w in vt],'i')
                weights=np.array([w for a,w in vt])
                a,b,c=weights@xyz[pts]
                if np.linalg.norm(np.cross(b-a,c-a))<1.e-5:continue
                normal=weights@arrays[1][j].astype('d')
                normal=np.rint(normal*32767./np.maximum(.1,np.linalg.norm(normal,axis=1,keepdims=True))).astype('<i2')
                records.append([ix[:,None],normal]+[(weights@arr[j]).astype('<f4')for arr in arrays[2:]])
                parent.append(j)
        xp=np.array(extra,'<f4');assert len(xp)
        assert permitted(position(t,xp[:,[1,0,2]].astype('d')*.01)).all()
        source=np.r_[np.flatnonzero(~touch),np.array(parent,'i')];sort=np.argsort(source,kind='stable')
        count=len(source);sections=[];start=0
        for col,nf in src['materials']:
            remain=int(np.sum((source>=start)&(source<start+nf)))
            if remain:sections.append([col,remain])
            start+=nf
        assert start==k and sum(i for c,i in sections)==count
        buf=[struct.pack('<4sIII',tag,n+len(extra),count,uv),xyz.tobytes(),xp.tobytes()]
        for u,arr in enumerate(arrays):
            add=np.array([row[u]for row in records],dtype=arr.dtype)
            buf.append(np.concatenate((arr[~touch],add))[sort].tobytes())
        blob=b''.join(buf)
        assert len(blob)==16+(n+len(extra))*12+(78+(24 if uv==3 else 0))*count
        info=[sections,src['nanite'],src['distance'],src['collision'],src['proxy'],'leaf_area_1'if src['leaves']else 'v4']
        digest=hashlib.sha256(blob+json.dumps(info,separators=(',',':')).encode()).hexdigest()
        fresh=g[:2]+digest[:22];file=pk.dm/(fresh+'.bin')
        if file.exists():assert file.read_bytes()==blob
        else:file.write_bytes(blob)
        meta=dict(src,id=fresh,dir=fresh[2:4],hash=digest,materials=sections,triangles=count,verts=n+len(extra))
        print(g[:9],k-count,'net,',len(edge),'shared faces split at',depth)
        yield dict(actor=label,original=g,new=fresh,mesh=meta,removed=k-count,retinted=0,reason=why)
