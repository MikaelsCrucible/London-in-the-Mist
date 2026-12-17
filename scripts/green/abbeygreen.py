import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Ironwork along St Margaret’s and the Abbey North Green.
Project four local survey lines onto the existing 25 cm height field, with
allowances for mature root flares, road splays and the accessible gates."""
from ornament import *
from groundplan import lots,woods,sample,centreline,routes
import shapely as sh
from scipy.spatial import cKDTree
BLACK='Tarred iron';EDGES='Black bronze';PAD='Limestone grey';LIGHT='Portland'
REFS=[
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.500281%2C-0.1271892&heading=195',
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.4997106%2C-0.1286188&heading=212',
 'https://tickets.westminster-abbey.org/footer/faq',
 'https://www.westminster-abbey.org/support-us/the-king-charles-iii-sacristy']
def outline():
    ids={370051641,672068843,370051646,672068842}
    f=sh.line_merge(sh.MultiLineString([p for o,t,p in lots()['ways']if o in ids]))
    assert f.geom_type=='LineString' and 193.8<f.length<194.3
    return f.reverse()if f.coords[0][0]<-450 else f

def runline(f,ss):
    knots=np.array([(0,1.5),(15,1.56),(27,.83),(38,.64),(59,.39),(69,.254),(74,.26),
        (78.1,1.694),(82.1,2.669),(88.,3.612),(92.,3.712),(96.,.882),(99,-.12),
        (102,-1.),(110.,-1.13),(117,-.825),(125,-.821),(137.,-.177),(149.,-.13),(164.,-.128),
        (169.,-.06),(176.,-.13),(188.,-.066),(194.,.04)])
    xy=lambda x:sh.get_coordinates(sh.line_interpolate_point(f,np.clip(x,.001,f.length-.001)))
    ss=np.asarray(ss)
    a=xy(ss);t=xy(ss+.5)-xy(ss-.5)
    l=np.linalg.norm(t,axis=1)
    normal=np.stack([-t[:,1],t[:,0]],1)/l[:,None]
    pts=a+np.interp(ss,knots[:,0],knots[:,1])[:,None]*normal
    zv=sample(pts,'height').astype(float)
    assert np.all((zv>4.3)&(zv<5.1)),(pts[np.abs(zv-4.72)>.35],zv)
    return np.column_stack((pts,zv))

def merlon(m,x,y,z,main=False):
    # Faceted spear and cast collar. Secondary bars alternate with the taller uprights.
    if main:
        lathe(m,x,y,[(.023,z-.168),(.044,z-.14),(.046,z-.119),(.03,z-.104),(.037,z-.085),(.037,z-.057),(.02,z-.035),(.025,z+.006)],EDGES,8)
        orb(m,x,y,z+.036,.044,.044,.051,BLACK,9,5)
        m.band(x,y,z+.121,.034,.076,EDGES,6,.002)
    else:
        m.band(x,y,z+.014,.018,.041,BLACK,5,.002)
def pillar(m,x,y,z,formal):
    if not formal:
        for b,c,d in [(.106,.264,.244),(.776,.171,1.16),(1.292,.229,.111),(1.356,.193,.036)]:
            m.box((x,y,z+b),(c,c*1.07,d),PAD,.009)
        return
    m.box((x,y,z+.148),(.456,.439,.353),PAD,.017)
    lathe(m,x,y,[(.267,z+.093),(.26,z+.31),(.225,z+.34),(.221,z+.497),(.238,z+.521),(.237,z+.557),(.202,z+.576),(.165,z+1.811),(.193,z+1.822),(.198,z+1.876),(.174,z+1.888),(.17,z+2.076),(.195,z+2.092),(.195,z+2.136),(.122,z+2.154),(.112,z+2.251),(.01,z+2.411)],LIGHT,8,offset=pi/8)
    for b in [.325,.932,1.461,1.922]:m.band(x,y,z+b,.209 if b<1. else .184,.016,'Limestone grey',8)
    for s in [-1.,1.]:
        m.box((x+s*.118,y-.124,z+1.325),(.014,.027,.907),'Limestone grey',.002)

def panel(m,n,u,v,seq,end=False,atgate=False):
    dx,dy,dz=v-u
    w=sqrt(dx*dx+dy*dy);a=atan2(dy,dx);zang=-atan2(dz,w)
    count=max(round(w/.133),3)
    with basis(m,*u,a):
        with basis(m,0,0,0,zang,axis='y'):
            # Darker lip just above the earth and salt marks at the grout joints.
            for k in range(2):
                m.box(((k+.5)*w*.5,0,.018),(w*.5-.007,.173,.185),PAD,.009,shade=.015*((seq+k)%4))
            for b,r,t in [(.108,.205,.037),(.199,.043,.034),(.976,.041,.033),(1.018,.026,.014)]:
                m.box((w*.5,0,b),(w,r,t),PAD if b<.15 else EDGES,.004)
        for j in range(count+int(end)):
            x=j*w/count;z=dz*j/count
            up=1.093 if j else 1.148
            b=.125;r=.021 if j else .039
            m.box((x,0,z+(up+b)*.5),(r,r,up-b),BLACK)
            merlon(m,x,0,z+up,j==0)
            if j in [0,count//2]:m.band(x,0,z+.142,.037,.041,EDGES,7)
        if seq>0 and seq%5==0:pillar(m,0,0,0,False)
        if atgate:pillar(m,0,0,0,True)
        if end:pillar(m,w,0,dz,True)
    with basis(n,*u,a):
        with basis(n,0,0,0,zang,axis='y'):n.box((w*.5,0,.529),(w+.02,.155,1.159),'Portland')
        if atgate:n.box((0,0,1.005),(.385,.391,2.227),'Portland')
        if end:n.box((w,0,dz+1.005),(.385,.391,2.227),'Portland')
def gateleaf(m,n,u,a,width=1.383):
    # Open leaves turn inward, parallel to the pedestrian cut, never across it.
    with basis(m,*u,a):
        for z in [.204,.292,.921,1.01]:m.box((width*.5,0,z),(width,.037,.034),EDGES,.004)
        for t in range(12):
            v=t*width/11
            m.box((v,0,.64),(.031,.037,.951),BLACK)
            merlon(m,v,0,1.089,t==11)
        for j in [.281,.951]:m.band(0,0,j,.039,.105,EDGES,12)
        m.tube((.02,.023,.288),(width-.041,.023,.923),.013,BLACK,7)
    with basis(n,*u,a):n.box((width*.5,0,.575),(width,.085,1.027),'Portland')
def information(m,n,u,angle=0):
    with basis(m,*u,angle):
        for s in [-1,1]:
            x=s*.371;m.box((x,0,.994),(.049,.05,2.026),BLACK,.004)
            m.band(x,0,2.011,.045,.079,EDGES,7,.018)
            m.box((x,0,.071),(.101,.105,.141),PAD,.006)
        m.box((0,-.012,1.361),(.736,.104,1.156),EDGES,.009)
        rim(m,0,-.077,1.362,.699,1.112,.017,.03,'Old gilt')
        words(m,'WESTMINSTER',0,-.098,1.764,.578,.067,IV,0)
        words(m,'A B B E Y',0,-.098,1.66,.493,.059,IV,0)
        m.box((0,-.089,1.201),(.581,.017,.687),'Civic cream',.004)
        words(m,'Welcome',0,-.106,1.456,.421,.064,BLACK,0)
        for k in range(7):
            m.box((-.038+.013*(k%3),-.103,1.337-.046*k),(.343+k*.01,.006,.01),BRONZE if k in (0,4)else 'Dull lead')
        words(m,'NORTH  DOOR',0,-.106,.945,.454,.04,BLACK)
        pane(m,0,-.12,1.359,.673,1.083)
    with basis(n,*u,angle):n.box((0,0,.977),(.761,.123,1.967),'Portland')
BRONZE='Black bronze'

def build(w):
    f=outline()
    w.p.credit.extend(REFS)
    # Nonstraight ground and fencelines. Short panels meet at a post.
    specs=[(.21,73.1),(80.52,91.37),(97.,168.47),(177.,192.63)]
    ds=[];ts=[];trees=cKDTree(woods()[:,:2])
    paths=centreline()
    for j,(lo,hi) in enumerate(specs):
        pp=np.linspace(lo,hi,round((hi-lo)/1.947)+1)
        q=runline(f,pp)
        for start in range(0,len(pp)-1,8):
            b=q[start:start+9];k0=b[0]
            h=Facing('North Green ironwork %d.%d'%(j,start),k0,0.)
            m=Surface();n=Module()
            for k,(a,c)in enumerate(zip(b[:-1],b[1:])):
                end=(start+k+2==len(pp))
                panel(m,n,a-k0,c-k0,start+k,end,not (start+k))
                vv=np.linspace(a,c,19)
                assert not (sample(vv)==1).any(),(a,c)
                ds.append(float(np.min(sh.distance(sh.points(vv[:,:2]),paths))))
                ts.append(float(trees.query(vv[:,:2])[0].min()))
                if end and j==0:gateleaf(m,n,c-k0+[-.104,-.21,0],-1.745,2.08)
                if start+k==0 and j==1:gateleaf(m,n,a-k0+[.174,-.19,0],-1.745,2.08)
                if end and j==2:gateleaf(m,n,c-k0+[.261,-.019,0],.021,1.99)
                if k+start==1 and j==1:
                    information(m,n,a-k0+[.255,.435,0],pi+.23)
            w.add(h,m,n)
    assert min(ds)>1.85 and min(ts)>.88,(min(ds),min(ts))
    print('North Green',len(ds),round(min(ts),3),round(min(ds),3))
    for i,(x,y,a,b,v,ang) in enumerate([
        (-411.57,-418.981,-409.5,-436.4,3.241,81),(-412.355,-426.098,-415.707,-429.524,1.582,70),
        (-482.935,-455.113,-445.475,-439.905,2.72,80),(-501.272,-467.896,-483.566,-465.841,1.973,76),
        (-402.754,-425.037,-383.167,-442.554,2.851,82),(-354.385,-424.032,-371.01,-432.652,2.496,84)]):
        z=sample([x,y],'height')
        h=Facing('Abbey Green review',[x,y,z],0.)
        w.cameras.append(h.view(6700+i,(0.,0.,1.673),(a-x,b-y,v),ang))
    w.p.notes.append(dict(coverage='North Green. Low spear-tipped ironwork, Portland piers and gate leaves. Two public gate positions plus a separate opening for an existing movement line. Access retained, not an as-built model of new visitor construction.',treeCentre_m=round(min(ts),3),routeCentre_m=round(min(ds),3),panels=len(ds)))
