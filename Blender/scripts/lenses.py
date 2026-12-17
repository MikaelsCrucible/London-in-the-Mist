"""Numerical check of all stock viewpoints. Near hits and contact renders have different purposes."""
from pathlib import Path
import bpy,sys,math,json,time,csv
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
S=bpy.context.scene;S.frame_set(1)
G=bpy.context.evaluated_depsgraph_get()
res=[];t0=time.perf_counter()
for cam in sorted((o for o in S.objects if o.type=='CAMERA' and o.name[0].isdigit()),key=lambda o:int(o.name.split(' ')[0])):
 f=cam.data.view_frame(scene=S);q=cam.matrix_world.to_3x3();p=cam.matrix_world.translation
 samples=[]
 for x,y in [(0.5,0.5),(.13,.14),(.85,.17),(.17,.78),(.85,.84),(.33,.38),(.66,.62),(.38,.69),(.61,.37)]:
  d=(q @ f[3].lerp(f[0],x).lerp(f[2].lerp(f[1],x),y)).normalized()
  hit,loc,n,idx,obj,m=S.ray_cast(G,p,d,distance=4)
  r=(p-loc).length if hit else 4.
  samples.append((round(r,3),obj.name if hit else '',n.dot(d)>.01))
 near=sum(a[0]<1.3 for a in samples);inside=sum(a[2] and a[0]<2.1 for a in samples)
 res.append([cam.name,*[round(v,4) for v in p],round(cam.data.lens,2),near,inside,samples[0][0],samples[0][1]])
 if near>=3 or inside>=3:print('CHECK',res[-1],flush=True)
 if len(res)%10==0:print('PROGRESS',len(res),round(time.perf_counter()-t0,1),flush=True)
with open(ROOT/'docs/camera_near.csv','w',encoding='utf-8-sig',newline='') as h:
 w=csv.writer(h);w.writerow(('camera','east','north','aod','lens','near 1.3m /9','backface 2.1m /9','centre <4m','object'));w.writerows(res)
print('TOTAL',len(res),flush=True)
