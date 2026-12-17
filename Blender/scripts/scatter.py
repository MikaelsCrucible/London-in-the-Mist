# Non-destructive instance fields. Prototypes stay editable in 98 / Parts.
parts=col('98   PARTS • edit originals')
parts.hide_render=True;parts.hide_viewport=True
batches=collections.defaultdict(list)
def scatter(proto,pos,a=0,scale=1,group='30   CITY /30g   Window fields'):
 scale=(float(scale),)*3 if isinstance(scale,(int,float)) else scale
 batches[proto,group].append((tuple(pos), (0,0,a) if isinstance(a,(float,int)) else tuple(a),tuple(scale)))
def flush():
 trees={}
 for (proto,group),batch in batches.items():
  me=B.meshes.new('Anchors • '+proto.name);p,rot,scale=zip(*batch);me.from_pydata(p,[],[]);me.update()
  for name,data in [('bearing',rot),('size_m',scale)]:
   attr=me.attributes.new(name,'FLOAT_VECTOR','POINT')
   attr.data.foreach_set('vector',np.array(data,dtype='f').ravel())
  fld=ob(proto.name+'   × '+str(len(batch)),me,group)
  mod=fld.modifiers.new('Population • editable points','NODES')
  if proto not in trees:
   t=B.node_groups.new('Field | '+proto.name,'GeometryNodeTree');trees[proto]=t;t.is_modifier=True
   for io in ('INPUT','OUTPUT'):t.interface.new_socket(name='Geometry',in_out=io,socket_type='NodeSocketGeometry')
   ip=node(t,'NodeGroupInput',-651,130);out=node(t,'NodeGroupOutput',278,100)
   inst=node(t,'GeometryNodeInstanceOnPoints',0,145)
   obj=node(t,'GeometryNodeObjectInfo',-384,4);obj.inputs['Object'].default_value=proto;obj.inputs['As Instance'].default_value=True
   wire(t,ip,inst,0,'Points');wire(t,obj,inst,'Geometry','Instance');wire(t,inst,out)
   for i,(attr,dst) in enumerate([('bearing','Rotation'),('size_m','Scale')]):
    v=node(t,'GeometryNodeInputNamedAttribute',-388+i*229,-290);v.data_type='FLOAT_VECTOR';v.inputs['Name'].default_value=attr
    wire(t,v,inst,'Attribute',dst)
  mod.node_group=trees[proto]
 log('Instances:',sum(map(len,batches.values())),len(batches),'fields')
 batches.clear()

