import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

"""Only launch dirty CPU tasks. There is no automatic installation, cooking,
UE session, route replay or deletion. The expensive read-only inputs stay put.
"""
from lens import DATA,ROOT,HOME,read,dump,signature,digest,compact
import json,os,time,hashlib,subprocess,msvcrt,platform
from importlib.metadata import version
from contextlib import contextmanager
from collections import deque
from datetime import datetime,timezone
def code(*names):return ['scripts/'+f+'.py'for f in names]
def paths(path,names,suffix=''):return [path+'/'+n+suffix for n in names.split()]
def sheet(k):return 'build/public/roads/sheets/'+k+'.json'
def roads(names):return paths('build/public/roads',names,'.wkb')
def public(names):return paths('build/public',names)
def data(names):return paths('data/addresses',names,'.json')
def root():
    return code('pack','partition','levels')+['raw/scene.json','build/materials.json','build/motion.json','build/fabric/grade.npz']
def sources():
    return code('carriageways','cross_section','public_sites','address_book','contacts')
def ground(setname):
    r='build/'+setname
    idx=ROOT/r/'pages.json'
    src=['pages.json']+json.loads(read(idx))['pages']if idx.exists()else ['map.json']
    return [r+'/'+s for s in src+['entrances.csv','Survey/Survey.json']]+['build/fabric/extendedFootings.json','build/tenements/frontages.npz']
