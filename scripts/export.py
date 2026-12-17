"""Read-only Blender 4.5 -> Thames Forge geometry and transform interchange.
Run with upstream file open in background. No bpy.ops.wm.save or modifications on disk.
Output arrays are metric, Blender Z-up. All stored vertex normals are per corner.
"""
import os, sys, math, re, json, hashlib, time, ast, collections, struct
from pathlib import Path
import numpy as np, bpy
from mathutils import Matrix, Vector, Euler
R=Path(__file__).resolve().parents[1]; root=R/'raw'
B=bpy.data; S=bpy.context.scene; t0=time.perf_counter()
assert Path(B.filepath).name=='Thames_Survey.blend' and S.unit_settings.scale_length==1
sys.dont_write_bytecode=True
def log(*a):print('TRANSIT',round(time.perf_counter()-t0,1),*a,flush=True)
def dump(path,data): (R/path).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf8')
def npblock(coll,prop,shape=3,d='f'):
    z=np.empty((len(coll),shape),dtype=d);coll.foreach_get(prop,z.ravel());return z
def matrix(m):return np.asarray(m,dtype=np.float64)[:3,:4].ravel().tolist()
def matnames(o):return [a.material.name if a.material else 'Default' for a in o.material_slots]
def layer(o):return o.users_collection[0].name if o.users_collection else ''
def code(o):return layer(o).split(' ')[0]
geom={};scene=[];fields=[];sources=[];light=[];controls=[];omitted=[]
GIDS={};owners={};track=[];fonts={}
def geom_key(o):
 if o.type=='FONT':
    c=o.data
    return ('font',c.body,c.font.name,c.size,c.extrude,c.align_x,c.align_y,c.offset,c.shear,c.space_character,c.space_line,c.bevel_depth,c.resolution_u)
 return ('mesh',o.data.name_full)
def gsave(o,collision=False):
    k=geom_key(o)
    if k in GIDS:return GIDS[k]
    idx=len(GIDS);gid=f'{idx:05d}';GIDS[k]=gid
    istext=o.type=='FONT'
    if istext:
        ob=o.evaluated_get(dg);me=ob.to_mesh()
    else:me=o.data
    me.calc_loop_triangles()
    if not len(me.loop_triangles):
        omitted.append([o.name,'empty tessellation']);GIDS[k]=None
        if istext: ob.to_mesh_clear()
        return None
    verts=npblock(me.vertices,'co')
    tri=npblock(me.loop_triangles,'vertices',3,'i')
    a=dict(p=verts,f=tri)
    uvname=''
    shape=[]
    if not collision:
        lids=npblock(me.loop_triangles,'loops',3,'i')
        polys=npblock(me.loop_triangles,'polygon_index',1,'i').ravel()
        a['m']=npblock(me.polygons,'material_index',1,'i').ravel()[polys].astype('<u2')
        norms=npblock(me.corner_normals,'vector')
        if len(norms)==len(me.loops):
            a['n']=np.round(np.clip(norms[lids],-1,1)*32767).astype('<i2')
        else:
            nface=npblock(me.polygons,'normal')[polys]
            a['n']=np.broadcast_to(np.rint(nface*32767).astype('<i2')[:,None,:],(len(tri),3,3)).copy()
        if me.uv_layers:
            lay=me.uv_layers.get('UVMap') or me.uv_layers.get('Metres') or me.uv_layers.active
            uvname=lay.name;a['uv']=npblock(lay.data,'uv',2)[lids]
        if me.attributes.get('Fabric'):
            a['fabric']=npblock(me.attributes['Fabric'].data,'value',1).ravel().astype('f2')
        if me.shape_keys:
            keys=me.shape_keys.key_blocks
            shape=[b.name for b in keys]
            if shape[0] not in ('Still tide','Calm','Ebb'):
                # The character loops use one-hot pose keys. Store posed positions as offsets.
                a['poses']=np.stack([npblock(b.data,'co')-verts for b in list(keys)[1:]]).astype('f2')
            elif shape[0]=='Calm':
                a['wind']=(npblock(keys[1].data,'co')-verts).astype('f2')
            else:
                a['waves']=np.stack([(npblock(b.data,'co')-verts) for b in list(keys)[1:]]).astype('f2')
    h=hashlib.sha256()
    for name,raw in a.items():
        h.update(name.encode());h.update(np.ascontiguousarray(raw).view(np.uint8))
    signature=h.hexdigest()
    # content-addressed arrays allow incremental re-export, independent of object ordering
    file=signature[:24]+'.npz'
    if not (root/file).exists() or '--force' in sys.argv:np.savez(root/file,**a)
    geom[gid]=dict(mesh=o.data.name,kind=o.type,source=o.name,file=file,hash=signature,vertices=len(verts),triangles=len(tri),uv=uvname,shapes=shape,min=verts.min(axis=0).tolist(),max=verts.max(axis=0).tolist(),text=o.data.body if istext else '')
    if istext:ob.to_mesh_clear()
    return gid
