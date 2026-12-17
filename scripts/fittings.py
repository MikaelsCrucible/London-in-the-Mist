"""Place public amenities as resident world-partitioned instance meshes.
Use exact surveyed site overrides before inferring any default part.
"""
from pathlib import Path
import sys,math,collections,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from civic_register import *
import ironwork as iron
from carillon import Module,basis
import terraces as x,streets,paifang
from address_book import A
SOURCE='Public amenities • OSM & street photographs'
SOURCES={
 'K2':'https://www.the-telephone-box.co.uk/kiosks/k2/',
 'Broad Court':['https://historicengland.org.uk/listing/the-list/list-entry/'+str(k)for k in (1291518,1066400,1066401,1291521,1357233)],
 'Letter boxes':'https://lbsg.org/photographs/',
 'Bus flags':'https://content.tfl.gov.uk/buses-bus-stop-graphics-standard-issue02.pdf',
 'Westminster':'https://www.westminster.gov.uk/sites/default/files/media/documents/westminster%E2%80%99s-streets-and-spaces-public-realm-guidance-spd.pdf'}
def pose(r):
    xy=np.asarray(r['site']);ang=r['angle']
    if r['type']=='belt':xy=xy-1.498*np.array([cos(ang),sin(ang)])
    return paifang.world(xy,r['z'],ang)
def kind(r):
    key=r['type']
    return key,r.get('cypher',''),r['node']==FLEET,r.get('link',False)
def batch(a):
    return [mesh for mesh,_ in streets.simple_mesh(a,'Proto',False)]
def build(code):
    st,cypher,fleet,link=code
    original={'K6':23,'K6black':23,'K6blue':23,'bench':14,'rack':22,'lamp':15,'litter':13}
    if st in original:
        ref=pk.anchors[original[st]]
        if st in ('K6black','K6blue'):
            ref=dict(ref,materials=[(BLACK if st=='K6black'else 'Post blue')if s=='Post red'else s for s in ref['materials']])
        return pk.prototype(ref)
    fn={
        'K2festival':lambda:iron.k2(True),'K2':iron.k2,'twin':lambda:iron.mailbox(True,cypher,fleet),
        'pillar':lambda:iron.mailbox(False,cypher,fleet),'bollard':iron.bollard,'steel':lambda:iron.bollard('steel'),
        'red':lambda:iron.bollard('red'),'stone':lambda:iron.bollard('stone'),'swiss':iron.pole,
        'column':lambda:iron.pole('regular'),'pair':iron.reliner,'zone':iron.zone,'belt':lambda:iron.rope(link),
        'bench_m':lambda:iron.stone_bench(True),'bench_s':iron.stone_bench,'hoop':iron.hoop,'stop':iron.bus_flag}
    return batch(fn[st]().block())
BLACK='Tarred iron'
def collision(st,link):
    m=Module();w,d,_,z,_=ENVELOPES[st]
    def box(cx,cy,w,d,h):
        m.box((cx,cy,(h-.124)*.5),(w,d,h+.124),'Granite')
    if st in ('bench','bench_s','bench_m'):
        box(.0,.0,w*1.977,d*1.937,.503)
        if st=='bench':box(0.,.219,w*1.936,.087,.933)
    elif st in ('belt','rack','hoop','zone'):
        if st=='belt':
            # Fine enough to follow a sloping plaza. Include the belt so
            # that a walking capsule cannot pass between its upright posts.
            box(1.498,0.,3.002,.083,.993)
            for x0 in ((2.996,)if link else(.0,2.996)):box(x0,0.,.14,.14,.981)
        else:box(.0,.0,w*1.99,d*1.99,z)
    elif st in ('litter','pillar','lamp','column','swiss','stop','bollard','steel','red'):
        height=min(z,4.156)
        m.band(.0,.0,(height-.131)*.5,min(w,d)*.93,height+.131,'Granite',12)
    else:box(.0,.0,1.918*w,1.948*d,z-.071)
    return obstacle(m.block())
