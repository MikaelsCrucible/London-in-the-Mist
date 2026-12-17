"""Evidence-led street fronts for the migrated city, generated in a new stage.
The .blend and the user's City_06 package are never write targets.
"""
import sys,collections,math,functools,argparse,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
import terraces as x
import boroughs as b
import whitehall as wh
from rebate import Rebate
from joinery import R,D,np
from mixed_type import cast
from address_book import A,REF,load
SOURCE=R/'data/evidence/review'
def simple_mesh(q,prefix,brute=False):
    # Keep glass in a different mesh so translucent sections do not force
    # the sculpted masonry on the same frontage off Nanite.
    glass=np.isin(q['id'],[pk.groups[k]for k in pk.transparent])
    out=[]
    for kind,rows in [('core',~glass),('glass',glass)]:
        if not np.any(rows):continue
        ids=np.flatnonzero(rows)
        for batch in np.array_split(ids,max(1,math.ceil(len(ids)/147256))):
            cut=pk.choose(q,batch,np.zeros(3))
            out.append((pk.binary(cut,prefix,kind=='core',brute and kind=='core'),kind))
    return out
class Work:
    def __init__(self,dataset=None):
        self.stats=b.counts
        self.infill=bool(dataset)
        self.enable_corners=self.infill
        self.dataset=dataset or A
        self.data=load(self.dataset/'units.json')
        self.Q=load(self.dataset/'subjects.json')
        self.unit={r['id']:r for r in self.data['entries']}
        self.cut=Rebate(x,self.stats)
        self.photos=[];self.sites=[];self.direct=set()
        self.staff=[]
        self.sections=collections.defaultdict(list)
        self.partials=collections.defaultdict(list)
        self.cut_units=set()
        self.large_parts=[]
        self.mirrors=[]
    def mirror(self,i,u,z,w,d=.157):
        xy=x.pos(i,u,d)
        self.mirrors.append([*pk.xyz([xy[0],xy[1],z+1.735]),round(float(x.norm[i,1]),8),round(float(x.norm[i,0]),8),round(float(w)*50,3),int(i)])
    def elevation(self,i,fn,title,depth,height,sources,notes,web,doors,reach=.286,
            bands=None,fixtures=(),blockers=(),osmid='',side='Whitehall',high=True):
        assert i not in self.direct
        self.direct.add(i)
        length=float(x.L[i]);u=length*.5
        z=float(x.grade(i,u))
        self.cut.reserve(i,0.,length,z,height,depth,title,high)
        for left,right,forward in (bands or [(0.,length,reach)]):
            x.stop(i,(left+right)*.5,right-left,z,forward)
        for at,width,distance in blockers:x.stop(i,at,width,z,distance,1.32)
        for key in sources:
            label=('C'+str(key)if type(key)==int else key)
            src=load(SOURCE/(label+'.json'))
            self.photos.append(dict(site=title,i=i,label=label,author=src['author'],date=src['date'],url=src['link'],license=src['license'],licenseURL=src['licenseURL']))
        for dist,lampz,offset,watts,radius in fixtures:
            x.fixture(i,dist,z+lampz,offset,title,watts,radius,True)
        row=dict(wall=i,wing=int(x.wing[i]),place=title,street=side,start=0.,end=length,base=z,cell=x.pos(i,u,0).tolist(),
            reason=notes,method='Dated street photography + survey footprint. Secondary measurements and display fittings estimated.',
            osm=osmid,photos=list(sources),references=list(web),entrances=list(doors),depth=depth,frontLimit=height)
        self.sites.append(row)
        self.sections[i].append((0.,length))
        self.mirror(i,u,z,length)
        for lo in doors:
            x.doors.append(dict(wall=i,at=float(lo),use=title,basis='photo',estimated=True))
        self.large_parts.append((fn,row))
    def custom_meshes(self):
        for fn,info in self.large_parts:
            i=info['wall'];length=info['end']-info['start'];name=info['place'];z=info['base']
            q=fn(length).block()
            tag='shop_openings.json/'+str(i)
            xy=x.pos(i,info['start'],0.)
            pose=np.array([xy[0],xy[1],z,0.,0.,x.angle[i],1.,1.,1.])
            tf=pk.placements(pose[None])[0].tolist()
            grid=tuple(map(int,np.floor(x.pos(i,info['start']+length*.5,0.)/pk.sector_size('Blocks'))))
            assert set(pk.shaders[int(j)]for j in np.unique(q['id']))<={'Solid','Fabric','Glass','Sash','Loom'},name
            mq=simple_mesh(q,'Proto',True)
            visible=(q['id']!=pk.groups['Glass'])&pk.simplifier(q,'Monument')
            proxy=pk.choose(q,np.flatnonzero(visible),np.zeros(3),True)
            proxyid=pk.binary(pk.cluster(proxy,.098),'Proxy',False,False,True)
            info.update(meshes=[a for a,c in mq],farMesh=proxyid,triangles=len(q['f']),centreline=xy.tolist(),bearing=float(x.angle[i]))
            for n,(m,kind)in enumerate(mq):
                pk.add('Blocks',grid,name,m,tf,'Verified frontages',proxyid if n==0 else '',rawid=tag)
            self.stats['individualFacades']+=1
            self.stats['individualTriangles']+=len(q['f'])
            self.stats['photoEntrances']+=len(info['entrances'])
            pk.log(name,info['triangles'],'triangles',len(mq),'meshes')
    def records(self):
        pk.write(pk.root/'photographed.json',dict(sites=self.sites,photos=self.photos),True)
        with (pk.root/'survey_fronts.csv').open('w',encoding='utf-8-sig',newline='')as file:
            out=csv.writer(file)
            out.writerow(['Wall','Title','Depth in m','Observation','Photo ids','Reference links','Evidence for door','Visible thresholds from left in m'])
            for v in self.sites:out.writerow([v['wall'],v['place'],v['depth'],v['reason'],' / '.join(map(str,v['photos'])),' / '.join(v['references']),v['method'],v['entrances']])
