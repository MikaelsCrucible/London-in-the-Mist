"""Inventory each collection and evaluated GN field, including a budget for viewport primitives."""
import bpy, collections, csv, json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1];S=bpy.context.scene;B=bpy.data
def get(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
def inventory():
 data=[];layers=[];instances=[]
 unique={}
 for c in B.collections:
  counts=collections.Counter()
  for o in c.objects:
   count=1
   if o.type!='MESH':
    counts[o.type]+=1;continue
   proto=o
   if o.modifiers and o.modifiers[0].type=='NODES':
    mod=o.modifiers[0]
    node=next((n for n in mod.node_group.nodes if n.type=='OBJECT_INFO'),None)
    if node and node.inputs['Object'].default_value:
     proto=node.inputs['Object'].default_value
     count=len(o.data.vertices)
     counts['fields']+=1;counts['instances']+=count
     instances.append((c.name,proto.name,count,len(proto.data.loop_triangles),count*len(proto.data.loop_triangles)))
   me=proto.data
   if c.name.startswith(('98 ','99 ')):continue
   if me.name not in unique:unique[me.name]=[len(me.vertices),len(me.polygons),len(me.loop_triangles)]
   n=len(me.loop_triangles)
   data.append((c.name,o.name,me.name,count,n*count))
   counts['triangles']+=n*count
   counts['MESH']+=1
  layers.append((c.name,dict(counts)))
 prefix=get('--tag','Scene')
 for path,labels,rows in [('layers',['District','Objects','Fonts','Lights','Cameras','Fields','Instances','Triangles'],[(k,*[v.get(j,0) for j in ('MESH','FONT','LIGHT','CAMERA','fields','instances','triangles')]) for k,v in layers]),('objects',['District','Object','Mesh','Uses','Triangles'],data),('fields',['District','Asset','Points','Triangles each','Total'],instances)]:
  with (root/'docs'/(prefix+'_'+path+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.writer(f);w.writerow(labels);w.writerows(rows)
 results=dict(cameras=sum(1 for o in S.objects if o.type=='CAMERA'),objects=len(S.objects),collections=len(B.collections),meshes=len(unique),vertices=sum(q[0] for q in unique.values()),faces=sum(q[1] for q in unique.values()),triangles=sum(q[2] for q in unique.values()),expanded=sum(row[-1] for row in data),fields=len(instances),points=sum(row[2] for row in instances),materials=len(B.materials),images=len([i for i in B.images if i.source=='FILE']),missing=[i.name for i in B.images if i.source=='FILE' and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).exists()],textures=sum(i.size[0]*i.size[1]*4*(4 if i.is_float else 1) for i in B.images if i.source=='FILE'))
 print(results,flush=True)
 (root/'logs'/(prefix+'_inventory.json')).write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
inventory()
