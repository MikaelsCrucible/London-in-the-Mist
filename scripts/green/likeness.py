import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Landmarks on the existing local actor. Units are metres, forward +X."""
from exterior import *
from functools import lru_cache
import pack as pk
@lru_cache(1)
def scan():
    av=next(a for a in pk.objs if a.get('track',-1)>=0 and a['layer'].split()[0]=='75' and pk.assets[a['geometry']]['shapes'] and 'man-in-winter-coat' in a['materials'][0])
    b=pk.prep(av,False)
    return pk.choose(b,np.flatnonzero(b['p'][b['f'],2].max(1)>1.57),np.zeros(3))
class Profile:
    def __init__(self,axis=0,fwd=True):
        b=scan()
        v=b['p'][b['f']].astype('d');q=v[:,:,[1-axis,2] if axis!=2 else [0,1]]
        inv=np.ones((len(q),3,3));inv[:,:,:2]=q
        ok=(np.abs(np.linalg.det(inv))>1.e-12)
        self.inv=np.linalg.inv(inv[ok]);self.hit=v[ok,:,axis];self.uv=b['uv'][ok]
        self.mul=1 if fwd else -1
        self.tex=np.memmap(ROOT/'build/textures/T_Crowd_AR.bin','u1','r',shape=(8192,8192,4))
    def sample(self,y,z):
        a=np.array([y,z,1.])@self.inv
        i=np.flatnonzero(a.min(1)>=-1.e-8)
        if not len(i):return None,None
        x=(self.hit[i]*a[i]).sum(1)
        idx=np.argmax(x*self.mul);j=i[idx]
        uv=a[j]@self.uv[j]
        iq=np.floor(2048*(np.array([0.,1.])+.015625+(uv%1.)*.96875)).astype('i')
        return x[idx],self.tex[iq[1],iq[0],:3][::-1]
    def bound(self,y,z):
        x,_=self.sample(y,z)
        if x is None:raise ValueError((y,z))
        return x
from wardrobe import *
from functools import cached_property
def raw_head(m):
    # Separate the photographed head along the jaw, preserving the face, ears and its own authored UVs.
    b=scan()
    p=b['p'].astype('d');t=b['f'];uv=b['uv'];n=b['n'].astype('d')/32767
    d=p[:,2]-1.656+.070*soft((p[:,0]-.031)/.109)
    clips=[];seams=[]
    for j in np.flatnonzero((d[t].max(1)>.0)):
        face=[];bridge=[]
        for i in range(3):
            a=t[j,i];b=t[j,(i+1)%3]
            if d[a]>=0:face.append((p[a],n[j,i],uv[j,i]))
            if (d[a]>=0)!=(d[b]>=0):
                w=d[a]/(d[a]-d[b])
                v=p[a]+(p[b]-p[a])*w
                face.append((v,n[j,i]*(1-w)+n[j,(i+1)%3]*w,uv[j,i]*(1-w)+uv[j,(i+1)%3]*w))
                bridge.append((v,d[a]>=0))
        for i in range(1,len(face)-1):clips.append((face[0],face[i],face[i+1]))
        if len(bridge)==2:
            if bridge[0][1]:seams.append((bridge[0][0],bridge[1][0]))
            else:seams.append((bridge[1][0],bridge[0][0]))
    orig=np.array([[q[0] for q in f]for f in clips])
    ns=np.array([[q[1] for q in f]for f in clips])
    tex=np.array([[q[2]for q in f] for f in clips])
    # Curvature-aware subdivision, retaining independent photo coordinates at every UV seam.
    verts,fi=np.unique(np.rint(orig.reshape(-1,3)*1.e7),axis=0,return_inverse=True)
    verts/=1.e7;fi=fi.reshape(-1,3)
    def normals(p,faces):
        f=p[faces];v=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])
        v/=np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1.e-15)
        n=np.zeros_like(p)
        for k in range(3):np.add.at(n,faces[:,k],v)
        return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1.e-15)
    n=normals(verts,fi)
    edges=np.stack([fi,np.roll(fi,-1,axis=1)],axis=-1)
    e,u=np.unique(np.sort(edges.reshape(-1,2),axis=1),axis=0,return_inverse=True)
    w=u.reshape(-1,3)+len(verts)
    mid=verts[e].mean(1)
    delta=verts[e]-mid[:,None,:]
    shape=(((n[e]*delta).sum(-1,keepdims=True))*n[e]).mean(1)
    mid+=np.clip(shape*.488,-.00132,.00132)
    verts=np.concatenate([verts,mid])
    tri=np.array([[0,3,5],[3,1,4],[5,4,2],[3,4,5]])
    fc=np.concatenate([fi,w],axis=1)[:,tri].reshape(-1,3)
    tex=np.concatenate([tex,(tex+np.roll(tex,-1,axis=1))*.5],axis=1)[:,tri].reshape(-1,3,2)
    ok=np.linalg.norm(np.cross(verts[fc[:,1]]-verts[fc[:,0]],verts[fc[:,2]]-verts[fc[:,0]]),axis=1)>1.1e-10
    fc=fc[ok];tex=tex[ok]
    n=normals(verts,fc)
    # Under-chin return into the roll neck. The old winter scarf ends at the cut, not in the new garment.
    def blend(q,w):
        a=atan2(q[1],q[0]-.062)
        t=np.array([.046+.064*cos(a),.064*sin(a),1.514])
        f=soft(min(1.,w*1.567))
        front=max(0.,cos(a))
        t1=q*(1.-f)+t*f
        # Taper through the throat. A continuous return goes inside the
        # jumper, leaving no intersecting horizontal cylinder at the nape.
        t1[2]=q[2]*(1.-w)+t[2]*w-.0098*front*sin(pi*w)
        t1[0]+=.0031*cos(a)*sin(pi*w)
        return t1
    for a,b in seams:
        if np.linalg.norm(a-b)<.00001:continue
        grid=[[blend(a,w),blend(b,w)]for w in [1.,.82,.652,.504,.366,.27,.163,.084,.035,.0]]
        normal=np.cross(grid[0][1]-grid[0][0],a-grid[0][0])
        inward=np.dot(normal,[(a[0]+b[0])*.5-.059,(a[1]+b[1])*.5,0.])<0
        weave(m,grid,SKIN,False,inward)
    return dict(p=verts.astype('f'),f=fc.astype('i'),id=np.full(len(fc),pk.groups['Avatar'],'u1'),m=np.full(len(fc),80.5/512,'f'),uv=tex.astype('f'),n=np.rint(n[fc]*32767).astype('<i2'),nav=False)
def features(m):
    # Match each eye to the shallow, asymmetric socket in the source. The iris is partly under the upper lid.
    r=Random(31197)
    face=Profile()
    def xat(y,z,gap=0.):
        return np.array([face.bound(y,z)+gap,y,z])
    for s in [-1,1]:
        cy=.0321*s+.0008;cz=1.7053+.00052*s
        def eye(u,t,d=0.):
            h=max(.005,1.-u*u)**.703
            y=cy+.0135*u
            z=cz+.00097*s*u+h*(-.00364+t*.00829)
            return xat(y,z,.00097+h*(.0019+.00073*sin(pi*t))+d)
        u=np.linspace(-.999,.999,23)
        weave(m,[[eye(a,t)for a in u]for t in np.linspace(0.,1.,6)],SCLERA,False)
        for t in [0.,1.]:
            # Top and bottom lid with a separate, tapered edge.
            path=[eye(a,t,.00018) for a in u]
            rad=np.maximum(.00025,(1.-u*u)**.48*(.00129 if t else .00103))
            thread(m,path,rad,LID,7)
            if t:
                thread(m,[v+[.00069,0.,-.00059] for v in path],rad*.461,BROW,5)
                thread(m,[xat(cy+.0127*a,cz+.003+.00481*(1.-a*a),.00061)for a in u],rad*.297,MOUTH,5)
        for scale,material in [(1.,PUPIL),(.888,IRIS),(.422,PUPIL)]:
            seg=[]
            for v in np.linspace(-1.,1.,11):
                t=.568+v*.445*scale
                w=max(.003,1.-v*v)**.499*.355*scale
                seg.append([eye(a,t,.00034+.00033*(1.-scale))for a in np.linspace(-w,w,11)])
            weave(m,seg,material,False)
        pearl(m,eye(-.151,.812,.00114),(.00049,.00065,.00052),HIGHLIGHT,7,4)
        # Individual brow groups radiate from the medial head towards the temple.
        for j in range(25):
            f=j/25.
            y=.013+.0389*f;z=1.7205+.0057*sin(pi*f)-.0033*f+r.uniform(-.001,.001)
            a=[]
            for q in [0.,.33,.67,1.]:
                a.append(xat(s*(y+q*(.0036+.003*f)),z+q*.0054*(.94-f*1.47)+.00143*sin(pi*q),.00132))
            thread(m,a,[.00027,.00061,.00049,.00014],BROW if j%3 else HAIR,5)
        # Recesses follow the underside of each nostril. Shading is deliberately softer than the brow.
        thread(m,[xat(s*(.004+.009*u),1.6591+.00191*sin(pi*u)+.00181*u,.00057)for u in np.linspace(0,1,11)],.00088,NOSTRIL,6)
        for i in range(3):
            u=np.linspace(0,1,10)
            thread(m,[xat(s*(.0445+v*.0103),1.706+.0026*i-(.0031-.0022*i)*v,.0003)for v in u],.00022,LID,4)
    path=np.linspace(-1.,1.,41)
    thread(m,[xat(.0258*q,1.63527+.00171*abs(q)-.0017*cos(q*4.6)+.00052*q,.00103)for q in path],.00046+.00064*(1-path**2),MOUTH,6)
    path=np.linspace(-1.,1.,23)
    thread(m,[xat(.0186*q,1.6279+.00177*q*q,.00076)for q in path],.00044,LID,6)
def comb(m):
    r=Random(4240)
    # Tapered, low-profile locks follow the head scan in three projections. No flat alpha cards.
    top=Profile(2);back=Profile(0,False);front=Profile()
    def tuft(path,width,depth,dye):
        v=np.array(path)
        if len(v)<4:return
        tangent=np.gradient(v,axis=0)
        tangent/=np.maximum(np.linalg.norm(tangent,axis=1,keepdims=True),1.e-9)
        n=(v-[.063,0,1.731])*[1.,1.51,1.05]
        n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1.e-9)
        u=np.cross(n,tangent)
        u/=np.maximum(np.linalg.norm(u,axis=1,keepdims=True),1.e-9)
        t=np.linspace(0,pi,len(v))[:,None]
        w=(.064+.936*np.sin(t)**.741)*width
        c=v+n*(depth*(.19+np.sin(t)*.81))
        rows=np.stack([c-u*w,c+n*w*.66,c+u*w],axis=1)
        weave(m,rows,dye,False,True)
    def tint():
        return r.choices([HAIR,STRAND,BROW],[.601,.284,.115])[0]
    # Swept short crown with an off-centre part. Overlapping groups break the silhouette at the forehead.
    for j in range(98):
        y0=r.uniform(-.058,.054)
        frontx=.162-.022*(abs(y0)/.054)**2+r.uniform(-.007,.002)
        path=[]
        z=r.uniform(.0013,.0056)
        shift=r.uniform(.005,.019)
        x1=r.uniform(-.006,.038)
        for t in np.linspace(0,1,13):
            x=frontx*(1.-t)+x1*t
            y=y0*(1-.22*t)+shift*sin(t*pi)*(-1 if y0<-.029 else 1)
            v=top.sample(x,y)[0]
            if not v or v<1.749:continue
            path.append([x,y,v+z*sin(pi*t)+.0031*sin(t*tau)*(.6+abs(y))])
        tuft(path,r.uniform(.00114,.00315),r.uniform(.00064,.0038),tint())
    # Fine pieces along the hairline, including the short transition into the sideburn.
    for i in range(53):
        y0=-.051+i*.00199+r.uniform(-.0006,.0006)
        direction=-1 if y0<-.03 else 1
        low=1.774-.006*(y0/.055)**2+r.uniform(-.003,.001)
        path=[]
        dx=r.uniform(.005,.017)
        for tt in np.linspace(0.,1.,8):
            y=y0*(1.-tt*.233)+direction*dx*tt
            zz=low+.033*tt
            x=front.sample(y,zz)[0]
            if x is None:continue
            path.append([x+.0021*sin(pi*tt),y,zz])
        tuft(path,r.uniform(.00072,.00169),r.uniform(.00067,.00167),tint())
    for s in [-1,1]:
        side=Profile(1,s>0)
        for i in range(68):
            f=i/67.
            x0=.124-.04*f+r.uniform(-.006,.005)
            z0=1.713+.066*f+r.uniform(-.004,.003)
            x1=.006+.078*(1.-f)**4+r.uniform(-.011,.013)
            z1=1.678+.06*f+r.uniform(-.007,.006)
            path=[]
            for u in np.linspace(0.,1.,9):
                x=x0*(1.-u)+x1*u
                z=z0*(1.-u)+z1*u+.011*sin(u*pi)
                if x<.09:z=max(z,1.714-.017*soft((.045-x)/.04))
                y=side.sample(x,z)[0]
                if y is None:continue
                path.append([x,y,z])
            tuft(path,r.uniform(.00097,.00226),r.uniform(.00068,.00259),tint())
        for i in range(8):
            x=.086+.0025*i
            pts=[]
            for t in np.linspace(0.,1.,7):
                z=1.72-.040*t+.0024*cos(i)
                u=x-.004*t+.00086*sin(i+t)
                y=side.sample(u,z)[0]
                if y is not None:pts.append([u,y,z])
            tuft(pts,r.uniform(.0006,.00137),.00134,tint())
        # A narrow helix inside the original ear contour.
        ear=[]
        for x,z in [(.079,1.686),(.069,1.694),(.058,1.693),(.052,1.683),(.052,1.672),(.061,1.662),(.067,1.663)]:
            y=side.bound(x,z)
            ear.append((x,y+.00083*s,z))
        line(m,ear,[.0007,.0014,.0021,.0022,.002,.0018,.00067],LID,6)
    for j in range(106):
        y0=r.uniform(-.063,.063)
        dz=(abs(y0)/.065)**2
        bottom=1.654+.032*dz+r.uniform(.0,.011)
        z0=1.802-.038*dz+r.uniform(-.007,.014)
        sweep=r.uniform(-.013,.008)
        path=[]
        for t in np.linspace(0.,1.,11):
            y=y0*(.921+.13*sin(t*pi))+sweep*sin(t*pi)
            z=z0*(1.-t)+bottom*t
            x=back.sample(y,z)[0]
            if x is not None and x<.06:path.append([x,y,z])
        tuft(path,r.uniform(.00066,.00282),r.uniform(.00065,.00286),tint())
def identity(m):
    with m.rig(HEAD):
        b=raw_head(m);features(m);comb(m)
        # The scanned jaw now continues to a closed loop inside the collar.
    return b
