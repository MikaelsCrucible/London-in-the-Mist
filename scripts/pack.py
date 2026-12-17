"""World-space, metre-correct static tiles and reusable prototype meshes for the SurveyBake editor.
Use: python -B scripts/pack.py pilot | city. Inputs raw/... are immutable.
All arrays stay in Blender order until the final write. A handedness inversion plus UE clockwise
front faces preserves triangle order. Both ordinary mirrors and negative object scale are handled.
"""
import os,sys,time,json,collections,re,hashlib,struct,math,functools,csv,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.sparse import csr_matrix
from partition import cut,continuous_visibility
from scipy.sparse.csgraph import connected_components
R=Path(__file__).resolve().parents[1]
read=lambda s:json.loads((R/s).read_text(encoding='utf-8-sig'))
def write(f,d,pretty=False):
    buf=json.dumps(d,ensure_ascii=False,allow_nan=False,indent=1 if pretty else None,separators=(',',':'))
    f.with_suffix('.part').write_text(buf,encoding='utf8');f.with_suffix('.part').replace(f)
pilot='pilot' in sys.argv
stage='pilot' if pilot else 'city';root=R/'build'/stage;root.mkdir(exist_ok=True)
dm=R/'build'/'mesh';dm.mkdir(exist_ok=True)
t0=time.monotonic()
log=lambda *a:print(round(time.monotonic()-t0,2),*a,flush=True)
ao_dir=R/'build'/'ao'
ao_data=read('build/ao/index.json') if (ao_dir/'index.json').is_file() and '--no-ao' not in sys.argv else {}
src=read('raw/scene.json');assets=src['assets'];objs=src['scene'];anchors=src['fields']
palette=read('build/materials.json');vat=read('build/motion.json')
fields={b['prototype']:b for b in anchors}
uses=collections.Counter((a['geometry'],tuple(a['materials'])) for a in objs)
shaders=sorted({v['shader'] for v in palette.values()}|{'Proxy','March','Flag','Dew','Bark','Bough','Avatar','Walk','Sash'})
groups={k:i for i,k in enumerate(shaders)}
transparent={'Glass','Froth','Dew','Pool','Rain'}
no_nanite=transparent|{'Walk','March','Flag','Avatar','Tide','Crowd','Proxy','Horizon'}
nonsolid={'Leaf','Dew','Froth','Glass','Pool','Rain','Tide','Crowd','March','Avatar','Flag','Bough','Bark','Walk','Proxy','Horizon'}
all_meshes={};archive={};dropped=collections.Counter();checklist=[];indexes=[];globalmaps={}
parts={};reuse={};proxies={};actors={};moving=[];luminaries=[]
static_cache={};total_fields=0
rotation=np.array([[0.,1,0],[1.,0,0],[0,0,1.]])
order=[1,0,2]
fmt=lambda p:np.ascontiguousarray(p[...,order]*100,dtype='<f4')
xyz=lambda p:[round(float(p[1])*100,4),round(float(p[0])*100,4),round(float(p[2])*100,4)]
def identity(p):return xyz(p)+[0,0,0,1,1,1,1]
def transform(m):
    m=np.asarray(m,dtype='d').reshape(3,4)
    s=np.maximum(1.e-8,np.linalg.norm(m[:,:3],axis=0))
    if np.linalg.det(m[:,:3])<0:s[0]*=-1
    rot=rotation@(m[:,:3]/s)@rotation
    q=Rotation.from_matrix(rot).as_quat()
    return xyz(m[:,3])+q.round(8).tolist()+s[order].round(7).tolist()
def placements(arr):
    r=Rotation.from_euler('xyz',arr[:,3:6]).as_quat()
    r=r[:,[1,0,2,3]]*np.array([-1.,-1.,-1.,1.])
    q=np.hstack((np.round(fmt(arr[:,:3]).astype('d'),3),r.round(7),arr[:,[7,6,8]].astype('d').round(6)))
    return q
def grid(indices):
    if not len(indices):return
    a=(indices[:,0].astype('i8')+50000)*100000+indices[:,1]+50000
    ix=np.argsort(a,kind='stable');ar=a[ix]
    split=np.flatnonzero(ar[1:]!=ar[:-1])+1
    for sl in np.split(ix,split):
        yield (int(indices[sl[0],0]),int(indices[sl[0],1])),sl
