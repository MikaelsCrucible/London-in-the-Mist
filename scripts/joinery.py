"""Metre-scale joinery for the London district pass.
A kit of complete three-dimensional parts. Local +X runs along the cornice, -Y
is outside, +Z is up. All dimensions precede the sole conversion to UE centimetres.
"""
import sys,math,collections,itertools,functools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
import numpy as np
from scipy.spatial import ConvexHull
from math import sin,cos,pi,sqrt
R=pk.R
D=R/'build'/'fabric'
D.mkdir(exist_ok=True)
pal=pk.palette
GLASS=['Window','Office','Reflect','Half blind','Desk','Lit','Curtain','Glints']
DEPTH=[0,1,2,3,4]
def unit(a):
    return a/max(1.e-12,math.sqrt(float(a@a)))
def rotate(a,axis='y'):
    i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[axis]
    r=np.eye(3);r[i,i]=r[j,j]=cos(a);r[i,j]=-sin(a);r[j,i]=sin(a)
    return r
def prism(top):
    v=np.array(list(itertools.product((-1,1),repeat=3)),'f')
    if top:
        v=np.repeat(v,3,axis=0)
        off=v*(1-np.tile(np.eye(3,dtype='f'),(8,1)))
    else:off=np.zeros_like(v)
    h=ConvexHull(v-.139*off)
    f=h.simplices.copy()
    p=v[f]-off[f]*.139
    inv=(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])*p[:,0]).sum(1)<0
    f[inv]=f[inv,::-1]
    return v,off,f
CUBES=[prism(False),prism(True)]
@functools.lru_cache(32)
def profile(steps):
    a=np.arange(steps)*2.*pi/steps
    q=np.column_stack((np.cos(a),np.sin(a)))
    f=[]
    for i in range(steps):
        j=(i+1)%steps
        f.extend([[i,j,steps+j],[i,steps+j,steps+i]])
    for i in range(1,steps-1):f.extend([[0,i+1,i],[steps,i+steps,i+1+steps]])
    return q,np.asarray(f,'i')
