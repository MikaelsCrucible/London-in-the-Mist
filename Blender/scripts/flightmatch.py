"""Load the relevant Blender collections, preserve their transforms, and measure point-to-triangle distances.
No alignment, scaling or ICP. All figures in metres. Does not write to the supplied files.
"""
import bpy,numpy as np,sys,os,json,math,time
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
def arg(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
def main():
 tic=time.time();bpy.ops.wm.read_factory_settings(use_empty=True)
 B=bpy.data;S=bpy.context.scene
 label=arg('--id','A')
 files=arg('--sources','versions/S11.blend').split(',')
 near={'central':['55'],'lantern':['55'],'clock':['51'],'victoria':['54'],'county':['61'],'vane':['54'],'rims':['42'],'shaft':['41','42'],'frame':['41'],'canopy':['44','45']}
 if '--court' in sys.argv:near={}
 if '--compact' not in sys.argv:near.update({k:['33'] for k in ('court','club','lanterns')})
 codes=set(n for c in near.values() for n in c)
 if '--compact' in sys.argv:codes-={'54','51','61'}
 parts={}
 for f in files:
  with B.libraries.load(str(ROOT/f),link=False) as (src,dst):
   dst.collections=[n for n in src.collections if n.split(' ')[0] in codes]
  for c in dst.collections:
   S.collection.children.link(c)
   code=c.name.split(' ')[0];parts.setdefault(code,[]).extend(c.all_objects)
 S.frame_set(1);bpy.context.view_layer.update()
 print('CLOUD SECTIONS',sorted([(k,len(v)) for k,v in parts.items()]),flush=True)
 slices=np.load('build/landmark_returns.npz')
 dest={};snap={}
 def make(ids):
  pts=[];faces=[];offset=0;detail=[]
  for name in ids:
   for obj in parts[name]:
    if obj.type!='MESH' or obj.hide_render:continue
    me=obj.data
    if not me.vertices or not me.polygons:continue
    m=np.array(obj.matrix_world)
    a=np.empty((len(me.vertices),3),'f');b=np.empty((len(me.loop_triangles),3),'i')
    me.vertices.foreach_get('co',a.ravel());me.loop_triangles.foreach_get('vertices',b.ravel())
    q=a@m[:3,:3].T+m[:3,3]
    pts.append(q);faces.append(b+offset);offset+=len(a)
    detail.append(dict(name=obj.name,triangles=len(b),xyz_lo=np.round(q.min(0),4).tolist(),xyz_hi=np.round(q.max(0),4).tolist()))
  return BVHTree.FromPolygons(np.vstack(pts).tolist(),np.vstack(faces).tolist(),all_triangles=True),detail
 out={'files':files,'surfaces':{},'groups':{}}
 for numbers in sorted(set(tuple(c) for c in near.values())):
  if not set(numbers)<=set(parts):continue
  st=time.time();tree,objects=make(numbers)
  out['surfaces'][','.join(numbers)]=objects
  for k,ids in near.items():
   if tuple(ids)!=numbers:continue
   group={}
   for year in ['2018','2020']:
    src=slices[k+year]
    pairs=[tree.find_nearest(Vector(pt)) for pt in src]
    target=np.array([p[0][:] for p in pairs])
    values=np.linalg.norm(src-target,axis=1)
    snap[k+year]=np.column_stack((src,target,values)).astype('f')
    group[year]=values
   group['both']=np.concatenate(list(group.values()))
   def metrics(a):
    return dict(n=int(len(a)),median=float(np.median(a)),p75=float(np.percentile(a,75)),p90=float(np.percentile(a,90)),mean=float(a.mean()),inside_0p5=float(np.mean(a<.5)),inside_1=float(np.mean(a<1)))
   out['groups'][k]={y:metrics(a) for y,a in group.items()}
   print('FIT',label,k,len(group['both']),round(np.median(group['both']),3),round(np.percentile(group['both'],90),3),flush=True)
  del tree
 np.savez_compressed('build/distances_'+label+'.npz',**snap)
 Path('logs/cloud-match-'+label+'.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
 print('SURVEY',label,'elapsed',round(time.time()-tic,2))
main()