def assign_lamp(r):
    st=r['type']
    if st not in ('swiss','column','lamp'):return
    p=np.asarray(r['site'])
    h=7.525 if st=='swiss'else 5.928 if st=='column'else 4.906
    side=np.array([sin(r['angle']),-cos(r['angle'])]);pp=p+(.584 if st=='column'else .131)*side
    x.lights.append(dict(name='Lamp • '+str(r['node']),kind='POINT',at=pk.xyz([*pp,r['z']+h]),
          forward=[0.,0.,-1.],up=[1.,0.,0.],color=[1.,.777,.576]if st=='lamp'else [1.,.891,.767],
          watts=423. if st=='swiss'else 316.,night=True,radius=11.88 if st=='swiss'else 9.439,
          w=0.,h=0.,cone=67.,track=-1))
def flag_text(rows):
    printed=0
    # Individual two-sided station names grouped per area. Keep the red
    # mast and background as one resident, shared instance model.
    po=np.asarray([pose(r)for r in rows])
    for key,idx in pk.grid(np.floor(po[:,:2]/pk.sector_size('Street')).astype('i')):
        center=po[idx[0],:3].copy()
        m=Module()
        for j in idx:
            row=rows[j]
            if not row['stop']and not row['ref']and not row['services']:continue
            with basis(m,*(po[j,:3]-center),ang=po[j,5]):
                iron.flag_line(m,row['stop'],row['ref'],row['services'])
                printed+=1
        if not m.p:continue
        models=batch(m.block())
        model_group('Stop lettering',paifang.world(center[:2],center[2],.0)[None],models,'Street',SOURCE,'street_items.csv')
    return printed
def sources(w,items):
    pick={row['photo']:row['type'] for row in items if 'photo'in row}
    pick.update({192803951:'K2festival',192948528:'Lisle lanterns',132371782:'Lisle lanterns'})
    for k,kind0 in pick.items():
        source=load(streets.SOURCE/('C%d.json'%k))
        venue={'K2festival':'Broad Court, Bow Street','Lisle lanterns':'Lisle Street','red':'Wardour Street','zone':'Wardour Street','twin':'Pillar box'}
        w.photos.append(dict(site=venue.get(kind0,'Swiss Court'),i=-1,label='C'+str(k),author=source['author'],date=source['date'],
                             url=source['link'],license=source['license'],licenseURL=source['licenseURL']))
