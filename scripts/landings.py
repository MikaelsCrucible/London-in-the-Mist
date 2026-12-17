"""Survey ledger and World Partition packages for the two joined landings."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import terraces as x, pack as pk, streets, paifang, neighbourhoods as n
import quay_patch,lambeth_pier as lp,woods_quay as woods
from address_book import load
CAFE=85232;SAVOY=85271
def register(w):
    quay_patch.activate(w,x,pk)
    def add(i,title,address,ids,note,urls,portals,z,depth,key):
        for k in ids:
            src=load(streets.SOURCE/('C%d.json'%k))
            w.photos.append(dict(site=title,i=i,label='C%d'%k,author=src['author'],date=src['date'],url=src['link'],license=src['license'],licenseURL=src['licenseURL']))
        length=float(x.L[i])
        info=dict(wall=i,wing=int(x.wing[i]),place=title,street=address,start=0.,end=length,base=z,cell=x.pos(i,length*.5,0.).tolist(),
            reason=note,method='Recorded platform and building edges, street photography and public documentation. Tide, height, furniture, materials and interior are an interpretation.',
            osm=key,photos=ids,references=urls,entrances=portals,depth=depth,frontLimit=2.341 if i==CAFE else 3.38,meshes=[],triangles=0,centreline=x.p[i].tolist(),bearing=float(x.angle[i]))
        w.sites.append(info)
        return info
    key='n3186425172'
    w.riverside=add(CAFE,'Riverside Cafe | Lambeth Pier','Albert Embankment',[158259096,156366910,134287628,123705322,130170146,139730773,107513706],
        'Deep blue weatherboard timber pavilion on a pile grid. The measured main doorway is open. Five limestone treads on the walk, a lower floating pier, narrow gallery and blue truss gangway. Structure from earlier photos. Tenant rechecked using the 2026 registers.',
        ['https://ratings.food.gov.uk/business/1972403','https://find-and-update.company-information.service.gov.uk/company/16434496/filing-history','https://www.lambeth.gov.uk/sites/default/files/2022-01/local_heritage_list_10.12.21.pdf#page=7'],[lp.P],lp.LEVEL,9.926,key)
    row=w.unit[key];w.cut_units.add(key)
    door=n.record_door(w,CAFE,lp.P,'door_node','cafe','',0.,'n10998118284')
    door['threshold']=lp.LEVEL
    x.retail_log.append(dict(row,actualDoorSpans=[[2.129,3.229]],z=lp.LEVEL,h=2.21,role='cafe',finish='navy timber',depthBuilt=9.926,inside=[.99,6.884],
                             method='pier stair and cafe, verified shop node',fsa='1972403',evidence=row['evidence']+['dated pier photos','2026 FSA address'],links=row['links']+w.riverside['references']))
    for name in ('shopFrontages','merchantNames','businessEntrances','foodRegister','shopDepth3m','photoPortions','tenancy_'+row['shape']):w.stats[name]+=1
    for u,v,h,p in [(4.91,.712,1.826,287),(2.807,2.592,1.906,314),(2.677,5.621,1.895,227),(3.156,8.216,1.951,183),(4.106,-.491,2.002,93)]:
        x.fixture(CAFE,u,lp.LEVEL+h,-v,'Lambeth Pier',p,4.82,True)
    w.woods=add(SAVOY,'Woods Quay | Victoria Embankment','Victoria Embankment',[183788474],
        'Reception pontoon, covered central deck, brass fasciae, timber forks, low planted roof, dining wing to east and bar to west. Access arrangement based on surveyed edges, set at a fixed reference tide. Detailed mooring, without temporary moored private vessels.',
        ['https://www.woodsquay.co.uk/','https://www.woodsquay.co.uk/wp-content/uploads/2023/06/Woods-Quay-Brochure.pdf#page=9',
         'https://www.woodsquay.co.uk/venues/cormorant-deck/','https://www.riba.org/explore/awards/uk-awards/regional-awards/2022/london/woods-quay/',
         'https://www.silverfleet.co.uk/wp-content/uploads/2026/01/WSF-Sustainability-Brochure-2026.pdf#page=2'],[],woods.BASE,7.136,'w1256346289')
    w.woods['publicApproach']=[*x.pos(SAVOY,53.439,4.412),5.13]
    for u in np.arange(2.349,48.95,4.354):
        for v in (2.311,5.929):x.fixture(SAVOY,u,woods.BASE+2.617,-v,'Woods Quay',168,4.76,True,True)
def supply(w):
    for i,info,mod,title,raw in ((CAFE,w.riverside,lp.pier,'Lambeth Pier','w256618957'),
            (SAVOY,w.woods,woods.reception,'Woods Quay reception','w1256346289'),
            (SAVOY,w.woods,woods.mooring,'Woods Quay mooring','w186177889')):
        geo=mod().block();col=mod(True).block()
        assert set(pk.shaders[int(j)]for j in np.unique(geo['id']))<={'Solid','Fabric','Glass','Sash','Loom'},title
        origin=x.p[i];theta=x.angle[i]
        count=0
        # The 145 m service pontoon straddles the grid. Split it at station
        # bands and place each band at its centre to bound WP and HLOD cost.
        def chunks(block):
            p=block['p'];f=block['f']
            cells=np.floor(p[f,0].mean(1)/38.).astype('i') if mod==woods.mooring else np.zeros(len(f),'i')
            for cell in np.unique(cells):
                ix=np.flatnonzero(cells==cell)
                v=p[f[ix]]
                local=(v.min((0,1))+v.max((0,1)))*.5
                centre=x.pos(i,local[0],-local[1])
                pose=paifang.world(centre,local[2],theta)[None]
                yield pk.choose(block,ix,local),pose
        for part,pose in chunks(geo):
            vis=paifang.component(title,part,pose,'Blocks',raw)
            info['meshes']+=vis;info['triangles']+=len(part['f']);count+=len(part['f'])
        for part,pose in chunks(col):paifang.obstacles(part,pose,title+' | walk',raw)
        w.stats['landingTriangles']+=count
        w.stats['landingCollision']+=len(col['f'])
        pk.log(title,count,'triangles',len(col['f']),'walking faces')