class Module:
    def __init__(self):
        self.p=[];self.f=[];self.k=[];self.glass=[];self.used=0
        self.xform=np.eye(3);self.t=np.zeros(3)
        self.uv=[];self.ao=[];self.face=0;self.rooms=[];self.smooth=[]
    def poly(self,pts,face,mat,shade=0.,pane=None,smooth=0):
        m=pal[mat]
        points=np.asarray(pts,'d')@self.xform.T+self.t
        # Tiny collinear ears of outlined lettering can disappear after
        # the engine's float32 position conversion. Reject those triangles
        # before assigning face numbers to the remaining part of the mesh.
        if len(face)>55 and not smooth and pane is None:
            tri=points.astype('f')[face].astype('d')
            ok=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)>1.e-11
            if not np.all(ok):face=face[ok]
            if not len(face):return
        self.p.append(points)
        self.f.append(face+self.used)
        self.k.extend([m['id']]*len(face))
        self.ao.extend([round(255*shade)]*len(face))
        if smooth:self.smooth.append((self.used,self.face,smooth))
        if pane is not None:
            self.rooms.append((self.used,len(pts),pane))
            self.glass.extend(range(self.face,self.face+len(face)))
            self.uv.append((self.face,face))
        self.used+=len(pts);self.face+=len(face)
    def box(self,c,size,mat,b=0.,rot=None,shade=0.):
        v,k,f=CUBES[int(b>0)]
        a=v*(np.asarray(size)*.5)-k*min(b,min(size)*.439)
        self.poly((a@rot.T if rot is not None else a)+c,f,mat,shade)
    def rail(self,x0,x1,y,z,dy,dz,mat,b=0.,shade=0.):
        self.box(((x0+x1)*.5,y,z),(x1-x0,dy,dz),mat,b,shade=shade)
    def panel(self,x,y,z,w,h,mat='Window',room=1):
        # Normal points to the public street. All room UVs run upwards.
        self.poly([(x-w*.5,y,z-h*.5),(x+w*.5,y,z-h*.5),
                   (x+w*.5,y,z+h*.5),(x-w*.5,y,z+h*.5)],
                  np.array([[0,1,2],[0,2,3]],'i'),mat,0,room)
    def tube(self,a,b,r,mat,n=12,r1=None,shade=0.,smooth=True):
        delta=np.asarray(b,'d')-a;axis=unit(delta)
        x=unit(np.cross((0,1,0)if abs(axis[1])<.94 else (0,0,1),axis))
        y=np.cross(axis,x)
        q,f=profile(n)
        p=q@np.stack((x,y))
        self.poly(np.concatenate((a+p*r,b+p*(r if r1 is None else r1))),f,mat,shade,smooth=n if smooth else 0)
    def band(self,x,y,z,r,h,mat,n=12,top=None):
        self.tube((x,y,z-h*.5),(x,y,z+h*.5),r,mat,n,top)
    def arc(self,x,y,z,r,w,a,b,gauge,mat,n=14,sides=7):
        pts=[(x+r*cos(v),y,z+w*sin(v))for v in np.linspace(a,b,n+1)]
        for u,v in zip(pts,pts[1:]):self.tube(u,v,gauge,mat,sides)
    def frame(self,x,y,z,w,h,bar,thick,mat,b=0.,shade=0.):
        for side in [-1,1]:
            self.box((x+side*(w-bar)*.5,y,z),(bar,thick,h),mat,b,shade=shade)
            self.box((x,y,z+side*(h-bar)*.5),(w-2*bar,thick,bar),mat,b,shade=shade)
    def block(self):
        p=np.concatenate(self.p).astype('f')
        f=np.concatenate(self.f).astype('i')
        pts=p[f].astype('d')
        norm=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
        a=np.linalg.norm(norm,axis=1)
        if not np.all(a>1.e-11):raise ValueError(('zero-area',np.min(a),len(pts)))
        norm/=a[:,None];n=np.repeat(norm[:,None],3,axis=1)
        # Split the tube caps from smooth extruded sides.
        for pi0,fi0,sides in self.smooth:
            nx=norm[fi0:fi0+2*sides:2]
            ny=nx+np.roll(nx,1,axis=0)
            ny/=np.maximum(1.e-9,np.linalg.norm(ny,axis=1,keepdims=True))
            n[fi0:fi0+2*sides]=ny[(f[fi0:fi0+2*sides]-pi0)%sides]
        nt=np.rint(n*32767.).astype('i2')
        key=np.asarray(self.k,'i')
        slots=np.zeros(512,'u1')
        for name,v in pal.items():slots[v['id']]=pk.groups[v['shader']]
        ids=slots[key]
        uv=pk.calc_uv(pts,nt);uv[:,:,1]=1-uv[:,:,1]
        m=(key.astype('f')+.5)/512.
        out=dict(p=p,f=f,n=nt,uv=uv,m=m,id=ids,nav=False)
        if self.rooms:
            fabric=np.zeros(len(p),'f')
            for i,c,r in self.rooms:fabric[i:i+c]=r
            ids[self.glass]=pk.groups['Sash']
            pattern=np.array([[0,0],[1,0],[1,1],[0,1]],'f')
            for i,g in self.uv:uv[i:i+len(g)]=pattern[g]
            out['fabric']=fabric
        if any(self.ao):
            out['ao']=np.repeat(np.asarray(self.ao,'u1')[:,None],3,axis=1)
        return out
