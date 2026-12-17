import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Close-up ground cover. Generate only on the raised survey surface and keep
the original planting bed and the outside edge free of floating blades."""
from micrograde import *
from streets import Collection,transform
from scipy.ndimage import map_coordinates
def leafmesh(q,tri,uv,tint,wind,norm):
    p=np.array(q,dtype='f').reshape(-1,3)
    n=len(q[0])
    f=(np.arange(len(q))[:,None,None]*n+np.array(tri)[None,:,:]).reshape(-1,3).astype('i')
    norm=np.asarray(norm,'f').reshape(-1,3)
    norm=norm/np.maximum(1.e-6,np.linalg.norm(norm,axis=1,keepdims=True))
    return dict(p=p,f=f,n=np.rint(norm[f]*32767).astype('i2'),
        m=np.full(len(f),(pk.palette['Olive']['id']+.5)/512,'f'),nav=False,
        uv=np.tile(np.array(uv,'f'),(len(q),1))[f],motion=np.array(wind,'f').reshape(-1,2),
        fabric=np.repeat(np.asarray(tint,'f'),n),id=np.full(len(f),pk.groups['Leaf'],'u1'))
def grass(index):
    r=Random(755+index)
    q=[];norm=[];tint=[];wind=[]
    # Compact tufts, fewer long stems on the mown lawn than in the root holes.
    wide=(index<5)
    spots=104 if wide else 8
    tall=(index>=9)
    for i in range(spots):
        a=i*2.3999632+r.uniform(-.42,.42)
        rad=(.473 if wide else .084)*sqrt(i/(spots-1))
        ctr=np.array([cos(a)*rad,sin(a)*rad*.78,-.015])
        base=r.uniform(.14,.83)
        for j in range(r.randint(2,4) if wide else r.randint(3,5)):
            t=r.uniform(0,tau);v=t+r.uniform(-.69,.73)
            lean=np.array([cos(t),sin(t),0.]);axis=np.array([-sin(v),cos(v),0.])
            w=r.uniform(.00161,.00381);l=r.uniform(.034,.081)*(1.149 if tall else .916)
            h=r.uniform(.213,.819)
            foot=ctr+lean*r.uniform(.002,.026)
            mid=foot+lean*(l*h*.228)+[0.,0.,l*.648]
            tip=foot+lean*(l*h)+[0.,0.,l*(1.-.237*h)]
            q.append([foot-w*axis,foot+w*axis,mid-w*.755*axis,mid+w*.755*axis,tip])
            norm.append([lean*.48+[0,0,.85],lean*.58+[0,0,.74],lean*.63+[0,0,.89],lean*.66+[0,0,.76],lean*.37+[0,0,1.]])
            tint.append(125.+min(.96,max(.039,base+r.uniform(-.14,.14))))
            s=r.uniform(.18,.69)
            wind.append([[0,0],[0,0],[.23*s,.16*s],[.23*s,.16*s],[s,.58*s]])
    return leafmesh(q,[[0,2,1],[1,2,3],[2,4,3]],[[-.52,0],[.52,0],[-.39,.64],[.39,.64],[0.,1.]],tint,wind,norm)
def litter(index):
    # The lobed, serrated outline and short petiole are geometry even at shoe height.
    r=Random(83545+index)
    q=[];norm=[];tint=[];wind=[]
    uv=[(0,0),(.46,.16),(.3,.28),(.6,.55),(.29,.537),(.32,.746),(.155,.692),(.014,1.),(-.148,.679),(-.316,.768),(-.316,.535),(-.58,.536),(-.274,.291),(-.44,.145),(0,.446),(-.017,.06),(.016,.06),(-.041,-.37)]
    for j in range(1 if index==0 else r.randint(2,5)):
        a=r.uniform(0,tau);s=r.uniform(.044,.117)
        u=np.array([cos(a),sin(a),0.]);v=np.array([-sin(a),cos(a),0.])
        ctr=np.array([r.uniform(-.191,.191),r.uniform(-.145,.145),.00391+.0009*j])
        q.append([ctr+s*(x*u+y*v)+[0,0,.0058*(1.-2*abs(x))+.01*y*y*y+r.uniform(-.002,.001)] for x,y in uv])
        norm.append([[x*.68,y*.22,1.] for x,y in uv]);tint.append(127.+r.uniform(.03,.942))
        wind.append([[0.,0.]]*len(uv))
    return leafmesh(q,[[14,i,(i+1)%14]for i in range(14)]+[[15,17,16]],uv,tint,wind,norm)
def sit(name,x,y,z,a,scale=1.,up=1.,slope=(0.,0.)):
    t=transform(Facing(name,(x,y,z),a),(scale,scale,scale*up))
    # Turf clumps are small, but a 5% fall can still expose half the roots.
    sx,sy=slope
    if abs(sx)+abs(sy)>.002:
        t[3:7]=(Rotation.from_rotvec([sx,-sy,0.])*Rotation.from_quat(t[3:7])).as_quat().round(7).tolist()
    return t
def grow():
    p=Collection('Meadow',['25 cm ground survey','Cut lawn on soft microrelief. Wind in centimetres, cuttings fixed to the surface.'])
    g=np.load(HILLS);d=np.load(GRID);rng=np.random.default_rng(9240)
    h=d['height']+np.load(ROOT/'build/green/rising.npy')
    ok=g['garden'] & (g['border']>1.1) & (g['limit']<.81)
    r=dist(g['garden'])
    ok&=(maximum_filter(h,3)-minimum_filter(h,3)<.066)
    xforms=[]
    for i in range(11):p.add('Tuft%d'%i,grass(i),'Detail')
    for i in range(5):p.add('Fall%d'%i,litter(i),'Detail')
    for v in [0,1]:
        candidate=ok & ((r>.54) if v==0 else (r<=.54))
        y,x=np.nonzero(candidate);n=len(x)
        pick=rng.random(n)<(.0675 if v==0 else .212)
        x=x[pick];y=y[pick];n=len(x)
        cols=x+rng.uniform(-.43,.43,n);rows=y+rng.uniform(-.43,.43,n)
        z=map_coordinates(h,[rows,cols],order=1)
        sx=(h[y,x+1]-h[y,x-1])*2.;sy=(h[y+1,x]-h[y-1,x])*2.
        a=rng.uniform(0.,tau,n);s=rng.uniform(.696,1.193,n)
        indices=rng.integers(5,11,n) if v else rng.integers(0,5,n)
        for u in range(n):
            name='Tuft%d'%indices[u]
            t=sit(name,BASE+STEP*(cols[u]+.5),BASE+STEP*(rows[u]+.5),z[u],a[u],s[u],1.16 if v else .91,(sx[u],sy[u]))
            p.place(name,t)
        print('tufts',v,n,flush=True)
    # Fallen leaves concentrate under mature crowns. Keep steep surfaces, roads and shop sills clear.
    y,x=np.nonzero((g['penumbra']>.164)&(g['border']>1.2)&(g['limit']<.24)&(maximum_filter(h,3)-minimum_filter(h,3)<.013)&(d['ground']!=MAT.index('Road')))
    u=np.nonzero(rng.random(len(x))<.0168)[0]
    for i in u:
        a=int(x[i]);b=int(y[i]);name='Fall%d'%rng.integers(0,5)
        slope=((h[b,a+1]-h[b,a-1])*2.,(h[b+1,a]-h[b-1,a])*2.)
        p.place(name,sit(name,AX[a],AX[b],h[b,a],rng.uniform(0,tau),rng.uniform(.801,1.08),1.,slope))
    p.notes.append(dict(bladeGroups=sum(len(t)for names in p.groups.values()for t in names.values())-len(u),leafGroups=len(u)))
    p.write()
if __name__=='__main__':grow()
