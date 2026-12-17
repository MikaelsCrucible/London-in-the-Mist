import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Inspected kerb furniture and low irregular ground shapes at tree sockets.
No cut into the navigation surface, with independent collision for the posts."""
from meadow import *
from exterior import *
def dish(i):
    m=Surface()
    rng=Random(542+i);n=63
    k=rng.uniform(-1.,1.);b=rng.uniform(.1,2.4)
    def polar(a,r,z):
        dr=1.+.105*sin(3*a+.3*k)+.061*cos(4*a+b)+.08*sin(7*a+.79)+.033*cos(21*a+.187)
        return (r*cos(a)*dr,r*sin(a)*dr*.906,z)
    # Irregular collar of compressed soil, raised on the old trunk side. Hide lip below path.
    rows=[]
    for r,z in [(1.,-.021),(.897,-.0026),(.83,.008),(.699,.018),(.59,.024),(.537,.028),(.387,.043),(.297,.063),(.19,.084),(.106,.119),(.025,.126)]:
        row=[]
        for j in range(n):
            a=j*tau/n;lift=(.007*cos(8.*a)+.016*sin(5*a+b)+.018*cos(3.*a+2.41))*max(0,1.-r)
            row.append(polar(a,r,z+lift+rng.uniform(-.0043,.0053)))
        rows.append(row)
    weave(m,rows,'Ground • bark')
    for k in range(rng.randint(5,9)):
        a=(k+.17)*2.39996+rng.uniform(-.177,.177)
        last=rng.uniform(.527,.949)
        with m.coat(rng.choice(['4d4235','615141','473a32','473c2d'])):
            spine=[];rad=[]
            for j in range(15):
                u=j/14.;w=u**.851
                r=.083+last*u
                z=.24*((1.-w)**3)+.038-.056*w
                spine.append(polar(a+.24*sin(6.*w+k)*w,r,z))
                rad.append(.004+.077*(1.-u)**1.46)
            thread(m,spine,rad,WHITE,8)
    for j in range(61):
        a=rng.uniform(0,tau);r=rng.uniform(.347,.865)
        x,y,_=polar(a,r,0.)
        z=(1.-r)*.07-.016+rng.uniform(-.008,.007)
        size=rng.uniform(.007,.029)
        with m.coat(rng.choice(['574b3d','453930','706457','63533b','605740'])):
            sphere(m,x,y,z,size,size*.811,size*.612,WHITE,6,4)
    return m
def post(p):
    m=Surface()
    with m.coat('272a29'):
        lathe(m,0,0,[(.146,-.099),(.149,.012),(.151,.073),(.149,.084),(.139,.092),(.136,.136),(.124,.725),(.122,.736),(.118,.739),(.118,.779),(.126,.783),(.129,.808),(.122,.843),(.105,.856),(.095,.859),(.003,.864)],WHITE,36,smooth=True)
        m.band(0,0,.862,.009,.004,WHITE,24)
    with m.coat('3b3e3d'):
        lathe(m,0,0,[(.1185,.743),(.125,.747),(.126,.752),(.12,.758),(.117,.758)],WHITE,32,smooth=True)
        lathe(m,0,0,[(.139,.084),(.146,.087),(.141,.095),(.136,.097)],WHITE,32,smooth=True)
    with m.coat('46453e'):
        lathe(m,0,0,[(.167,-.024),(.167,.002),(.15,.008),(.143,.008)],WHITE,32)
    p.add('Post',m,'Street')
    z=Surface();z.band(0,0,.402,.137,.908,WHITE,12);p.add('PostWalk',z,'Walk')
    # South-west row at Horse Guards Road. Only use mapped features on this edge.
    count=0
    for osm,t,x,y,z,*_ in read(SURF)['bollard']:
        if -567.<x<-540 and 18.<y<90. and t.get('bollard') is None:
            q=transform(Facing(str(osm),(x,y,z),.11))
            if p.fit_all(['Post','PostWalk'],q):count+=1
    return count
def scatter(p):
    rng=Random(7241)
    for i in range(6):p.add('Stem%d'%i,dish(i),'Detail')
    for i in range(3):p.add('Sedge%d'%i,grass(9+i),'Detail')
    for i in range(4):p.add('Crinkle%d'%i,litter(6+i),'Detail')
    t=np.load(HILLS);h=np.load(GRID)['height']+np.load(ROOT/'build/green/rising.npy')
    count=0;chips=0;grassN=0
    for tree in read(ROOT/'build/green/flared.json'):
        if tree['paved']:continue
        a=tree['t'];x=a[1]*.01;y=a[0]*.01;z=tree['top']
        size=float(np.clip((1.11 if tree['yard'] else 1.264)*tree['radius'],.28,1.21))
        col=int(key(x));row=int(key(y))
        yq,xq=np.mgrid[row-2:row+3,col-2:col+3]
        elev=h[yq,xq]
        if np.ptp(elev)>.18:continue
        xy=np.column_stack(((AX[xq]-x).ravel(),(AX[yq]-y).ravel(),np.ones(25)))
        sx,sy,b=np.linalg.lstsq(xy,elev.ravel(),rcond=None)[0]
        z=float(np.clip(b,z-.019,z+.019))
        if np.ptp(elev)>.077:
            size*=.78;z-=.013;sx=np.clip(sx,-.113,.113);sy=np.clip(sy,-.113,.113)
        name='Stem%d'%rng.randrange(6)
        tr=sit(name,x,y,z,rng.uniform(0.,tau),size,.846 if not tree['yard'] else 1.07,(sx,sy))
        if p.fit_all([name],tr):count+=1
        else:continue
        for j in range(17 if tree['yard'] else 8):
            a=j*2.39996323+rng.uniform(-.43,.43)
            r=size*rng.uniform(.53,1.12)
            dx=cos(a)*r;dy=sin(a)*r
            leaf=j%4==0
            name=('Crinkle%d'%rng.randrange(4)) if leaf else ('Sedge%d'%rng.randrange(3))
            scale=rng.uniform(.587,1.04)*min(1.,size/.635)
            dz=max(0.,(.79-r/size)*.059)*size
            tr=sit(name,x+dx,y+dy,z+sx*dx+sy*dy+dz,rng.uniform(0.,tau),scale,1.,(sx,sy))
            if p.fit_all([name],tr):
                if leaf:chips+=1
                else:grassN+=1
    return count,grassN,chips
def main():
    p=Collection('Drift',['https://commons.wikimedia.org/wiki/File:Horse_Guards_Parade_2026-04-22.jpg','https://www.royalparks.org.uk/visit/parks/st-jamess-park/horse-guards-parade','July 2025 Street View 51.505377,-0.12953 heading 99','OpenStreetMap contributors / local survey'])
    pillars=post(p)
    count,g,c=scatter(p)
    p.notes.append(dict(posts=pillars,rootFlares=count,herbs=g,leafClusters=c))
    print(p.notes)
    p.write()
if __name__=='__main__':main()
