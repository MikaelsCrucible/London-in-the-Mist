"""Measure animated traffic in three dimensions at every frame, no rendering. 
Direct F-curve interpolation mirrors the location tracks on the root objects.
The footprint is the main shell, excluding mirrors, garments and coupling gear."""
import bpy,numpy as np,math,sys,csv,collections,json
from pathlib import Path
from mathutils import Vector as V
ROOT=Path(__file__).resolve().parents[1];B=bpy.data;S=bpy.context.scene
F=1584;out=ROOT/'docs/walk'
def curves(o):
 ad=o.animation_data
 if ad and ad.action:return ad.action.fcurves
def mk(o):
 mode=o.users_collection[0].name.split(' ')[0]
 if mode not in ('70r','71','72','75','76'):return
 fs=curves(o)
 if fs is None or not fs.find('location',index=0):return
 def channel(name,j):
  c=fs.find(name,index=j)
  if not c:return np.full(F,float(getattr(o,name)[j]))
  return np.fromiter((c.evaluate(f) for f in range(1,F+1)),float,count=F)
 x,y,z=(channel('location',i) for i in range(3))
 a=channel('rotation_euler',2);s=channel('scale',0)
 if mode=='70r':w,h,z1,z2=9.912,1.43,.386,3.766
 if mode=='71':w,h,z1,z2=(17.683 if o.name.startswith('River service') else 14.613),4.145,.08,5.961
 if mode=='72':w,h,z1,z2=(5.701,1.292,.071,4.325) if o.name.startswith('New') else (2.354,.961,.08,1.671)
 if mode=='75':w,h,z1,z2=.221,.283,.088,1.719
 if mode=='76':w,h,z1,z2=.919,.367,.08,1.74
 k=s>.02
 return (mode,o.name,np.array([x,y,z+z1*s,z+z2*s,np.cos(a),np.sin(a),w*s,h*s,np.hypot(w*s,h*s),k]).T)
def conflicts(a,b):
 x=a[:,0]-b[:,0];y=a[:,1]-b[:,1]
 keep=((x*x+y*y)<(a[:,8]+b[:,8])**2)&(a[:,2]<b[:,3])&(b[:,2]<a[:,3])&(a[:,9]>.5)&(b[:,9]>.5)
 idx=np.flatnonzero(keep)
 if not len(idx):return None
 l=a[keep];r=b[keep]
 co=np.abs(l[:,4]*r[:,4]+l[:,5]*r[:,5]);si=np.abs(l[:,4]*r[:,5]-l[:,5]*r[:,4])
 x=x[keep];y=y[keep];overlaps=[]
 for m,t in ((l,r),(r,l)):
  overlaps.extend((m[:,6]+t[:,6]*co+t[:,7]*si-np.abs(m[:,4]*x+m[:,5]*y),m[:,7]+t[:,7]*co+t[:,6]*si-np.abs(m[:,5]*x-m[:,4]*y)))
 score=np.min(overlaps,axis=0)
 it=score.argmax()
 if score[it]>0:return (int(idx[it]),int((score>0).sum()),round(score[it],3))
def dynamic():
 moving=[r for o in B.objects if o.parent is None and o.users_collection if (r:=mk(o))]
 incidents=[];totals=collections.Counter();positions=0
 for i,(mode,name,a) in enumerate(moving):
  totals[mode]+=1
  positions+=int(a[:,9].sum())
  for other,o,b in moving[:i]:
   bad=conflicts(a,b)
   if bad:
    f,n,dep=bad
    incidents.append([mode,name,other,o,f+1,n,dep,*np.round(a[f,:3],3),*np.round(b[f,:3],3)])
 print('INCIDENTS',len(incidents),positions,totals,flush=True)
 for row in incidents[:25]:print(row[:7],flush=True)
 with open(out/'pairwise.csv','w',encoding='utf-8-sig',newline='') as h:
  wr=csv.writer(h);wr.writerow(('type1','object1','type2','object2','worst frame','overlap frames','depth m','x1','y1','base1','x2','y2','base2'));wr.writerows(incidents)
 meta=dict(objects=totals,visible_positions=positions,pairs=len(moving)*(len(moving)-1)//2,frames=F,overlap_pairs=len(incidents))
 (out/'motion.json').write_text(json.dumps(meta,indent=2))
 return moving
if __name__=='__main__':dynamic()
