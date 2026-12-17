"""Cache dense decorative fields in 240 m blocks. Workbench only, generated from the actual local anchors.
A return to full mode disables all cache objects. No view layer or render pass uses these meshes.
"""
import numpy as np,bpy,collections,time,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
def fast_fields():
 t0=time.perf_counter()
 cache=B.collections.new('97   Street preview');S.collection.children.link(cache)
 cache.hide_render=True;cache.hide_select=True
 counts=collections.Counter()
 def read(me,data,name='vector'):
  v=np.empty((len(me.vertices),3),dtype='f')
  data.foreach_get(name,v.ravel())
  return v
 def make(name,v,faces,materials,idx):
  v=np.array(v,dtype='f',order='C').reshape(-1,3);faces=np.array(faces,dtype='i',order='C')
  mech=B.meshes.new(name)
  for ma in materials:mech.materials.append(B.materials[ma])
  mech.vertices.add(len(v));mech.vertices.foreach_set('co',v.ravel())
  mech.loops.add(faces.size);mech.loops.foreach_set('vertex_index',faces.ravel())
  mech.polygons.add(len(faces));mech.polygons.foreach_set('loop_start',np.arange(len(faces),dtype='i')*faces.shape[1])
  mech.polygons.foreach_set('material_index',np.array(idx,dtype='i',order='C').ravel())
  mech.update(calc_edges=True)
  o=B.objects.new(name,mech);cache.objects.link(o);o.hide_render=True
  counts['cached faces']+=len(faces);counts['objects']+=1
 arrays=collections.defaultdict(list)
 for c in list(B.collections):
  if c.name.startswith('Windows'):role='windows'
  elif c.name=='Trees • L3':role='plane'
  elif c.name.startswith('82 '):role='garden'
  elif c.name.startswith('11d   Drainage'):role='grille'
  else:continue
  for o in list(c.objects):
   if o.type!='MESH' or not o.modifiers or o.modifiers[0].type!='NODES':continue
   if role=='garden' and not o.name.startswith(('Garden turf','Late seedheads')):continue
   if role=='grille' and not 'grill' in o.name.lower():continue
   me=o.data;pts=read(me,me.vertices,'co');rot=read(me,me.attributes['bearing'].data)[:,2];size=read(me,me.attributes['size_m'].data)
   if role=='windows':shade=int(o.name.split(' · ')[1])
   else:shade=0
   counts[role]+=len(pts)
   arrays[role].append(np.column_stack((pts,rot,size,np.full(len(pts),shade,dtype='f'))))
   o['LOD field']=True;o.hide_viewport=True
 for role,pieces in arrays.items():
  data=np.vstack(pieces)
  ids=np.floor(data[:,0]/240)*200+np.floor(data[:,1]/240)
  for i in np.unique(ids):
   q=data[ids==i];N=len(q);a=q[:,3];s=np.sin(a);c=np.cos(a)
   org=q[:,:3];d=np.column_stack((c,s,np.zeros_like(s)))*q[:,4:5]
   side=np.column_stack((-s,c,np.zeros_like(s)))*q[:,5:6]
   up=np.column_stack((np.zeros_like(s),np.zeros_like(s),q[:,6]))
   title='Preview • '+role+'  '+str(int(i));f=[];v=[];j=[]
   def put(x,y,z):
    v.append(org+d*x+side*y+up*z);return len(v)-1
   def face(ids,ma):
    f.append(ids);j.append(np.full(N,ma,dtype='i') if np.isscalar(ma) else ma)
   if role=='windows':
    mats=['Window','Office','Reflect','Half blind','Desk','Lit','Curtain','Glints','Stone','Reveals']
    # All casements have physical depth, at each actual opening. Kerb-facing joinery stays at its original quality.
    for depth in [-.149,.006]:
     for x,z in [(-.821,-1.186),(.821,-1.186),(.821,1.186),(-.821,1.186)]:put(x,depth,z)
    face((0,1,2,3),q[:,7].astype('i'))
    for t in range(4):face((t,t+4,(t+1)%4+4,(t+1)%4),8 if t in (0,2) else 9)
    for half,base,high,depth,ma in [(.936,-1.213,-1.123,-.236,8),(.032,-1.114,1.17,-.17,9)]:
     face([put(x,depth,z) for x,z in [(-half,base),(half,base),(half,high),(-half,high)]],ma)
   elif role=='garden':
    mats=['Sedge','Umber','Blade','Olive'];rd=np.random.default_rng(4396+int(i))
    for k in range(14):
     x,y=rd.uniform(-.948,.948,size=2);h=rd.uniform(.066,.194)
     face([put(x+.052,y,.001),put(x-.052,y,.001),put(x+.013,y+.067,h)],int(rd.integers(0,4)))
   elif role=='plane':
    mats=['Bark','Twig','Umber','Loam','Ochre','Olive','Bud']
    for k in range(4):
     theta=k*np.pi*.5;dx=np.cos(theta)*.297;dy=np.sin(theta)*.297
     face([put(dx,dy,0),put(-dy,dx,0),put(-dy,dx,5.67),put(dx,dy,5.67)],0)
    for k in range(5):
     phase=k*2.471;dx=np.cos(phase);dy=np.sin(phase);h=8.719+.536*k
     r=1.686+(k%3)*.321;rr=2.129 if k!=4 else 1.013
     for l,z in enumerate([h-2.694,h,h+1.905]):
      for j0 in range(6):
       alpha=j0*np.pi/3;r0=r*(.446,1,.37)[l]
       put(rr*dx+r0*np.cos(alpha),rr*dy+r0*np.sin(alpha),z+np.sin(alpha)*.51)
     v0=len(v)-18
     for l in range(2):
      for j0 in range(6):
       a0=v0+l*6
       face([a0+j0,a0+(j0+1)%6,a0+6+(j0+1)%6,a0+6+j0],(2,3,5,6,3)[k])
     face([put(-.146,-.136,3.917),put(.142,.159,3.917),put(rr*dx+.166,rr*dy+.156,h-.579),put(rr*dx-.141,rr*dy-.139,h-.528)],1)
   elif role=='grille':
    mats=['Rail']
    face([put(x,y,.004) for x,y in ((-.233,-.167),(.233,-.167),(.233,.167),(-.233,.167))],0)
   v0=np.stack(v,axis=1)
   f0=np.asarray(f,dtype='i')+np.arange(N,dtype='i')[:,None,None]*len(v)
   make(title,v0,f0.reshape(-1,len(f[0])),mats,np.stack(j,axis=1))
 counts['seconds']=round(time.perf_counter()-t0,3)
 print('BATCHED',dict(counts),flush=True)
 (ROOT/'logs/batches.json').write_text(json.dumps(dict(counts),indent=2),encoding='utf8')
 S['Preview batches']=counts['objects']
 B.materials['Water'].diffuse_color=(.113,.128,.13,1.)
 bpy.context.view_layer.update()
if __name__=='__main__':
 fast_fields()
 if '--out' in sys.argv:
  bpy.context.preferences.filepaths.save_version=0
  bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/sys.argv[sys.argv.index('--out')+1]),compress=True,relative_remap=True)

