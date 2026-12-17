from pathlib import Path
import os,sys,hashlib,json
root=Path(__file__).resolve().parents[1];os.chdir(root)
sys.path.insert(0,str(root/'scripts'))
from fetch import get
for name in ['kloppenheim_07_puresky']:
 rec=json.loads(Path('source/'+name+'.json').read_text(encoding='utf8'))['hdri']['8k']['hdr']
 path='assets/'+name+'_8k.hdr'
 payload=get(rec['url'],path,rec['md5'])
 assert len(payload)==rec['size'] and hashlib.md5(payload).hexdigest()==rec['md5']
 print(name,len(payload),rec['md5'])

