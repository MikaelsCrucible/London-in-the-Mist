# Sweep representative body volumes along animation curves. Report penetrations and missing support.
import bpy,sys,math,json,collections,csv
from pathlib import Path
from mathutils import Vector as V
source=Path(__file__).with_name('clearance.py').read_text(encoding='utf8').split('def sample(')[0]
exec(compile(source.replace('15.3','17.4').replace('p.z<14.99','p.z<17.0').replace('17.49','17.64'),'clearance.py','exec'))
P=bpy.data
report=[];counts=collections.Counter()
def alert(cat,msg,name,f,xyz,who):
 report.append((cat,msg,name,int(f),*[round(v,3) for v in xyz],who))
def track(o):
 ad=o.animation_data
 if not ad or not ad.action:return
 curves=ad.action.fcurves
 loc=[curves.find('location',index=i) for i in range(3)]
 if not loc[0]:return
 ang=curves.find('rotation_euler',index=2)
 sc=curves.find('scale',index=0)
 name=o.name;cat=o.users_collection[0].name[:3];mode=cat.strip()
 if mode=='70r':a,b,z1,z2,step=9.4,1.38,.94,3.662,5
 elif mode=='72':
  bus=name.startswith('New')
  a,b,z1,z2,step=(5.49,1.255,.326,4.22,5) if bus else (2.176,.916,.301,1.512,6)
 elif mode=='75':a,b,z1,z2,step=.124,.238,.282,1.682,5
 elif mode=='76':a,b,z1,z2,step=.316,.382,.451,1.677,3
 elif mode=='71':a,b,z1,z2,step=(16.8 if name.startswith('River service') else 14.4),4.124,1.234,5.989,3
 else:return
 for f in range(1,1585,step):
  if sc and sc.evaluate(f)<.01:continue
  p=V([c.evaluate(f) for c in loc])
  heading=ang.evaluate(f) if ang else o.rotation_euler.z
  u=V((math.cos(heading),math.sin(heading),0));v=V((-u.y,u.x,0))
  counts[mode]+=1
  if mode not in ('71','70r'):
   hit,n,tag,d=ray(p+V((0,0,.225)),(0,0,-1),.789)
   if not hit or abs(hit.z-p.z)>.152:alert(mode,'contact',name,f,p,tag)
  block=False
  for r in (-b,0,b):
   for dist in ((-a,0,a) if a>1 else (0,)):
    eye=p+u*dist+v*r+V((0,0,z1))
    hit,n,tag,d=ray(eye,(0,0,1),z2-z1)
    if hit is not None:
     alert(mode,'overlap',name,f,hit,tag);block=True;break
   if block:break
  if mode=='75' and not block:
   for z in (.59,1.41):
    hit,n,tag,d=ray(p-v*b+V((0,0,z)),v,2*b)
    if hit is not None:
     alert(mode,'width',name,f,hit,tag);break
for o in P.objects:
 if o.parent or not o.users_collection:continue
 track(o)
print('DYNAMIC',counts,len(report),flush=True)
print(collections.Counter((r[0],r[1],r[-1]) for r in report).most_common(36))
with open(ROOT/'docs/walk/transport.csv','w',encoding='utf-8-sig',newline='') as stream:
 w=csv.writer(stream);w.writerow(('group','test','name','frame','x','y','z','hit'));w.writerows(report)
(ROOT/'logs/transport.json').write_text(json.dumps({'counts':counts,'bad':len(report)}))
