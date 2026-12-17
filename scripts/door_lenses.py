"""Auditable eye-height images for the additional parcels. Select entries
from both sides of the street. Save rejected positions separately.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import csv,math
from shops_review import writeposes,save,np,B
import contacts as c, levels
T=B.parent/'tenements'
def views():
    G=np.load(T/'frontages.npz')
    levels0=np.load(c.B/'public_levels.npz')
    p=G['p'];n=G['norm'];t=G['t'];L=G['L']
    c.init()
    def pose(k,i,u,d,s,tilt,fov,focus=None,protrusion=0.,raised=0.,allow=False):
        ax,ay=p[i]+u*t[i];z0=np.interp(u/L[i],(.095,.293,.5,.707,.905),levels0['before'][i])
        target=np.r_[(p[i]+(focus if focus is not None else u)*t[i]+n[i]*(.55+protrusion))[::-1],z0+1.628+levels.grade(np.array([ax,ay]))]
        for depth in (d,d*.853,d*.629,d*.487,d*.35):
            for shift in (s,s+.54,s-.54,s+1.57,s-1.57,.216):
                if not allow and depth<1.902:continue
                eye=p[i]+(u+shift)*t[i]+depth*n[i]
                at=np.r_[eye[::-1],z0+levels.grade(eye)][None]
                ok,dz,tile=c.ground(at)
                if not ok[0]:continue
                at[:,2]+=dz
                if c.trace(at+[0,0,.14],at+[0,0,2.019])[:,0].min()>=0:continue
                at[:,2]+=1.691+raised
                facing=target[None]-at
                if c.trace(at,target[None])[0,0]>=0 and not allow:continue
                return [1,k,*at[0],tilt,math.degrees(math.atan2(facing[0,1],facing[0,0])),fov+7.*(1-depth/d)]
    ward=[]
    for j,(i,u,d,s,pit,fov)in enumerate([(80062,.767,11.82,-.476,21.,90.),(80062,.76,6.971,1.06,15.,86.),
      (80061,2.637,6.746,.672,13.,81.),(80063,4.,7.91,-2.92,12.1,79.),
      (42863,4.102,7.62,-1.34,8.72,84.),(80066,2.25,5.316,.63,9.93,75.1),
      (80070,2.1,4.217,-.34,9.15,77.2),(80074,2.752,5.61,-.615,10.15,75.17),
      (79996,2.12,6.6,2.411,13.48,83.),(79995,.282,11.673,-.423,23.73,85.),
      (80000,3.533,7.415,2.61,16.13,82.),(80014,4.79,7.451,.98,8.86,79.),
      (80066,2.763,10.427,-6.717,15.596,88.),(80066,2.,10.541,5.876,13.86,86.),
      (80070,2.,10.82,0.,21.,94.),(80063,1.776,3.283,1.645,6.72,81.)]):
        f=pose(621+j,i,u,d,s,pit,fov)
        if f:ward.append(f)
        else:print('inspect approach',i)
    for f in (B/'WardourCheck.csv').read_text().splitlines()[1:]:
        arr=list(map(float,f.split(',')))
        if int(arr[1])in(601,602,603,616,617,618,619,620):ward.append(arr)
    writeposes(ward,'WardourOppo')
    doors=list(csv.DictReader((c.B/'entrances.csv').open(encoding='utf-8-sig')))
    d0=[];ledger=[]
    for group in ('home','shop'):
        seen=set();q0=[]
        for j,row in enumerate(doors):
            i=int(row['wall']);u=float(row['offset'])
            if i<67734 or not row['street']:continue
            if G['clearance'][i,2]<5.01:continue
            private=row['door use']in('house','office')
            if private!=(group=='home'):continue
            if private and not row['house number']:continue
            if not private and not row['record']:continue
            cell=tuple(np.floor(p[i]/537).astype('i'))
            if cell in seen:continue
            k=(641 if private else 691)+len(q0)
            pose0=pose(k,i,u,7.261 if private else 5.678,(1.71,-1.23,.244,3.19)[k%4],(8.,17.,11.4,6.)[k%4],81.)
            if not pose0:continue
            ledger.append([k,i,row['street'],row['record'],row['house number'],row['door use'],row['basis']])
            q0.append(pose0);seen.add(cell)
            if len(q0)>=42:break
        writeposes(q0,'NewHouses'if group=='home'else 'NewShops')
        d0.extend(q0[:18])
    writeposes(d0,'NewStreets')
    with (c.B/'local_sample.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        f=csv.writer(fp);f.writerow(['camera','wall','street','origin','number','use','evidence']);f.writerows(ledger)
    c.lib.th_end()
if __name__=='__main__':views()