def sector_size(tier):
    return {'Base':384,'Horizon':1024,'Water':128,'Walk':64,'Foliage':64,'Street':64,'Crowd':64,'Detail':64,'Monument':64,'Blocks':64,'Drops':64,'River':128,'Vista':256}.get(tier,64)
def core(tier,x,y):
    s=sector_size(tier);return np.array([(x+.5)*s,(y+.5)*s,0.],dtype='d')
def tile_active(tier,x,y):
    if not pilot:return True
    if tier in ('Base','Horizon','River','Water','Vista','Colours'):return True
    p=core(tier,x,y)[:2]
    # Test strip on the north bank and second area along the Eye, including enough prefetch cells.
    return min(np.linalg.norm(p-[-330,-224]),np.linalg.norm(p-[107,-134]))<159
def proxy_active(tier,x,y):
    if not pilot:return True
    xy=core(tier,x,y)[:2];return abs(xy[0]+153)<665 and abs(xy[1]+180)<839
def tier_for(a,field=False):
    c=a['layer'].split()[0];name=a['name'];m=a['materials']
    if a.get('navigation'):return 'Walk'
    if c=='79':return 'Drops'
    if c=='77':return 'Colours'
    if c in ['30f','30h']:return 'Horizon'
    if c=='10b':
        if 'horizon' in name:return 'Horizon'
        if 'Water' in m:return 'Water'
        return 'River'
    if c in ['10a','11a'] or c=='11b' and 'kerbs, walks' in name:return 'Base'
    if c in ['20c','24']:return 'Vista'
    if a['layer'].startswith('Trees'):
        return 'Vista' if a['layer'].endswith('L3') else 'Foliage'
    if c in ['73','74']:return 'Crowd' if c=='74' else 'Street'
    if c in ['11d','11f','11h','82','65c','77'] or assets[a['geometry']]['kind']=='FONT' and c not in ['21','51','41','52']:return 'Detail'
    if c in ['21','22','23','41','51','52','53','54','55','56','58','61','62','63','68','33a','33b','33c','67']:return 'Monument'
    if c in ['11b','11i','11n','44','45','46'] or c.startswith('65'):return 'Street'
    return 'Blocks'
def builder(tier):return tier in ('Monument','Blocks','Foliage')
def is_glass(s):return s in transparent
def resolve(a):
    z=assets[a['geometry']]['shapes'];shape=z[0] if z else ''
    vt=[];slots=[]
    for key in a['materials']:
        p=palette[key];tag=p['shader']
        if shape=='Calm':
            tag={'Glass':'Dew','Fabric':'Bark','Leaf':'Leaf'}.get(tag,'Bough')
        elif shape=='Neutral' or shape=='Basis':tag='March'
        elif shape in ('Luff','TDC'):tag='Flag'
        elif shape=='Ebb':tag='Froth' if key not in ('Water',) else 'Tide'
        elif key=='Hanging rain':tag='Glass'
        slots.append(groups[tag]);vt.append((p['id']+.5)/512)
    return np.asarray(vt,dtype='f'),np.asarray(slots,dtype='u1')
@functools.lru_cache(maxsize=16)
def raw(g):
    with np.load(R/'raw'/assets[g]['file']) as z:return dict(z.items())
def calc_uv(tris,n):
    # A fallback only for meshes which do not carry an authored UV. Metres and UVMap stay untouched.
    norm=n[:,0,:].astype('f')*(1/32767)
    dom=np.abs(norm).argmax(axis=1)
    out=np.empty((len(tris),3,2),'f')
    out[:,:,0]=np.where((dom==0)[:,None],tris[:,:,1],tris[:,:,0])
    out[:,:,1]=np.where((dom==2)[:,None],tris[:,:,1],tris[:,:,2])
    return out
