"""Make a new map manifest while leaving the import and benchmark versions intact."""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from circulation import *
import roadways
dst=R/'build'/'basin'
inputs=R/'build'/'city'
dst.mkdir(exist_ok=True)
for path in inputs.glob('*'):
    if path.is_dir():shutil.copytree(path,dst/path.name,dirs_exist_ok=True)
    elif path.is_file():shutil.copy2(path,dst/path.name)
result={}
ticking();walk_and_rail();river();flight()
result['lanes']=roadways.activate(inputs,dst)
result['groups']=metrics()
save(dst/'Survey'/'Circulation.bin')
result['format']='TCL2'
result['groups_legend']=['buoys and clocks','two rail consists','people and umbrellas','hulls, wash and fixed signage','road traffic and cycles','gulls']
result['track_count']=len(streams)
result['source_count']=len(tr)
result['tracks']=[dict(i=int(i),root=root,group=kind,name=items[i] if i<len(items) else 'district vehicle',duration=round(period,5),keys=len(streams[i]))for i,(period,root,kind)in sorted(metadata.items())]
write(dst/'circulation.json',result)
