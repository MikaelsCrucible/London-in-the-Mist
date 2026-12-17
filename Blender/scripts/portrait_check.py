from pathlib import Path
import numpy as np,json,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
kit=json.loads((ROOT/'build/portraits.json').read_text(encoding='utf8'))
rows=[]
for r in kit:
 img=Image.open(ROOT/'library'/r['path'])
 assert img.size==(320,320) and img.mode=='RGBA'
 x=np.asarray(img)
 mask=x[:,:,3]>40
 a=mask.sum();edge=mask[:,[0,-1]].sum()+mask[[0,-1],:].sum()
 rows.append(dict(id=r['n'],name=r['name'],coverage=int(a),edge=int(edge),mean=round(float(x[:,:,:3][mask].mean()),2) if a else -1))
(ROOT/'logs/portraits.json').write_text(json.dumps(rows,ensure_ascii=False),encoding='utf8')
print('Total',len(rows),'on edge',sum(r['edge']>2 for r in rows))
print('Sparse',[(r['id'],r['name'],r['coverage']) for r in sorted(rows,key=lambda q:q['coverage'])[:8]])
print('Dark',[(r['id'],r['name'],r['mean']) for r in sorted(rows,key=lambda q:q['mean'])[:5]])