def prep(a,world):
    g=a['geometry'];h=assets[g];z=raw(g);p=z['p'];f=z['f'];nav=bool(a.get('navigation'))
    if world:
        m=np.asarray(a['world'],'d').reshape(3,4)
        p=p@m[:,:3].T+m[:,3]
    if nav:return {'p':p,'f':f,'nav':True}
    nt=z['n'];uv=z.get('uv');idx=z['m']
    if world:
        if not np.allclose(m[:,:3],np.eye(3),atol=.000001):
            n=nt.astype('f')@np.linalg.pinv(m[:,:3]).astype('f')
            n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),.001)
            nt=np.rint(n*32767).astype('i2')
        if np.linalg.det(m[:,:3])<0:
            nt=nt[:,::-1];f=f[:,::-1]
            if uv is not None:uv=uv[:,::-1]
    if uv is None:uv=calc_uv(p[f],nt)
    uv=uv.copy();uv[:,:,1]=1-uv[:,:,1]
    value,tag=resolve(a)
    if int(idx.max())>=len(value):raise ValueError((a['name'],int(idx.max()),len(value)))
    out={'p':p,'f':f,'n':nt,'uv':uv,'m':value[idx],'id':tag[idx],'nav':False}
    if 'fabric' in z:out['fabric']=z['fabric']
    if g in vat:
        v=vat[g];out['motion']=np.empty((len(p),2),dtype='f')
        out['motion'][:,0]=(v['start']+np.arange(len(p))*v['poses'])/4194304.
        out['motion'][:,1]=v['poses']
    elif 'wind' in z:out['motion']=np.ascontiguousarray(z['wind'][:,[1,0]],dtype='f')*100
    return out
def choose(b,indices,origin,proxy=False):
    # Compact each section; maintain shared topology and loop normals.
    if not len(indices):return None
    face=b['f'][indices];p=b['p'];mode=b['nav']
    used,inv=np.unique(face.ravel(),return_inverse=True)
    f=inv.reshape((-1,3)).astype('i')
    pos=(p[used]-origin).astype('f')
    if mode:return dict(f=f,p=pos,nav=True,id=np.full(len(f),groups['Walk'],'u1'))
    out=dict(f=f,p=pos,nav=False,n=b['n'][indices],uv=b['uv'][indices],m=b['m'][indices],id=b['id'][indices])
    if 'ao' in b:out['ao']=b['ao'][indices]
    if proxy:
        out['id']=np.where(out['id']==groups['Horizon'],groups['Horizon'],groups['Proxy']).astype('u1')
        out['id'][b['id'][indices]==groups['Tide']]=groups['Tide']
    if 'fabric'in b and not proxy:out['fabric']=b['fabric'][used]
    if 'motion'in b and not proxy:out['motion']=b['motion'][used]
    return out
def union(batches):
    if len(batches)==1:return batches[0]
    p=np.concatenate([q['p'] for q in batches])
    offsets=np.cumsum([0]+[len(q['p']) for q in batches[:-1]])
    f=np.concatenate([q['f']+np.int32(shift) for q,shift in zip(batches,offsets)])
    nav=batches[0]['nav']
    out=dict(p=p,f=f,nav=nav,id=np.concatenate([q['id'] for q in batches]))
    if not nav:
        for k in ('n','uv','m'):out[k]=np.concatenate([q[k] for q in batches])
        if any('ao' in q for q in batches):
            out['ao']=np.concatenate([q['ao'] if 'ao' in q else np.zeros((len(q['f']),3),'u1') for q in batches])
        for k in ('fabric','motion'):
            if any(k in q for q in batches):
                out[k]=np.concatenate([q[k] if k in q else np.zeros((len(q['p']),2) if k=='motion' else len(q['p']),'f') for q in batches])
    return out
def shade_key(tag):
    s=shaders[tag]
    if s in ('Glass','Pool','Dew','Froth','Rain'):return 'G'
    if s in ('Tide','Flag','Crowd','March','Avatar','Walk'):return 'V'
    return 'S'