def restore(w,light=True):
    data=read(SITES)
    valid=[q for q in data['items']if not q.get('hold')]
    groups=collections.defaultdict(list)
    for q in valid:groups[kind(q)].append(q)
    records=[];stops=[]
    for k,rows in groups.items():
        st,cypher,fleet,link=k
        po=np.asarray([pose(r) for r in rows])
        models=build(k)
        # The original red booth is oversized for most measured pavements.
        if st.startswith('K6'):po[:,6:9]*=np.array([.824,.824,.942])
        title='London • '+st+(' • '+cypher if cypher else '')
        if st=='stop':stops.extend(rows)
        model_group(title,po,models,'Street',SOURCE,'street_items.csv')
        col=collision(st,link)
        walk_group(title,np.column_stack((po[:,:6],np.ones((len(po),3)))),col,SOURCE,'street_items.csv')
        for r in rows:
            if light:assign_lamp(r)
            entries=[r['node'],st,*r['point'],*r['site'],r['z'],r['angle'],r['basis'],r.get('ref',''),r.get('photo',''),
                  r.get('cypher',''),r.get('stop',''),r.get('naptan',''),' '.join(r.get('services',[])),','.join(models),col]
            records.append(entries)
    w.stats['publicStopFlags']=flag_text(stops)
    w.stats['urbanFixtures']=len(valid)
    w.stats['routeNumberBoards']=sum(1 for r in stops if r.get('services'))
    pk.log('Street installations',len(valid),'named stops',w.stats['publicStopFlags'],'with mapped lines',w.stats['routeNumberBoards'])
    with (pk.root/'street_items.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        out=csv.writer(fp)
        out.writerow(['node','class','sourceEast','sourceNorth','east','north','z','angle','provenance','ref','photo','cypher','stop','code','routes','meshes','walk'])
        out.writerows(records)
    pk.write(pk.root/'fittings.json',dict(sources=SOURCES,counts=data['counts'],holds=data['reasons'],basis=data['credit'],remarks=
       'Mapped sites plus photographic details. Orientation and fittings estimated unless a survey tag provided them. Booth colours for Broad Court observed May 2026. Stop codes are not live service information.'),True)
    sources(w,valid)
    lisle_lights(w)

def lisle_lights(w):
    from wardour import lantern,disc
    north=[80063,80057,80050,42856,42909,42684,81982,81977,81973]
    south=[40436,42862,40889]
    F=40432
    origin=p[F];axis=t[F]
    def along(items,d):
        for i in items:
            u=(d-(p[i]-origin)@axis)/(t[i]@axis)
            if .015<u<x.L[i]-.015:
                return i,u,x.pos(i,u,.024)
        raise ValueError(('Unregistered light anchor',d))
    spans=[(5.689,11.169),(34.918,34.876),(38.403,39.387),(41.48,42.583),
        (45.376,44.843),(48.309,47.296),(51.718,50.874),(55.449,54.325),(59.124,58.691),
        (62.633,62.411),(66.076,66.571),(69.829,69.078),(73.576,72.854),(76.942,76.629),
        (80.627,80.563),(84.267,83.678),(87.821,87.432),(91.41,90.412)]
    cobbles=[[],[]];cabinet=[];tethers=[];report=[]
    for j,(a,b)in enumerate(spans):
        i0,u0,v0=along(north,a);i1,u1,v1=along(south,b)
        z0=float(lv.grade(v0)+5.16+6.663+sin(2.14*j)*.336)
        z1=float(lv.grade(v1)+5.16+6.822+cos(j*.56)*.349)
        if not j:z0-=.202;z1+=.291
        a0=np.r_[v0,z0];b0=np.r_[v1,z1]
        cable=Module();mark=paifang.line(cable,np.zeros(3),b0-a0,'Tarred iron')
        for idx,u in [(i0,np.zeros(3)),(i1,b0-a0)]:
            direction=np.r_[n[idx],.0]
            cable.tube(u-.131*direction,u+.089*direction,.018,'Tarred iron',8)
            cable.tube(u-.031*direction,u+.013*direction,.069,'Gunmetal',10)
        cups=15 if j==0 else int(np.linalg.norm(v1-v0)/.602)
        for k in range(cups):
            u=(k+.531)/cups
            if j==0 and (u<.191 or u>.917):continue
            q=mark(u)
            drop=.119+.045*math.sin(j*.131+k*4.213)
            cable.tube(q,q-[0,0,drop],.007,'Old gilt',6)
            xyz=a0+q-np.array([0.,.0,drop+.265])
            angle=atan2(axis[1],axis[0])+.152*sin(k*.393+j)
            xy=xyz[:2]
            cobbles[(k+j)%2].append(paifang.world(xy,xyz[2],angle))
        models=batch(cable.block())
        model_group('Lisle Street suspension',paifang.world(v0,z0,.0)[None],models,'Street',SOURCE,'lisle_lanterns.json')
        report.append(dict(index=j,start=i0,end=i1,u=round(float(u0),4),v=round(float(u1),4),a=a0.tolist(),b=b0.tolist()))
    for j,ts in enumerate(cobbles):
        m=Module()
        lantern(m,0.,0.,0.,.218,'Lantern silk','福'if j==0 else '')
        disc(m,.0,.166,.0,.063,'Lantern gold',.025,13)
        model_group('Lisle Street silk',np.array(ts),batch(m.block()),'Street',SOURCE,'lisle_lanterns.json')
    w.stats['lisleLanterns']=sum(len(r)for r in cobbles)
    pk.write(pk.root/'lisle_lanterns.json',dict(anchors=report,num=w.stats['lisleLanterns'],sources=[192948528,132371782],method='May 2026 appearance. Cross-street span counts and sag estimated from the facade geometry.'),True)
if __name__=='__main__':
    import infill,types
    infill.mount()
    x.gather(T);x.reset(collections.Counter())
    pk.root=Site/'check';pk.root.mkdir(exist_ok=True)
    dummy=types.SimpleNamespace(photos=[],stats=collections.Counter())
    restore(dummy)
    print('Parts',len(pk.all_meshes),'tris',sum(m['triangles']for m in pk.all_meshes.values()),len(pk.indexes),dummy.stats)
