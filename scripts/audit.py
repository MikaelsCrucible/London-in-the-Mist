from pathlib import Path
import csv,hashlib,json,collections,sys,shutil
S=Path('D:/伦敦复刻')
R=Path('D:/LondonUE5')
def digest(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def csv0(p):
    with p.open('r',encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def j(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def put(p,ob): (R/p).write_text(json.dumps(ob,indent=2,ensure_ascii=False),encoding='utf-8')
srcs=['Thames_Survey.blend','Thames.blend','versions/S13.blend','versions/S12.blend']
refs=['工程内说明.txt','制作日志.md','机位表.csv','运镜.csv','普通街景精修对照.md','街景对照.html','依赖清单.json','dependencies.json','来源与许可.md','照片署名.csv','地理原件.csv','声音.md','材质与天空.csv','人物源模型.csv','UE5伦敦漫游迁移提示词.txt']
for n in refs:
    if (S/'docs'/n).exists() and not (R/'docs'/n).exists():shutil.copy2(S/'docs'/n,R/'docs'/n)
for name in ('OFL.txt',):
    if (S/'assets/fonts'/name).exists():shutil.copy2(S/'assets/fonts'/name,R/'docs'/name)
manifest={}
for k in srcs+['docs/'+n for n in refs if (S/'docs'/n).exists()]:
    p=S/k
    if p.exists():manifest[k]=dict(sha256=digest(p),size=p.stat().st_size,mtime=p.stat().st_mtime)
deps=j(S/'docs/dependencies.json')
for d in deps:
    p=S/d['path']
    d['sha256_read']=digest(p) if p.is_file() else '-';d['ok']=d['sha256']==d['sha256_read']
put('reports/source_hashes.json',manifest);put('reports/input_assets.json',deps)
c=csv0(S/'docs/机位表.csv');m=csv0(S/'docs/运镜.csv')
assert len(c)==346 and [int(r['camera']) for r in c]==list(range(1,347))
assert len(m)==1824
for name,rows in [('cameras',c),('takes',m)]:
    for a in rows:
        for k in a.keys()-{'name','camera'}:a[k]=float(a[k])
        assert abs(a['x']-a['easting']+530500)<.002 and abs(a['y']-a['northing']+180000)<.002
    put('data/'+name+'.json',rows)
out={'camera_count':len(c),'take_frames':dict(collections.Counter(i['camera'] for i in m)),'files':len(deps),'external_hash_mismatch':[i['path'] for i in deps if not i['ok']],'originals':{k:v for k,v in manifest.items() if k.endswith('blend')},'versions':{v:j(S/f'logs/{v}_inventory.json') for v in ('S12','S13')},'packed':j(S/'logs/Master13Detached.json')}
put('reports/source.json',out)
print(len(deps),len(out['external_hash_mismatch']),len(c),len(m),flush=True)
