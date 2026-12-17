"""As-built survey placements for local street furniture. No grid/random
street seeding. Retain source id, position, projection and every rejection.
Most bearings are inferred from the nearest mapped kerb, pavement or road.
"""
import sys,csv,re,math,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from public_sites import *
from address_book import D
from math import atan2,pi,cos,sin
BROAD=(452485149,452485169,452485170,452485173,452485174)
W1=(466926227,565470142)
FLEET=414630758
GATE=10544188927
SITES=Site/'street_items.json'
LAMP='lamp'
# Specs are oriented envelopes in metres, corrected for the base of the model.
# half width, half depth, contact z over ground, head, minimum free shoulder
ENVELOPES={
  'K2':(.492,.499,.019,2.76,.42),'K2festival':(.493,.492,.018,2.76,.432),
  'K6':(.476,.479,.011,2.594,.401),'K6black':(.476,.479,.011,2.594,.401),'K6blue':(.476,.479,.011,2.594,.401),
  'twin':(.458,.288,.021,1.497,.34),'pillar':(.296,.299,.019,1.497,.33),
  'bench':(.961,.283,.003,.966,.437),'bench_m':(.914,.236,.016,.76,.424),'bench_s':(.917,.236,.012,.52,.424),
  'litter':(.302,.302,-.003,1.05,.289),'pair':(.53,.28,.01,1.1,.381),
  'lamp':(.166,.166,-.007,5.8,.27),'column':(.121,.121,.01,6.181,.27),'swiss':(.131,.131,.015,8.65,.273),
  'rack':(.049,.443,-.009,.841,.324),'hoop':(.343,.062,.019,.974,.31),
  'stop':(.138,.138,.012,3.725,.295),'bollard':(.103,.103,.008,.98,.348),'steel':(.112,.112,.016,.96,.348),
  'red':(.109,.109,.017,.953,.311),'stone':(.164,.164,.028,.72,.323),'zone':(.317,.062,.023,4.03,.366),
  'belt':(1.498,.068,-.014,1.04,.438)}
# Old authored occurrences have priority within the ground area.
EXIST={'K2':([23],1.014),'K6':([23],1.013),'lamp':([8,15,16],3.752),'litter':([13],1.405),'stop':([24],3.477),'rack':([22],1.44),'bench':([14],1.892),'signal':([26,27],2.14)}
F=np.load(T/'frontages.npz')
p,n,t=F['p'],F['norm'],F['t']
class Align:
    def __init__(self,ways,tags):
        items=[]
        for k,a,u in ways:
            road=a.get('highway','')
            if road not in tags or a.get('tunnel') in ('yes','building_passage') or a.get('area')=='yes':continue
            v=np.asarray(u)
            if len(v)<2:continue
            delta=v[1:]-v[:-1];keep=np.linalg.norm(delta,axis=1)>.06
            if keep.any():items.append(np.stack([v[:-1][keep],v[1:][keep]],1))
        self.segs=np.concatenate(items)
        self.tree=sh.STRtree(sh.linestrings(self.segs))
    def bearing(self,xy):
        h,dist=self.tree.query_nearest(sh.points(xy),return_distance=True,all_matches=False)
        assert np.array_equal(h[0],np.arange(len(xy)))
        a,b=np.split(self.segs[h[1]],2,1)
        a=a[:,0,:];b=b[:,0,:];u=b-a
        u/=np.linalg.norm(u,axis=1,keepdims=True)
        c=np.column_stack([u[:,1],-u[:,0]])
        side=np.sum((a-xy)*c,1)
        ang=np.arctan2(u[:,1],u[:,0])+np.where(side>0.,.0,pi)
        return ang,dist
def classify(k,t,post):
    a=t.get('amenity','');h=t.get('highway','');b=t.get('barrier','');mat=t.get('material','')
    if t.get('indoor')=='yes' or t.get('access')in ('private','no','customers') or t.get('tunnel')=='yes' or (t.get('level','0')not in ('0','0.0','G','ground')):return
    if k in BROAD:return 'K2festival'
    if t.get('man_made')=='telephone_box' or a=='telephone':
        tip=t.get('booth')
        if tip=='K2':return 'K2'
        if tip=='K6':
            return {'black':'K6black','blue':'K6blue'}.get(t.get('colour'),'K6')
        return
    if a=='post_box':
        if t.get('post_box:type')!='pillar' or t.get('colour','red')!='red':return
        tip=t.get('post_box:design','')
        if tip=='type_c' or t.get('post_box:apertures')=='2':return 'twin'
        if tip in ('type_a','type_b',''):return 'pillar'
    if h=='bus_stop':return 'stop'
    if a=='bench':
        return 'bench_s'if mat in ('concrete','stone')else 'bench_m'if mat=='metal' else 'bench'
    if a=='waste_basket':return 'litter'
    if b=='bollard':
        if k==GATE:return 'red'
        if t.get('bollard')in ('foldable','flexible') or mat=='wood':return
        if mat in ('stone','concrete'):return 'stone'
        return 'steel'if t.get('bollard')in ('rising','removable')else 'bollard'
    if h=='street_lamp':return LAMP
    if a=='bicycle_parking'and t.get('covered','no')!='yes':
        if t.get('bicycle_parking')=='stands':return 'rack'
        if t.get('bicycle_parking')=='post_hoop':return 'hoop'