def recipes():
    base=root()+sources()
    ways=base+data('public_realm')+public('road_attributes.json')
    catalogue=base+code('paving_tiles')
    footprint=code('river_profile','span_schema','on_foot')
    p=code('paving_bind','public_sites','contacts')
    tasks={}
    def add(name,deps,cmd,inputs,outputs):
        command=cmd.split()
        tasks[name]=dict(deps=deps.split(),cmd=['scripts/'+command[0]+'.py']+command[1:],inputs=sorted(set(inputs+code(command[0]))),outputs=outputs)
    add('paving','','paving_tiles --set=oxford',catalogue+roads('blacktop stone_lanes service pedestrian_residual greens'),[sheet('Streets')])
    add('kerbs','','granite --bake --set=oxford',ways+footprint+code('paving_tiles')+roads('motor old limits stone_lanes service pedestrian'),[sheet('Kerb'),'build/public/roads/profiles.npz'])
    spans=catalogue+footprint+code('joinery','bridge_draw','bridge_roads','bridge_steps','bridge_rail','bridge_wire')
    add('spans','','river_spans --set=oxford',spans,[sheet('Spans'),'build/public/roads/spans_walks.json'])
    add('crossings','paving kerbs spans','kerb_exam --set=oxford --extended --paving',base+ground('oxford')+p,public('roads/edge_oxford.json'))
    add('spancheck','paving kerbs spans','bridge_exam --set=oxford --extended --paving',base+ground('oxford')+footprint+p,public('roads/spans_test.json'))
    add('streetitems','paving kerbs spans','civic_register --set=oxford --extended --paving',ways+ground('oxford')+p+data('kiosks_and_post service_flags')+public('treeline.npz'),public('street_items.json'))
    add('crowds','paving kerbs spans','promenade --set=tavern --extended --paving --arrange --recut',ways+ground('tavern')+p,public('Pavement.bin pedestrians.json walkers.csv routes_people.npz'))
    zones=code('film_zone')+['build/tavern/Survey/Survey.json','build/tavern/residential_fronts.csv','build/tavern/photographed.json','build/tenements/frontages.npz']
    studio=root()+zones+code('film_add','craft','joinery','mixed_type','lettering','workshop')
    add('mask','','film_light',zones+roads('water'),['Thames/Source/Thames/ThamesFilmArea.inl'])
    west=studio+code('film_grade')+['build/fabric/westbank_tin.npz']
    add('lion','','red_lion',west+code('planters'),['build/first/Lion.json'])
    domestic=studio+code('row_joinery','equipment')+['build/tavern/architecture.json','build/tavern/placements.npy']
    refs=['data/evidence/review/C%d.json'%k for k in (132054037,121460786,174311137,130170575,130170571,193474763,148802077,173766664,161648175,193630131,202903388,131838906,189208686,173138231,173138177,176611120)]
    add('sashes','','film_sashes',domestic+refs,['build/first/Sashes.json'])
    add('mews','','film_mews',domestic+code('film_sashes','planters')+refs,['build/first/Mews.json'])
    add('steps','','film_steps',domestic+code('film_mews','film_sashes','planters')+refs,['build/first/Steps.json'])
    trade=studio+code('film_trade','planters','equipment')+['build/first/type_extra.json']
    add('kitchen','','film_kitchen',trade+code('east_wardour','wardour','film_pastry'),['build/first/Kitchen.json'])
    add('inns','','film_inns',trade+code('film_kitchen','east_wardour','wardour'),['build/first/Inns.json'])
    add('landings','','film_landings',trade+code('film_kitchen','east_wardour','wardour'),['build/first/Landings.json'])
    add('spots','','film_tracklight',trade,['build/first/Fittings.json'])
    add('plaza','','film_plaza',trade+code('film_tracklight','film_landings','film_kitchen','east_wardour','wardour'),['build/first/Plaza.json'])
    add('chimes','','film_chimes',trade+code('carillon','film_cantons','paifang')+['build/tavern/Survey/Population.json'],['build/first/Chimes.json'])
    add('pastry','','film_pastry',trade+code('film_recut')+['build/tavern/map.json','build/tavern/geometry.json'],['build/first/Pastry.json'])
    add('register','','film_survey',domestic+['build/tavern/districts.csv','build/tavern/tenants.csv'],['build/fabric/GreenRegister.json'])
    add('courts','register','film_courts',domestic+code('film_steps','film_sashes','film_mews','planters','film_survey','film_recut','film_renew')+['build/fabric/GreenRegister.json'],['build/first/Courts.json','build/fabric/GardenHouses.csv'])
    add('fixtures','register','film_fixtures',trade+code('film_survey','film_shopbook','film_tracklight')+['build/fabric/GreenRegister.json'],['build/first/Fixtures.json'])
    add('prints','register','film_prints',trade+code('film_survey','film_shopbook','film_tracklight','film_fixtures')+['build/fabric/GreenRegister.json'],['build/first/Prints.json'])
    add('gable','register','film_gable',trade+code('film_survey','film_shopbook','film_tracklight','film_courts')+['build/fabric/GreenRegister.json','data/evidence/review/C192812693.json','data/evidence/review/C150084244.json'],['build/first/Gable.json','build/fabric/TavernSky.csv'])
    add('show','register','film_show',trade+code('film_survey','film_shopbook','film_tracklight','film_fixtures','film_prints','film_pastry')+['build/fabric/GreenRegister.json'],['build/first/Show.json'])
    add('arcade','','film_arcade',trade+west+code('film_survey','film_shopbook','film_show','film_tracklight','film_fixtures','film_prints','film_pastry'),['build/first/Arcade.json','build/fabric/BridgeStalls.csv'])
    add('county','','film_county',trade+code('film_survey','film_shopbook','film_show','film_tracklight','film_fixtures','film_prints','film_pastry','film_gable')+['data/evidence/review/C192560293.json','data/evidence/review/C192559850.json'],['build/first/County.json','build/fabric/QueenPortico.csv'])
    add('herald','','film_herald',trade+west+code('film_survey','film_shopbook','film_show','film_tracklight','film_fixtures','film_prints','film_pastry','film_gable')+['data/evidence/review/C174384180.json'],['build/first/Herald.json','build/fabric/ParliamentDoors.csv'])
    add('taps','register','film_taphouse',trade+code('film_survey','film_shopbook','film_tracklight','film_gable','film_courts','film_finish','film_renew','film_recut')+['build/fabric/GreenRegister.json']+['data/evidence/review/C%d.json'%n for n in (173946510,174383556,130170426,175988817,175988820,183247300,175988819,158718077)],['build/first/Taprooms.json','build/fabric/TapReview.csv'])
    add('whitehall','register','film_whitehall',trade+code('film_survey','film_shopbook','film_tracklight','film_gable','film_courts','film_taphouse','film_finish','film_renew','film_recut','film_show','film_pastry')+['build/fabric/GreenRegister.json','data/evidence/review/C155981854.json'],['build/first/Whitehall.json'])
    return tasks
LOGS=ROOT/'logs'
@contextmanager
def exclusive():
    with (DATA/'assets.lock').open('a+b')as f:
        f.seek(0)
        try:msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
        except OSError:raise SystemExit('Another module build is active.')
        try:yield
        finally:f.seek(0);msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)
def envkey():
    return [sys.version.split()[0],platform.machine(),*[version(k)for k in ('numpy','scipy','shapely')]]
