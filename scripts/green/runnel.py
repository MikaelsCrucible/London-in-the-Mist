import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Inset cast-iron channel slots and removable access panels along park paths."""
from knoll import *

def slot(m,l,k):
    d=.112
    m.box((0,0,-.002),(l,d,.009),'Black bronze',.002)
    m.box((0,0,.001),(l-.007,.081,.004),'Recess dark',.0014,shade=.302)
    for s in (-1,1):
        m.box((0,.046*s,.004),(l,.012,.01),'Dull lead',.003,shade=.07)
        m.box((s*(l*.5-.009),0,.004),(.016,.081,.009),'Steel',.003,shade=.22)
    n=round((l-.046)/.0317)
    for j in range(n):
        x=-l*.5+.024+(l-.048)*(j+.5)/n
        m.box((x,0,.004),(.013,.089,.008),'Steel',.0021,shade=.15+.044*sin(j*87.24+k))
    if k%3==2:
        m.box((.066,0.,.009),(.109,.083,.006),'Black bronze',.003)
        for s in [-1,1]:m.band(.066+s*.041,.002,.014,.006,.005,'Nickel',6)
    else:
        m.box((0,0,.005),(l-.021,.008,.008),'Black bronze',.002)
def build(w):
    old,z,keep,d,stem,seat=field()
    count=0
    for i in range(1,5):
        p,n,v,ok=frames(i)
        a=p-n*.383
        for start in range(0,len(ok),20):
            h=Facing('Drain %d %d'%(i,start),[*a[start],5.134],.0)
            m=Surface()
            for k in range(start,min(start+20,len(ok))):
                if not ok[k]:continue
                t=np.linspace(a[k],a[k+1],9);base=tap(old,t)
                if not (sample(t)==4).all() or np.max(np.abs(base-5.134))>.0051:continue
                if tap(stem,t).min()<1.27 or tap(seat,t).min()<.957:continue
                q=a[k+1]-a[k];l=np.linalg.norm(q)
                if l<.94 or l>1.32:continue
                mid=(a[k+1]+a[k])*.5-h.p[:2]
                with basis(m,*mid,0.,atan2(q[1],q[0])):slot(m,l-.007,k)
                count+=1
            if m.used:w.add(h,m,None,'Detail')
    print(count,'grates')
    assert count>35
    w.p.notes.append('%d slotted cast channel sections on pavement tangents. Placement sampled on the live ground field.'%count)
    eye=Facing('Setting out',(0.,0.,0.),0)
    for j,(x,y,u,v,z) in enumerate([(146.51,10.781,147.1,8.473,5.749),(163.003,18.245,161.451,19.81,5.321),(146.919,9.825,143.412,2.661,6.074),(174.67,94.,181.,87.,5.748),(170.,68.592,184.,63.,10.33),(182.092,39.,166.234,18.647,9.873)]):
        h=float(tap(np.maximum(old,field()[1]),np.array([[x,y]]))[0])+1.641
        w.cameras.append(eye.view(7220+j,(x,y,h),(u,v,z),69.,1))
