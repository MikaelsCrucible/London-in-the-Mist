from pathlib import Path
import numpy as np,struct,json
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
def part(i):
 name=json.load(open('assets/cast/cast.json'))[i]['name']
 raw=open('assets/cast/'+name+'.glb','rb').read();h=20+struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:h]);a=np.frombuffer(raw[h+8:h+8+g['bufferViews'][0]['byteLength']],'f').reshape(-1,3)[:,[2,0,1]].copy();a[:,2]-=a[:,2].min();a/=a[:,2].max()
 x,y,z=a.T
 v=g['bufferViews'][3];start=h+8+v["byteOffset"];f=np.frombuffer(raw[start:start+v['byteLength']],'I').reshape(-1,3)
 e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[0,2]],cKDTree(a).query_pairs(.0012,output_type='ndarray')])
 return a,e
def components(a,e,zcut):
 x,y,z=a.T
 e=e[np.max(z[e],axis=1)<zcut];m=csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(a),len(a)))
 _,label=connected_components(m,directed=False)
 return label
# Identify forearms at sewn cuff below upper arm intersections.
m={}
for i,zm in [(0,.586),(5,.551)]:
 a,e=part(i);l=components(a,e,zm);sizes=np.bincount(l)
 m['arm'+str(i)]=((sizes[l]>210)&(sizes[l]<1800)).astype('f')
np.savez('build/arm.npz',**m)

