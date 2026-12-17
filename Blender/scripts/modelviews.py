"""Compact solid-mode web previews of the actual local meshes, incl. original polygon edges.
Run in Blender 4.5 with library/ThamesAssets.blend open. No source file is saved.
"""
from pathlib import Path
import bpy,sys,os,base64,json,zlib,math,time,hashlib
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'library'
def get(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
def col(ls,k,size=1,kind=np.int32):
 arr=np.empty(len(ls)*size,dtype=kind)
 ls.foreach_get(k,arr)
 return arr.reshape(len(ls),size) if size>1 else arr
def uchar(f):
 t=min(1.,max(0.,f))
 return max(0,min(255,round(255*(12.92*t if t<=.0031308 else 1.055*t**(1/2.4)-.055))))
def encode(r):
 now=time.perf_counter()
 o=bpy.data.objects[r['name']]
 assert o.asset_data and o.type=='MESH' and not o.library
 graph=bpy.context.evaluated_depsgraph_get()
 obj=o.evaluated_get(graph);me=obj.to_mesh()
 try:
  me.calc_loop_triangles()
  pos=col(me.vertices,'co',3,np.float32)
  loops=col(me.loop_triangles,'loops',3)
  vi=col(me.loops,'vertex_index')
  ii=vi[loops]
  nums=col(me.loop_triangles,'material_index')
  norm=col(me.corner_normals,'vector',3,np.float32)[loops]
  # The edges opposite these three corners can be internal triangulation diagonals.
  # Keep one bit per boundary edge, so original polygons can be studied in the viewer.
  eid=col(me.loops,'edge_index')
  edges=col(me.edges,'vertices',2)
  e=edges[eid]
  boundary=np.zeros(len(ii),dtype=np.uint8)
  for j in (0,1,2):
   a,b=(j+1)%3,(j+2)%3
   av=ii[:,a];bv=ii[:,b];ea=e[loops[:,a]];eb=e[loops[:,b]]
   bit=(ea[:,0]==bv)|(ea[:,1]==bv)|(eb[:,0]==av)|(eb[:,1]==av)
   boundary|=bit.astype(np.uint8)<<j
  lo=pos.min(axis=0);hi=pos.max(axis=0)
  ext=hi-lo
  assert np.all(np.isfinite(pos)) and np.all(np.isfinite(norm))
  coord=np.clip(np.rint(65535*(pos-lo)/np.maximum(ext,1e-9)),0,65535).astype('<u2')
  index_type=2 if len(pos)<65536 else 4
  palette=[[uchar(c) for c in m.diffuse_color[:3]] if m else [150,150,148] for m in me.materials] or [[150,150,148]]
  assert 0<=nums.min()<=nums.max()<len(palette)<256
  axis=np.rint(127*norm).clip(-127,127).astype(np.int8)
  raw=coord.tobytes()+ii.astype('<u2' if index_type==2 else '<u4').tobytes()+axis.tobytes()+nums.astype('u1').tobytes()+boundary.tobytes()
  packed=zlib.compress(raw,6)
  rec=dict(id=r['n'],vertices=len(pos),triangles=len(ii),edges=len(me.edges),size=index_type,lower=lo.tolist(),extent=ext.tolist(),palette=palette,bytes=len(raw))
  txt='window.THAMES_MESH('+json.dumps(rec,ensure_ascii=False,separators=(',',':'))+',"'+base64.b64encode(packed).decode('ascii')+'");\n'
  dst=LIB/'meshes'/('%03d.js'%r['n'])
  dst.write_text(txt,encoding='utf8')
  row=dict(id=r['n'],vertices=len(pos),edges=len(me.edges),faces=len(me.polygons),triangles=len(ii),disk=dst.stat().st_size,seconds=round(time.perf_counter()-now,4),sha256=hashlib.sha256(raw).hexdigest(),groups=len(palette),flat=int((ext<.0001).sum()))
  assert len(me.polygons)==r['faces'],r['name']
  return row
 finally:obj.to_mesh_clear()
def main():
 (LIB/'meshes').mkdir(parents=True,exist_ok=True)
 bpy.context.view_layer.update()
 f=LIB/'index.json'
 take=get('--pick','')
 ids=list(map(int,take.split(','))) if take else []
 catalog=json.loads(f.read_text(encoding='utf-8-sig'))
 logs=[]
 for r in catalog:
  if r['kind']!='model' or ids and r['n'] not in ids:continue
  rec=encode(r)
  if len(logs)%16==0 or ids:print('EXPORTED',r['name'],rec,flush=True)
  logs.append(rec)
 if not ids:
  (ROOT/'logs/modelviews.json').write_text(json.dumps(logs,indent=1),encoding='utf8')
  (LIB/'summary.js').write_text('window.THAMES_KIT='+json.dumps(catalog,ensure_ascii=False,separators=(',',':'))+';\nwindow.THAMES_COUNTS='+json.dumps({r['id']:[r['vertices'],r['edges'],r['triangles']] for r in logs},ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
 print('MESHES',len(logs),'triangles',sum(r['triangles'] for r in logs),'bytes',sum(r['disk'] for r in logs),flush=True)
main()
