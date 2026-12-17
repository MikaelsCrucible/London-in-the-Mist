"""Reveal actual display recesses in the independent UE export.
Cut only the measured pair of structural triangles behind each accepted bay.
Give the opening a persistent shop back and four returns, so removing a local
World Partition cell cannot reveal an empty shell. Keep the original AO/UVs,
visibility and collision of all unaffected faces, including landmark meshes.
"""
import sys,collections,functools,math,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
from joinery import R,D,pk,np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

def pieces(x,f):
    ij=np.vstack((f[:,:2],f[:,1:],f[:,[2,0]])).T
    count,c=connected_components(csr_matrix((np.ones(ij.shape[1],'u1'),ij),shape=(len(x),len(x))),directed=False)
    return c,c[f[:,0]],count

class Rebate:
    def __init__(self,x,stats):
        self.x=x
        self.keep=np.ones(len(x.win['wall']),'?')
        self.counters=stats
        self.bays=collections.defaultdict(list)
        self.objects=collections.defaultdict(set)
        self.infill=collections.defaultdict(list)
        self.facing={}
        self.objects_by_name={j['geometry']:i for i,j in enumerate(pk.objs)if j['layer'][:3]in ('30a','30b','30c','30f','30h')}
        self.rebuilt=set()
        self.gear=collections.defaultdict(list)
        self.userstyle={}
        self.bare=set()
        self.slots=collections.defaultdict(list)
        self.heights={} # world z of re-measured horizontal wall heads
        self.front_cut={} # stepped roof is provided by a surveyed elevation
    def party(self,i,a,b,label):
        self.reserve(i,a,b,self.x.ground[i],self.x.househeight[i],0.,label,True)
    def cap_heights(self,obj,b):
        # Each roof includes its own structural vertices, identified from
        # the source triangles. Do not move the tops of unrelated objects.
        x=self.x
        local=[i for i in self.objects[obj] if i in self.front_cut or i in self.heights]
        if not local:return
        p=b['p'];f=b['f']
        changed=[]
        for i in local:
            fc=int(x.w[i,8])
            ix=f[fc:fc+2][[0,1],[2,2]]
            target=self.front_cut.get(i,self.heights.get(i))
            assert len(np.unique(ix))==2
            p[ix,2]=target;changed.extend(ix)
        edit=np.any(np.isin(f,changed),axis=1)
        pts=p[f[edit]].astype('d')
        n=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
        mag=np.linalg.norm(n,axis=-1)
        assert np.all(mag>1.e-8),('broken roof',obj,np.flatnonzero(edit)[mag<1.e-8])
        b['n'][edit]=np.rint(n[:,None,:]*32767./mag[:,None,None]).astype('i2')
        # Metre UVs throughout the original model are local. Preserve their
        # lateral origin and derivative while remapping each wall height.
        for i in self.objects[obj]:
            if i not in self.heights and i not in self.front_cut:continue
            fc=int(x.w[i,8])
            assert np.allclose(p[f[fc,2],2],p[f[fc+1,2],2],atol=.005)
            z0=p[f[fc,0],2]
            v=b['uv'][fc,0,1]
            b['uv'][fc:fc+2,:,1]=v-(p[f[fc:fc+2],2]-z0)
        self.counters['capFacesRemapped']+=int(edit.sum())
    def reserve(self,i,a,b,base,h,depth,label,full=False):
        i=int(i);L=float(self.x.L[i]);a=max(0.,float(a));b=min(L,float(b))
        assert .21<b-a<=L+.01,(i,a,b,L)
        assert i in self.x.ids and self.x.active[i]
        v=dict(i=i,a=a,b=b,z=float(base),h=float(h),deep=float(depth),label=str(label),full=bool(full))
        for old in self.bays[i]:
            if min(b,old['b'])-max(a,old['a'])>.007:raise ValueError(('Overlap',i,label,old,v))
        self.bays[i].append(v)
        self.objects[int(self.x.w[i,6])].add(i)
        self.exclude_windows(i,a,b,base+.005,base+h+.006,full)
    def exclude_windows(self,i,a,b,z0,z1,full=False):
        x=self.x
        if not x.central[i]:return
        k=slice(x.begin[i],x.begin[i+1])
        frame=x.win['frames'][k];u=x.win['u'][k];style=x.win['kinds'][k,0]
        width=frame[:,6]*np.where(np.isin(style,[0,1,4]),1.061,.935)
        height=frame[:,8]*np.where(np.isin(style,[0,1,4]),1.436,1.332)
        blocked=(u+width>a+.043)&(u-width<b-.043)
        if not full:blocked&=(frame[:,2]-height<z1-.097)&(frame[:,2]+height>z0)
        self.keep[k]&=~blocked
    def party_walls(self):
        # A return projected from the adjacent parcel can interfere with
        # an actual new shop even if its main wall lies in another batch.
        # Test the oriented original sill footprint, not a radial exclusion.
        from scipy.spatial import cKDTree
        x=self.x;P=x.win['frames'];walls=x.win['wall']
        centre=P[:,:2]+x.norm[walls]*.186
        radius=P[:,6]*np.where(np.isin(x.win['kinds'][:,0],[0,1,4]),1.071,.945)
        tree=cKDTree(centre)
        before=int(self.keep.sum())
        for i,rows in self.bays.items():
            for k in rows:
                if k['deep']<.06:continue
                span=(k['b']-k['a'])*.5
                depth=k['deep']*.5
                point=x.pos(i,k['a']+span,-depth)
                ids=np.asarray(tree.query_ball_point(point,math.hypot(span,depth)+3.7),'i')
                j=walls[ids];f=P[ids]
                if not len(ids):continue
                delta=centre[ids]-point
                dt=delta@x.t[i];dn=delta@x.norm[i]
                co=x.t[j]@x.t[i];si=x.t[j]@x.norm[i]
                along=np.abs(co);across=np.abs(si)
                # SAT on four axes, with the actual height of each bay.
                mask=(j!=i)&(f[:,2]-f[:,8]*1.436<k['z']+k['h']+.048)&(f[:,2]+f[:,8]*1.436>k['z']-.085)
                mask&=(np.abs(dt)<span+along*radius[ids]+across*.194-.018)&(np.abs(dn)<depth+across*radius[ids]+along*.194-.013)
                mask&=np.abs(dt*co+dn*si)<radius[ids]+span*along+depth*across-.031
                mask&=np.abs(dt*si-dn*co)<.19+span*across+depth*along-.018
                self.keep[ids[mask]]=False
        self.counters['partyWallIntersections']=before-int(self.keep.sum())
    def make_keep(self):
        self.party_walls()
        # x.win is sorted by the target wall for exclusion. Re-establish
        # raw Blender ordering before restoring the instanced prototypes.
        with np.load(D/'windows.npz') as data:
            order=np.argsort(data['wall'],kind='stable')
            mask=np.ones(len(order),'?');mask[order]=self.keep
            assert np.array_equal(data['sources'][order],self.x.win['sources'])
            out={};source=data['sources'];start=0
            for j in np.unique(source):
                ix=np.flatnonzero(source==j)
                assert ix[0]==start and ix[-1]==start+len(ix)-1
                start+=len(ix)
                key=pk.anchors[int(j)]['file']
                o=np.load(R/'raw'/key)
                assert len(o)==len(ix)and np.max(np.abs(o-data['frames'][ix]))<.0001
                out[int(j)]=mask[ix]
            assert start==len(mask)
        np.savez(pk.root/'window_replacements.npz',originalIndex=np.flatnonzero(~mask),wall=self.x.win['wall'][np.argsort(order)][~mask])
        return out
    def trim(self,i0,b,good):
        # Keep any untouched connected section, even inside the same source
        # object. When converting a Blender placeholder remove its entire
        # disconnected object, not just its street-facing polygon.
        x=self.x
        if not x.central[i0]:return
        obj=int(x.w[i0,6]);p=b['p'];f=b['f']
        vid,fc,k=pieces(p,f)
        structural=set(fc[x.w[(x.w[:,6]==obj)&x.active,8].astype('i')])
        lo=np.full((k,3),np.inf);hi=-lo.copy()
        np.minimum.at(lo,vid,p);np.maximum.at(hi,vid,p)
        omit=np.zeros(k,'?')
        for i in sorted(self.objects[obj]):
            local=p[:,:2]-x.p[i]
            u=local@x.t[i];d=local@x.norm[i]
            mn=np.full((k,2),np.inf);mx=-mn.copy()
            np.minimum.at(mn,vid,np.stack((u,d),axis=1));np.maximum.at(mx,vid,np.stack((u,d),axis=1))
            for row in self.bays[i]:
                a,h,bt,deep=row['a'],row['h'],row['z'],row['deep']
                dz=bt+h+.115 if not row['full'] else x.w[i,4]+4.25
                s=(mx[:,0]>a+.018)&(mn[:,0]<row['b']-.018)&(mx[:,1]>-max(deep,.63))&(mn[:,1]<.941)&(hi[:,2]>bt-.48)&(lo[:,2]<dz)
                # An adjacent perpendicular wall may carry trim too, but
                # keep its rear side when it sits well beyond the recess.
                s&=((mx[:,1]+mn[:,1])*.5>-max(deep+.48,1.25))|((lo[:,2]>x.w[i,4]-.94)&row['full'])
                omit|=s
        for j in structural:omit[j]=False
        good[omit[fc]]=False
        self.counters['supersededTrimParts']+=int(omit.sum())
        self.counters['supersededTrimFaces']+=int(omit[fc].sum())
    def patch(self,a,b):
        obj=self.objects_by_name.get(a['geometry'],-1)
        if obj not in self.objects:return b
        if obj in self.rebuilt:raise ValueError(('duplicated geometry',obj))
        self.rebuilt.add(obj)
        x=self.x
        p=b['p'];faces=b['f'];good=np.ones(len(faces),'?')
        assert 'fabric'not in b and 'motion'not in b
        has_ao='ao'in b
        if obj in getattr(self,'vacant',{}):good[self.vacant[obj]]=False
        self.trim(next(iter(self.objects[obj])),b,good)
        self.cap_heights(obj,b)
        new=[];fn=[];uv=[];mat=[];tag=[];ao=[]
        for i in sorted(self.objects[obj]):
            u0=x.p[i];t=x.t[i];normal=x.norm[i];length=float(x.L[i])
            f0=int(x.w[i,8]);zA=float(p[faces[f0,0],2]);zB=float(p[faces[f0,2],2])
            assert np.linalg.norm(p[faces[f0,0],:2]-u0)<.005
            assert np.linalg.norm(p[faces[f0,1],:2]-x.w[i,2:4])<.005
            original=np.unique(faces[f0:f0+2])
            assert len(original)==4 and np.max(abs((p[original,:2]-u0)@normal))<.006,(i,faces[f0:f0+2])
            U=b['uv'][f0]
            ax=(U[1]-U[0])/length;ay=(U[2]-U[1])/(zB-zA)
            if has_ao:
                shade=np.array([b['ao'][f0,0],b['ao'][f0,1],b['ao'][f0,2],b['ao'][f0+1,2]],'f')
            def quad(corners,material=None,shade0=0):
                points=np.asarray(corners,'d')
                pp=np.column_stack((u0+points[:,0,None]*t-normal*points[:,1,None],points[:,2]))
                cross=np.cross(pp[1]-pp[0],pp[2]-pp[0])
                norm=np.linalg.norm(cross)
                if norm<.000002:return
                cross=cross/norm
                indx=[[0,1,2],[0,2,3]]
                new.append(pp)
                fn.append(np.broadcast_to(np.rint(cross*32767.),(2,3,3)))
                if material is None:
                    uv0=U[0]+points[:,0,None]*ax+(points[:,2:3]-zA)*ay
                    uv.append(uv0[indx])
                    mat.extend([b['m'][f0]]*2);tag.extend([b['id'][f0]]*2)
                    if has_ao:
                        st=points[:,0]/length;v=(points[:,2]-zA)/(zB-zA)
                        q=(1-v)*(shade[0]*(1-st)+shade[1]*st)+v*(shade[3]*(1-st)+shade[2]*st)
                        ao.append(q[indx])
                else:
                    q=pk.palette[material]
                    tag.extend([pk.groups[q['shader']]]*2)
                    mat.extend([(q['id']+.5)/512]*2)
                    mode=0 if abs(points[0,0]-points[1,0])>.001 else 1
                    st=points[:,[mode,2 if abs(cross[2])<.53 else 1]]
                    uv.append(st[indx]);ao.append(np.full((2,3),shade0))
            def panel(l,r,bot,top):
                if r-l<.00032 or top-bot<.00033:return
                quad([(l,0,bot),(r,0,bot),(r,0,top),(l,0,top)])
            cuts=sorted([row for row in self.bays[i]if row['deep']>.012],key=lambda q:q['a'])
            if cuts:
                good[f0:f0+2]=False
                prev=0.
                for row in cuts:
                    l=max(row['a']+.027,prev);r=row['b']-.027
                    bottom=max(zA,row['z']-.053)
                    top=min(zB,row['z']+row['h']-.055)
                    depth=row['deep']+.031
                    assert bottom+.47<top and r>l+.108,(i,row,zA,zB)
                    panel(prev,l,zA,zB);panel(l,r,zA,bottom);panel(l,r,top,zB)
                    prev=r
                    # All display sides share a single interior and ceiling.
                    if row.get('wrap'):continue
                    # Correct orientation in the Blender right-handed basis
                    # (local positive y points into the premises).
                    quad([(l,depth,bottom),(r,depth,bottom),(r,depth,top),(l,depth,top)],'Black bronze',132)
                    quad([(l,0,bottom),(l,depth,bottom),(l,depth,top),(l,0,top)],'Recess dark',93)
                    quad([(r,depth,bottom),(r,0,bottom),(r,0,top),(r,depth,top)],'Recess dark',93)
                    quad([(l,0,bottom),(r,0,bottom),(r,depth,bottom),(l,depth,bottom)],'Marl',35)
                    quad([(l,depth,top),(r,depth,top),(r,0,top),(l,0,top)],'Recess',46)
                    self.counters['shopAndDoorRebates']+=1
                panel(prev,length,zA,zB)
        z={k:(v[good]if k not in ('p','nav')else v) for k,v in b.items()}
        if new:
            n=len(new);g=(len(p)+np.arange(n)*4)[:,None,None]+np.array([[[0,1,2],[0,2,3]]])
            z['p']=np.concatenate((p,np.asarray(new,'f').reshape((-1,3))))
            for k,v in [('f',g.reshape(-1,3)),('n',np.concatenate(fn)),('uv',np.concatenate(uv)),('m',mat),('id',tag)]:
                z[k]=np.concatenate((z[k],np.asarray(v,dtype=z[k].dtype)))
            if has_ao:z['ao']=np.concatenate((z['ao'],np.rint(np.concatenate(ao)).astype('u1')))
        if obj in self.slots:
            import facade_slice
            z=facade_slice.adjust(x,obj,z,self.slots)
        return z
    def rebuild(self):
        # Determine the precise batches via the original ledger. A batch can
        # include a non-shop roof or a civic building on the opposite corner.
        # Rebuild those from the exact same originals in the original order.
        terrain=getattr(self,'terrain',None)
        layers=('Blocks','Horizon','Street','Base') if terrain else ('Blocks','Horizon')
        if terrain:
            import street_trees
            if street_trees.extended(pk.stage) and '--with-river-spans' in __import__('sys').argv:layers+=('Vista',)
        source={};rebuild=set();kept=[];old=set();flags=set()
        for row in pk.indexes:
            if row[0].split('_')[0] in layers and row[1].startswith('T_'):
                source[tuple(row[3:6])]=1
                rebuild.add(tuple(row[:3]))
                old.update((row[1],row[2]))
            else:kept.append(row)
        pick=[(j,a)for j,a in enumerate(pk.objs)if (a['layer'],a['name'],a['geometry'])in source and 'eye'not in a and a['track']<0]
        assert len(pick)==len(source)
        pick.extend((j,a)for j,a in enumerate(pk.objs)if a.get('infill'))
        assert not(set(self.objects)-set(j for j,a in pick))
        touched=set()
        for uid in list(pk.actors):
            if uid.split('_')[0]not in layers:continue
            c=pk.actors[uid]['components']
            for k,v in list(c.items()):
                t=(uid,v['mesh'],v['proxy'])
                if t in rebuild:
                    touched.add(t)
                    del c[k]
            if not c:del pk.actors[uid]
        assert touched==rebuild
        pk.indexes[:]=kept
        pk.log('Survey wall cuts',len(self.objects),'objects',len(self.bays),'walls',len(source),'source groups relinked')
        assert not pk.parts and not pk.proxies
        for j,a in pick:
            if j in getattr(self,'vacant',{}) and self.vacant[j].all():
                if j in self.objects:self.rebuilt.add(j)
                self.counters['entireLandingReplaced']+=1
                continue
            op=functools.partial(terrain.transform,j) if terrain else self.patch if j in self.objects else None
            pk.split_static(a,op)
        assert set(self.objects)==self.rebuilt
        pk.flush_tiles()
        referenced={k for j in pk.indexes for k in j[1:3]}
        for m in old-referenced:
            if m and (m.startswith('T_')or m.startswith('P_')):pk.all_meshes.pop(m,None)
        pk.write(pk.root/'shop_openings.json',list(v for l in self.bays.values()for v in l))
        pk.log('Verified',len(self.rebuilt),'edited mesh sources',self.counters['shopAndDoorRebates'],'recesses')
