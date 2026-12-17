"""Late-summer hanging baskets. Seeded, cupped flowers with scalloped rims,
veined, bent leaves and trailing stems. Each crown is actual Nanite geometry.
Repetitive forms are batched numerically before entering the local module."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from craft import *
def unit(q):
    return q/np.maximum(1e-9,np.linalg.norm(q,axis=-1,keepdims=True))
def facet(m,p,f,material,shade=.0):
    p=np.asarray(p)
    if not len(p):return
    f=np.asarray(f,'i')
    g=(f[None,:,:]+np.arange(p.shape[0],dtype='i')[:,None,None]*p.shape[1]).reshape(-1,3)
    m.poly(p.reshape(-1,3),np.vstack((g,g[:,::-1])),material,shade)
def radial(z,angle):
    v=np.asarray(z)
    x=unit(np.cross(v,np.where((abs(v[:,2])<.89)[:,None],[0,0,1],[0,1,0])))
    y=np.cross(v,x)
    x=x*np.cos(angle[:,None])+y*np.sin(angle[:,None])
    return x,np.cross(v,x)
def leaves(m,p,n,d,mat,r):
    if not len(p):return
    x,y=radial(n,r.uniform(-1.2,1.2,len(p)))
    z=n*.85-np.array([0,0,.31])
    u=p+d*(z*.52+y*.046)
    end=p+d*(z-y*.16)
    f=p+d*(z*.56+y*.184)
    b=u+d*x*.232
    a=u-d*x*.232
    facet(m,np.stack([p,a,f,b,end],1),[(0,1,2),(0,2,3),(2,1,4),(2,4,3)],mat,.136)
def trumpet(m,p,n,d,mat,r):
    if not len(p):return
    x,y=radial(n,r.random(len(p))*pi)
    x*=d;y*=d
    centre=p+n*d*.54
    corners=[];faces=[]
    for k in range(10):
        a=k*pi/5
        corners.append(centre+(sin(a)*x+cos(a)*y)*(1. if k%2 else .658)+n*d*(.133 if k%2 else -.059))
        faces.append([0,k+1,(k+1)%10+1])
    facet(m,np.stack([p]+corners,1),faces,mat,.042)
    core=p+n*d*.292
    facet(m,np.stack([core+x*.177,core-x*.218+y*.14,core-x*.33-y*.215],1),[[0,1,2]],'Winter • pansy')
def bouquet(m,r,loc,size,count,main=0,cascade=False):
    gap=np.array(size,'d')
    n=count
    ang=r.random(n)*pi*2
    z=r.uniform(-.63 if not cascade else -.96,1.,n)
    a=np.sqrt(1.-z*z)
    ray=np.stack((np.cos(ang)*a,-np.abs(np.sin(ang))*a,z),1)
    stem=ray*r.uniform(.34,.96,(n,1))*gap+loc
    mag=r.uniform(.047,.127,(n,1))
    pots=r.choice(4,n,p=[.387,.355,.14,.118])
    for j,k in enumerate(['Privet','Clover','English green','Sprig']):
        g=pots==j
        leaves(m,stem[g],ray[g],mag[g],k,r)
    choice=r.choice(n,int(n*.699),replace=False)
    f=ray[choice]
    v=unit(f+r.normal(size=f.shape)*.247)
    tips=np.array(loc)+gap*f*r.uniform(.918,1.091,(len(f),1))
    w=r.uniform(.018,.034,(len(f),1))
    materials=[['Poppy','Parade','Tea rose','Cotoneaster'],['Cayenne','Front yellow','Winter • pansy','Parade'],['Fuchsia','Parade','Poppy','Tea rose'],['Ice','Porcelain','Front yellow','Cotoneaster']][int(main)]
    which=r.choice(4,len(f),p=[.441,.336,.153,.07])
    for j,k in enumerate(materials):
        take=which==j
        trumpet(m,tips[take],v[take],w[take],k if k in pk.palette else 'Porcelain',r)
    if cascade:
        for j in range(7):
            start=loc+np.array([r.uniform(-.21,.21),-gap[1]*.268,0.])
            end=start+np.array([r.uniform(-.27,.27),r.uniform(-.18,.0),-r.uniform(.24,.585)])
            mid=.5*(start+end)-np.array([0,.11,0.])
            relief(m,[start,mid,end],.0033,'English green',5)
            t=np.linspace(.13,.98,10)[:,None]
            q=start*(1.-t)**2+2.*t*(1.-t)*mid+t*t*end
            ve=unit(np.column_stack((np.where(np.arange(len(q))%2,1.,-1.),-.46*np.ones(len(q)),r.uniform(-.8,.2,len(q)))))
            leaves(m,q,ve,r.uniform(.044,.122,(len(q),1)),'Clover' if j%2 else 'Privet',r)
            trumpet(m,q[-3:],ve[-3:],r.uniform(.014,.027,(3,1)),materials[j%3]if materials[j%3]in pk.palette else 'Porcelain',r)
def hanging(m,r,x,level=2.163,color=2,y=-.66,scale=1.):
    with basis(m,x,y,level,scale=(scale,scale,scale)):
        for a in np.arange(3)*2*pi/3:
            m.tube((0.,0.,.672),(.242*cos(a),.242*sin(a),0.),.0074,'Cast',7)
        m.band(0,0,-.107,.126,.213,'Black bronze',18,.283)
        m.band(0,0,-.013,.283,.041,'Wrought',24)
        m.tube((0.,.61,.706),(0.,-.036,.706),.027,'Wrought',9)
        relief(m,[(0.,.584,.411),(0.,.36,.543),(0.,.196,.705)],.016,'Wrought',8)
        m.band(0,0,.676,.031,.115,'Old gilt',10)
        bouquet(m,r,np.array([0.,.046,.018]),(.446,.393,.357),264,color,True)
        for a in (-1,1):
            bouquet(m,r,np.array([.281*a,-.052,-.051]),(.26,.221,.219),83,1 if a<0 else 0)
def parapet(m,r,l,h,y,z,depth=.345):
    x=.5*(l+h)
    m.box((x,y+.084,z-.074),(h-l,depth,.267),'Black bronze',.022)
    m.box((x,y+.084,z+.023),(h-l+.022,depth+.043,.048),'Old oak',.01)
    n=max(1,round((h-l)/.473))
    for k in range(n):
        u=l+(k+.5)*(h-l)/n
        z0=z+r.uniform(.0,.158)
        main=[0,2,0,1,1,0,2,0,1,2,0,0][k%12]
        bouquet(m,r,np.array([u,y,z0]),(r.uniform(.302,.452),.284,r.uniform(.235,.424)),210,main,k%4==1)
        if k%2:
            bouquet(m,r,np.array([u-.197,y-.142,z0-.123]),(.269,.182,.221),71,0)