def anim(o):
    if o is None:return False
    ad=o.animation_data
    return bool(ad and (ad.drivers or ad.action))
def moves(o):
    return anim(o) or (o.parent is not None and moves(o.parent))
def first_root(o):
    while o.parent:o=o.parent
    return o
def thing(o):
    return dict(name=o.name,layer=layer(o),parent=o.parent.name if o.parent else '',root=first_root(o).name,world=matrix(o.matrix_world),basis=matrix(o.matrix_basis),materials=matnames(o))
def proto(o):
    refs=[n.inputs['Object'].default_value for n in o.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO' and n.inputs['Object'].default_value]
    full=next(n for n in refs if code(n)=='98')
    return full
# The render fields use their original anchors even when Blender has viewport batching enabled.
S.frame_set(1)
dg=bpy.context.evaluated_depsgraph_get()
srcs=sorted(S.objects,key=lambda o:(layer(o),o.name))
log('scene',len(srcs))
for ix,o in enumerate(srcs):
    c=code(o)
    if c in ('97','98','98p','99') or o.hide_render and o.type!='LIGHT':continue
    if o.type=='CAMERA':
        controls.append(dict(name=o.name,layer=layer(o),world=matrix(o.matrix_world),parent=o.parent.name if o.parent else '',lens=o.data.lens,shift=[o.data.shift_x,o.data.shift_y],sensor=o.data.sensor_width))
        continue
    if o.type=='LIGHT':
        d=o.data
        a=thing(o)
        a.update(type=d.type,rgb=list(d.color),watts=d.get('watts',d.energy),flux=d.energy,evening=bool(d.get('evening',False)),radius=getattr(d,'shadow_soft_size',.1),size=getattr(d,'size',.1),size_y=getattr(d,'size_y',.1),spot=getattr(d,'spot_size',0),hidden=o.hide_render)
        light.append(a);continue
    if o.type not in ('FONT','MESH'):continue
    if c=='01':omitted.append([o.name,'converted to volumetric atmosphere']);continue
    a=thing(o)
    if o.modifiers and o.modifiers[0].type=='NODES':
        ref=proto(o);g=gsave(ref)
        p=npblock(o.data.vertices,'co');e=npblock(o.data.attributes['bearing'].data,'vector');scale=npblock(o.data.attributes['size_m'].data,'vector')
        arr=np.hstack((p,e,scale));sha=hashlib.sha256(arr.view('u1')).hexdigest()
        file='field_'+sha[:20]+'.npy'
        if not (root/file).exists():np.save(root/file,arr)
        a.update(file=file,geometry=g,prototype=ref.name,materials=matnames(ref),count=len(p),hash=sha,viewport_reduced=bool(o.get('LOD field')))
        fields.append(a);continue
    g=gsave(o)
    if g is None:continue
    a.update(geometry=g,track=-1,hidden=o.hide_render)
    if c in ('42','43') or (o.parent is not None and o.parent.name.startswith('Capsule ')):
        a['eye']='rotor' if c=='42' else 'level'
    elif moves(o):
        track.append(o);a['track']=len(track)-1
    scene.append(a)
    if ix%500==0:log(ix,len(geom),len(track))
log('nav')
collider=B.objects['Walk | proxy'];nav=thing(collider);nav['geometry']=gsave(collider,True)
rotor=B.objects['Rotor | 30 minutes per turn']
wheel=dict(origin=list(rotor.matrix_world.translation),axis=list(rotor.matrix_world.to_3x3()@Vector((1,0,0))),period=1800.0)
dump('raw/scene.json',dict(assets=geom,scene=scene,fields=fields,lights=light,controls=controls,collision=nav,wheel=wheel,omitted=omitted))
sys.path.insert(0,str(Path(B.filepath).parent/'scripts'))
from weather import weather
wn=[]
for variant in range(1,7):
    weather(variant)
    w=dict(sky=S.world.name,exposure=S.view_settings.exposure,emission={},lights={})
    for ma in B.materials:
        bs=ma.node_tree and ma.node_tree.nodes.get('Principled BSDF')
        if bs:w['emission'][ma.name]=list(bs.inputs['Emission Color'].default_value[:3])+[bs.inputs['Emission Strength'].default_value]
    for lamp in light:w['lights'][lamp['name']]=B.objects[lamp['name']].data.energy
    wn.append(w)
weather(1)
dump('raw/weather.json',wn)
log('data',len(scene),len(fields),len(geom),len(light),len(controls),len(omitted))
# Evaluate transforms from the original FCurves at 12Hz (24Hz for fast motion in hi setting).
# Shape keys, rotor orbit and material evolution are sampled separately. No execution of blend text.
def safe_expr(s):
    expr=ast.parse(s,mode='eval')
    for item in ast.walk(expr):
        if not isinstance(item,(ast.Expression,ast.UnaryOp,ast.BinOp,ast.Name,ast.Constant,ast.Call,ast.Load,ast.Add,ast.Sub,ast.Mult,ast.Div,ast.Mod,ast.USub,ast.UAdd,ast.Pow)):
            raise ValueError(s)
        if isinstance(item,ast.Name) and item.id not in ('frame','cos','sin','pi'):raise ValueError(s)
        if isinstance(item,ast.Call) and (not isinstance(item.func,ast.Name) or item.func.id not in ('cos','sin')):raise ValueError(s)
    return compile(expr,'motion','eval')
def make_sampler(o):
    vals=[list(o.location),list(o.rotation_euler),list(o.scale)];keys=[]
    if anim(o):
        ad=o.animation_data
        for f in list(ad.action.fcurves if ad.action else [])+list(ad.drivers):
            if f.mute or f.data_path not in ['location','rotation_euler','scale']:continue
            j=['location','rotation_euler','scale'].index(f.data_path)
            keys.append((vals[j],f.array_index,f.evaluate if not f.driver else None,safe_expr(f.driver.expression) if f.driver else None))
    order=o.rotation_mode
    assert order in ('XYZ','XZY','YXZ','YZX','ZXY','ZYX') or not keys, (o.name,order)
    base=o.matrix_basis.copy()
    par=make_sampler(o.parent) if o.parent else None
    pinv=o.matrix_parent_inverse.copy()
    def sample(frame):
        if keys:
            for vec,i,fc,expr in keys:
                vec[i]=fc(frame) if fc else eval(expr,{'__builtins__':{},'cos':math.cos,'sin':math.sin,'pi':math.pi},{'frame':frame})
            b=Matrix.LocRotScale(Vector(vals[0]),Euler(vals[1],order),Vector(vals[2]))
        else:b=base
        return par(frame)@pinv@b if par else b
    return sample
st=1 if '--24' in sys.argv else 2
frames=np.arange(1,1585,st,dtype=int).tolist()
if frames[-1]!=1584:frames.append(1584)
samples=np.empty((len(track),len(frames),10),dtype='<f')
err=[];items=[]
for j,o in enumerate(track):
    sm=make_sampler(o);tm=sm(1)
    delta=max(abs(x-y) for x,y in zip(matrix(tm),matrix(o.matrix_world)))
    if delta>0.002:err.append([o.name,delta])
    for fidx,fr in enumerate(frames):
        m=sm(fr);p,q,s=m.decompose()
        samples[j,fidx]=(p.y*100,p.x*100,p.z*100,-q.y,-q.x,-q.z,q.w,s.y,s.x,s.z)
    items.append(o.name)
    if not j%125:log('Track',j,o.name)
np.save(root/'motion.npy',samples)
dump('raw/tracks.json',dict(items=items,frames=frames,step=st,frame1_errors=err))
log('tracks',samples.shape,'frame 1 mismatches',len(err),err[:4])
