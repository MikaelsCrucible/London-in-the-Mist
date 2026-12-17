import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Live parts are appended to the existing stream, never to baked clip tracks.
All registration positions are in the green footprint. Navigation stays in independent pages."""
from streets import *
class MotionPack:
    def __init__(self,name,sources):
        self.name=name;self.sources=sources
        self.live=[];self.meshes={};self.titles={};self.protos={};self.notes=[]
    def define(self,key,m):
        assert key not in self.protos
        b=m.block() if isinstance(m,Module)else m
        assert not b.get('nav') and np.isfinite(b['p']).all()
        ids=[]
        for part in shader_groups(b):
            uid=pk.binary(part,self.name,False,False)
            assert uid and not pk.dropped,pk.dropped
            ids.append(uid);self.meshes[uid]=pk.all_meshes[uid];self.titles[uid]=key
        self.protos[key]=ids,b['p'][ConvexHull(b['p'][:,:2]).vertices]
    def place(self,key,h,code,radius=85,scale=(1,1,1),pivot=None):
        ids,hull=self.protos[key]
        t=transform(h,scale)
        assert sh.covers(domain(),sh.Polygon(position(t,hull)[:,:2])),(key,h.name,h.p)
        for uid in ids:
            self.live.append(dict(id=uid,name=h.name+' / '+key,family='green',role='follow',at=t,pivot=pk.xyz(h.p if pivot is None else pivot),track=-1,distance=radius,local=code))
    def write(self):
        used=Counter(g['id']for g in self.live)
        assert used and used.keys()==self.meshes.keys()
        ledger=[['Live_'+self.name,g,'','Green / '+self.name,self.titles[g],'green/'+self.name+'.json',0,n]for g,n in used.items()]
        rec=dict(name=self.name,source=self.sources,actors=[],meshes=list(self.meshes.values()),triangles={},crosswalk=ledger,tests=[],notes=self.notes,lamps=[],live=self.live)
        pk.write(LAYER/(self.name+'.json'),rec)
        pk.log(self.name,len(used),'models',len(self.live),'instances',sum(n*self.meshes[g]['triangles']for g,n in used.items()),'triangles')
def install(parts,tmp,docs,db,data,report):
    extra=[g for group in parts for g in group.get('live',[])]
    if not extra and not any(q.get('avatar') or q.get('motors') or q.get('excursionRefit') for q in parts):return
    path='Survey/Population.json'
    new=read(tmp/path);frozen=read(FROZEN/path)
    dyn=read(tmp/'dynamic.json')
    assert len(new['instances'])>=len(frozen['instances'])
    initial=len(new['instances'])
    for group in parts:
        if 'casual' in group:
            plan=group['casual'];skip=set(plan['skip']);seated=set(plan['cabin']);remain=set(plan['keep'])
            for serial,row in enumerate(new['instances']):
                if row['family']=='75' and row['track'] in skip:row['offstage']=True
                if serial in seated|remain:
                    assert row['family']=='74' and row['role']=='level'
                    if serial in seated:row['offstage']=True
                    else:row['passenger']=serial+1
            report['streetSurvey']=group['notes'][0]
        if 'motors' in group:
            from dispatch_fleet import enlist
            enlist(new,dyn,db,group,report)
        if 'premises' in group:
            assert 'premises' not in new
            assert [i['id']for i in group['premises']]==list(range(20))
            new['premises']=group['premises']
            levels={int(t['local'])for t in group['live']}
            assert all(800+2*i in levels for i in range(20))
            report['openingFronts']=len(new['premises'])
        if 'avatar' in group:
            g=group['avatar']
            assert g in db
            new['avatar']=g
            if g not in dyn['meshes']:dyn['meshes'].append(g)
        if 'excursion' in group:
            assert 'excursion' not in new
            new['excursion']=group['excursion']
    for module in parts:
        if 'excursionRefit' in module:
            from deckmotion import fit
            fit(new,dyn,db,module,report)
    for g in extra:
        assert g['id']in db and g['track']==-1 and g['family']=='green'
        new['instances'].append(g)
        if g['id']not in dyn['meshes']:dyn['meshes'].append(g['id'])
    assert len(set(dyn['meshes']))==len(dyn['meshes'])
    pk.write(tmp/'dynamic.json',dyn)
    pk.write(tmp/path,new)
    assert read(tmp/path)['instances'][:initial]==new['instances'][:initial]
    docs.pop(path,None)
    report['localMotion']={'before':initial,'added':len(extra),'controls':len(set(g['local']for g in extra))}
    pk.log('Live append',report['localMotion'])
def foyles():
    from books import terrace,leafdoor
    p=MotionPack('Threshold',['Foyles / Southbank Centre, June 2026 street reference. Inward hinge movement for game interaction.'])
    h=terrace[3]
    for s in [-1,1]:
        key='Foyles door '+str(s)
        m=Module()
        leafdoor(m,s)
        p.define(key,m)
        p.place(key,h.child('Foyles',1.031*s,.047,.08),1 if s<0 else 2,185,pivot=h.world(0,.047,.08))
    p.notes.append('E toggles paired leaves. The shop is a window display. The collision threshold stays behind the hinges.')
    p.write()
if __name__=='__main__':foyles()