family=np.array([{'S':0,'G':1,'V':2}[shade_key(i)] for i in range(len(shaders))],dtype='u1')
def simplifier(b,tier):
    # Filter complete disconnected components rather than punching holes in masonry.
    f=b['f'];p=b['p'];n=len(p)
    if not n:return np.zeros(0,bool)
    e=np.hstack((f[:,:2].ravel(),f[:,2]));d=np.hstack((f[:,1:].ravel(),f[:,0]))
    cnt,comp=connected_components(csr_matrix((np.ones(len(e),'u1'),(e,d)),shape=(n,n)),directed=False)
    lo=np.full((cnt,3),np.inf,'f');hi=-lo.copy();np.minimum.at(lo,comp,p);np.maximum.at(hi,comp,p)
    span=hi-lo;extent=np.max(span,axis=1);s=np.sort(span,axis=1)
    width=s[:,1]
    a=(.31 if tier=='Monument' else .45)
    keep=(extent>a)&((width>.046)|(extent>1.32))
    if tier=='Monument':keep|=(extent>.139)&(width>.055)
    if tier=='Foliage':keep[:]=True
    return keep[comp[f[:,0]]]

def cluster(b,step):
    # Snap corners within a 3-D cell to their common centroid, keeping UV seams per wedge.
    if len(b['f'])<24:return b
    p=b['p'];iq=np.rint(p/step).astype('i8')
    pack=(iq[:,0]*1048576+iq[:,1])*1048576+iq[:,2]
    keys,index=np.unique(pack,return_inverse=True);index=index.ravel()
    counts=np.bincount(index)
    c=np.stack([np.bincount(index,p[:,i])/counts for i in range(3)],-1).astype('f')
    f=index[b['f']];mask=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])
    if not mask.any():return b
    q=dict(nav=False,p=c,f=f[mask].astype('i'),n=b['n'][mask],uv=b['uv'][mask],m=b['m'][mask],id=b['id'][mask])
    if 'ao' in b:q['ao']=b['ao'][mask]
    return q
def binary(b,context,nanite=True,distance=True,proxy=False):
    # TMS4: uint32 magic/vertices/faces/uvsets; positions, triangle indices, per-corner normals, UV sets.
    f=b['f'];p=b['p'];nav=b['nav']
    v=p[f]
    e1=v[:,1]-v[:,0];e2=v[:,2]-v[:,0]
    area=np.cross(e1,e2)
    good=np.sum(area*area,axis=1)>1.e-20
    if not good.all():dropped['singular']+=int((~good).sum())
    if not np.any(good):return ''
    if not np.all(np.isfinite(p)):raise ValueError('Nonfinite '+context)
    sort=np.argsort(b['id'],kind='stable');si=sort[good[sort]]
    idx=b['id'][si]
    unique,counts=np.unique(idx,return_counts=True)
    ids=[shaders[i] for i in unique];sections=[[k,int(x)] for k,x in zip(ids,counts)]
    motion='motion' in b or 'Leaf'in ids
    texsets=0 if nav else (3 if motion else 2)
    n=len(si)
    nanite=bool(nanite and not proxy and not any(k in no_nanite for k in ids) and n>=1620)
    distance=bool(distance and not proxy and any(k not in nonsolid for k in ids) and n>=180 and max(np.ptp(p,axis=0))>1.)
    header=struct.pack('<4sIII',b'TMS4',len(p),n,texsets)
    buffers=[header,fmt(p),np.ascontiguousarray(f[si],dtype='<i4')]
    if not nav:
        ns=b['n'][si].copy()
        if np.any(np.all(ns==0,axis=-1)):
            invalid=(np.sum(ns.astype('f')**2,axis=-1)<1)
            ni=area[si]; ni/=np.maximum(np.linalg.norm(ni,axis=1,keepdims=True),1.e-12)
            ns[invalid]=np.repeat(np.rint(ni*32767).astype('<i2')[:,None,:],3,axis=1)[invalid]
        buffers.append(np.ascontiguousarray(ns[:,:,order],dtype='<i2'))
        uv=np.ascontiguousarray(b['uv'][si],dtype='<f4')
        if not np.all(np.isfinite(uv)):
            dropped['nan_uv']+=1;uv=np.nan_to_num(uv,nan=0,posinf=0,neginf=0)
        tint=np.zeros_like(uv);tint[:,:,0]=b['m'][si,None]
        if 'fabric' in b:tint[:,:,1]=b['fabric'][f[si]]
        # Positive Y is fabric tint on people. Negative values encode a separate geometry-only AO mask.
        if 'ao' in b:tint[:,:,1]=np.where(b['ao'][si]>0,b['ao'][si]*(-1./255.),tint[:,:,1])
        buffers.extend([uv,tint])
        if motion:buffers.append(np.ascontiguousarray(b['motion'][f[si]],dtype='<f4') if 'motion'in b else np.zeros_like(uv))
    signature=hashlib.sha256()
    for raw0 in buffers:signature.update(raw0)
    identity_data=json.dumps([sections,nanite,distance,nav,proxy,'leaf_area_1' if 'Leaf' in ids else 'v4'],separators=(',',':')).encode()
    signature.update(identity_data);digest=signature.hexdigest()
    prefix='W' if nav else 'P' if proxy else 'T' if context=='Tile' else 'M'
    identifier=prefix+'_'+digest[:22]
    if identifier in all_meshes:return identifier
    path=dm/(identifier+'.bin')
    if not path.exists() or '--force'in sys.argv:
        with path.with_suffix('.partial').open('wb') as fd:
            for raw0 in buffers:fd.write(raw0)
        path.with_suffix('.partial').replace(path)
    all_meshes[identifier]=dict(id=identifier,dir=identifier[2:4],hash=digest,triangles=n,verts=len(p),uvsets=texsets,materials=sections,nanite=nanite,leaves='Leaf' in ids,distance=distance,collision=nav,proxy=proxy,span=fmt(np.ptp(p,axis=0)).round(2).tolist())
    return identifier
