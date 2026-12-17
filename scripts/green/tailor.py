import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Pack the individual green playable character as a separate local module.
Executing without --publish validates and stages only the new mesh & motion."""
from stride import *
from likeness import identity
from finish import visibility
import hashlib
def assemble():
    m=Suit()
    head=identity(m);clothes(m)
    b,t,j=m.shapes()
    b['id'][:]=pk.groups['Avatar']
    b['m'][:]=80.5/512
    # Lengthwise weave in garment space, tangent charts at elbows and shoes.
    p=b['p'][b['f']]
    tangent=np.argmax(np.abs(b['n'].astype('f').mean(1)),axis=1)
    u=np.where((tangent==0)[:,None],p[:,:,1],p[:,:,0])
    v=np.where((tangent==2)[:,None],-p[:,:,1],-p[:,:,2])
    b['uv']=np.stack((u,v),axis=2).astype('f')
    b.pop('ao',None)
    z=pk.union([b,head])
    v=visibility(z,np.ones(len(z['f']),bool),np.full(len(z['f']),80,'i'),52,8.77,0.)[:len(b['f'])]
    a=b['f'].ravel()
    coverage=np.bincount(a,v.ravel(),minlength=len(t))/np.maximum(1,np.bincount(a,minlength=len(t)))
    print('coverage',np.round(np.percentile(coverage,[10,50,90]),3),'vertices',len(z['p']),'tris',len(z['f']),flush=True)
    z['fabric']=np.r_[(-t-.667*coverage).astype('f'),np.zeros(len(head['p']),'f')]
    assert np.max(np.ptp(np.floor(-z['fabric'][z['f']]+.012),axis=1))==0
    return z,np.r_[j,np.full(len(head['p']),HEAD,'i')]
def main():
    z,j=assemble()
    offsets=encode(z['p'].astype('d'),j)
    atlas=ROOT/'stages/41-tailoring/build/textures/T_Motion.bin'
    assert hashlib.sha256(atlas.read_bytes()).hexdigest()=='2d33254cb8ff33e99b8de97569cdc55e72b66e71296c7f305638227429468363'
    vat=np.fromfile(atlas,'<f2').reshape(-1,4)
    start=2856062
    assert not np.any(vat[start:])
    poses=offsets.shape[1];m=len(z['p'])
    end=start+poses*m
    assert end<=len(vat)
    vat[start:end,:3]=offsets.reshape(-1,3)
    motion=np.zeros((m,2),'f')
    motion[:,0]=(start+np.arange(m)*poses)/4194304.
    motion[:,1]=poses
    z['motion']=motion
    uid=pk.binary(z,'Proto',False,False)
    assert uid and not pk.dropped,pk.dropped
    print(uid,start,end,flush=True)
    chart=ROOT/'build/textures/T_MotionPlayer.bin'
    vat.tofile(chart)
    layer=dict(name='Tailor',source=['Original project player face scan, new eyelids, ears, hair, teeth line, apparel and motion.'],actors=[],
        meshes=[pk.all_meshes[uid]],triangles={},crosswalk=[['Local_Player',uid,'','Green / Tailor','London raincoat','green/Tailor.json',0,1]],
        tests=[],notes=[dict(vertices=m,poses=poses,texels=[start,end],model='unhatted')],lamps=[],avatar=uid)
    pk.write(LAYER/'Tailor.json',layer)
    np.savez(ROOT/'build/green/stride.npz',j=j,offset=offsets.astype('f'),**z)
    if '--publish'in sys.argv:
        path=ROOT/'build/textures.json'
        manifest=read(path)
        manifest['T_Motion'].update(file=str(chart),sha=hashlib.sha256(memoryview(vat)).hexdigest())
        pk.write(path,manifest,True)
if __name__=='__main__': main()
