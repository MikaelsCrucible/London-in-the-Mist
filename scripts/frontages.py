"""Tie the imported sash transforms and exposed exterior walls to each street grade.
Output is a geometric index, not a replacement for the original survey.
"""
import sys,os,json,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.spatial import cKDTree
from fabric_survey import R,D,pk,objs,anchors,assets,positions
import contacts as c

# Project separate samples on both sides of each street, never under a map pin.
def trace_scene(kinds):
    c.check(c.lib.th_start(5,12))
    for a in objs:
        if a["hidden"]or a["track"]>=0 or a["layer"][:3] not in kinds:continue
        if a['layer'][:3]=='30h' and not a['name'].startswith('Roof clusters'):continue
        x,f,_=positions(a)
        if len(f):
            x=np.ascontiguousarray(x,'<f4');f=np.ascontiguousarray(f,'<i4')
            c.check(c.lib.th_add(c.fp(x),len(x),c.fp(f),len(f)))
    c.check(c.lib.th_commit())
def project(p,top,bottom):
    a=np.column_stack((p.reshape(-1,2),np.broadcast_to(top,p.shape[:-1]).ravel()))
    b=a.copy();b[:,2]=np.broadcast_to(bottom,p.shape[:-1]).ravel()
    v=c.trace(a,b)
    z=a[:,2]+v[:,0]*(b[:,2]-a[:,2])
    z[v[:,0]<0]=0
    return z.reshape(p.shape[:-1])
def index_windows(p,t,L,central):
    nn=np.where(central,np.ceil(L/.7).astype('i')+1,0)
    iw=np.repeat(np.arange(len(L)),nn)
    start=np.cumsum(nn)-nn
    dist=(np.arange(len(iw))-start[iw])/np.maximum(1,nn[iw]-1)*L[iw]
    ref=p[iw]+dist[:,None]*t[iw]
    tree=cKDTree(ref)
    st=[];kinds=[];poses=[];protos=[]
    for j,a in enumerate(anchors):
        if not a['layer'].startswith('Windows'):continue
        q=np.load(R/'raw'/a['file'])
        tag=a['prototype'].split(' ')
        st.append(np.full(len(q),j));kinds.append(np.tile([int(tag[1]),int(tag[3]),int(tag[5][-1])],(len(q),1)))
        poses.append(q)
    frames=np.concatenate(poses).astype(np.float64)
    sources=np.concatenate(st)
    kinds=np.concatenate(kinds)
    x=frames[:,:2];d=np.stack((np.cos(frames[:,5]),np.sin(frames[:,5])),axis=1)
    _,hits=tree.query(x,k=7)
    candidates=iw[hits]
    along=t[candidates];v=x[:,None,:]-p[candidates]
    s=np.sum(v*along,axis=2)
    s=np.clip(s,0,L[candidates])
    error=np.linalg.norm(v-s[:,:,None]*along,axis=2)
    penalty=error+2.*(1.-(along*d[:,None,:]).sum(axis=2))
    b=(np.arange(len(x)),np.argmin(penalty,axis=1))
    wall=candidates[b];u=s[b]
    bad=(penalty[b]>.34)
    print('Matched',len(wall)-int(bad.sum()),'/',len(x),'errors',np.percentile(error[b],[50,95,99,100]),flush=True)
    ids=np.flatnonzero(bad)
    if len(ids):print('unmatched',frames[ids[:3],:3])
    np.savez(D/'windows.npz',wall=wall,u=u,frames=frames,sources=sources,kinds=kinds,error=penalty[b])
    return wall[~bad],kinds[~bad]
def main(dest=D):
    w=np.load(dest/'walls.npy')
    p=w[:,:2];q=w[:,2:4]
    L=np.linalg.norm(q-p,axis=1)
    t=(q-p)/L[:,None]
    norm=np.stack((t[:,1],-t[:,0]),axis=1)
    mid=(p+q)*.5
    ids=np.arange(len(w));src=w[:,6].astype('i');central=w[:,7]>0
    # Continuous original lower edges identify a wing; a new edge chain is
    # started at each change of object, height band or discontinuous point.
    wing=np.r_[True,(np.linalg.norm(p[1:]-q[:-1],axis=1)>.01)|(src[1:]!=src[:-1])|(np.abs(w[1:,4]-w[:-1,4])>.98)].cumsum()-1
    if dest!=D:
        q0=pk.read(dest/'subjects.json')
        for a0 in q0:wing[a0['first']:a0['end']]=a0['wing']
        old=np.load(D/'frontages.npz')
        assert np.array_equal(wing[:len(old['wing'])],old['wing'])
    fractions=np.array([.095,.293,.5,.707,.905])
    a=p[:,None,:]+(q-p)[:,None,:]*fractions[None,:,None]
    trace_scene({'10a','11a','11b'})
    road=project(a+norm[:,None,:]*.964,8.6,2.28)
    road0=project(a+norm[:,None,:]*.271,8.6,2.28)
    road=np.where(road>2,road,np.where(road0>2,road0,5.11))
    c.lib.th_end()
    trace_scene({'30a','30b','30c','30f','30h'})
    height=np.maximum(w[:,4]+15,126.)[:,None]
    front=project(a+norm[:,None,:]*.87,height,road+.16)
    close=project(a+norm[:,None,:]*.373,height,road+.16)
    other=project(a+norm[:,None,:]*2.763,height,road+.16)
    # Project horizontally from the pavement towards the opposite elevation.
    test=a+norm[:,None,:]*.561
    s=np.column_stack((test.reshape(-1,2),(road+1.558).ravel()))
    d=s.copy();d[:,:2]+=np.repeat(norm,len(fractions),axis=0)*39.
    r=c.trace(s,d)[:,0].reshape(road.shape)
    space=np.where(r<0,40,r*39+.561)
    c.lib.th_end()
    # A wall past the adjacent roof is still exposed upstairs.
    hidden=np.minimum(front,close)
    hidden[(front<w[:,4,None]+.731)&(close-front>2.0)]=0
    if dest==D:
        wall_id,types=index_windows(p,t,L,central)
        counts=np.bincount(wall_id,minlength=len(w))
        styles=np.full(len(w),-1,dtype='i')
        styles[wall_id]=types[:,0]
        detailed=np.zeros(len(w),dtype='i');detailed[wall_id]=1-types[:,2]
    else:
        counts,styles,detailed=[np.pad(old[k],(0,len(w)-len(old[k])),constant_values=v)for k,v in [('original_count',0),('styles',-1),('detailed',0)]]
    np.savez(dest/'frontages.npz',w=w,ids=ids,p=p,t=t,L=L,norm=norm,wing=wing,central=central,
             road=road,roof=hidden,front=front,close=close,other=other,clearance=space,
             styles=styles,original_count=counts,detailed=detailed)
    for tag,which in (('ordinary',central),('surrounding',~central)):
        print(tag,'wings',len(np.unique(wing[which])),'segments',which.sum(),'window walls',(counts[which]>0).sum(),
             'accessible',int(np.sum(((hidden<road+.25)&(space>1.12)).any(1)&which)),
             'grade',np.round(np.percentile(road[which],[0,10,50,90,100]),2))
    print('style histogram',collections.Counter(styles[central].tolist()))
if __name__=='__main__':main()