def fingerprint(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def tree(t,requested):
    seen=[];stack=set()
    def walk(k):
        if k in seen:return
        if k in stack:raise ValueError('Module cycle '+k)
        if k not in t:raise ValueError('Choose '+', '.join(t))
        stack.add(k)
        for d in t[k]['deps']:walk(d)
        stack.remove(k);seen.append(k)
    for k in requested:walk(k)
    return seen
class Cache:
    def __init__(self,db,strict=False,directory=DATA,root=ROOT):
        self.directory=directory;self.root=root
        self.f=directory/'digests.json'
        self.bin=json.loads(read(self.f)) if self.f.exists() else {}
        self.strict=strict
        self.db=db;self.values={};self.changed=False
        self.env=envkey()
    def stamp(self,k):return self.directory/(k+'.stamp.json')
    def value(self,s):
        if s in self.db and not self.strict:return self.db[s]['sha']
        p=self.root/s
        if not p.is_file():return None
        stat=signature(p)
        rec=self.bin.get(s)
        if not self.strict and rec and rec[0]==stat:return rec[1]
        if self.values.get(s,[None])[0]==stat:return self.values[s][1]
        value=digest(p)
        self.values[s]=[stat,value];self.bin[s]=[stat,value];self.changed=True
        return value
    def store(self):
        if self.changed:dump(self.f,self.bin)
    def artifacts(self,t):
        vals={}
        for s in t['outputs']:
            v=self.value(s)
            if v is None:return {},s
            vals[s]=v
            if s.startswith(('build/public/roads/sheets/','build/first/')):
                f=json.loads(read(self.root/s));idx=set()
                for m in f['meshes']:
                    z='build/mesh/'+m['id']+'.bin'
                    idx.add(m['id'])
                    val=self.value(z)
                    if val is None:return {},z
                    vals[z]=val
                def components(r):
                    if 'component' in r:return [r['component']]
                    return [u['mesh']for u in r['components']]
                if not f['actors'] or any(u not in idx for r in f['actors']for u in components(r)):return {},'asset references '+s
        return vals,None
    def inputs(self,t):
        return dict(files={s:self.value(s) for s in t['inputs']},command=t['cmd'],env=self.env)
    def validate(self,k,t,parents):
        state=self.inputs(t);state['parents']=parents
        missing=[m for m,v in state['files'].items()if v is None]
        if missing:return state,'MISSING '+','.join(missing[:4]),None
        p=self.stamp(k)
        if not p.exists():return state,'NEW',None
        entry=json.loads(read(p))
        old=entry['inputs']
        changes=[f for f,v in state['files'].items()if old['files'].get(f)!=v]
        if changes:return state,'CHANGED '+','.join(changes[:2]),None
        if old!=state:return state,'RECIPE or UPSTREAM CHANGED',None
        actual,m=self.artifacts(t)
        if m:return state,'LOST '+m,None
        if actual!=entry['outputs']:return state,'OUTPUT CHANGED',None
        return state,'HIT',entry
    def build(self,k,t,initial):
        f=LOGS/('mod_'+k+'.txt')
        start=time.monotonic()
        print(k,'building |',f.name,flush=True)
        with f.open('wb')as out:
            r=subprocess.run([sys.executable,'-B','-X','utf8','-u',*t['cmd']],cwd=self.root,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'),stdout=out,stderr=subprocess.STDOUT)
        tails=[compact(q,160)for q in deque(read(f).splitlines(),maxlen=6)]
        if r.returncode:
            print(*tails,sep='\n')
            raise SystemExit('No new receipt | '+k)
        check=Cache({},True,self.directory,self.root).inputs(t)
        if check!={x:y for x,y in initial.items()if x!='parents'}:raise SystemExit('Input changed during build '+k)
        actual,m=self.artifacts(t)
        if m or not actual:raise SystemExit('Incomplete outputs '+str(m))
        report={'time':datetime.now(timezone.utc).isoformat(),'seconds':round(time.monotonic()-start,2),'inputs':initial,'outputs':actual,'tail':tails[-2:]}
        dump(self.stamp(k),report);self.store()
        return report
def invoke(a,db):
    tasks=recipes()
    if a.op=='check':
        import parts_check
        return parts_check.run()
    selected=list(tasks) if not a.query or a.query=='all' else a.query.split(',')
    if a.op=='make'and not a.query:raise SystemExit('Choose: '+', '.join(tasks))
    with exclusive():
        cache=Cache(db,a.strict or a.op=='verify')
        done={};fail=[]
        for k in tree(tasks,selected):
            t=tasks[k]
            wait=[p for p in t['deps']if p not in done]
            if wait:print(k,'WAIT',' '.join(wait));fail.append(k);continue
            lookup={j:done[j]for j in t['deps']}
            state,status,report=cache.validate(k,t,lookup)
            if not report and a.op=='make' and not status.startswith('MISSING'):
                report=cache.build(k,t,state);status='BUILT'
            if report:
                done[k]=fingerprint(report['outputs'])
                print(k,status,len(report['outputs']),'artifacts',report['seconds'],'s' if status=='BUILT' else 's avoided')
            else:print(k,status);fail.append(k)
        cache.store()
        if fail and a.op in ('verify','make'):raise SystemExit(1)
