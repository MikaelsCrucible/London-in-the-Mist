"""Outer carriageway survey. Work from features, never from a generated street grid.
OSM geometry is retained. Only the transverse widths are reconstructed, with a
record for each section. All processing in EPSG:27700 on the scene's own origin.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from public_sites import *
from scipy.ndimage import gaussian_filter1d,median_filter
import json,re
from math import pi
Root=Site/'roads'
Root.mkdir(exist_ok=True)
OUTER=sh.box(-2308.,-2307.,2308.,1768.)
CORE=sh.box(-702.,-821.,523.,487.)
ACTIVE=OUTER.difference(CORE)
MOTORS={'trunk','primary','secondary','tertiary','unclassified','residential','living_street','service','primary_link','trunk_link','tertiary_link','secondary_link','busway'}
MAIN={'trunk','primary','secondary','tertiary','primary_link','trunk_link','tertiary_link','secondary_link','busway'}
STONE={'paving_stones','cobblestone','sett','unhewn_cobblestone','brick','bricks','tiles','stone','paving_stones:30'}
STANDARDS=['https://www.westminster.gov.uk/media/document/materials-palette-appendix-1#page=10',
 'https://www.cityoflondon.gov.uk/assets/Services-Environment/public-realm-technical-manual-2016.pdf#page=18',
 'https://newsite.cityoflondon.gov.uk/assets/Services-Environment/city-public-realm-toolkit-2024.pdf#page=16']
def geometry(tag,key=None):
    return sh.from_wkb((Root/((tag if not key else str(key)+'_'+tag)+'.wkb')).read_bytes())
def record(tag,shape,key=None):
    (Root/((tag if not key else str(key)+'_'+tag)+'.wkb')).write_bytes(sh.to_wkb(shape))
def blocks(items,grid=.002):
    shapes=np.asarray(items)
    shapes=sh.get_parts(shapes)
    shapes=shapes[(sh.get_type_id(shapes)==3)&(sh.area(shapes)>1.e-5)]
    if not len(shapes):return sh.Polygon()
    bad=~sh.is_valid(shapes)
    if bad.any():shapes[bad]=sh.buffer(shapes[bad],0.)
    g=sh.union_all(shapes,grid_size=grid)
    return sh.set_precision(g,0.)
def database():
    db=load(A/'public_realm.json')
    meta=load(Site/'road_attributes.json')
    return [(k,t|meta.get(str(k),{}),v)for k,t,v in db['way']]
def outside(t):
    if t.get('location')in('underground','indoor','roof')or t.get('indoor')in('yes','corridor')or t.get('area')=='yes':return False
    if t.get('level','0')not in ('0','0.0','G','ground','0;1') or t.get('layer','0')not in('ground','0'):return False
    if t.get('covered')in ('yes','arcade')or t.get('bridge','no')!='no'or t.get('tunnel','no')!='no':return False
    if t.get('access')in ('no','private','customers','permit')or t.get('service')in ('slipway','parking_aisle','drive-through'):return False
    return True
def eligible(ways):
    for k,t,v in ways:
        if not outside(t)or t.get('highway')not in MOTORS:continue
        q=sh.LineString(v)
        if q.length<.328 or not q.intersects(ACTIVE):continue
        yield k,t,q
def old_surfaces():
    o=pk.objs[76]
    tri=pk.prep(o,True);faces=tri['p'][tri['f']]
    positive=np.cross(faces[:,1]-faces[:,0],faces[:,2]-faces[:,0])[:,2]>.00001
    ids=pk.raw(o['geometry'])['m']
    for k,name in [(0,'old'),(2,'walk'),(4,'sett')]:
        pts=faces[positive & (ids==k)]
        if k!=4:
            high=(pts.mean(1)[:,0]<0)*.02
            floors=(5.171 if k==0 else 5.134)+high
            pts=pts[np.abs(pts[:,:,2].mean(1)-floors)<.0038]
        shapes=sh.polygons(pts[:,:,:2])
        out=blocks(shapes)
        record(name,out)
        pk.log('Existing',name,len(pts),round(out.area,2),[round(f,2) for f in out.bounds])
    # Shoreline is the upper walk face of the model, without water or bridges.
    g=pk.prep(pk.objs[0],True)
    tri=g['p'][g['f']]
    face=tri[(tri[:,:,2].min(1)>2.)&(np.abs(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])[:,2])>.000001)]
    dry=blocks(sh.polygons(face[:,:,:2]))
    record('dryland',dry)
    pk.log('banks',dry.area,dry.bounds)
    water=sh.difference(sh.box(-2150.,-2150.,2150.,1600.),dry,grid_size=.004)
    record('water',water)
    green=pk.prep(pk.objs[75],True)
    tri=green['p'][green['f']]
    a=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])[:,2]
    record('green',blocks(sh.polygons(tri[a>.0001,:,:2])))
    for key in ('old','walk','sett','dryland','green','water'):
        g=geometry(key);pk.log('points',key,sh.get_num_coordinates(g),'components',sh.get_num_geometries(g))

class Crossings:
    """Match parallel measured kerb segments and labelled sidewalks to
    perpendicular samples. A side road cutting the sample is not an edge."""
    def __init__(self,ways):
        self.items=[]
        for k,t,v in ways:
            if not outside(t):continue
            kerb=t.get('barrier')=='kerb'
            mark=t.get('footway')=='sidewalk'
            if not(kerb or mark):continue
            self.items.append((k,1 if kerb else 2,np.array(v)))
        self.lines=np.concatenate([np.stack([v[:-1],v[1:]],axis=1)for k,r,v in self.items])
        ix=np.repeat(np.arange(len(self.items)),[len(v)-1 for k,r,v in self.items])
        self.kind=np.array([a[1]for a in self.items],'i')[ix]
        self.keys=np.array([a[0]for a in self.items],'i8')[ix]
        self.tree=sh.STRtree(sh.linestrings(self.lines))
    def widths(self,p,n,approx):
        m=len(p);reach=np.maximum(approx+3.994,6.429)
        rays=sh.linestrings(np.stack([p,p+n*reach[:,None]],1))
        a,b=self.tree.query(rays,predicate='intersects')
        seg=self.lines[b]
        e=seg[:,1]-seg[:,0]
        length=np.sqrt((e**2).sum(1))
        parallel=np.abs(np.sum(n[a]*e,axis=1))<.544*length
        edge=np.stack([-e[:,1],e[:,0]],1)
        d=np.sum((seg[:,0]-p[a])*edge,1)/np.where(parallel,np.sum(n[a]*edge,1),1.)
        good=parallel&(d>np.maximum(1.078,.437*approx[a]))&(d<reach[a]+.02)
        k=self.kind[b]
        # Prefer a kerb record over the inferred edge of a footway.
        price=np.where(k==1,d,d+6.139)
        take=np.flatnonzero(good)
        sort=take[np.argsort(price[take])]
        identity,j=np.unique(a[sort],return_index=True)
        w=sort[j]
        how=np.zeros(m,'i');width=approx.copy();ref=np.zeros(m,'i8')
        how[identity]=k[w]
        width[identity]=d[w]
        ref[identity]=self.keys[b[w]]
        return width,how,ref

def basis(t):
    h=t['highway']
    if re.match(r'^\d+(?:\.\d+)?(?:\s*m)?$',t.get('width','')):
        span=float(t['width'].replace('m','').strip())
        if 1.98<=span<=28.:return span,'width'
    lanes=t.get('lanes','')
    if lanes.isdigit()and 0<int(lanes)<8:
        count=int(lanes)
        lane=3.08 if h in MAIN else 2.917
        return max(3.29,count*lane+.348),'lanes'
    if h=='service':return (2.948 if t.get('service')in ('alley','driveway')else 3.662),'typology'
    if h in ('residential','living_street'):return 5.237 if t.get('oneway')=='yes'else 5.98,'typology'
    if t.get('oneway')in ('yes','-1'):return (5.948 if h in MAIN else 4.774),'typology'
    return (7.521 if h in ('primary','trunk')else 6.592 if h in MAIN else 5.99),'typology'

def sampling(w):
    stamps=[];xy=[];normal=[];initial=[];rows=[];length=0
    for k,t,line in eligible(w):
        q=sh.get_coordinates(sh.segmentize(line.simplify(.059),4.328))
        dq=np.linalg.norm(np.diff(q,axis=0),axis=1)
        q=q[np.r_[True,dq>.036]]
        if len(q)<2:continue
        s=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
        def at(step):return np.stack([np.interp(step,s,q[:,j])for j in range(2)],1)
        heading=at(s+1.292)-at(s-1.292)
        n=np.stack([-heading[:,1],heading[:,0]],1)
        speed=np.linalg.norm(n,axis=1)
        n/=np.maximum(.001,speed)[:,None]
        n[speed<.051]=[0.,1.]
        span,reason=basis(t)
        stamps.append(k);xy.append(q);normal.append(n);initial.extend([span*.5]*len(q))
        rows.append((k,t,s,reason,slice(length,length+len(q))))
        length+=len(q)
    return np.vstack(xy),np.vstack(normal),np.array(initial),rows

def profile():
    w=database()
    p,n,h,rows=sampling(w)
    pk.log('road sections',len(rows),len(p))
    cross=Crossings(w)
    old=geometry('old');sh.prepare(old)
    inside=sh.contains_xy(old,*p.T)
    out=[];distance=collections.Counter()
    for sign in (1.,-1.):
        width,how,ref=cross.widths(p,n*sign,h)
        kerb=how==1;walk=how==2
        # Sidewalk centreline is commonly 0.8-1.9 m from an edge.
        # Bias to a measured road width where both are available.
        width[walk]=np.maximum(1.298,
            np.clip(width[walk]-1.252,np.maximum(1.269,h[walk]*.61),h[walk]+1.381))
        # Do not reduce a straight stretch solely because the footway
        # crosses near a line end or turns a corner.
        width[walk]=.649*width[walk]+.351*h[walk]
        how[kerb&(width>h+3.78)]=0
        width[how==0]=h[how==0]
        pk.log('Transverse constraints',sign,collections.Counter(how.tolist()))
        out.append((width,how,ref))
    report=[];shapes=[];type_ids=[]
    for k,t,s,why,ii in rows:
        banks=[];descriptions=[]
        for sign,(width,how,ref) in zip([1.,-1.],out):
            wt=width[ii];code=how[ii]
            blend=.82 if why=='width'else .285 if why=='lanes'else .08
            use=np.where(code==2,wt*(1.-blend)+h[ii]*blend,wt)
            if (code==1).any()and (code==0).any():
                gaps=code==0
                normal=np.interp(s,s[~gaps],use[~gaps])
                use[gaps]=normal[gaps]*.57+use[gaps]*.43
            if len(use)>2:
                smooth=gaussian_filter1d(median_filter(use,3,mode='nearest'),.766,mode='nearest')
                use=np.where(code==1,.623*use+.377*smooth,.278*use+.722*smooth)
            for j in range(1,len(use)):
                deltamax=.11+.292*(s[j]-s[j-1])
                use[j]=max(use[j-1]-deltamax,min(use[j-1]+deltamax,use[j]))
            banks.append(use)
            ids=np.unique(ref[ii]);ids=ids[ids!=0]
            descriptions.append([int((code==1).sum()),int((code==2).sum()),float(np.median(use)),' '.join(map(str,ids))])
        a,b=banks
        q=p[ii]
        edge=q+n[ii]*a[:,None];opp=q-n[ii]*b[:,None]
        # Extend midpoints to round the junction between separately tagged ways.
        # Shape follows both sides rather than a constant-width line buffer.
        shape=sh.Polygon(np.vstack([edge,opp[::-1]]))
        if not shape.is_valid:shape=shape.buffer(.001)
        if not shape.area:continue
        tip=[]
        for v in (0,-1):
            r=(a[v]+b[v])*.5
            tip.append(sh.Point(q[v]+n[ii][v]*.5*(a[v]-b[v])).buffer(max(.134,r-.006),quad_segs=4))
        surface=t.get('surface','')
        stony=surface in STONE
        if stony:category='setts'
        elif t['highway']=='service' and surface in ('concrete',''):category='yard'
        else:category='road'
        shapes.append(sh.union_all([shape,*tip]))
        type_ids.append(category)
        j=len(s);length=sh.LineString(q).intersection(ACTIVE).length
        distance[category]+=length
        report.append([k,t.get('name',''),t['highway'],surface,category,round(length,3),why,j,int(inside[ii].sum()),*descriptions[0],*descriptions[1]])
    pk.log('Surface m',distance,len(report))
    with (Root/'sections.csv').open('w',encoding='utf-8-sig',newline='')as f:
        dst=csv.writer(f);dst.writerow('way name highway surface finish metres widthBasis samples existing kerbL footwayL left refsL kerbR footwayR right refsR'.split())
        dst.writerows(report)
    buf=sh.to_wkb(np.array(shapes))
    np.savez(Root/'sections.npz',sizes=np.array([len(s)for s in buf],'<i4'),data=np.frombuffer(b''.join(buf),np.uint8),
       kinds=np.array(type_ids),keys=np.array([r[0]for r in report],'<i8'))
    area={}
    for name in ('road','yard','setts'):
        group=blocks(np.array(shapes)[np.array(type_ids)==name],.006)
        record('routes_'+name,group)
        area[name]=round(group.area)
        pk.log(name,'area',area[name])
    return report
if __name__=='__main__':
    if '--baseline'in sys.argv:old_surfaces()
    profile()