def candidates():
    ox=load(A/'public_realm.json');rich=load(A/'kiosks_and_post.json')
    tags={k:[v,e,b] for k,v,e,b in ox['node']}
    for k,v in rich.items():tags[int(k)]=v
    out=[];priority={'K2festival':0,'twin':3,'K2':2,'K6':2,'K6black':2,'K6blue':2,'stop':4,'pillar':5,'lamp':6,'bench':7,'litter':8,'rack':9}
    for k,(a,e,y) in tags.items():
        if not (abs(e)<2180 and -2180<y<1660):continue
        tip=classify(k,a,rich)
        if tip is None:continue
        row=dict(node=k,point=[e,y],site=[e,y],type=tip,rank=priority.get(tip,8),basis='mapped')
        if tip in ('K2festival','K2','K6','K6black','K6blue'):row['model']=a.get('booth')
        if tip in ('twin','pillar'):
            row['cypher']=a.get('royal_cypher','no').split(';')[0]
            row['ref']=a.get('ref','')
            if k in W1:row['photo']=192815370 if k==W1[0]else 141589631;row['rank']=1
            if k==FLEET:row['photo']=198425387;row['rank']=1
        if tip=='stop':
            row['stop']=a.get('name','')
            row['naptan']=a.get('naptan:AtcoCode','')
            row['ref']=a.get('local_ref','')
            row['shelter']=a.get('shelter','')
        if tip=='bench'and a.get('direction','').isnumeric():row['angle']=pi-int(a['direction'])*pi/180
        if tip=='K2festival':
            # OSM is 0.2-0.55m beyond the simplified building line at 28 Bow
            # Street. Project perpendicular to the actual as-built UE frontage.
            i=32246;u=float((np.array([e,y])-p[i])@t[i])
            offsets=[.037,-.187,-.085,.0,.0]
            u+=offsets[BROAD.index(k)]
            a0=p[i]+t[i]*u+n[i]*1.117
            row.update(site=a0.tolist(),angle=float(atan2(t[i,1],t[i,0])),photo=192803950,basis='group aligned to wall 32246')
        if k==GATE:row.update(photo=192948505,rank=0)
        out.append(row)
    def local(i,u,d,style,angle,photo):
        a0=p[i]+t[i]*u+n[i]*d
        out.append(dict(node=0,point=a0.tolist(),site=a0.tolist(),type=style,rank=-1,basis='observed, position estimated',photo=photo,
                angle=float(atan2(t[i,1],t[i,0])+angle),wall=i,u=u,d=d))
    local(40432,15.691,2.336,'swiss',0.,192948258)
    local(40432,3.24,2.348,'swiss',0.,192948258)
    local(40432,19.873,2.488,'pair',-.061,192948258)
    local(40432,18.194,1.614,'belt',0.,192948258)
    local(40432,21.190,1.614,'belt',0.,192948258)
    local(40818,24.854,5.612,'red',-pi*.5,192948505)
    local(40818,24.853,9.64,'red',-pi*.5,192948505)
    local(40818,26.495,10.761,'zone',-pi*.5,192948505)
    out.sort(key=lambda row:(row['rank'],row['node']))
    return out,ox

def envelope_vectors(yaw):
    return np.stack((np.cos(yaw),np.sin(yaw)),-1),np.stack((-np.sin(yaw),np.cos(yaw)),-1)
