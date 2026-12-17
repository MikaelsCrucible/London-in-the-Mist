"""Match Blender inputs in linear light. Palette LUT uses an exact row per weather for light output."""
import numpy as np,json,math,sys,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[1]
rd=lambda s:json.loads((R/s).read_text(encoding='utf-8-sig'))
dump=lambda p,s:(R/p).write_text(json.dumps(s,ensure_ascii=False,indent=1),encoding='utf-8')
dst=R/'build'/'textures';dst.mkdir(exist_ok=True)
D=rd('build/atlas.json'); mats=rd("analysis/materials.json"); weathers=rd('raw/weather.json')
sc=rd("raw/scene.json"); A=sc['assets']; metadata={}; lookups={}
def tex(key,size,flavour='Masks',n=1):
    x,y=size if isinstance(size,tuple) else (size,size)
    f=dst/(key+'.bin')
    if not f.exists() and n==6 and '--no-sky' in sys.argv:return
    assert f.stat().st_size==x*y*(8 if flavour in ('Lookup','Cube','Pose') else 4)*n,(key,x,y,n)
    metadata[key]=dict(file=str(f),width=x,height=y,mode=flavour,slices=n,sha=hashlib.file_digest(f.open('rb'),'sha256').hexdigest())
def ramp(m,link,t=.5,default=None):
    if not isinstance(link,str):return link
    info=m.get(link[1:].split(':')[0],{})
    if 'colors' in info:
        x,c=zip(*info['colors']);return [float(np.interp(t,x,q)) for q in zip(*c)]
    return default
def val(m,v,default=.5):
    w=ramp(m,v,default=default)
    return w[0] if isinstance(w,(tuple,list)) else w
def material(name,i,buf):
    spec=mats.get(name,{'color':[.17,.19,.2,1],'nodes':{}})
    nodes=spec['nodes'];types={a['type'] for a in nodes.values()}
    bs=next((v['inputs'] for v in nodes.values() if v['type'] in ('BSDF_PRINCIPLED','BSDF_GLOSSY')), {})
    def get(k,d=0):return val(nodes,bs.get(k,d),d)
    c=ramp(nodes,bs.get('0 Base Color',bs.get('0 Color',spec['color'])),default=spec['color'])[:3]
    metal=get('1 Metallic',.0)
    rough=get('2 Roughness',get('1 Roughness',.43))
    coat=get('19 Coat Weight',0)
    if name=='Default':c=[.18,.18,.18]
    ink=spec['color'][:3]; power=0.; index=-1;weight=0;scale=1;streak=0;moisture=0;mix=1;disturbance=0
    bitmaps=[v['image'] for v in nodes.values() if v['type']=='TEX_IMAGE']
    style='Solid'
    if 'BSDF_TRANSPARENT' in types or get('18 Transmission Weight')>0:
        style='Glass';mix=.16
        for n in nodes.values():
            if n['type']=='MIX_SHADER':mix=val(nodes,n['inputs']['0 Fac'],.112 if name.startswith('Court') else .167)
        if name=='Puddle':style='Pool';mix=.265
        if name=='Hanging rain' or name.endswith('dew') or name=='Dew':mix=.293
        if name=='Court • drawn glass':c=[.18,.21,.22];metal=.64
        if name=='Visor':rough=.068
    elif name=='Water':style='Tide'
    elif name in ['Wake','Foam']:style='Froth'
    elif name=='Falling rain':style='Rain'
    elif name.startswith('Beyond •'):style='Horizon'
    elif 'BSDF_TRANSLUCENT' in types:style='Leaf'
    elif any(f.endswith('_Diffuse.jpg') for f in bitmaps):
        style='Fabric'
        index=D['tiles'].index(next(f[:-12] for f in bitmaps if f.endswith('_Diffuse.jpg')))
        for v in nodes.values():
            inp=v['inputs']
            if v['type']=='VECT_MATH' and 'One unit' in str(inp):scale=float(inp['1 Vector'][0])
            if v['type']=='MIX_RGB' and '/ Diffuse:' in str(inp['2 Color2']):
                weight=inp['0 Fac'];c=inp['1 Color1'][:3] if type(inp['1 Color1'])==list else c
            if v['type']=='MIX_RGB' and type(inp['2 Color2'])==list and abs(inp['2 Color2'][0]-.513)<.001:moisture=inp['0 Fac']
            if v['type']=='BUMP':disturbance=val(nodes,inp.get('1 Distance',.009))*.53
        if name=='Plane • exfoliating bark':weight=.63;scale=.737
        streak=float('Rain streaks' in nodes)
    elif any(f.endswith('_color.jpg') for f in bitmaps):
        style='Crowd';index=D['actors'].index(next(f[:-10] for f in bitmaps if f.endswith('_color.jpg')))
        if 'ATTRIBUTE' in types:
            for v in nodes.values():
                if v['type']=='MIX_RGB' and isinstance(v['inputs']['2 Color2'],list):ink=v['inputs']['2 Color2'][:3]
                if v['type']=='MATH' and 'Attribute' in str(v['inputs']):power=v['inputs']['1 Value']
    ox=float('Local oxidation' in nodes)
    for v in nodes.values():
        if v['type']=='BUMP' and not disturbance:disturbance=val(nodes,v['inputs'].get('1 Distance',.002))*.25
    if 'Bottle glass' in nodes: c=list(.443*np.asarray(c)+.557*np.asarray(ramp(nodes,'@Bottle glass:Color')[:3]))
    if 'BSDF_TRANSLUCENT' in types:c=spec['color'][:3]
    if style=='Solid' and (name in ('Window','Office','Shopfront','Reflect','Half blind','Glints','Inky','Dark glass') or rough<.21 and coat>.2):ox=2
    buf[0,i]=[*c,rough];buf[1,i]=[metal,coat,mix,ox]
    buf[2,i]=[index,scale,weight,moisture];buf[3,i]=[*ink,power]
    buf[4,i]=[streak,disturbance,float('Dry fraction' in nodes),get('13 Specular IOR Level',.5)]
    for sky,w in enumerate(weathers):
        emitter=w['emission'].get(name,[0,0,0,0])
        buf[5+sky,i]=[*[a*emitter[3] for a in emitter[:3]],emitter[3]]
    lookups[name]=dict(id=i,shader=style,linear=c,roughness=rough,metallic=metal,opacity=mix,tile=index,uvScale=scale,textureMix=weight,wet=moisture,images=bitmaps)