def anchored(b,x=0.,y=0.,z=0.,sx=1.,sy=1.,sz=1.,room=None,flip=False):
    """Stack complete modules before baking. Keep metre UVs on textured masonry."""
    out=dict(b)
    scale=np.array([-sx if flip else sx,sy,sz],dtype='f')
    out['p']=b['p']*scale+np.array([x,y,z],dtype='f')
    if sx!=1. or sy!=1. or sz!=1. or flip:
        n=b['n'].astype('f')/scale
        n/=np.maximum(.00001,np.linalg.norm(n,axis=2,keepdims=True))
        out['n']=np.rint(n*32767.).astype('i2')
    if room is not None and 'fabric'in b:
        out['fabric']=np.where(b['fabric']>0,room,0.).astype('f')
    if flip:
        for k in ('f','uv','n','ao'):
            if k in out:out[k]=out[k][:,::-1].copy()
    return out

@functools.lru_cache
def casement(style,variant):
    """Fully restore the authored high resolution prototype, retaining every
    triangle, including curtains. Augment it with weather seals, staff beads,
    daylight reveals, meeting rail, flashing, locks, jambs and hood details.
    """
    original=pk.fields[f'Fenestration {style} · {variant} · L0']
    core=pk.prep(original,False)
    points=core['p'][core['f']]
    front=(np.abs(core['m']*512-.5-pal[GLASS[variant]]['id'])<.001)&(core['n'][:,0,1]<-32600)
    # Distinguish the original large double-glazing front from small fins of
    # the same material. Each pane has its own normalization, even on L0.
    front&=np.ptp(points[:,:,2],axis=1)>2.
    assert front.sum()==2
    pos=points[front][:,:,[0,2]]
    core['uv'][front]=(pos-np.min(pos,axis=(0,1)))/np.ptp(pos,axis=(0,1))
    core['id'][front]=pk.groups['Sash']
    core['fabric']=np.zeros(len(core['p']),'f')
    core['fabric'][core['f'][front]]=1+8*style+variant
    m=Module();box=m.box
    if style in (0,1,4):
        paint=['Stone sash','Cill white',None,None,'Cill white'][style]
        wood=['Cill white','Old oak',None,None,'Stone sash'][style]
        # Inner recessed rebate and slim weather lip.
        m.frame(0,-.207,0,1.597,2.22,.052,.063,wood,.006,.29)
        m.frame(0,-.25,0,1.641,2.27,.035,.039,paint,.007)
        m.frame(0,-.294,0,1.805,2.427,.038,.028,'Reveals',.006)
        for s in (-1,1):
            box((s*.754,-.213,.56),(.043,.058,1.093),paint,.005)
            box((s*.756,-.229,-.56),(.047,.075,1.053),paint,.005)
            box((s*.866,-.295,.005),(.031,.028,2.231),paint,.005)
            box((s*.988,-.387,-1.248),(.042,.216,.154),'Reveals',.009)
            box((s*.913,-.16,-1.321),(.146,.228,.095),'Reveals',.015,shade=.32)
            # Brass lifts just above the cill.
            box((s*.364,-.261,-1.061),(.146,.022,.036),'Bronze',.005)
            m.tube((s*.364-.06,-.284,-1.05),(s*.364+.06,-.284,-1.05),.0082,'Old gilt',8)
            for dx in (-.051,.051):
                m.tube((s*.364+dx,-.258,-1.05),(s*.364+dx,-.284,-1.05),.0081,'Bronze',7)
            # Counterweight stops and narrow muntins.
            box((s*.381,-.212,0),(.022,.045,2.171),paint,.004)
            box((s*.781,-.256,.244),(.018,.026,.56),'Reveals',.003)
        box((0,-.241,0),(.031,.041,2.214),paint,.006)
        box((0,-.269,-1.073),(1.524,.043,.076),paint,.005)
        box((0,-.267,-1.12),(1.587,.082,.029),wood,.005)
        for j in (-.37,.37):box((0,-.238,j),(1.584,.042,.038),paint,.005)
        box((0,-.255,.351),(1.485,.032,.025),wood,.005)
        box((.072,-.263,.378),(.091,.022,.047),'Bronze',.004)
        m.tube((.063,-.263,.38),(.063,-.302,.38),.016,'Old gilt',10)
        box((.093,-.302,.38),(.086,.014,.013),'Bronze',.004)
        # Run-off and drip undercut, with a shallow fall towards the street.
        box((0,-.402,-1.156),(2.067,.232,.03),'Stone sash',.004,rotate(.062,'x'))
        box((0,-.519,-1.183),(2.103,.016,.043),'Reveals',.005)
        box((0,-.49,-1.315),(1.984,.021,.016),'Bronze',.003,shade=.35)
        if style==0:
            for s in (-1,1):
                box((.98*s,-.345,0),(.097,.032,2.728),'Dressed',.006)
                box((.994*s,-.371,1.125),(.228,.124,.149),'Dressed',.016)
                box((.99*s,-.364,-1.086),(.216,.117,.119),'Dressed',.011)
            for j in range(-7,8):
                box((j*.146,-.449,1.375),(.084,.062,.097),'Reveals',.006)
            box((0,-.411,1.495),(2.531,.143,.048),'Stone sash',.008)
            box((0,-.411,1.288),(2.473,.092,.054),'Reveals',.008)
        if style==1:
            # Individually tilted gauged bricks of a shallow jack arch.
            for k in range(-6,7):
                box((k*.145,-.111,1.331),(.139,.258,.188),'Brick red' if k%3 else 'Stock',.008,rotate(k*.013))
            box((0,-.171,1.207),(1.945,.131,.046),'Reveals',.006)
        if style==4:
            for j in range(13):
                a=(j+.5)*pi/13.
                rot=rotate(math.atan2(.56*cos(a),1.047*sin(a)))
                d=.268 if j==6 else .213
                box((1.037*cos(a),-.288,1.229+.49*sin(a)),(.23*sqrt(sin(a)**2+.27*cos(a)**2),.132,d),'Dressed' if j==6 else 'Stone',.009,rot)
            m.arc(0,-.321,1.222,1.055,.543,.02,pi-.02,.023,'Stone sash',18,7)
    else:
        # Thermally broken curtain-wall modules rest on a metal sill pan.
        m.frame(.002,-.204,.003,1.625,2.346,.033,.038,'Tarred iron',.004,.47)
        m.frame(.001,-.236,.003,1.664,2.383,.021,.077,'Steel',.005)
        box((.812,-.237,0),(.027,.155,2.37),'Rail',.004)
        box((.005,-.274,0),(.031,.066,2.39),'Nickel',.005)
        box((.002,-.277,.496),(1.67,.055,.026),'Tarred iron',.003)
        box((0,-.277,1.157),(1.665,.061,.042),'Steel',.005)
        for u in [-.762,-.372,.41,.748]:
            for z in [-1.151,.547,1.158]:
                m.tube((u,-.289,z),(u,-.313,z),.012,'Nickel' if z!=.547 else 'Rail',8)
        box((0,-.336,-1.098),(1.678,.124,.025),'Zinc',.004,rotate(.079,'x'))
        box((0,-.392,-1.137),(1.677,.024,.063),'Rail',.005)
        box((0,-.37,-1.17),(1.676,.033,.015),'Nickel',.003)
        for s in (-1,1):
            box((s*.396,-.204,.834),(.746,.033,.018),'Steel',.004)
            for j in (0,1,2):
                box((s*.396,-.223,.946+j*.056),(.736,.047,.016),'Rail',.003,rotate(.32,'x'))
        if style==3:
            box((-.802,-.478,.002),(.113,.032,2.39),'Dressed',.009)
            for z in (-.926,0,.928):
                box((-.801,-.487,z),(.154,.016,.018),'Reveals',.002)
    return pk.union([core,m.block()])

def hash32(x):
    x=((int(x)^0x9E3779B9)*0x85EBCA6B)&0xFFFFFFFF
    x=((x^(x>>13))*0xC2B2AE35)&0xFFFFFFFF
    return x^(x>>16)