def keep_context(q):
    if not len(q['f']):return False
    pts=q['p'];z0=pts.min(0);z1=pts.max(0)
    return bool(np.isfinite(z0).all() and np.isfinite(z1).all())
def add(tier,key,name,mesh,xform,source,proxy='',k=0,rawid=''):
    if not mesh:return
    x,y=key;id=f'{tier}_{x:+04d}_{y:+04d}'.replace('-','n').replace('+','p')
    if id not in actors:
        actors[id]=dict(label=id,tier=tier,cell=[x,y],at=xyz(core(tier,x,y)),components={})
    c=actors[id]['components']
    key=mesh+'|'+proxy+'|'+str(k)
    if key not in c:c[key]=dict(mesh=mesh,proxy=proxy,items=[],kind=k)
    xf=xform if isinstance(xform[0],list) else [xform]
    start=len(c[key]['items'])
    c[key]['items'].extend(xf)
    if source:indexes.append((id,mesh,proxy,source,name,rawid,start,len(xf)))
def split_static(a,prepare_wall=None):
    b=prep(a,True);tier=tier_for(a);name=a['name'];layer=a['layer'];f=b['f'];p=b['p']
    size=sector_size(tier);hname=a['geometry']
    entry=ao_data.get('index',{}).get(name)
    if entry and not b['nav']:
        assert entry[0]==hname and entry[2]==assets[hname]['hash'],('rebuild visibility',name)
        b['ao']=np.load(ao_dir/ao_data['fingerprint'][:16]/entry[1])
        assert b['ao'].shape==(len(f),3)
        if not pilot:b['ao']=continuous_visibility(b,b['ao'])
    if prepare_wall is not None:
        b=prepare_wall(a,b)
        f=b['f'];p=b['p']
    broad=builder(tier)
    mask=simplifier(b,tier) if broad else None
    if not pilot and tier in ('Walk','Monument','Blocks','Street','Detail') and not ('motion' in b or 'fabric' in b):
        b,mask=cut(b,size,mask)
        f=b['f'];p=b['p']
    t=(p[f[:,0],:2]+p[f[:,1],:2]+p[f[:,2],:2])/(size*3)
    xy=np.floor(t).astype('i')
    for (x,y),ii in grid(xy):
        origin=core(tier,x,y)
        vis=tile_active(tier,x,y)
        need_proxy=broad and proxy_active(tier,x,y)
        if not vis and not need_proxy:continue
        k=(tier,x,y)
        if vis:
            if b['nav']:slots=np.zeros(len(ii),'u1')
            else:slots=family[b['id'][ii]]
            for slot in np.unique(slots):
                sub=ii[slots==slot]
                part=choose(b,sub,origin)
                if not part:continue
                if k not in parts:parts[k]=collections.defaultdict(list)
                parts[k][int(slot)].append((part,layer,name,hname))
        if need_proxy:
            sub=ii[mask[ii]]
            if len(sub):
                q=choose(b,sub,origin,True)
                proxies.setdefault(k,[]).append(q)
