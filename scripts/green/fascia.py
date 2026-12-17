import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Splayed masonry reveals, ironwork and enamel signs measured by bay.
No street photography is used on any surface."""
from northface import *
from math import asin,atan
from loft import lathe
def spandrel(m,r,b,h,z,y,material,thick=.068,steps=17):
    # Fill only the actual spandrel, leave the space within the arch open.
    t=np.linspace(0,pi,steps+1)
    arc=[(r*cos(a),b+h*sin(a))for a in t]
    pierce(m,[(-r,z),(r,z)]+arc,y,thick,material)
def sweep(m,r,b,h,y,w,d,mat=FORGE,start=0.,end=pi,n=28):
    arc=np.linspace(start,end,n+1)
    def border(a,t):
        q=np.array([h*cos(a),r*sin(a)])
        v=q/(np.linalg.norm(q)+1.e-10)
        return [r*cos(a)+t*v[0],b+h*sin(a)+t*v[1]]
    rows=[]
    for a in arc:
        k,j=border(a,.0);u,v=border(a,w)
        rows.append([(k,y,j),(k,y+d,j),(u,y+d,v),(u,y,v)])
    weave(m,rows,mat,closed=True,smooth=False)
    for rr in (rows[0],rows[-1][::-1]):
        m.poly(rr,np.array([[0,1,2],[0,2,3]],'i'),mat)
def hoop(m,r,b,h,y,k,bars=3,paint=GREEN,louvers=True):
    # Transom with X-strap ventilating panels.
    def lift(x):return b+h*sqrt(max(0.,1.-(x/r)**2))
    with m.coat('161e1e'):
        pierce(m,[(r*cos(a),b+h*sin(a))for a in np.linspace(0,pi,21)],y+.053,.03,T)
    if louvers:
        for z in np.arange(.016,h-.009,.047):
            s=r*sqrt(max(0.,1-(z/h)**2))
            m.box((0.,y+.042,b+z),(2*s,.026,.013),'Rail',.002)
    with m.coat(paint):
        sweep(m,r,b,h,y-.036,.046,.106,T)
        m.box((0.,y-.003,b),(2*r,.096,.063),T,.003)
    with m.coat(k):
        for i in range(bars):
            a=-r+2*r*i/bars;d=a+2*r/bars
            if i:m.box((a,y,b+.5*(lift(a)-b)),(.037,.041,lift(a)-b+.036),T,.003)
            # Square divisions crop against the top ellipse and never protrude through stone.
            ax=a+.025;dx=d-.025
            if i==0 or i==bars-1:
                ax+=.015;dx-=.015
            m.tube((ax,y-.003,b+.023),(dx,y-.003,lift(dx)-.016),.013,T,6)
            m.tube((dx,y-.006,b+.025),(ax,y-.006,lift(ax)-.016),.013,T,6)
            cx=.5*(a+d);cz=b+.34*min(lift(cx)-b,.69)
            if not(i==0 or i==bars-1):m.tube((cx,y-.02,cz),(cx,y-.029,cz),.031,T,9)
def bow(m,label,r,b,h,y,hi,w,k,paint='daded7',text='152127'):
    # The sign and each individual glyph follow the radius, including its return trim.
    def q(x):return b+h*sqrt(max(0,1-(x/r)**2))
    xx=np.linspace(-w*.5,w*.5,31)
    with m.coat(paint):
        pierce(m,[(x,q(x))for x in xx]+[(x,q(x)+hi)for x in xx[::-1]],y,.068,T)
    for s in (0,hi):thread(m,[(x,y+.004,q(x)+s)for x in xx],.012,FORGE,7)
    pitch=.887*w/len(label)
    for i,c in enumerate(label):
        if c.isspace():continue
        x=(i-(len(label)-1)*.5)*pitch
        with basis(m,x,y-.004,q(x)+hi*.5,atan(h*x/r**2/sqrt(1.-(x/r)**2)),axis='y'):
            sign(m,c,0.,-.001,.0,pitch*(.42 if c=='I'else .92),k,text,3)
def bracket(m,x,y,z,lights=True,d=1.035):
    # Strapped cast brackets with a green band around the frosted pendant.
    with basis(m,x,y,z):
        for a in [0.,-.387]:
            m.box((0.,-.044,a),(.164,.11,.171),FORGE,.009)
            for u in (-.057,.057):
                m.tube((u,-.106,a),(u,-.119,a),.014,'Nickel',6)
        m.box((0.,-.075,-.197),(.081,.092,.643),FORGE,.005)
        m.box((0.,-d*.5,0.),(.092,d+.193,.069),FORGE,.006)
        for off in [-.027,.027]:
            m.tube((off,-.091,-.385),(off,-.634,.018),.023,FORGE,7)
        thread(m,[(0.,-.15-.255*a,-.202+.208*sin(a*1.833)) for a in np.linspace(.0,1,10)],.016,FORGE,7)
        m.band(.0,-d,-.122,.024,.256,FORGE,9)
        m.band(.0,-d,-.201,.133,.147,FORGE,18,.057)
        lathe(m,.0,-d,[(.015,-.465),(.073,-.444),(.119,-.393),(.144,-.329),(.158,-.3),(.166,-.256)],'Lamp globe' if lights else 'Cill white',20,smooth=True)
        m.band(.0,-d,-.28,.186,.032,'Steel band',21,.167)
        for a in (-.297,-.24):m.band(.0,-d,a,.163,.017,'Black bronze',20)
        m.band(.0,-d,-.471,.034,.037,FORGE,11,.052)
def stop(m,x,y,z,width,r=0):
    m.box((x,y+.033,z),(width,.173,.081),'Steel band',.007)
    m.box((x,y-.056,z-.021),(width-.067,.038,.043),'Canopy light',.006)
    for side in [-1,1]:m.box((x+side*width*.471,y-.038,z),(.059,.058,.087),'Steel',.007)
def ballast(m,x,y,z,span,mat=P,s=0):
    # Stone coursing with a clear quirk instead of a painted line.
    rev=Random(4533+s)
    m.box((x,y+.094,.51*z),(span,.154,z*1.062),'Stone',.003,shade=.136)
    n=max(1,round(z/.47))
    for j in range(n):
        w=z/n
        m.box((x,y+.043,(j+.5)*w),(span-.004,.099,w-.005),mat,.004,shade=.08+rev.random()*.116)
    m.box((x,y+.054,.044),(span,.182,.178),'Granite',.005,shade=.12)