def lookup():
    buf=np.zeros((16,512,4),dtype='<f2')
    for j,n in enumerate(['Default']+list(mats)):material(n,j,buf)
    from pigments import repaint
    repaint(buf,lookups)
    assert len(lookups)<=512 and np.isfinite(buf).all()
    buf.tofile(dst/'T_Paints.bin')
    tex('T_Paints',(512,16),'Lookup')
    dump('build/materials.json',lookups)
    print('Materials',collections.Counter(a['shader'] for a in lookups.values()))
    print('odd texture',[(n,a['textureMix']) for n,a in lookups.items() if a['shader']=='Fabric' and a['textureMix']==0])
def vat():
    # Consecutive poses for the same vertex occupy adjacent texels. Vertex id remains exact in UV2.
    offsets={};p=0;side=2048
    arr=np.zeros((side*side,4),'<f2')
    for g in sorted(A):
        a=A[g]
        if not a['shapes'] or a['shapes'][0] not in ('Neutral','Basis','TDC','Luff'):continue
        ps=np.load(R/'raw'/a['file'])['poses'].astype('f4');k,v,_=ps.shape
        assert p+k*v<=len(arr)
        arr[p:p+v*k,:3]=ps.transpose(1,0,2)[:,:,[1,0,2]].reshape(-1,3)*100
        offsets[g]={'start':p,'poses':k,'verts':v,'interval':4 if k==8 else 2,'bound':float(np.max(np.abs(arr[p:p+v*k,:3])))}
        p+=v*k
    arr.tofile(dst/'T_Motion.bin');tex('T_Motion',side,'Pose')
    dump('build/motion.json',offsets)
    print('Pose texels',p,'of',len(arr),'objects',len(offsets))
lookup();vat()
for cat,s in [('Fabric',D['surfaces']),('Crowd',D['cloth'])]:
    tex(f'T_{cat}_AR',s,'Colour');tex(f'T_{cat}_N',s)
tex('T_Tide',1024)
if (dst/'T_Reach.bin').is_file():tex('T_Reach',(1024,2048))
for j in range(1,7):tex(f'T_Clouds{j}',1024,'Cube',6)
dump('build/textures.json',metadata)
