"""Fit the public surface west of the Palace. Vertical reference is Ordnance Datum, metres.
State the seam constraints explicitly. Smooth the noisy under-building DTM with robust survey windows.
"""
from pathlib import Path
import numpy as np,csv
ROOT=Path(__file__).resolve().parents[1]
g=np.load(ROOT/'build/survey.npz')['terrain']
xx=np.array([-676,-638,-596,-568,-540,-513,-488,-465,-446,-429,-410,-391,-371,-354,-343,-335,-326,-319,-307,-295,-282,-267,-254,-245,-235,-221,-210,-192,-181],float)
yy=np.array([-781,-722,-665,-631,-603,-563,-540,-508,-492,-473,-451,-434,-422,-409,-398,-388,-380,-370,-359,-351,-345,-322,-312,-288,-264,-240,-217,-185,-169,-147,-126,-104,-81,-55,-26,3,23,47,69,89,108,130,157,190,218,239],float)
x,y=np.meshgrid(xx,yy)
z=x.copy()
for row,col in np.ndindex(x.shape):
 ix=int(2000+xx[col]);iy=int(1600-yy[row]);r=8 if -430<xx[col]<-220 and -446<yy[row]<-312 else 14
 patch=g[iy-r:iy+r,ix-r:ix+r];keep=patch[(patch>1.859)&(patch<6.35)]
 z[row,col]=np.median(keep) if keep.size>r*r*.81 else 4.455
raw=z.copy()
for t in range(2):
 pad=np.pad(z,1,mode='edge')
 z=.411*z+.589*np.mean([pad[r:r+len(yy),c:c+len(xx)] for r in range(3) for c in range(3) if r!=1 or c!=1],axis=0)
def curve(q,pts):
 a,b=zip(*pts);return np.interp(q,a,b)
def ramp(q,a,b):return np.clip((q-a)/(b-a),0.,1.)
def limit(q,a,b,c,d):return ramp(q,a,b)*ramp(q,d,c)
def art(value,weight):
 global z
 z=z*(1-weight)+value*weight
# Keep district-scale variation from the DTM, excluding the vertical scars of tube and service shafts.
z=np.clip(z,2.63,5.64)
# Street and square long-sections. Four shallow landings, several present-day road junctions.
west=curve(y,[(-640,4.77),(-492,4.579),(-423,4.63),(-394,4.692),(-380,4.76),(-359,5.213),(-345,5.34),(-312,5.41),(-260,5.03),(-193,4.38),(-122,4.465),(-45,4.129),(0,4.22),(84,3.86),(138,3.72),(220,3.94)])
art(west,limit(x,-419,-367,-331,-289))
art(curve(y,[(-530,4.427),(-468,4.633),(-410,4.81),(-360,5.389),(-333,5.341)]),limit(x,-557,-502,-392,-359)*limit(y,-593,-508,-345,-288))
# The grade of the yard is different from Bridge Street. The actual bridge has its own vertical parabola.
yard=curve(y,[(-540,4.22),(-468,3.11),(-410,3.263),(-396,3.568),(-379,4.459),(-370,4.401),(-359,4.322),(-351,4.644),(-345,5.12)])
art(yard,limit(x,-336,-299,-262,-218)*limit(y,-551,-442,-354,-339))
weight=limit(x,-676,-571,-244,-181)*limit(y,-781,-632,147,239)
weight*=1-ramp(x,-378,-335)*limit(y,-361,-351,-312,-233)
delta=np.round(weight*(z-5.12),4)
np.savez_compressed(ROOT/'build/bng_tin.npz',x=xx,y=yy,d=delta)
with open(ROOT/'docs/west_levels.csv','w',encoding='utf-8-sig',newline='') as fp:
 w=csv.writer(fp);w.writerow(['East','North','DTM neighbourhood median AOD m','control AOD m','blend to boundary'])
 for i,j in np.ndindex(x.shape):w.writerow([530500+x[i,j],180000+y[i,j],round(raw[i,j],3),round(5.12+delta[i,j],4),round(weight[i,j],3)])
print('WEST',x.size,'vertices',5.12+delta.min(),5.12+delta.max(),'peak grade',max(np.max(abs(np.diff(delta,axis=0)/np.diff(yy)[:,None])),np.max(abs(np.diff(delta,axis=1)/np.diff(xx)))))

