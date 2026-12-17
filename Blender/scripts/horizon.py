"""A walker's line of sight, over the whole static model. Full azimuth at three declinations.
Tests coverage, not the quality or age of each facade. No moving cars, GN clutter, trees, or sky.
"""
from pathlib import Path
import bpy,sys,json,csv,math,time
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
def arg(key,d):return sys.argv[sys.argv.index(key)+1] if key in sys.argv else d
def stations():
 step=float(arg('--step',5.))
 for i,track in enumerate(json.loads(bpy.data.texts['Walk paths.json'].as_string()).values(),1):
  length=track[-1][0];cursor=0
  for t in [*np.arange(0.,length-.001,step),length]:
   while cursor+2<len(track) and track[cursor+1][0]<t:cursor+=1
   a=track[cursor];b=track[cursor+1]
   u=(t-a[0])/max(.00001,b[0]-a[0])
   pos=Vector(a[1:4]).lerp(Vector(b[1:4]),u)
   pos.z+=1.682
   yield i,float(t),pos
def main():
 S=bpy.context.scene;S.frame_set(1)
 assert S.get('Landmark pass',0)>=13
 dst=ROOT/'docs/walk';anchors=list(stations())
 declination=[-4.,-1.,0.]
 bearings=list(range(0,360,int(arg('--az',5))))
 directions=[Vector((math.sin(math.radians(y))*math.cos(math.radians(e)),math.cos(math.radians(y))*math.cos(math.radians(e)),math.sin(math.radians(e)))) for e in declination for y in bearings]
 n=len(anchors);D=len(directions)
 origins=[p for i,d,p in anchors]
 closest=np.full(n*D,5000.,dtype='f');group=np.full(n*D,-1,dtype='i')
 vlist=[];flist=[];tags=[];name=[];N,T=0,0
 retained=0;raw=0;batches=0;start=time.monotonic()
 def trace():
  nonlocal vlist,flist,tags,N,T,retained,batches
  if not T:return
  pts=np.concatenate(vlist);faces=np.concatenate(flist);ids=np.concatenate(tags)
  tree=BVHTree.FromPolygons(pts.tolist(),faces.tolist(),all_triangles=True)
  for i,p in enumerate(origins):
   for j,v in enumerate(directions):
    k=i*D+j
    a,b,c,d=tree.ray_cast(p,v,float(closest[k]))
    if c is not None and d<closest[k]:
     group[k]=ids[c];closest[k]=d
  batches+=1;retained+=T
  print('HORIZON',batches,T,'triangles,',int((group<0).sum()),'remaining',round(time.monotonic()-start,2),flush=True)
  vlist=[];flist=[];tags=[];N=0;T=0
 objs=[]
 for ob in S.objects:
  if ob.type!='MESH' or ob.hide_render or not ob.users_collection or not ob.data.polygons:continue
  code=ob.users_collection[0].name.split(' ')[0]
  if not code.startswith(('1','2','3','4','5','6')) or code.startswith(('42','43')):continue
  if any(m.type=='NODES' for m in ob.modifiers):continue
  if ob.users_collection[0].hide_render or ob.name.startswith(('Autumn','Leaf fall','Lamp guard','Calm')):continue
  objs.append((code,ob))
 cutoff=max(p.z for p in origins)+.023
 print('VERTICAL LIMIT',cutoff,'ORIGINS',n,'DIRECTIONS',D,flush=True)
 for code,o in sorted(objs,key=lambda q:q[0]):
  me=o.data;m=np.array(o.matrix_world,dtype='f')
  xyz=np.empty((len(me.vertices),3),'f');me.vertices.foreach_get('co',xyz.ravel())
  xyz=xyz@m[:3,:3].T+m[:3,3]
  if xyz[:,2].min()>cutoff or xyz[:,2].max()<-1.2:continue
  f=np.empty((len(me.loop_triangles),3),'i');me.loop_triangles.foreach_get('vertices',f.ravel())
  raw+=len(f)
  for part in np.array_split(f,1+len(f)//244000):
   q=xyz[part]
   z=q[:,:,2]
   norm=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
   # Retain walls, street and water triangles; small reveals only add occlusion.
   mask=(z.min(1)<cutoff)&(z.max(1)>-1.2)&(np.einsum('ij,ij->i',norm,norm)>4.e-6)
   if not np.any(mask):continue
   keep=part[mask];idx,inv=np.unique(keep,return_inverse=True)
   vlist.append(xyz[idx]);flist.append(inv.astype('i').reshape(-1,3)+N)
   tags.append(np.full(len(keep),len(name),dtype='i'));name.append((code,o.name))
   N+=len(idx);T+=len(keep)
   if T>750000:trace()
 trace()
 lines=[];gaps=[];near=[]
 distances=closest.reshape(n,len(declination),len(bearings));obj=group.reshape(distances.shape)
 for i,(route,d,p) in enumerate(anchors):
  for j,angle in enumerate(declination):
   ok=obj[i,j]>=0
   row=distances[i,j][ok]
   missing=[bearings[k] for k in np.flatnonzero(~ok)]
   lines.append([route,round(d,2),*(round(v,3) for v in p),angle,int(ok.sum()),len(missing),*[round(float(v),3) for v in ([row.min(),np.median(row),row.max()] if len(row) else [math.nan]*3)],' '.join(map(str,missing))])
   gaps.extend([[route,round(d,2),angle,y] for y in missing])
   for k in np.flatnonzero(distances[i,j]<.2):
    near.append([route,round(d,2),angle,bearings[k],round(float(distances[i,j,k]),4),*name[obj[i,j,k]]])
 summary={}
 for i in range(15):
  mask=np.array([i==0 or route==i for route,d,p in anchors])
  vals=distances[mask]
  summary[i]=dict(samples=int(mask.sum()),by_elevation={str(angle):dict(rays=int(vals[:,j].size),open=int((vals[:,j]>=5000).sum()),under_20cm=int((vals[:,j]<.2).sum()),beyond_1km=int((vals[:,j]>=1000).sum()),min=round(float(vals[:,j].min()),4),median=round(float(np.median(vals[:,j])),3)) for j,angle in enumerate(declination)})
 out=dict(source=Path(bpy.data.filepath).name,frame=S.frame_current,eye_height=1.682,step_m=float(arg('--step',5)),azimuth_step=360./len(bearings),directions=len(directions),ray_limit_m=5000,retained_faces=retained,coverage=summary,missing=gaps,near=near)
 with (dst/'horizon.csv').open('w',encoding='utf-8-sig',newline='') as h:
  w=csv.writer(h);w.writerow('route,distance,X,Y,eye_AOD,elevation_deg,covered,open,min_m,median_m,max_m,open_azimuth_deg'.split(','));w.writerows(lines)
 (dst/'horizon.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
 np.savez_compressed(ROOT/'build/horizon.npz',xyz=np.array([list(p)for p in origins]),dist=distances,indices=obj,names=np.array(name),angle=declination,az=bearings)
 print('COVERAGE',summary[0],'elapsed',round(time.monotonic()-start,2),flush=True)
main()
