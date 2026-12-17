import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Change only unlabeled lawn trees whose full branch set stays inside the garden.
Keep the original stem origin and exact wind connection of each leaf socket."""
sys.path.insert(0,str(Path(__file__).resolve().parent))
from streets import Collection
from canopy import cluster,unit
from groundplan import *
from scalpel import StreetBook
import instances
from collections import Counter,defaultdict
REFS=['https://jubileegardens.org.uk/trees-of-jubilee-gardens/','https://www.west8.com/projects/jubilee-gardens/',
'Interpretive planting. The Trust documents the species at park level. Unlabelled individual positions reproduce the original survey, not a claim of individual tree identification.']
# Crown height, spread below waist and near apex, angle of growth in the crown,
# crown lean in two axes, vertical sag, taper stretch and lateral asymmetry.
TYPES={
 1:('Hornbeam',1.136,.761,.524,.141, .79,-.56,-.126,.91,-.054),
 2:('Small-leaved lime',1.123,.978,.655,-.179,-.746,.273,.291,1.,.052),
 3:('English oak',.878,1.073,1.092,.18, .316,-.409,.288,.945,-.065),
 4:('Field maple',.821,.95,.81,-.18,.684,.595,.119,1.,.08),
 5:('Common beech',1.065,.89,.822,.141, -.754,.442,.341,.915,.073)
}
# Silhouettes are folded around a central vein and a downturned tip.
def blade(k):
    edge={
    1:[(-.12,.117),(-.212,.265),(-.267,.427),(-.227,.62),(-.167,.78),(.0,1),(.208,.721),(.269,.49),(.227,.279),(.154,.141)],
    2:[(-.233,-.003),(-.37,.091),(-.429,.282),(-.354,.499),(-.188,.71),(.026,1.),(.274,.61),(.391,.326),(.336,.133),(.235,.026)],
    3:[(-.214,.116),(-.138,.31),(-.312,.434),(-.156,.6),(-.276,.785),(.007,1.),(.238,.741),(.143,.55),(.303,.366),(.094,.26)],
    4:[(-.361,.195),(-.252,.374),(-.53,.628),(-.159,.521),(-.114,.81),(.006,1.),(.204,.559),(.531,.605),(.237,.329),(.344,.152)],
    5:[(-.111,.12),(-.238,.255),(-.314,.4),(-.311,.589),(-.164,.82),(.042,1.),(.219,.744),(.302,.51),(.264,.31),(.153,.148)]
    }[k]
    return np.array([(0.,.02,0.)]+[(x,y,-.153*abs(x))for x,y in edge]+[(0.,.435,.065)],'f')
def curve(P,k):
    x,y,z=P.T
    _,height,shoulder,tip,twist,dx,dy,sag,flat,skew=TYPES[k]
    # Vanish exactly below the crown collar, keeping all ground clearances.
    def ease(a):
        a=np.clip(a,0.,1.)
        return a*a*(3.-2.*a)
    t=ease((z-2.44)*.219)
    u=ease((z-5.83)*.117)
    s=1.+t*(shoulder-1.+(tip-shoulder)*u)
    a=twist*u
    g=t*(.323+.677*u)
    r2=x*x+y*y
    xs=np.cos(a)*x-np.sin(a)*y
    ys=np.sin(a)*x+np.cos(a)*y
    X=xs*s*(1.+skew*t*np.sin(.44*ys)) + dx*g
    Y=ys*s*(1.+t*(flat-1.)+skew*t*np.cos(.67*xs)) + dy*g
    Z=z+np.maximum(z-2.44,0.)*(height-1.) - sag*t*r2*.048
    return np.stack([X,Y,Z],axis=1)
def bent(b,k,extra=False):
    P=b['p'];F=b['f']
    # Cofactor of the deformation acts on the discontinuous per-corner normals.
    a,d,h=[(curve(P+v,k)-curve(P-v,k))*100. for v in np.eye(3,dtype='f')*.005]
    c=np.cross(d,h)
    assert np.all((a*c).sum(1)>.065),k
    co=np.stack((c,np.cross(h,a),np.cross(a,d)),1)
    N=unit(np.einsum('fvi,fvij->fvj',b['n'].astype('f'),co[F]))
    b['n']=np.rint(N*32767).astype('i2')
    b['p']=curve(P,k).astype('f')
    if extra:b['fabric']=np.clip(b['fabric']-101.,.056,.944)+101.+k
    else:b['fabric']=np.full(len(P),70.+k,'f')
    V=b['p'][F]
    good=np.sum(np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0])**2,axis=1)>1.e-20
    if not good.all():b=pk.choose(b,np.where(good)[0],np.zeros(3))
    return b
def build():
    q=StreetBook('greenlane')
    p=Collection('GardenTrees',REFS)
    anchors=defaultdict(list);retire=[];counts=Counter()
    for row in q.raw:
        if row[7]=='Foliage':anchors[tuple(row[-1])].append(row)
    trees=read(STORE/'arbor.json')
    for root in trees:
        t=root['t'];x,y,z=np.array(t[:3])[[1,0,2]]*.01
        if root['species'] or not(130<x<223 and -55<y<91) or sample([x,y])!=7:continue
        if sh.distance(sh.Point([x,y]),domain().boundary)<12.:continue
        k=int(root['name'].split()[1])
        if k==3 and int(root['id'])%2==1:continue
        assert root['profile']=='0'
        rows=anchors[tuple(t)]
        assert len(rows)==3 and sum(rec[6].startswith('Fin_Canopy')for rec in rows)==1
        key=TYPES[k][0]
        if key not in p.shapes:
            p.add(key,bent(pk.prep(pk.fields[f'Platanus {k} • LOD 0'],False),k),'Foliage')
            p.add(key+' flush',bent(cluster(k,0,blade(k)),k,True),'Foliage')
        if not p.fit_all([key,key+' flush'],t):continue
        counts[key]+=1
        retire.extend(dict(actor=rec[6],mesh=rec[10],transform=t,reason='Jubilee Gardens mixed planting, new '+key+' upper canopy, original trunk and anchors')for rec in rows)
    print(counts,len(retire),'components')
    assert len(counts)==5 and len(retire)>=54
    p.notes=['Existing surveyed stems on the four lawns. %d individually sited trees with wind-linked foliage and a five-species planting palette.'%sum(counts.values()),str(dict(counts)),'Unmarked species inferred. Identified London planes and all original trunk collisions remain.']
    p.write()
    instances.attach('GardenTrees',retire)
if __name__=='__main__':build()