def register():
    rows,db=candidates()
    signs=load(A/'service_flags.json')
    coords=np.array([r['site']for r in rows])
    pk.log('Street sites considered',len(rows))
    facing,dist=Align(db['way'],{'residential','trunk','tertiary','primary','secondary','unclassified','primary_link','living_street'}).bearing(coords)
    foot,walkd=Align(db['way'],{'pedestrian','footway','path'}).bearing(coords)
    lookup={k:(cKDTree(pinned(ii)),d)for k,(ii,d)in EXIST.items()}
    found=Safeguard()
    margin,normal=found.plots.closest(coords,True)
    for j,a in enumerate(rows):
        style=a['type'];r=facing[j]
        if style in ('bench','bench_s','bench_m','rack','bollard','litter') and dist[j]>6.662 and walkd[j]<dist[j]*.75:r=foot[j]
        if style in ('K2','K6','K6black','K6blue','twin','pillar'):
            if margin[j]<2.832 and dist[j]>3.2:
                r=atan2(-normal[j,0],normal[j,1])
            if a['node']==W1[0]:r=facing[j]+pi
            if a['node']==FLEET:r=facing[j]
        if style=='stop':
            a['services']=signs.get(str(a['node']),[])
            r=facing[j]+pi*.5
        if style=='lamp' and (coords[j,0]>117. or coords[j,1]<-1638 or dist[j]<6.271):a['type']='column'
        if 'angle'not in a:a['angle']=float((r+pi)%(2*pi)-pi)
        if style.startswith('bench'):identifier='bench'
        elif style in ('hoop','rack'):identifier='rack'
        elif style.startswith('K6'):identifier='K6'
        elif style=='K2festival':identifier='K2'
        else:identifier=style
        if identifier in lookup:
            kd,r0=lookup[identifier]
            if kd.query(coords[j])[0]<r0:a['hold']='covered by original'
    # Full rectangular footprint and a contact ring for doors, tree trunks,
    # public walking routes and level changes. No furniture spans a kerb.
    angle=np.array([r['angle']for r in rows]);u,v=envelope_vectors(angle)
    for j,a in enumerate(rows):
        if a['node']==W1[0]:
            coords[j]+=.198*v[j];a['site']=coords[j].tolist();a['basis']='mapped with 0.198 m kerb correction'
    w,h,base,headz,pad=np.asarray([ENVELOPES[r['type']]for r in rows]).T
    offsets=np.array([[-1,-1],[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1],[-1,0],[0,0]])
    sample=coords[:,None,:]+(w[:,None]*u)[:,None,:]*offsets[None,:,0:1]+(h[:,None]*v)[:,None,:]*offsets[None,:,1:2]
    cloud=sample.reshape(-1,2)
    poly=sh.polygons(sample[:,[0,2,4,6,0]])
    flags={}
    def require(passmask,label):
        flags[label]=np.flatnonzero(~passmask)
    require((dist>1.493)|np.array([r['rank']<=1 for r in rows]),'road centre')
    ok=np.ones(len(rows),bool)
    ok[found.plots.tree.query(poly,predicate='dwithin',distance=.182)[0]]=False
    require(ok,'wall')
    qv=found.distance(cloud).reshape(len(rows),-1).min(1)
    require(qv>=-.006,'door, path, or existing object')
    stand=np.load(Site/'treeline.npz')['data']
    d,idx=cKDTree(stand[:,:2]).query(cloud)
    gap=(d-np.maximum(stand[idx,6],stand[idx,7])*.453).reshape(len(rows),-1).min(1)
    require(gap>.297,'tree')
    floor_init(False)
    q,ok=floor(cloud)
    h0=q[:,2].reshape(-1,9)
    require(ok.reshape(-1,9).all(1)&(np.ptp(h0,axis=1)<np.minimum(.177,.052+.079*np.maximum(w,h))),'floor')
    ray=q.copy();ray[:,2]+=np.repeat(headz,9)+.022
    collision=c.trace(q+[0,0,.111],ray)[:,0]
    require((collision<0.).reshape(-1,9).all(1),'obstacle')
    qa=q.reshape(-1,9,3)
    free=np.ones(len(rows),bool)
    for ids in ((0,4),(2,6),(1,5),(3,7)):
        for h1 in (.204,.57):
            shift=np.column_stack((w*0.,h*0.,np.minimum(headz-.064,h1)))
            free &=c.trace(qa[:,ids[0]]+shift,qa[:,ids[1]]+shift)[:,0]<0.
    require(free,'crossing rail')
    c.lib.th_end()
    for label,seq in flags.items():
        for j in seq:rows[j].setdefault('hold',label)
    # Accurate planar shape distance allows two items on the same narrow strip.
    neighbours=sh.STRtree(poly)
    x,y=neighbours.query(poly,predicate='dwithin',distance=.246)
    candidates0=collections.defaultdict(list)
    for j,k in zip(x,y):
        if k<j:candidates0[int(j)].append(int(k))
    for j,r in enumerate(rows):
        if 'hold'in r:continue
        for k in candidates0[j]:
            if 'hold'in rows[k]:continue
            if r['type']==rows[k]['type'] and r['type'] in ('belt','K2festival','K2','K6','K6black','K6blue'):
                if sh.intersection(poly[j],poly[k]).area<.002:continue
            r['hold']='adjacent '+rows[k]['type'];break
        if 'hold'in r:continue
        r['z']=round(float(h0[j,8]+base[j]),5)
        if a0:=r.get('u'):
            if r['type']=='belt' and a0>21.:r['link']=True
    accepted=[r for r in rows if 'hold'not in r]
    count=collections.Counter(r['type']for r in accepted)
    reasons=collections.Counter(r.get('hold','added')for r in rows)
    pk.write(SITES,dict(credit=db['credit'],baseline=c.B.name,counts=count,reasons=reasons,items=rows))
    pk.log('Accepted',sum(count.values()),count)
    print('Filter',reasons)
    for j,r in enumerate(rows):
        if r['rank']<=1:print(r['node'],r['type'],r.get('hold','placed'),round(margin[j],2),round(qv[j],2),round(gap[j],2))
if __name__=='__main__':register()
