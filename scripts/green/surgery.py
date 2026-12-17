"""Surgical edits to individual placed components, never a global material."""
from core import *
import film_recut as rc
rc.BASE=FROZEN
from scipy.spatial.transform import Rotation
from collections import Counter,defaultdict
from functools import lru_cache
LUT={k['id']:n for n,k in pk.palette.items()}
def material(name):
    return (pk.palette[name]['id']+.5)/512.
@lru_cache(None)
def refs():
    c=defaultdict(list)
    for row in csv.reader((FROZEN/'crosswalk.csv').open(encoding='utf-8-sig')):
        if len(row)>5:c[row[1]].append(row)
    return c
def query(names):
    return set(g for g,r in refs().items()if any(any(k.lower() in (a[3]+' '+a[4]).lower()for k in names)for a in r))
def position(t,p):
    return Rotation.from_quat(t[3:7]).apply(p[:,[1,0,2]]*t[7:])[:,[1,0,2]]+np.array(t[:3])[[1,0,2]]*.01
def nearby(h,keys,box=None,radius=200):
    for a in rc.props():
        if np.linalg.norm(np.array(a['at'])[[1,0]]*.01-h.p[:2])>radius:continue
        for c in a['components']:
            g=c['mesh']
            if g not in keys or rc.shelf()[g]['uvsets']!=2:continue
            m=rc.mesh(g)
            for i,t in enumerate(c['items']):
                p=h.local(position(t,m['p']))
                if box is not None and (np.any(p.max(0)<box[0])or np.any(p.min(0)>box[1])):continue
                yield a,c,g,i,m,p
def inventory(h,names,box,namestr=True):
    counter=Counter()
    for a,c,g,i,m,p in nearby(h,query(names),box):
        counter[g]+=1
        if counter[g]>1:continue
        subset=np.all((p>=box[0])&(p<=box[1]),axis=1)
        if not np.any(subset):continue
        q=p[subset]
        u=set(v[4][:22]for v in refs()[g] if any(k.lower()in(v[3]+' '+v[4]).lower()for k in names))
        v=Counter(m['m'][subset[m['f']].all(axis=1)]).most_common(3)
        print(a['tier'][:3],g[2:9],len(c['items']),len(q),q.min(0).round(2),q.max(0).round(2),' '.join(LUT[int(k*512)]for k,n in v),'/'.join(sorted(u)[:2]) if namestr else '')
def boxmask(p,low,high):
    return ((p>=low)&(p<=high)).all(axis=-1)
class Refit:
    def __init__(self):
        self.swaps={}
        self.reason=defaultdict(list)
        self.ops=[]
    def alter(self,h,keys,box,why,fun,required=True):
        number=0
        for a,c,g,i,b,p in nearby(h,keys,box):
            near=boxmask(p,*box)[b['f']].any(axis=1)
            if not np.any(near):continue
            if g not in self.swaps:
                self.swaps[g]=(b,np.zeros(len(b['f']),bool))
            m,drop=self.swaps[g]
            q=p[m['f']]
            was=m['m'].copy();old=drop.copy()
            fun(m,q,q.mean(axis=1),drop)
            change=(was!=m['m'])|(old!=drop)
            if not change.any():continue
            assert len(c['items'])==1,(h.name,a['label'],g,len(c['items']))
            target=position(c['items'][i],b['p'])[b['f'][change]]
            assert permitted(target[:,:,:2]).all(),(why,'outside')
            self.reason[g].append(why);number+=int(change.sum())
        if required:assert number,(why,'empty')
        print(why,number)
    def save(self,part):
        s=[rc.variant(g,*self.swaps[g],', '.join(set(self.reason[g])))for g in sorted(self.reason)]
        rc.attach(LAYER/(part+'.json'),s)
        print(len(s),'refits')

@lru_cache(None)
def placements():
    return [(a,c,t)for a in rc.props()for c in a['components']for t in c['items']if a['tier']not in ('Walk','Horizon','Base','Vista','Water')]
@lru_cache(None)
def places():return np.array([t[:3][1::-1]+t[2:3]for a,c,t in placements()])*.01
def placed(h,low,high):
    local=h.local(places())
    for j in np.flatnonzero(boxmask(local,low,high)):
        a,c,t=placements()[j];g=c['mesh']
        yield a,c,t,local[j],sorted(set(r[4].split('   ×')[0]for r in refs()[g]))
def list_places(h,low,high):
    q=Counter()
    for a,c,t,p,labels in placed(h,low,high):
        q[tuple([c['mesh'][2:10],*labels[:1]])]+=1
    print(q)
