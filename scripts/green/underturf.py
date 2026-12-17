import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Fine wind-blown clumps on the raised part only. Orientation follows metric grade."""
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from meadow import sit,grass,litter,Collection
from knoll import *

def build():
    q=Collection('Blades',REFS)
    r=np.random.default_rng(73331)
    old,z,ok,edge,stem,seat=field()
    dz=z-old;h=np.maximum(old,z)
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.
    dy=(np.roll(h,-1,0)-np.roll(h,1,0))*2.
    for v in range(10):
        q.add('Lawn'+str(v),grass(v),'Detail')
    for v in [0,1]:
        large=v==0
        pick=(dz>.048)&(stem>1.09)&ok&(seat>1.03)
        if large:
            pick&=minimum_filter(pick,3)&(edge>.992)
        else:pick&=(edge>.417)&(edge<1.086)
        y,x=np.nonzero(pick)
        a=r.uniform(0,1,len(x))<(.063 if large else .226)
        y,x=y[a],x[a]
        uv=np.c_[xs[x],ys[y]]+r.uniform(-.11,.11,(len(x),2))
        base=tap(h,uv)
        c=0
        for i,(u,vv)in enumerate(uv):
            name='Lawn'+str(int(r.integers(0,5) if large else r.integers(5,10)))
            sx,sy=dx[y[i],x[i]],dy[y[i],x[i]]
            if max(abs(sx),abs(sy))>.223:continue
            foot=base[i]-.003
            t=sit(name,u,vv,foot,r.uniform(0,tau),r.uniform(.751,1.064),.899 if large else 1.153,(sx,sy))
            if q.fit_all([name],t):c+=1
        print('blades',large,c)
    q.notes.append('Additional clumps fixed to the surveyed height field on the four lawns. Grass motion is from stem to toecap only.')
    q.write()
    # Old verge sprays grew on the flat survey. Keep the ones in real gaps,
    # move their bases to the new surveyed surface, clear the granite.
    import instances
    edited=[]
    for layer in ['Meadow','Drift']:
        part=read(LAYER/(layer+'.json'))
        label={k[1]:k[4] for k in part['crosswalk']}
        for actor in part['actors']:
            for item in actor['components']:
                key=label[item['mesh']]
                if not key.startswith(('Sedge','Stem','Tuft','Crinkle')):continue
                xy=np.asarray(item['items'])[:,[1,0]]*.01
                ids=np.where(mask(xy[:,0],xy[:,1]) & (xy[:,0]>132.) & (xy[:,1]<94.))[0]
                if not len(ids):continue
                points=xy[ids];rim=tap(edge,points);rise=tap(dz,points)
                select=np.flatnonzero((rim<1.01)|(rise>.012))
                for k in select:
                    t=item['items'][ids[k]]
                    clearance=(.799 if key.startswith('Tuft') and int(key[4:])<5 else .503 if key.startswith('Tuft') else .931)
                    if rim[k]>clearance and rise[k]<=.012:continue
                    info=dict(actor=actor['label'],mesh=item['mesh'],transform=t,reason='Jubilee Gardens stone edge clearance')
                    if rim[k]>clearance:
                        # Additional dense grass was already sown higher on the same patch.
                        if key.startswith('Tuft') and rise[k]>.074:pass
                        else:
                            shift=list(t)
                            shift[2]=round(float(t[2])+100.*float(rise[k]),4)
                            info['destination']=shift
                    edited.append(info)
    print('Old tufts/ground deposits adapted at garden edges',len(edited),sum('destination' in e for e in edited))
    instances.attach('Blades',edited)
if __name__=='__main__':build()
