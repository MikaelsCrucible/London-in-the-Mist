import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Terrain reconstruction only for green road, grass and walkable top surfaces."""
from catchment import *
import struct, json
from surgery import *
def cropper():
    selected={g for g,v in refs().items()if g[:2]=='T_'and any(a[3].startswith(('11a','11b','11d','11h','11c','21 '))for a in v)and g in rc.shelf() and rc.shelf()[g]['uvsets']==2}
    for a in rc.props():
        if a['tier']in ('Walk','Petals'):continue
        for comp in a['components']:
            g=comp['mesh']
            if g not in selected:continue
            n=len(comp['items'])
            if n!=1:continue
            t=comp['items'][0]
            if t[0]<-104100 or t[0]>79000 or t[1]<-106700 or t[1]>76800:continue
            b=rc.mesh(g);q=position(t,b['p'])
            if np.any(q.max(0)<[-600,-600,1.37]) or np.any(q.min(0)>[309,363,13.]):continue
            yield a,comp,g,t,b,q
def audit():
    affected={v['original']for f in LAYER.glob('*.json')for v in read(f).get('substitutions',[])}
    groups=Counter();mats=Counter();examples={};counts=Counter();overlap=Counter()
    for a,comp,g,t,b,q in cropper():
        tri=q[b['f']].mean(1)
        keep=sh.contains_xy(domain(),tri[:,0],tri[:,1])&(tri[:,2]<13.)&(tri[:,2]>1.3)
        if not keep.any():continue
        mat=(b['m']*512).astype(int);unit=refs()[g][0][3].split(' ')[0]
        counts[unit]+=1
        for k in np.unique(mat[keep]):
            cols=mat==k
            groups[LUT[k]]+=int((cols&keep).sum())
            mats[unit,LUT[k]]+=1
            if g in affected:overlap[unit,LUT[k]]+=1
        if unit not in examples:examples[unit]=(g,t,b['p'].shape[0],len(b['f']),a['tier'])
    print(counts,groups.most_common(28))
    print('overlap',overlap.most_common(11))
    print({k:(v[0],v[1][0:2],v[2],v[3],v[4])for k,v in list(examples.items())[:8]})
if __name__=='__main__':audit()
