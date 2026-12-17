import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Assemble derivatives of the measured traffic on the original animation rig.
Static vehicles wholly inside Green get matching high-detail refits.
No track curves, registration numbers, routes, ads or out-of-area models are edited."""
from core import *
from coachline import wheelset,Surface,BLACK,sizes
from routemaster import deck
from saloon import motor
from coachpanels import signs
from streets import Collection,shader_groups
from scalpel import StreetBook,position,buf
from finish import visibility
from instances import attach
from collections import defaultdict,Counter
SOURCES=['https://heatherwick.com/project/new-routemaster/','https://www.levc.com/new-models/tx-taxi-overview/',
    'Existing wheel centres, route blinds, body extents, livery and registrations from project traffic.']
def enamel(b,axle=False):
    p=b['p'][b['f']]
    normal=b['n'].astype('f').mean(1)
    tangent=np.argmax(np.abs(normal),axis=1)
    u=np.where((tangent==0)[:,None],p[:,:,1],p[:,:,0])
    v=np.where((tangent==2)[:,None],-p[:,:,1],-p[:,:,2])
    b['uv']=np.stack((u,v),axis=2).astype('f')
    b.pop('ao',None)
    solid=b['id']==pk.groups['Solid']
    v=visibility(b,solid,np.zeros(len(solid),'i'),32,5.94,None)
    a=b['f'].ravel();k=len(b['p'])
    cov=np.bincount(a,v.ravel(),minlength=k)/np.maximum(1,np.bincount(a,minlength=k))
    b['fabric']=np.array(-42.-.667*cov,'f')
    return b
def spec(name):
    if 'Axle'in name:
        return next((k,'wheel')for k,t in sizes.items() if f'{t[2]:.3f}'in name)
    if 'Saloon'in name:return 'car',name.split('•')[1].split('×')[0].strip()
    if 'London cab'in name:return 'hackney',BLACK
    if 'New London double deck'in name:return 'bus','Bus red'
    return None
def shape(k,paint,parked,original=None):
    if paint=='wheel':
        m=Surface();wheelset(m,k)
    elif k=='bus':m=deck(parked)
    else:m=motor(k,paint,parked)
    b=m.block()
    if k=='car'and paint!='wheel':
        mask=np.floor(b['m']*512)==pk.palette[paint]['id']; assert mask.sum()>100
    if parked:
        floor=float(b['p'][:,2].min());assert abs(floor)<.072,(k,floor)
    b=enamel(b,paint=='wheel')
    return signs(b,k,original) if parked else b
def validate(q,r):
    for k in [r[10],r[11]]:
        if k and not permitted(position(r[13],buf(k)['p'])).all():return False
    return True
def frame_of(t,name):
    return Facing(name,[t[1]*.01,t[0]*.01,t[2]*.01],-2*atan2(t[5],t[6]))
def testplan(pairs):
    cases=[];reads={}
    for key,ls in sorted(pairs.items()):
        a,col=key
        focus=sorted(ls,key=lambda t:((t[0]+1800)**2+(t[1]+21400)**2))
        n=3 if a=='bus'else 2
        for j,t in enumerate(focus[:2 if a=='hackney'else 1]):
            h=frame_of(t,col)
            sets=[(9.42,6.403,1.736),(-8.93,-6.27,2.277),(2.88,9.9,1.529)]if a=='bus'else[(4.28,3.001,1.328),(-3.89,-3.26,1.366)]
            for eye in sets:
                target=(.39,0,1.933 if a=='bus' else .778)
                u=4300+len(cases);cases.append(h.view(u,eye,target,68 if a!='bus'else 74))
                reads[u]=[a,col,h.p.round(2).tolist()]
    csv_view(cases,'Livery');pk.write(ROOT/'build/green/Livery.json',reads)
def assemble():
    import csv
    q=StreetBook('skylark');park=Collection('Fleet',SOURCES);gone=[]
    origins=defaultdict(list);lorries={}
    with (q.src/'crosswalk.csv').open(encoding='utf-8')as f:
        for row in csv.reader(f):
            if row[3].startswith('73 ') and spec(row[4]):lorries[row[1]]=spec(row[4])
    for r in q.raw:
        g,t=r[10],r[13]
        if g in lorries and sh.contains_xy(domain(),t[1]*.01,t[0]*.01):origins[tuple(t)].append(r)
    available=set()
    for t,ls in origins.items():
        key=lorries[ls[0][10]]
        assert all(lorries[i[10]]==key for i in ls)
        available.add(key)
    for k,c in sorted(available):
        source=next(g for g,a in lorries.items()if a==(k,c)and not g.startswith(('M_dc9667','M_0de21')))
        park.add(k+c,shape(k,c,True,source),'Street')
    pairs=defaultdict(list);skipped=[]
    for t,ls in origins.items():
        k,c=lorries[ls[0][10]]
        if not park.fits(k+c,t) or not all(validate(q,r)for r in ls):
            skipped.append(t[:3]);continue
        for r in ls:
            gone.append(dict(actor=r[6],mesh=r[10],transform=list(t),reason='Coachwork '+c))
        park.place(k+c,list(t));pairs[(k,c)].append(t)
    print('Static',len(gone),'instances',[(k,len(v))for k,v in pairs.items()],'boundary holds',len(skipped),flush=True)
    testplan(pairs);park.write();attach('Fleet',gone)
    registry=read(FROZEN/'Survey/Population.json');records={}
    for e in registry['instances']:
        if e['family'] in ('72','73')and spec(e['name']):records[e['id']]=(*spec(e['name']),e['family']=='73')
    doc=read(z.LAYER/'Fleet.json')
    ids=set(r['id']for r in doc['meshes']);sub={};sampler={}
    for uid,(k,c,parked)in sorted(records.items()):
        if uid.startswith(('M_dc9667','M_0de21')):
            sub[uid]=[] # glazing replaced on body track
            continue
        key=(k,c,parked)
        if key not in sampler:
            b=shape(*key,uid)
            sampler[key]=[]
            for part in shader_groups(b):
                g=pk.binary(part,'Proto',True,False)
                assert g and not pk.dropped,dict(pk.dropped)
                sampler[key].append(g)
                if g not in ids:
                    doc['meshes'].append(pk.all_meshes[g]);ids.add(g)
                    doc['crosswalk'].append(['Local_Fleet',g,'','Green / Fleet',k+' / '+c,'green/Fleet.json',0,1])
        sub[uid]=sampler[key]
    doc['motors']=sub
    doc['notes']=[dict(parked=sum(map(len,pairs.values())),hold=len(skipped),controls=len(sub))]
    pk.write(z.LAYER/'Fleet.json',doc)
    print(doc['notes'],len(ids),'new models',flush=True)
if __name__=='__main__':assemble()
