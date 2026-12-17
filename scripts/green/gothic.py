import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Cut-stone tracery, lead glazing, buttresses, louvres and high gables."""
from exterior import *
P='Dressed';WARM='Bath';T='Portland';CH='Granite';IRON='Tarred iron';SH='Slate';M='Black bronze'
def point(x,y,z,w,h,n=16,rise=.58):
    # Two smooth half arches meeting at a real cusp
    t=np.linspace(-1.,1.,n+1)
    return [(x+.5*w*a,y,z+h*(rise*(1.-abs(a))**.472+(1.-rise)*(1.-abs(a))))for a in t]
def hood(m,x,y,z,w,h,d,col,n=22,rise=.58):
    v=point(x,y,z,w,h,n,rise)
    thread(m,v,d*.5,col,8)
def quatre(m,x,y,z,r,c,p=.016):
    for q in range(4):
        v=q*pi*.5
        pts=[(x+r*(.542*cos(v)+.445*cos(t+v)),y,z+r*(.542*sin(v)+.445*sin(t+v)))for t in np.linspace(-2.39,2.39,11)]
        thread(m,pts,p,c,6)
    loop(m,x,y,z,r*1.073,r*1.073,p,c,20,6)
def glow(m,x,y,b,w,h,seed,n=2,vertical=3,sash=P,cross=0,recess=.122,lead=False,arched=0):
    # Stone transom and a darker separate metal window on a setback plane
    z=b+h*.5
    m.box((x,y+.006,z),(w+.154,.041,h+.152),'Reveals',.009)
    m.box((x,y-.017,z),(w+.048,.039,h+.041),IRON,.006)
    step=w/n
    for j,u in enumerate(split(x,n,w)):
        m.panel(u,y-.04,z,step-.076,h-.009,'Window',1536+(seed*47+j*5)%494)
        if cross:
            for v in split(u,cross,step)[:-1]:m.box((v+step/(2*cross),y-.079,z),(.017,.046,h),IRON)
        for k in range(1,vertical):m.box((u,y-.086,b+h*k/vertical),(step,.046,.026),IRON,.002)
        if lead:
            for v in np.arange(.168,h,.184):
                m.box((u,y-.065,b+v),(step-.063,.017,.013),M)
            for v in split(u,4,step)[:3]:
                m.box((v+step*.125,y-.064,z),(.012,.02,h),M)
        if arched:
            pts=point(u,y-.03,b+h,step-.048,arched,14)
            m.poly(pts,np.array([[0,k+1,k]for k in range(1,len(pts)-1)],'i'),IRON)
            hood(m,u,y-.114,b+h,step-.034,arched,.09,sash,14)
            for s in (-1,1):
                m.tube((u,y-.11,b+h-.051),(u+s*step*.302,y-.11,b+h+arched*.562),.023,sash,6)
    for j,u in enumerate(np.linspace(x-w*.5,x+w*.5,n+1)):
        t=.102 if j in (0,n)else .083
        m.box((u,y-recess*.717,z),(t,recess*1.67,h+.119),sash,.005)
        if j in (0,n):m.box((u+(-1 if j==0 else 1)*.079,y-recess*.513,z),(.078,recess*1.432,h+.164),sash,.004,shade=.091)
    if h>1.777:
        ht=b+h*(.666 if h<3.4 else .612)
        m.box((x,y-recess*.701,ht),(w+.084,recess*1.431,.105),sash,.004)
        m.box((x,y-recess*1.31,ht-.064),(w+.121,.123,.027),sash,.003)
    m.box((x,y-.14,b-.054),(w+.376,.355,.129),sash,.006)
    m.box((x,y-.111,b-.161),(w+.298,.232,.079),T,.008)
    if not arched:
        m.box((x,y-.121,b+h+.076),(w+.274,.282,.142),sash,.006)
        for s in [-1,1]:
            m.box((x+s*(w/2+.084),y-.219,b+h-.045),(.131,.155,.281),sash,.006)
def gable(m,x,y,z,w,col,material='Slate',flag=False):
    # Paired windows under a cusped roof, stone finials break the skyline
    with basis(m,x,y,z,scale=(w/2.872,1,w/2.872)):
        m.box((0,.526,1.07),(2.455,1.266,2.462),col,.009)
        cap(m,[(-1.228,2.19),(1.228,2.19),(0,3.662)],-.101,1.236,col)
        for s in [-1,1]:
            m.box((.626*s,.741,2.917),(2.217,1.879,.147),material,.006,rotate(.839*s,'y'))
            m.box((.651*s,-.209,2.948),(2.236,.297,.175),col,.011,rotate(.855*s,'y'))
            m.box((.641*s,-.366,2.9),(2.209,.074,.069),T,.007,rotate(.855*s,'y'))
            for k in range(4):
                sphere(m,s*(.276+.286*k),-.299,3.685-k*.345,.089,.132,.138,col)
            pier(m,s*1.186,-.177,.052,2.331,.188,col,False)
        glow(m,0,-.145,.244,1.598,1.58,17,2,3,col,2,arched=.412)
        quatre(m,0,-.216,2.698,.201,col,.029)
        lathe(m,0,-.177,[(.126,3.615),(.084,3.818),(.119,3.926),(.014,4.206)],col,8)
def pier(m,x,y,b,h,w,col=P,tip=True):
    m.box((x,y,b+h*.5),(w,w*1.13,h),col,.014)
    for part,size in [(.045,1.389),(.836,1.235),(.889,1.164),(.953,1.322),(.985,1.271)]:
        m.box((x,y,b+part*h),(w*size,w*size+.071,w*.284),col,.007)
    for s in (-1,1):m.box((x+s*w*.316,y-w*.564,b+h*.457),(w*.113,.077,h*.67),T,.009)
    if tip:lathe(m,x,y,[(w*.683,b+h),(w*.672,b+h+.08),(w*.264,b+h+w*2.137),(w*.331,b+h+w*2.284),(.021,b+h+w*3.122)],col,8)
def chimney(m,x,y,b,w,h,col,count=0):
    m.box((x,y,b+.5*h),(w,.933,h),col,.013)
    for z,d in [(h-.412,.195),(h-.16,.175),(h,.119)]:
        m.box((x,y,b+z),(w+.163,1.142,d),col,.011)
    for u in split(x,count,w):
        lathe(m,u,y,[(.153,b+h),(.161,b+h+.452),(.182,b+h+.48),(.18,b+h+.571),(.129,b+h+.572)],'Brick red',11)
def railing(m,x,y,b,w,h,n=0):
    n=n or max(3,int(w/.137))
    m.box((x,y,b+.112),(w,.226,.224),'Granite',.014)
    for z in (.287,h-.184,h):
        m.box((x,y,b+z),(w,.043,.036),IRON,.004)
    for j,u in enumerate(np.linspace(x-.5*w,x+.5*w,n+1)):
        t=.025 if j%14 else .053
        m.box((u,y,b+h*.5+.124),(t,t,h-.118),IRON,.002)
        if j%14==0:sphere(m,u,y,b+h+.063,.042,.042,.061,IRON)
        else:m.band(u,y,b+h+.073,.027,.076,IRON,5,.004)
