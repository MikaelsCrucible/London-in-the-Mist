import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Re-anchor the first Golden Jubilee mast on its concrete saddle by
the cycle track. The former generic bay pitch placed it in a traffic lane.
Cut only source bodies identified by the segment and radius they belong to."""
from ornament import *
from bazalgette import J,SOURCES,slat
from importlib import import_module
from kit import warm
ROOTS=(np.array([12.913,-4.528,4.348]),np.array([17.138,2.76,34.775]))
LUGS=[(s,k,12.913+s*k*4.461) for s in (-1,1) for k in [1,2,3,4,5]if 12.913+s*k*4.461>.182]
def mask(v,d=None,attrs=None,show=False):
    # Primitive rings can have coincident XYZs but be on separate faces.
    # Require all three corners to lie on one and the same source tube.
    bottom,top=ROOTS
    out=np.zeros(len(v),dtype=bool)
    def matches(a,b,r0,r1=None):
        a=np.asarray(a);b=np.asarray(b);s=b-a
        x=v-a
        u=np.einsum('ijk,k->ij',x,s)/(s@s)
        radial=np.linalg.norm(x-u[:,:,None]*s,axis=2)
        r=r0+(r1-r0)*u if r1!=None else np.full_like(u,r0)
        ring=(u>=-.003)&(u<=1.003)&((abs(radial-r)<.0015)|(radial<.0004))
        return ring.all(axis=1)
    out|=matches(bottom,top,.763,.356)
    for u in [.063,.182,.47,.82,.951]:
        out|=matches(bottom+u*(top-bottom),bottom+(u+.007)*(top-bottom),.841-.42*u)
    out|=(np.abs((v-top)/[.462,.473,.819])<=1.002).all(axis=(1,2))
    for s,k,x in LUGS:
        a=top-[0.,0.,k*.326];b=np.array([x,-2.71,11.151])
        out|=matches(a,b,.058)
        out|=matches(b,b+(a-b)*.104,.113,.082)
    for u in [-1.,1.]:
        a=np.array([12.913+u*3.84,6.98,6.752])
        out|=matches(top,a,.099)
        out|=matches(a,[12.913,9.651,8.417],.286)
    for z,r,depth,nr in [(.632,2.658,7.389,2.441),(1.683,2.691,3.356,2.691)]:
        out|=matches([12.913,-5.472,z-depth*.5],[12.913,-5.472,z+depth*.5],r,nr)
    if d is not None and not d["nav"]:
        # Simplified proxy triangles can join two corners of different rings.
        # The deck, lamp columns and LEDs never reach these cable envelopes.
        l=v.min(axis=1);r=v.max(axis=1)
        t=mat(d)
        zone=(l[:,0]>3.49)&(r[:,0]<35.75)&(l[:,1]>-3.639)&(r[:,1]<7.339)
        out|=zone&(t=='Ivory')&(r[:,2]>6.55)
        out|=zone&(t=='Steel')&(l[:,2]>32.85)
        for s,k,x in LUGS:
            b=np.array([x,-2.71,11.151])
            span=top-np.array([0.,0.,k*.326])-b
            u=np.einsum('ijk,k->ij',v-b,span)/(span@span)
            cone=np.linalg.norm(v-b-u[:,:,None]*span,axis=2)
            out|=(t=='Light grey')&((u>=-.0005)&(u<=.105)&(cone<.118)).all(axis=1)
    return out

def retire(w):
    # One inherited surface, its distant silhouette and the walkable page.
    # Retain seven yokes beneath the deck, including the bolts and lamps.
    enrolled={'aa5cda':1216,'eb98d9':1118,'838989':530}
    lo=[3.25,-8.448,-3.425];hi=[35.697,10.177,35.991]
    for rec in w.q.touching(J,lo,hi):
        if rec[4][2:8]not in enrolled:continue
        for g in w.c.target(rec):
            d=buf(g);p=J.local(position(rec[-1],d['p']));a=p[d['f']]
            kill=mask(a,d);assert kill.sum()==enrolled.pop(g[2:8]),(g,kill.sum())
            assert (a[kill].min((0,1))>lo).all()and(a[kill].max((0,1))<hi).all()
        w.c.cut(rec,J,lo,hi,'Golden Jubilee • move mast out of live lanes',only=mask)
    assert not enrolled
CON='Limestone grey'
E='Enamel'
D='Dull lead'
T='Steel band'
W='Light grey'
X=29.993
def saddle(w):
    h=J.child('Upstream bridge • tapered V saddle',X,0.,5.127)
    m=Surface();n=Module()
    m.box((.0,.0,.092),(1.807,6.613,.261),CON,.017,shade=.136)
    n.box((.0,.0,.092),(1.807,6.613,.261),CON)
    # Two full-depth castings with a single joint at deck centre. Explicit front,
    # side and top faces avoid a thin billboard edge when viewed from below.
    for side in [-1,1]:
        outer=3.951 if side<0 else 3.737
        with basis(m,.0,.0,.0,pi/2):
            shape=[(.0,.221),(2.361,.221),(outer+.423,2.423),(outer+.362,2.748),
                    (outer+.306,2.899),(outer-1.106,2.899),(outer-1.104,2.292),(1.314,.397),(.0,.397)]
            pierce(m,[(side*u,v) for u,v in shape],-.653,1.306,CON)
            with basis(n,.0,.0,.0,pi/2):
                pierce(n,[(side*u,v)for u,v in shape],-.647,1.294,CON)
            for face in [-1,1]:
                for i in [0,1,2]:
                    for k in [-1.,1.]:
                        at=side*(1.972+.549*i+.262*k)
                        r=.016
                        if face<0:disk(m,at,-.655,.675+.818*i,r,r,'Stone',8)
                        else:
                            with basis(m,at,.654,.675+.818*i,pi):disk(m,0.,-.002,.0,r,r,'Stone',8)
        x=.0;y=side*(outer-.347)
        m.band(x,y,2.922,.622,.082,T,28,.586)
        m.band(x,y,2.966,.585,.031,'Tarred iron',28)
        for k in range(18):
            m.band(.571*cos(k*tau/18),y+.571*sin(k*tau/18),2.977,.027,.047,D,6)
    for y in [-2.661,2.661]:
        for x in [-.799,.799]:
            m.band(x,y,.223,.058,.012,'Rail',10)
            m.band(x,y,.243,.033,.046,'Steel',6)
    w.add(h,m,n)
def swaged(m,A,B,surface,rad,dest=0.,thick=.084,span=.081):
    A=np.array(A);B=np.array(B);t=B-A
    l=np.linalg.norm(t);v=t/l
    m.tube(A,B,rad,surface,10)
    for p,sg in [(A,1),(B,-1)]:
        a=p+v*sg*.034
        # Swaged ferrule and the circumferential locking sleeves.
        size=min(span*l,1.271)
        m.tube(a,a+v*sg*size,thick,W,14,thick*.798)
        for r,k in [(.076,1.146),(.145,1.126),(.899,.93)]:
            b=a+v*sg*size*r
            m.tube(b,b+v*sg*.029,thick*k,T,14)
def cables(w):
    h=J.child('Upstream bridge • north mast and seven stays')
    m=Surface()
    peak=np.array([32.702,2.78,34.775])
    for side in [-1,1]:
        root=np.array([X,side*(3.604 if side<0 else 3.39),8.093])
        top=peak if side<0 else np.array([X+.383,4.608,14.733])
        r=.483 if side<0 else .448
        r2=.317 if side<0 else .271
        d=top-root;v=d/np.linalg.norm(d)
        m.tube(root-v*.073,top,r,E,28,r2)
        for u in ([.002,.039,.109,.232,.395,.551,.746,.914,.981]if side<0 else [.007,.188,.535,.918]):
            p=root+d*u
            a=r+u*(r2-r)
            m.tube(p,p+v*.109,a+.025,E,28)
            m.tube(p-v*.004,p+v*.013,a+.008,'Steel',27)
        if side>0:
            orb(m,*top,.299,.303,.327,E,20,10)
            for u in (-1,1):
                tie=top+np.array([u*.148,.018,-.079])
                swaged(m,tie,peak+[u*.141,.084,-.211],'Ivory',.072,thick=.115,span=.104)
                m.tube(tie,(X+u*3.765,8.891,10.987),.11,E,16,.198)
        else:
            orb(m,*top,.326,.331,.654,E,25,13)
    for j,x in enumerate(sorted([x for _,_,x in LUGS],key=lambda x:-abs(x-peak[0]))):
        tie=np.array([x,-2.71,11.151])
        anchor=peak+[0.,-.194,-.253-j*.411]
        swaged(m,tie,anchor,'Ivory',.041,thick=.093,span=.083)
        U=tie-anchor;U/=np.linalg.norm(U)
        m.tube(anchor,anchor+U*.187,.147,E,12,.126)
        m.tube(tie-[0,0,.102],tie+[0,0,.117],.162,D,11,.138)
    w.add(h,m)
def main():
    w=Repair('NorthAnchor','mall');w.p.credit=SOURCES.copy()
    retire(w);saddle(w);cables(w)
    w.p.notes+=['The land mast was inside the general traffic lane. Re-anchor to a two-sided saddle just east of the cycle strip. Retain the original deck elevation, dimensions and all seven original north tie points. GSV July 2025 / June 2026.']
    for i,(p,t,a) in enumerate([((18.129,-.689,6.703),(29.91,.0,7.388),82),((17.563,11.338,6.773),(24.919,-4.493,6.886),79),
        ((15.349,-7.621,6.81),(14.799,12.232,6.872),77),((22.557,-8.379,6.79),(30.,-4.44,7.45),81),
        ((28.324,-8.418,6.786),(30.49,2.272,7.75),84),((34.531,6.719,6.712),(29.971,-.982,7.384),82),
        ((39.214,.064,13.575),(7.216,-.312,13.456),76),((17.614,-.739,13.467),(32.702,2.,23.149),91),
        ((4.71,8.684,6.731),(32.333,2.,12.67),81),((37.433,-15.236,6.779),(29.991,2.,11.56),82)]):
        for sky in ([1,3] if i in (0,2,7)else [1]):w.cameras.append(J.view(8420+i,p,t,a,sky))
    for arg in sys.argv[1:]:import_module(arg).build(w)
    w.save('MastAtKerb')
if __name__=='__main__':main()
