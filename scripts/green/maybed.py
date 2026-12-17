import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Low flowering drifts at two edges of the Gardens. Species not individually mapped.
Broken height, loose shoots, small white flowers and dark root litter."""
sys.path.insert(0,str(Path(__file__).resolve().parent))
from streets import Collection,transform
from knoll import *
from kit import leaf

def petals(q,m,a,r):
    x,y,z=q
    s=r.uniform(.949,1.427)
    # five shallow folded cream petals, shadowed underside and a small yellow eye
    for j in range(5):
        v=a+j*tau/5
        f=.0187*s*r.uniform(.8,1.11)
        leaf(m,q,(f*cos(v),f*sin(v),.005*s),(-f*.374*sin(v),f*.374*cos(v),.0004),'Ivory',.0031)
    with m.coat('e1b341'):
        m.band(x,y,z+.0024,.0044*s,.0068,'Dressed',6,.003)
def rose(k):
    r=Random(451+k);m=Surface()
    lean=r.uniform(-.132,.132)
    # Centres of the tightly knitted lower sprays get a deeper material.
    bark='Ground • bark'
    m.tube((0.,0.,-.138),(.047,lean*.64,.26),.024,bark,7,.013)
    # Loose staggered outer sprays hide the wood, including at the feet.
    for j in range(54):
        a=j*2.39996+.217*k
        u=np.array([cos(a),sin(a),0.]);side=np.array([-sin(a),cos(a),0.])
        h=r.uniform(.126,.591)
        rad=r.uniform(.258,.483)
        start=np.array([.0,lean*.5,.081])
        end=np.array([.0,lean,h])+rad*u
        m.tube(start,end,r.uniform(.0023,.0046),bark,4,.0014)
        for t in range(6):
            p=start+(end-start)*(.22+.153*t)
            b=u*r.uniform(.067,.156)+side*r.uniform(-.089,.079)
            b[2]=r.uniform(-.082,.117)
            leaf(m,p,b,side*r.uniform(.023,.054)+[.0,.0,r.uniform(-.018,.043)],r.choice(['Privet','Acanthus','Olive','Garden shade']),.014)
        if j%7==1 and k%4==1:petals(end,m,a+.71,r)
    for j in range(74):
        a=j*2.399963+r.uniform(-.143,.143)
        v=r.uniform(.053,.465)
        st=np.array([.01*cos(a),lean*.45,.065+r.uniform(-.029,.079)])
        h=.416+(.467-v)*.711+r.uniform(-.103,.126)
        tip=np.array([cos(a)*v,lean+sin(a)*v,h])
        mid=.427*st+.573*tip+[0.,0.,.045]
        m.tube(st,mid,r.uniform(.003,.006),bark,5,.0026)
        m.tube(mid,tip,.0031,'Privet',4,.0016)
        for l in range(7):
            pos=mid+(tip-mid)*(.045+.144*l)
            b=a+2.39*l+r.uniform(-.152,.152)
            t=r.uniform(.059,.131)
            s=r.uniform(.021,.046)
            dye=r.choice(['Privet','Privet','Garden shade','Acanthus','Olive'] if l>3 else ['Garden shade','Privet','Acanthus'])
            leaf(m,pos,[cos(b)*t,sin(b)*t,r.uniform(.005,.106)],[-s*sin(b),s*cos(b),r.uniform(-.013,.013)],dye,.018)
        if k%4!=2 and j%7 in ([0,3,4] if k%4==1 else [1]):
            flower=tip+[.043*cos(a),.043*sin(a),r.uniform(.051,.085)]
            m.tube(tip,flower,.0018,'Privet',4,.0013)
            petals(flower,m,a,r)
            f=flower+[.013*sin(a),-.017*cos(a),.021]
            m.tube(flower,f,.0013,'Privet',4)
            petals(f,m,a+.3,r)
    return m
def bedsides():
    p=Collection('Maybed',REFS)
    for k in range(11): p.add('Woodland edge %02d'%k,rose(k),'Detail')
    old,z,ok,d,stem,seat=field();h=np.maximum(old,z)
    counts=[]
    for i in [1,4]:
        P,N,A,U=frames(i)
        r=Random(67263+i);count=0
        for j in np.where(U)[0]:
            for t,g in [(.13,.792),(.59,.891),(.411,1.388),(.899,1.536)]:
                e=P[j]*(1-t)+P[j+1]*t
                x,y=e
                if i==1 and not(x<154.32 and y>-8.231):continue
                if i==4 and not(x<192.8 and y>78.61):continue
                n=N[j]*(1-t)+N[j+1]*t
                a=e+n*(g+r.uniform(-.091,.13))
                if sample(a)!=7 or not tap(ok,[a])[0] or tap(d,[a])[0]<.638:continue
                if tap(stem,[a])[0]<1.12 or tap(seat,[a])[0]<1.44:continue
                if sh.distance(sh.Point(a),centreline())<1.17:continue
                b=Facing('Shrub %d-%d'%(i,count),[*a,float(tap(h,[a])[0])-.073],r.random()*tau)
                amp=r.uniform(.894,1.138)*(.926+.14*sin(.387*j+.5*t))
                name='Woodland edge %02d'%r.randrange(11)
                if p.fit_all([name],transform(b,(r.uniform(.891,1.143),r.uniform(.842,1.119),amp))):count+=1
        counts.append(count)
    print(counts,'low shrubs')
    assert min(counts)>14
    p.notes=['Soft edge at two western approaches, %d low flowering shrubs. Does not cover the standing benches, tree wells or walking routes.'%sum(counts)]
    p.write()

if __name__=='__main__':bedsides()
