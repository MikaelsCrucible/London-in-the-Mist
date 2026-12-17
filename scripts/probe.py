from pathlib import Path
import bpy, json, collections, sys, time
R=Path('D:/LondonUE5');B=bpy.data;S=bpy.context.scene
def save(k,data): (R/f'analysis/{k}.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
for name,target in [('Walk paths.json','routes'),('Figures.json','figures'),('Survey cameras.json','field'),('Walk audit.json','walk_check'),('Wheel survey.json','wheel')]:
 if B.texts.get(name): (R/f'data/{target}.json').write_text(B.texts[name].as_string(),encoding='utf8')
def anim(o):return bool(o and getattr(o,'animation_data',None) and (o.animation_data.action or o.animation_data.drivers))
def group(o):return o.users_collection[0].name if o.users_collection else 'none'
def objs():
 data={}
 for o in B.objects:
    c=group(o);d=o.data
    a=dict(layer=c,type=o.type,name=o.name,hide=o.hide_render,vp=o.hide_viewport,mat=[s.material.name if s.material else '' for s in o.material_slots],data=d.name if d else '',parent=o.parent.name if o.parent else '',anim=anim(o),scale=list(o.scale),xyz=list(o.matrix_world.translation),bounds=list(o.dimensions),rotation=list(o.rotation_euler),
    mods=[[m.name,m.type,m.show_viewport,m.show_render] for m in o.modifiers],constraints=[m.type for m in o.constraints])
    if o.type=='MESH':
     a.update(verts=len(d.vertices),polys=len(d.polygons),uv=[l.name for l in d.uv_layers],keys=[k.name for k in d.shape_keys.key_blocks] if d.shape_keys else [])
     if o.modifiers and o.modifiers[0].type=='NODES':
      a['proto']=[n.inputs['Object'].default_value.name for n in o.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO' and n.inputs['Object'].default_value]
      a['att']=[v.name for v in d.attributes]
    if anim(o):
     ad=o.animation_data;a['drivers']=[(f.data_path,f.array_index,f.driver.expression) for f in ad.drivers]
     if ad.action:a['action']=[(f.data_path,f.array_index,len(f.keyframe_points)) for f in ad.action.fcurves]
    data[o.name]=a
 return data
save('objects',objs())
save('layers',{c.name:[c.hide_render,c.hide_viewport,len(c.objects)] for c in B.collections})
def arr(b):
 try:return list(b)
 except:return str(b) if hasattr(b,'name') else b
def nodes(t):
 res={}
 for n in t.nodes:
    out=dict(type=n.type,inputs={})
    for ix,k in enumerate(n.inputs):
        key=str(ix)+' '+k.name
        if k.is_linked:out['inputs'][key]='@'+k.links[0].from_node.name+':'+k.links[0].from_socket.name
        elif hasattr(k,'default_value'):out['inputs'][key]=arr(k.default_value)
    for atr in ('blend_type','operation','projection','uv_map','attribute_name','vector_type','distribution','space','interpolation'):
        if hasattr(n,atr):out[atr]=getattr(n,atr)
    if hasattr(n,'image') and n.image:out['image']=n.image.name
    if n.type=='VALTORGB':out['colors']=[(e.position,list(e.color)) for e in n.color_ramp.elements]
    if n.type in ('RGB','VALUE'):out['val']=arr(n.outputs[0].default_value)
    res[n.name]=out
 return res
save('materials',{m.name:dict(color=list(m.diffuse_color),rough=m.roughness,metal=m.metallic,nodes=nodes(m.node_tree) if m.use_nodes else {}) for m in B.materials})
save('worlds',{w.name:nodes(w.node_tree) for w in B.worlds if w.use_nodes})
save('images',{i.name:[i.filepath, list(i.size),i.colorspace_settings.name] for i in B.images if i.source=='FILE'})
save('state',dict(scale=S.unit_settings.scale_length,frame=S.frame_current,simplify=S.render.use_simplify,exposure=S.view_settings.exposure,transform=S.view_settings.view_transform,look=S.view_settings.look,selected=S.camera.name,focus=S.world.name,engine=S.render.engine,render=[S.render.resolution_x,S.render.resolution_y],driver_scripting=bpy.app.autoexec_fail,version=bpy.app.version_string))
print('PROBE',len(B.objects),len(B.materials),len(B.images),flush=True)