def street_audit(w):
    import spring_gardens
    spring_gardens.add_sites(w,x)
    # Front edge of the Silver Cross prism intersected the dormers and
    # buried the stepped ridge. Replace the front with a real roof section.
    w.cut.front_cut[3729]=x.ground[3729]+14.51
    for wall in (3730,3736,2979,2983,4916,4923,3747,3742,3740):
        start,end=0.,x.L[wall]
        if wall in (3736,4923):start=end-6.63
        if wall in (2979,3742):end=9.261
        w.cut.party(wall,start,end,'Resurveyed return at Whitehall')
    w.elevation(3729,wh.silver_cross,'Silver Cross | 25-33 Whitehall',4.854,4.291,[174383687,158711043],
        'Two entrances. Two lower central banks of glazed lights, dark bar fascia, painted end pavilions. Four different upper elevations with Ionic details, paired sashes, canted stone and red terracotta gable.',
        [wh.NH+'1066104','https://www.greeneking.co.uk/pubs/greater-london/silver-cross','https://camra.org.uk/pubs/silver-cross-london-128830','https://www.greeneking.co.uk/pubs/greater-london/silver-cross/menu'],[2.072,13.578],.386,
        fixtures=[(2.01,2.185,-1.142,266,6.2),(7.892,2.626,-1.666,311,7.3),(4.827,2.195,-3.704,386,4.9),(11.057,2.195,-3.714,421,4.9),(13.53,2.268,-1.049,256,6.3),(3.973,2.873,.621,69,5.5),(11.653,2.952,.646,74.,5.5)],osmid='w547522392')
    w.elevation(2978,wh.gift35,'Gift Box Whitehall | 35 Whitehall',4.356,3.267,[174383687,158711043,112182663],
        '35: Gift Box Whitehall on 2025 planning photograph. Earlier Cool Britannia lettering superseded. Postcard spindles, timber street doors and white two-bay elevation with iron balcony rails. Souvenirs representative.',
        ['https://westminster.moderngov.co.uk/documents/s65747/ITEM%202%20-%2035%20WHITEHALL%20LONDON%20SW1A%202BX.pdf#page=4','https://coolbritannia.com/pages/coolbritannia-outlets'],[2.519,5.173],.185,
        blockers=[(.949,.502,.623),(4.004,.504,.653)],fixtures=[(1.666,2.445,-1.293,334,6.5),(4.74,2.633,-1.573,341,6.4),(2.946,2.631,-3.088,521,4.8)],osmid='w547522401')
    w.elevation(4915,wh.old_shades,'The Old Shades | 37 and door 39 Whitehall',5.874,3.961,[112182663,112182675,158711043,122810776],
        'Two distinct thresholds: left pub passage, independent panelled No 39 at right. Gold central plate, two rows of nine leaded lights and lanterns. Tiled bar and geometric stained-glass dome. Fit-out depth estimated.',
        ['https://www.oldshades.co.uk/','https://camra.org.uk/pubs/old-shades-london-128890','https://www.oldshades.co.uk/food-drink/'],[.798,4.125],.325,
        bands=[(.0,.201,.331),(.201,1.38,.024),(1.38,3.506,.395),(3.506,4.816,.118),(4.816,4.988,.329)],
        fixtures=[(1.257,2.09,-1.027,193,5.3),(3.215,2.347,-2.719,331,6.1),(2.359,2.164,-4.142,316,4.3),(.518,3.257,.845,65,5.),(4.434,3.253,.84,65,5.)],blockers=[(3.989,.859,1.263)],osmid='w547522399')
    w.elevation(3741,wh.house41,'Whitehall House | 41 and Caffè Concerto 43',5.332,4.835,[112182674,112182677,122810776,62765648,158711043],
        'The left entrance to 41 and the restaurant at 43 divide at 3.354 m. Central splayed oriel, pierced tower balconies, louvred roof lantern. Red drooping canopy and outdoor seating. Restaurant display estimated.',
        [wh.NH+'1066105','https://www.caffeconcerto.co.uk/locations/united-kingdom/central-london/caffe-concerto-whitehall'],[1.676,7.406],.241,
        fixtures=[(1.713,2.436,-.892,182,5.5),(4.932,2.66,-.828,313,5.2),(7.321,2.676,-1.475,313,5.6),(9.829,2.648,-1.261,313,5.4),(7.498,2.621,1.286,153,6.2),(7.468,2.435,-4.169,394,4.1),(5.242,3.238,-3.242,219,5.2),(9.825,3.238,-3.242,217,5.2)],
        blockers=[(5.074,2.568,1.876),(9.741,2.539,1.76)],osmid='w547522397')