def create_proxy(k,batches):
    tier,x,y=k
    if not batches:return ''
    q=union(batches)
    proxy=cluster(q,.072 if tier=='Monument' else .149)
    return binary(proxy,'Proxy',False,False,True)
def flush_tiles():
    keys=sorted(set(parts).union(proxies))
    log('Bake tiles',len(keys),'detail',len(parts),'proxies',len(proxies))
    for idx,k in enumerate(keys):
        tier,x,y=k;origin=core(tier,x,y)
        proxy=create_proxy(k,proxies.pop(k,[]))
        active=k in parts
        bind=bool(proxy)
        if not active and proxy:
            add('Vista',(int(origin[0]//256),int(origin[1]//256)),'Context',proxy,identity(origin),'Pilot')
        if active:
            groups0=parts.pop(k)
            for slot,chunks in sorted(groups0.items()):
                # Avoid building a single very large MeshDescription. Tile position is unchanged.
                segment=[];budget=0;batches=[]
                for item in chunks:
                    if budget+len(item[0]['f'])>172000 and segment:batches.append(segment);segment=[];budget=0
                    segment.append(item);budget+=len(item[0]['f'])
                if segment:batches.append(segment)
                for clusters in batches:
                    q=union([rec[0] for rec in clusters])
                    mesh=binary(q,'Tile',True,tier not in ('Horizon','Vista','Water','Detail','River'))
                    if not mesh:continue
                    assigned=proxy if bind else ''
                    add(tier,(x,y),'',mesh,identity(origin),'',assigned)
                    bind=False
                    uid=f'{tier}_{x:+04d}_{y:+04d}'.replace('-','n').replace('+','p')
                    for original,layer,name,gid in clusters:indexes.append((uid,mesh,assigned,layer,name,gid,0,1))
        if not idx%350:log('tile',idx,'of',len(keys),'mesh count',len(all_meshes))
def prototype(a,proxy=False,hero=False):
    g=a['geometry'];data=(g,tuple(a['materials']),proxy,hero)
    if data in reuse:return reuse[data]
    b=prep(a,False);gl=family[b['id']];ids=[]
    if proxy:
        tier=tier_for(a);sel=np.flatnonzero(simplifier(b,tier))
        if len(sel):
            q=choose(b,sel,np.zeros(3),True)
            q=cluster(q,.057 if tier=='Monument' else .112)
            m=binary(q,'Proxy',False,False,True)
            if m:ids=[m]
    else:
        for slot in sorted(np.unique(gl)):
            sel=np.flatnonzero(gl==slot)
            q=choose(b,sel,np.zeros(3))
            if hero:q['id'][:]=groups['Avatar']
            m=binary(q,'Proto',not hero,tier_for(a) not in ['Drops','Crowd','Detail','Street','Foliage','Vista'] and 'eye' not in a and a.get('track',-1)<0)
            if m:ids.append(m)
    reuse[data]=ids;return ids
def proxy_for(a,tier):
    if not builder(tier):return ''
    if tier=='Foliage':
        rawname=a.get('prototype','Platanus 1')
        number=int(rawname.split()[1]) if 'Platanus 'in rawname and rawname.split()[1].isdigit() else 1
        level=1 if a['layer'].endswith(('L0','L1')) else 2
        candidate=fields.get(f'Platanus {(number-1)%(5 if level==1 else 4)+1} • LOD {level}')
        if candidate:
            rough=prototype(candidate)
            if rough:return rough[0]
    return next(iter(prototype(a,True)),'')
def static_obj(a):
    g=a['geometry'];span=assets[g];size=max(np.subtract(span['max'],span['min']))
    tier=tier_for(a);s=sector_size(tier)
    pos=np.array(a['world']).reshape(3,4)@np.r_[np.mean([span['max'],span['min']],axis=0),1]
    if (uses[(g,tuple(a['materials']))]<2 and g not in vat or size>s*.81 or tier in ('Horizon','Base','Water','Vista','Walk') or np.max(np.abs(np.asarray(span['max'])[:2]))>200):
        split_static(a);return
    key=tuple(np.floor(pos[:2]/s).astype(int).tolist())
    xf=transform(a['world'])
    if tile_active(tier,*key):
        proxy=proxy_for(a,tier)
        for j,m in enumerate(prototype(a)):
            add(tier,key,a['name'],m,xf,a['layer'],proxy if j==0 else '',rawid=g)
    elif builder(tier) and proxy_active(tier,*key):
        proxy=proxy_for(a,tier)
        if proxy:add('Vista',tuple(np.floor(pos[:2]/256).astype(int).tolist()),a['name'],proxy,xf,'Pilot',rawid=g)
def field(a):
    global total_fields
    tier=tier_for(a);g=a['geometry'];arr=np.load(R/'raw'/a['file'])
    assert np.allclose(np.array(a['world']).reshape(3,4),np.eye(4)[:3,:])
    total_fields+=len(arr)
    poses=placements(arr)
    xy=np.floor(arr[:,:2]/sector_size(tier)).astype('i')
    for k,ii in grid(xy):
        if tile_active(tier,*k):
            proxy=proxy_for(a,tier)
            for j,m in enumerate(prototype(a)):
                add(tier,k,a['name'],m,poses[ii].tolist(),a['layer'],proxy if j==0 else '',rawid=g)
        elif builder(tier) and proxy_active(tier,*k):
            proxy=proxy_for(a,tier);p=core(tier,*k)
            if proxy:add('Vista',(int(p[0]//256),int(p[1]//256)),a['name'],proxy,poses[ii].tolist(),'Pilot',rawid=g)

def batch_run():
    log('Source reference',stage,len(objs),'renderers',len(anchors),'instance fields')
    for i,a in enumerate(objs):
        if 'eye' in a or a['track']>=0:continue
        static_obj(a)
        if not i%500:log('static',i,'tiles',len(parts),'meshes',len(all_meshes))
    nav=dict(src['collision'],navigation=True)
    split_static(nav)
    log('collision and static',len(parts))
    flush_tiles()
    for i,a in enumerate(anchors):
        field(a)
        if not i%125:log('fields',i,'actors',len(actors),'models',len(all_meshes))
    for aid,actor in actors.items():
        actor['components']=list(actor['components'].values())
        actor['builder']=any(e['proxy'] for e in actor['components'])
    assert total_fields==147708
def scene_controls():
    path=root/'Survey';path.mkdir(exist_ok=True)
    wheel=src['wheel']
    nodepositions={a['name']:xyz(a['world'][3::4]) for a in objs}
    members={a['name']:i for i,a in enumerate(objs)}
    motionkeys={a['name']:a['track'] for a in objs if a.get('track',-1)>=0}
    hero=None
    for a in objs:
        if a['track']<0 and 'eye' not in a:continue
        ids=prototype(a);xf=transform(a['world'])
        if not ids:continue
        tag=a['layer'].split()[0]
        if tag=='75' and hero is None and assets[a['geometry']]['shapes'] and 'man-in-winter-coat' in a['materials'][0]:
            hero=ids[0]
        role=a.get('eye','follow')
        origin=nodepositions.get(a['parent'],xf[:3]) if role=='level' and not a['name'].startswith('Capsule ') else xf[:3]
        draw={'72':365,'70r':740,'71':920,'74':127,'75':138,'76':183,'78':410}.get(tag,1900)
        if tag=='43' and not a['name'].startswith('Capsule '):draw=147
        for mesh in ids:
            moving.append(dict(id=mesh,name=a['name'],family=tag,role=role,at=xf,pivot=origin,track=a['track'],distance=draw))
            indexes.append(('Moving',mesh,'',a['layer'],a['name'],a['geometry'],0,1))
    assert hero
    frames=read('raw/tracks.json')
    log('motion',len(moving),'hero',hero,'export discrepancy',len(frames['frame1_errors']))
    assert not frames['frame1_errors']
    tr=np.load(R/'raw'/'motion.npy')
    assert np.isfinite(tr).all()
    tr.astype('<f4').tofile(path/'Life.bytes')
    write(path/'Population.json',dict(wheel=dict(origin=xyz(wheel['origin']),axis=[wheel['axis'][1],wheel['axis'][0],wheel['axis'][2]],period=wheel['period']),instances=moving,frames=len(frames['frames']),stride=frames['step'],avatar=hero))
    for l in src['lights']:
        if l['type']=='SUN' or l['hidden']:continue
        m=np.array(l['world'],'d').reshape(3,4)
        at=xyz(m[:,3]);fw=rotation@(-m[:,2]);up=rotation@m[:,1]
        fw=fw/np.linalg.norm(fw);up=up/np.linalg.norm(up)
        luminaries.append(dict(name=l['name'],kind=l['type'],at=at,forward=fw.tolist(),up=up.tolist(),color=l['rgb'],watts=l['watts'],night=l['evening'],radius=l['radius']*100,w=l['size']*100,h=l['size_y']*100,cone=math.degrees(l['spot'])*.5,track=motionkeys.get(l['parent'],-1)))
    write(path/'Lights.json',{'fixtures':luminaries})
    cams=[]
    for a in src['controls']:
        m=np.array(a['world'],'d').reshape(3,4)
        cam=rotation@np.column_stack((-m[:,2],m[:,0],m[:,1]))
        quat=Rotation.from_matrix(cam).as_quat()
        ix=re.match(r'^(\d+) \| ',a['name'])
        if not ix:continue
        fov=math.degrees(2*math.atan(a['sensor']/(2*a['lens'])))
        p=xyz(m[:,3])
        cams.append(dict(number=int(ix[1]),name=a['name'].split(' | ',1)[1],p=p,q=quat.tolist(),fov=fov,shift=a['shift'],seat=nodepositions.get(a['parent'],[])))
    cams.sort(key=lambda b:b['number'])
    assert len(cams)==346,len(cams)
    routes=read('data/routes.json')
    rows=[]
    for k,q in routes.items():
        pts=np.array([p[:6] for p in q],dtype='d')
        out=np.column_stack((pts[:,0]*100,pts[:,2]*100,pts[:,1]*100,pts[:,3]*100,pts[:,5],pts[:,4]))
        rows.append(dict(title=k,waypoints=out.round(4).tolist()))
    write(path/'Survey.json',dict(cameras=cams,routes=rows,stage=stage))
    write(path/'Weather.json',dict(names=[a['sky'] for a in read('raw/weather.json')]))
    write(root/'light_map.json',{'fixtures':luminaries})
    log('cameras',len(cams),'hikes',len(rows),'lighting',len(luminaries))
def manifest():
    stats=collections.defaultdict(lambda:collections.Counter())
    for id0,actor in actors.items():
        a=stats[actor['tier']];a['actors']+=1;a['components']+=len(actor['components'])
        for comp in actor['components']:
            a['placements']+=len(comp['items']);a['triangles']+=len(comp['items'])*all_meshes[comp['mesh']]['triangles']
            if comp['proxy']:a['proxy']+=len(comp['items'])*all_meshes[comp['proxy']]['triangles']
    report=dict(stage=stage,format='TMS4',visibility=ao_data.get('fingerprint',''),meshes=len(all_meshes),uniqueTriangles=sum(m['triangles'] for m in all_meshes.values()),nanite=sum(m['nanite'] for m in all_meshes.values()),proxies=sum(m['proxy'] for m in all_meshes.values()),colliders=sum(m['collision'] for m in all_meshes.values()),streamingActors=len(actors),tiers=stats,excluded=dropped,dynamicParts=len(moving),fieldSources=total_fields)
    log('summary',str(report)[:400])
    write(root/'report.json',report,True)
    with (root/'crosswalk.csv').open('w',encoding='utf-8-sig',newline='') as fd:
        w=csv.writer(fd);w.writerow(['UE cell','UE static mesh','HLOD mesh','Blender collection','Blender name','Raw block','Index within component','Count']);w.writerows(indexes)
    byid=sorted(all_meshes.values(),key=lambda m:m['id'])
    for i,v in enumerate(byid):v['ordinal']=i
    write(root/'geometry.json',dict(meshes=byid))
    write(root/'map.json',dict(stage=stage,actors=list(actors.values())))
    write(root/'dynamic.json',dict(meshes=sorted(set(m['id'] for m in moving))))
    log('READY',root,'placed',len(indexes))
if __name__=='__main__':
    batch_run();scene_controls();manifest()
