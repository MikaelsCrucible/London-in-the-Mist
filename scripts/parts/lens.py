import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

"""A local symbol table, never indexed asset dumps. Changed files only."""
import ast,json,re,os,argparse,hashlib
from collections import defaultdict
HOME=Path(__file__).resolve().parent
ROOT=HOME.parents[1]
DATA=ROOT/'build/parts'
DATA.mkdir(exist_ok=True)
def read(p):return p.read_text(encoding='utf-8-sig',errors='replace')
def dump(p,o):
    t=p.with_name(p.name+'.'+str(os.getpid())+'.tmp')
    t.write_text(json.dumps(o,ensure_ascii=False,separators=(',',':')),encoding='utf8')
    t.replace(p)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def signature(p):
    s=p.stat()
    return [s.st_size,s.st_mtime_ns,s.st_ctime_ns]
def compact(s,n=158):
    v=' '.join(s.split());return (v[:n-1]+'…') if len(v)>n else v
def outline(p,body):
    lines=body.splitlines()
    out=[];deps=set()
    if p.suffix=='.py':
        tree=ast.parse(body)
        for node in ast.walk(tree):
            if isinstance(node,ast.ImportFrom) and node.module:deps.add(node.module.split('.')[0])
            if isinstance(node,ast.Import):deps.update(x.name.split('.')[0]for x in node.names)
        def seq(a,stem=''):
            for node in a.body:
                if isinstance(node,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)):
                    out.append([stem+node.name,node.lineno,node.end_lineno,compact(lines[node.lineno-1])])
                    if isinstance(node,ast.ClassDef):seq(node,node.name+'.')
        seq(tree)
    else:
        for l in lines:
            if x:=re.match(r'^\s*#include\s+"([^"]+)"',l):deps.add(Path(x[1]).stem)
        if p.suffix=='.ps1':regexp=r'^\s*function\s+([\w-]+)\s*[( {]'
        else:regexp=r'^(?:[\w:<>,*&~]+[\t ]+)*([A-Za-z_~][\w:~]+)\s*\('
        for i,s in enumerate(lines):
            m=re.match(regexp,s)
            if not m or m[1]in {'if','while','for','switch','return','static_assert'}:continue
            name=m[1].replace('::','.')
            out.append([name,i+1,None,compact(s)])
        for j,line in enumerate(out):
            line[2]=(out[j+1][1]-1 if j+1<len(out) else len(lines))
    return out,sorted(deps)
def catalog():
    p=DATA/'module_index.json'
    old=json.loads(read(p))if p.exists()else {}
    units=json.loads(read(HOME/'units.json'))
    names={b:k for k,v in units.items()for b in v[1].split()}
    allfiles={};stats=[];cached=0
    for root in (ROOT/'scripts',ROOT/'Thames/Source',ROOT/'Thames/Config',ROOT):
        entries=root.rglob('*') if root!=ROOT else [ROOT/'dev.ps1']
        for v in sorted(entries):
            if v.suffix.lower()not in ('.ps1','.py','.cpp','.h','.cs','.html','.cjs','.hlsl','.ini'):continue
            rel=v.relative_to(ROOT).as_posix()
            stat=signature(v)
            info=old.get(rel,{})
            if info.get('stat')!=stat:
                s=read(v)
                try:defs,refs=outline(v,s)
                except SyntaxError as e:defs,refs=[],[];stats.append([rel,e.lineno,e.msg])
                info={'stat':stat,'sha':digest(v),'defs':defs,'deps':refs,'lines':len(s.splitlines())}
            else:cached+=1
            info['part']=names.get(v.stem,'game' if v.suffix=='.ini' else 'other')
            allfiles[rel]=info
    if cached!=len(allfiles)or old!=allfiles:dump(p,allfiles)
    return allfiles,units,cached,stats
def locate(file,db):
    paths=[p for p in db if p.lower()==file.lower().replace(chr(92),'/') or Path(p).name.lower()==file.lower()]
    if len(paths)!=1:raise SystemExit('Use an indexed file name with extension. '+', '.join(paths))
    return paths[0]
def scan(db,part):
    return [k for k,v in db.items() if not part or part in ('all',v['part'],Path(k).name,k)]
def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('op',choices=['list','index','part','sig','show','use','find','log','status','plan','make','verify','check'])
    parser.add_argument('query',nargs='?',default='')
    parser.add_argument('item',nargs='?',default='')
    parser.add_argument('-n','--lines',type=int,default=14)
    parser.add_argument('--at',type=int,default=0)
    parser.add_argument('--strict',action='store_true')
    a=parser.parse_args()
    lim=max(1,min(80,a.lines))
    if a.op=='log':
        key=Path(a.query)
        if key.name!=a.query or key.suffix not in ['.txt','.log']:raise SystemExit('Expected log name including suffix')
        p=ROOT/'logs'/key
        from collections import deque
        with p.open(encoding='utf8',errors='replace') as f:
            for s in deque((compact(l,180) for l in f if a.item.lower()in l.lower()),maxlen=lim):print(s)
        return
    db,units,cached,err=catalog()
    if err:print('Syntax',err[:3])
    op=a.op;k=a.query;t=a.item
    if op=='index':
        print('sources',len(db),'reused',cached,'parsed',len(db)-cached,'symbols',sum(len(i['defs'])for i in db.values()),'unassigned',scan(db,'other'))
        if err:raise SystemExit(1)
    elif op=='list':
        for key,data in units.items():print(key,data[0])
    elif op=='part':
        data=units[k]
        print(data[0],'/ entry',data[3],'/ output',data[2])
        print(' '.join(Path(q).name for q in scan(db,k)))
        note=HOME/'notes'/(k+'.md')
        if note.exists():print(read(note)[:710])
    elif op=='show':
        p=locate(k,db)
        if t.isdigit():start=int(t);stop=db[p]['lines']
        else:
            v=[d for d in db[p]['defs']if d[0]==t or d[0].endswith('.'+t)]
            if len(v)!=1:raise SystemExit('Specify a symbol or line. '+str([q[:2]for q in v[:5]]))
            _,start,stop,_=v[0]
        start+=a.at
        if start<1 or start>stop:raise SystemExit('Outside symbol')
        with (ROOT/p).open(encoding='utf-8-sig',errors='replace')as f:
            from itertools import islice
            for i,s in enumerate(islice(f,start-1,min(stop,start+lim-1)),start):print(f'{i:4}',s.rstrip()[:220])
        if start+lim<=stop:print(f'… to {stop}, next --at {a.at+lim}')
    elif op in ('sig','find','use'):
        paths=scan(db,k if op!='use' else '')
        if not paths:raise SystemExit('Unknown module or file')
        hits=[]
        for p in paths:
            if op=='use':
                if Path(k).stem in db[p]['deps']:hits.append(p)
            if op=='sig':
                hits.extend(f'{Path(p).name}:{lo}-{hi} {s}' for sym,lo,hi,s in db[p]['defs']if t.lower() in sym.lower())
            if op=='find':
                if not t:raise SystemExit('Use find <module> <literal>')
                for i,s in enumerate(read(ROOT/p).splitlines(),1):
                    if t.lower()in s.lower():hits.append(f'{Path(p).name}:{i} '+compact(s))
        print('\n'.join(hits[a.at:a.at+lim]))
        if len(hits)>lim+a.at:print(len(hits),'hits, next --at',lim+a.at)
    else:
        import reuse
        reuse.invoke(a,db)
if __name__=='__main__':run()