def build(key,region=True):
    assert key in ('streets','riverbank','boroughsB','mayfair','chinatown','avenue','parkland','theatre','southwark','arcade','terrace','oxford','tavern','regent','george','georgian','soho','borough','capital','fitzrovia','greatportland','waterloo','southbank','saville','bank','thameswalk','strand2','victoria','meridian','britannia','portland','voyage')
    dataset=None
    if b.has_infill(key):
        import infill
        dataset=infill.mount()
    b.open_city(key)
    x.gather(dataset);x.reset(b.counts)
    work=Work(dataset)
    import quay_patch
    work.quays=quay_patch.new(key)
    work.swiss=work.quays and key not in ("theatre","southwark")
    work.residences=work.swiss and key!='arcade'
    work.civic=work.residences and key not in ('terrace','oxford')
    work.enable_corners=b.has_infill(key) and key!='avenue'
    work.streetslope=key not in ('streets','riverbank')
    work.survey_hosts=key not in ('streets','riverbank','boroughsB')
    street_audit(work)
    if work.survey_hosts:
        import hosted
        hosted.reconcile(work,x)
    if not region:
        import neighbourhoods
        neighbourhoods.plan(work)
    work.cut.rebuild()
    b.restore(work.cut.make_keep())
    work.custom_meshes()
    if work.survey_hosts:
        import paifang
        paifang.entry(work)
    if work.quays:
        import landings
        landings.supply(work)
    if work.residences:
        import carillon
        carillon.mount(work)
    if work.civic:
        import fittings
        fittings.restore(work)
        import promenade
        promenade.stage(pk.root)
        if key!='tavern':
            import tailor
            tailor.wardrobe(pk.root)
            import paving_bind
            paving_bind.bring(b.counts)
    work.records()
    if not region:
        neighbourhoods.finish(work)
    else:
        x.collisions(x.strips)
        light=pk.root/'Survey/Lights.json'
        rec=pk.read(light);rec['fixtures'].extend(x.lights);pk.write(light,rec)
    light=pk.root/'Survey/Lights.json'
    rec=pk.read(light);rec['displays']=work.mirrors;pk.write(light,rec)
    b.counts['reflectingStreetFronts']=len(work.mirrors)
    b.counts.update(doorSegments=len(x.doors),publicDisplayLights=len(x.lights),frontageCollisionSegments=len(x.strips))
    b.commit()
if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('key')
    arg.add_argument('--all',action='store_true')
    args=arg.parse_args()
    build(args.key,not args.all)
