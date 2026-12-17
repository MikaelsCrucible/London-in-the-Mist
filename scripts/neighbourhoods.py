"""Assemble the compatible 3D rooms behind surveyed street doors. The logical
rows for each shop and entrance remain individually traceable to source,
including when two units share an original single Blender frontage.
"""
from pathlib import Path
import sys,math,csv,re,functools,collections,itertools
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import pack as pk, terraces as x, street_levels as lv
import shopfitters as sf, bricks
from address_book import A,load
from mixed_type import cast,layout
from joinery import Module,rotate
import shapely as sh

def rectangle(i,l,r,d,margin=.0):
    return sh.Polygon([x.pos(i,u,-h)for u,h in [(l+margin,.022),(r-margin,.022),(r-margin,d),(l+margin,d)]])
def available(w,i):
    length=float(x.L[i]);a=0.;gaps=[]
    for start,end in sorted(w.sections[i]):
        if start>a+.008:gaps.append((a,start))
        a=max(a,end)
    if a<length-.008:gaps.append((a,length))
    return gaps
def floorheight(w,i,sales=False):
    if i in w.height0:return w.height0[i]
    g=int(x.wing[i]);h=float(x.househeight[i]);n=int(x.subdivision[g])
    goal=h/n
    if n>1:
        # Do not suppress an extra floor where a shorter shop was measured.
        cap=h-(n-1)*2.516
    else:cap=h-.052
    if x.central[i] and x.original_count[i]:
        sl=slice(x.begin[i],x.begin[i+1]);zz=x.win['frames'][sl,2].astype('d')-x.ground[i]
        low=zz[zz>3.51]
        if len(low):goal=float(np.min(low))*.654
    a=goal+(.351 if sales and not x.central[i] and n>=2 else 0.)
    z=min(max(a,3.067 if sales else 2.999),4.487 if sales else 4.026,max(2.959,cap),h-.041)
    return max(2.48,z)
def duty(w):
    w.height0={};w.rooms=collections.defaultdict(list);w.prebook=collections.defaultdict(list)
    w.unit_list=collections.defaultdict(list)
    w.parcels={};w.notes=[];w.prints=collections.defaultdict(list);w.used=set();w.changed=set()
    w.recorded={int(j):t for j,t in w.data['portals'].items()}
    w.confirmed=collections.defaultdict(list)
    for a in x.doors:w.confirmed[a['wall']].append(a['at'])
    for r in w.data['entries']:
        w.unit_list[int(r['i'])].append(r)
    for i in w.direct:
        for a in w.cut.bays[i]:
            if a['deep']>.0:
                w.rooms[int(x.wing[i])].append(rectangle(i,a['a'],a['b'],a['deep'],.131))
    # Do not cut a door through an original shared return already seen in a photograph.
    for i in list(w.cut.bays):
        if i not in w.direct:
            for q in w.cut.bays[i]:w.sections[i].append((q['a'],q['b']))
    for g,q in enumerate(w.Q):
        if not q['closed'] or g in getattr(w,'hosted',()):continue
        pts=x.p[q['first']:q['end']]
        if len(pts)<3:continue
        a=sh.Polygon(pts)
        if not a.is_valid:a=a.buffer(0.)
        if a.is_empty or a.area<1.645:continue
        w.parcels[g]=a.buffer(.029,join_style=2)
        sh.prepare(w.parcels[g])
    # Reserve the immediate threshold first so the first corner shop we
    # visit cannot occupy the full depth and width of its neighbour.
    for r in w.data['entries']:
        i=r['i'];a=r['s'];b=r['e'];g=r['wing']
        if i in w.direct:continue
        c=r['du'] if r['du']is not None else (a+b)*.5
        c=min(b-.817,max(a+.817,c))
        l=max(a+.076,c-min(1.92,(b-a)*.336));t=min(b-.076,c+min(1.92,(b-a)*.336))
        for d in (2.96,2.189,1.397,.757):
            z=rectangle(i,l,t,d,.018)
            if g in w.parcels and w.parcels[g].covers(z):
                w.prebook[g].append((i,z));break
    for i,rows in w.recorded.items():
        for v in rows:
            u=v['u'];g=int(x.wing[i])
            z=rectangle(i,max(u-.66,.06),min(x.L[i]-.06,u+.66),.55,.03)
            if g in w.parcels and w.parcels[g].covers(z):w.prebook[g].append((i,z))
    w.parcel_index=list(w.parcels)
    w.shapes=list(w.parcels.values());w.adj=sh.STRtree(w.shapes)
def accommodate(w,i,a,b,u,depth,allow=True):
    """Find the largest rectangular cut with a back panel *inside* the
    shell. Clip the inside of acute street corners, preserve the shop width
    in front, and do not let an adjoining room cross the counter."""
    g=int(x.wing[i]);poly=w.parcels.get(g)
    def fits(l,r,d):
        o=rectangle(i,l,r,d,.051)
        if poly is not None and not poly.covers(o):return False
        if allow and any(j!=i and other.intersects(o) for j,other in w.prebook[g]):return False
        for other in w.rooms[g]:
            if other.intersects(o):return False
        return True
    options=[]
    width=b-a
    for d in (depth,depth*.817,depth*.671,depth*.494,depth*.361,1.099,.771,.526,.321):
        d=round(min(depth,d),3)
        if d<.304:continue
        if fits(a,b,d):
            options.append((width*d**.516,a,b,d))
            break
        # Select the containing interval, proceeding from the door towards
        # the inside corners. Parameters are independent for the two returns.
        c=min(b-.611,max(a+.611,u))
        if not fits(c-.573,c+.573,d):continue
        inn,out=c-.573,a
        if fits(a,c+.573,d):inn=a
        else:
            for t in range(7):
                v=(inn+out)*.5
                if fits(v,c+.573,d):inn=v
                else:out=v
        left=inn
        inn,out=c+.573,b
        if fits(left,b,d):inn=b
        else:
            for t in range(7):
                v=(inn+out)*.5
                if fits(left,v,d):inn=v
                else:out=v
        if inn-left>max(1.335,width*.56):
            options.append(((inn-left)*d**.516,left,inn,d))
    if not options:
        if allow:return accommodate(w,i,a,b,u,depth,False)
        return
    _,l,r,d=max(options)
    if l>a+.02 or r<b-.02:w.stats['splayedCorners']+=1
    return l,r,d
def legend(w,i,u,z,y,width,height,label,tone,face,key,space=59,relief=.018):
    if not label:return
    if layout(label,face,space,0) is None:
        face=1
        if layout(label,face,space,0)is None:
            w.notes.append((i,key,'missing printed character',label));return
    grid=tuple(map(int,np.floor(x.pos(i,u,-y)/64.)))
    w.prints[grid].append((i,u,z,y,width,height,label,tone,face,key,space,relief))
    w.stats['typesetSigns']+=1
def natural_bay(t):
    n=max(1,round(t/1.891))
    v=t/n
    k=0 if v<1.408 else 1 if v<2.061 else 2
    return n,k,(1.126,1.763,2.381)[k]
def scaled_lamp(i,x0,z,height,key,scheme):
    if sf.PAINT[scheme][-1] not in ('wood','leaded'):return
    x.put(i,x0,z+height-.059,('Gooseneck',scheme),1.,1.,1.)
def install_glass(w,i,a,b,z,scale,scheme):
    span=b-a
    if span<.009:return
    if span<.427:
        x.put(i,(a+b)*.5,z,('Mullion',scheme),span,1.,scale)
        return
    n,k,ref=natural_bay(span)
    for j in range(n):
        u=a+span*((j+.5)/n)
        x.put(i,u,z,('DisplayLight',scheme,k),span/n/ref,1.,scale)
    w.stats['displayBays']+=n
def display(w,i,l,r,z,height,d,door_spans,role):
    width=r-l;c=(l+r)*.5
    front,second,back,finish=sf.PROPS[role]
    s=height/3.52
    x.put(i,c,z,('Space',finish),width/4.8,(d-.057)/4.,s)
    def setpiece(u,fwd,what,kind='Goods',sx=1.,sy=1.):
        x.put(i,u,z+.058*s,(kind,what),sx,sy,min(1.115,s),-fwd)
        w.stats['windowProps']+=1
    n=max(1,int(round((width-.216)/1.926)))
    W=(width-.191)/n
    if d>.442:
        for j in range(n):
            u=l+.0955+(j+.5)*W
            what=back
            if d<1.05:
                if back=='curtain':what='collection'
                if back=='coat':what='coat'
            if back=='collection' and j%2==1 and role=='dining':what='crockery'
            setpiece(u,d-min(.638,d*.45),what,'Back',W/1.93,min(1.,max(.262,(d-.207)/.933)))
    if d>1.268:
        for k in range(n):
            u=l+.0955+(k+.5)*W
            x.put(i,u,z,('Island',finish),min(1.,W/1.9),1.,s,-min(1.021,d*.459))
        # A separate counter along the back wall is essential for depth.
        if d>3.17:
            for j in range(n):
                u=l+.0955+(j+.5)*W
                category='pay-plain'
                if role in ('coffee','cafe','tea','bakery','cocoa') and j==n//2:category='pay-coffee'
                elif role in sf.WARM:category='craft' if j==n//2 else 'pay-wine'
                elif role in ('dining','pasta','brasserie','noodles','wok','sushi')and j!=n//2:category=front
                elif j!=n//2 and role in ('clothes','tailor','laundry','office','salon','books','grocer','pharmacy','lobby','bakery'):category=second if not second.startswith('pay-') else front
                elif j!=n//2 and j%3==0:continue
                setpiece(u,d-1.524,category,'Goods',min(1.118,W/1.925),min(1.,(d-2.247)/1.21))
    # Leave a clear physical gap in front of each door leaf regardless of
    # how many rooms share the street elevation.
    spans=[];start=l+.104
    for v1,v2 in door_spans:
        if v1-start>.671:spans.append((start,v1-.06))
        start=v2+.06
    if r-start>.768:spans.append((start,r-.104))
    if d>1.524:
        room_for_props=(d-2.049 if d>3.17 else d-.975)
        seq=0
        for a,b in spans:
            size=b-a
            count=max(1,round(size/1.983))
            segment=size/count
            for j in range(count):
                u=a+segment*(j+.5)
                what=front if seq%2==0 else second
                if what.startswith('pay')and d>3.176:what=front
                sy=min((room_for_props-.115)/1.017,1.)
                scale=min(1.174,(segment-.036)/1.9)
                if (what.startswith('seat') and scale<.689)or scale<.448:
                    setpiece(u,room_for_props*.46,'palm','Accent',min(1.,segment/.69),sy)
                else:
                    setpiece(u,min(room_for_props*.479,.836),what,'Goods',scale,sy)
                seq+=1
    num=max(1,math.ceil(width/3.577))
    if d>.704:
        for j in range(num):
            u=l+width*(j+.5)/num
            power=368 if finish=='oak'else 309 if finish=='studio'else 324
            x.fixture(i,u,z+2.291*s,-min(1.476,d*.459),'Tenant '+role,power*min(d*.648,1.),4.75,True)
            if d>3.34:x.fixture(i,u,z+2.265*s,-d+.966,'Shop interior '+role,277,4.4,True)
def record_door(w,i,u,basis,use,number='',delta=0.,identifier=''):
    v=dict(wall=int(i),at=round(float(u),4),use=use,basis=basis,estimated=basis not in ('door_node','survey'),number=number,offsetToRecord=round(float(delta),4),source=identifier)
    x.doors.append(v);w.confirmed[i].append(u)
    if identifier:w.used.add(identifier)
    w.stats['door_'+basis]+=1
    return v
def shop(w,row):
    i=row['i'];key=row['id'];g=int(x.wing[i])
    a=row['s'];b=min(float(x.L[i]),row['e'])
    width=b-a;c=(a+b)*.5
    u0=float(row['du'])if row['du']is not None else c
    u0=min(b-.581,max(a+.581,u0))
    role=sf.activity(row)
    if i in w.direct:
        w.stats['photographedUnits']+=1;return
    if any(min(t,b)-max(l,a)>.006 for l,t in w.sections[i]):
        w.notes.append((i,key,'existing photographed return',row['sign']));return
    k=int(x.styleset[g]);scheme=sf.colours(row,role,k)
    target=min(5.88 if role in sf.WARM else 5.45 if role in sf.FOOD else 4.762,2.94+width*.427)
    fitted=accommodate(w,i,a,b,u0,target)
    if fitted:l,r,d=fitted
    elif row['shape']=='blender_shop':
        w.stats['heldOriginalWindow']+=1
        return
    else:
        # Retain a solid physical leaf and a shallow display where an acute
        # corner cannot seat a full shop. Never project into the next lot.
        l,r,d=a,b,.0
    if x.househeight[i]<2.68:
        w.notes.append((i,key,'insufficient clear height',row['sign']));return
    h=w.height0[i]=floorheight(w,i,True);s=h/3.52
    z=float(x.grade(i,u0))
    if d>.0:
        w.rooms[g].append(rectangle(i,l,r,d,.049))
        w.cut.reserve(i,l,r,z,h*.843,d,key)
        if l-a>.221:w.cut.reserve(i,a,l,z,h-.061,.0,key+'_left')
        if b-r>.221:w.cut.reserve(i,r,b,z,h-.061,.0,key+'_right')
    else:w.cut.reserve(i,a,b,z,h-.035,.0,key)
    # Remove the host panel and any overlapping original low sash within
    # the entire sign height. Keep all worn masonry on untouched sections.
    w.cut.exclude_windows(i,a,b,z-.071,z+h-.034)
    w.sections[i].append((a,b))
    x.put(i,c,z,('Fascia',scheme),width-.006,1.,s)
    for u in (a+.109,b-.109):x.put(i,u,z,('Apron',scheme),1.,1.,s)
    for start,end in ((a+.168,l+.04),(r-.04,b-.168)):
        if end>start+.016:x.put(i,(start+end)*.5,z,('Mullion',scheme),end-start,1.,s)
    start=max(l+.041,a+.195);end=min(r-.041,b-.195)
    candidates=[(u0,row['door'],row['du'])]
    for door in w.recorded.get(i,()):
        u=door['u']
        if door['id']==row['door']or door['id']in w.used or not a+.043<=u<=b-.043:continue
        if not row['door'] and candidates[0][1]=='' and door['kind']not in ('service','home','staircase'):
            v=min(end-.508,max(start+.508,u))
            if abs(v-u)<.599:candidates[0]=(v,door['id'],u)
        elif abs(u-candidates[0][0])>1.171:
            v=min(end-.508,max(start+.508,u))
            if abs(v-u)<.587:candidates.append((v,door['id'],u))
    doors=[]
    for at,ident,original in candidates:
        dbl=bool(r-l>5.689 and (role in sf.WARM or role in ('office','saleroom','lobby','grocer','clothes','dining','brasserie')) and len(candidates)==1 and min(at-start,end-at)>.795)
        ref=1.766 if dbl else 1.134
        span=min(ref,end-start,max(1.007,2*min(at-start,end-at)))
        u=min(end-span*.5,max(start+span*.5,at))
        if any(min(u+span*.5,v2)>max(u-span*.5,v1)-.094 for v1,v2 in doors):continue
        if not ident and end-start-span<1.43 and end-start-span>.47:u=start+span*.5
        doors.append((u-span*.5,u+span*.5))
        x.put(i,u,z,('Business',scheme,dbl),span/ref,1.,s,.229 if d<.251 else 0.)
        w.stats['businessEntrances']+=1
        delta=u-original if original is not None else 0.
        record_door(w,i,u,'door_node' if ident else 'unit_fit',role,'',delta,ident)
    doors.sort();at=start
    for v1,v2 in doors:
        install_glass(w,i,at,v1,z,s,scheme);at=v2
    install_glass(w,i,at,end,z,s,scheme)
    if d>.0:display(w,i,l,r,z,h,d,doors,role)
    else:w.notes.append((i,key,'angled return - shallow shop',row['sign']))
    ink,face=sf.PAINT[scheme][3:5]
    label=row['sign']
    if label:
        legend(w,i,c,z+3.082*s,-.223,min(width-.485,9.875),.369*s,label,ink,face,key,56,.032)
        w.stats['merchantNames']+=1
    else:w.stats['useOnly']+=1
    if width>3.817:
        for u in np.linspace(a+.641,b-.641,max(2,round(width/2.428))):scaled_lamp(i,float(u),z,h,key,scheme)
    w.mirror(i,c,z,width,.123)
    x.stop(i,c,width,z,.291 if d>.251 else .411,2.742*s)
    w.stats['shopFrontages']+=1
    w.stats['shopDepth3m']+=int(d>=3.)
    w.stats['tenancy_'+row['shape']]+=1
    w.stats['foodRegister']+=int(bool(row['fsa']))
    x.retail_log.append(dict(row,actualDoorSpans=doors,z=z,h=h,role=role,finish=scheme,depthBuilt=d,inside=[l,r],method='position + use; representative joinery and visible interior'))

def extras(code):
    name,*args=code
    m=Module()
    if name=='Gooseneck':
        sf.banner_lamp(m,0,-.246,0,'Bronze' if sf.PAINT[args[0]][-1]=='wood' else 'Black bronze',.335)
    elif name=='Mullion':
        wood,trim,metal=sf.PAINT[args[0]][:3]
        m.box((0,-.099,1.342),(1.002,.261,2.688),wood,.009)
        sf.raised(m,0,-.242,.626,.843,.941,wood,trim)
        sf.raised(m,0,-.235,1.767,.841,1.061,trim,wood)
        m.box((0,-.272,.054),(1.,.081,.093),metal,.008)
    elif name=='Accent':sf.plant(m,0,0,0,1.414,.195,'Dressed')
    else:return
    return m.block()
def check_kit(code):
    block=sf.kit(code)
    if block is None:block=extras(code)
    return block
def skip(w,i,key,reason):
    w.notes.append((i,key,reason,''))
def address_key(tag):
    num=tag.get('addr:housenumber','').strip()
    # A range denotes the whole building, not the first house in it.
    if re.fullmatch('[0-9]{1,4}[a-zA-Z]?(?:[-–][0-9]{1,4}[a-zA-Z]?)?',num):return num
    return ''
def street_name(i):
    return x.register['streetNames'][x.roadIndex[i]][1]
def roadkey(street):
    s=street.casefold().strip()
    for a,b in (('road','rd'),('street','st'),('avenue','ave'),('lane','ln'),('place','pl'),('square','sq')):
        if s.endswith(' '+a):s=s[:-len(a)]+b
    return re.sub('[^0-9a-z]','',s)
def pavement(w,i,u,depth=1.55):
    """Threshold and continuous exterior clearance in plan. Use samples only
    outside the face. Include the first metre of an adjacent party wall,
    even if the alley behind it is over 20 metres long."""
    t=x.t[i]*.452
    a=x.pos(i,u,.122);b=x.pos(i,u,depth)
    outside=sh.Polygon([a-t,a+t,b+t,b-t])
    for j in w.adj.query(outside,predicate='intersects'):
        if w.parcel_index[j]!=x.wing[i]:return False
    return True
def approach(w,i,u,minimum=1.4):
    # No door into the neighbour's party wall.
    j=min(4,int(u/x.L[i]*5.))
    if x.roof[i,j]>x.road[i,j]+.234 or x.clearance[i,j]<minimum:return False
    a=x.pos(i,u,.501)
    for b in w.adj.query(sh.Point(a).buffer(.51)):
        if w.parcel_index[b]==x.wing[i]:continue
        if w.shapes[b].contains(sh.Point(a)):return False
    return True

def house(w,i,u,interval,tag,key,kind,reason):
    g=int(x.wing[i]);q=w.Q[g];tags=q['osmTags']
    l,r=interval
    v0=u;pad=min(.801,max(.601,(r-l)*.5-.006))
    if reason=='door_node':pad=min(pad,max(.606,min(u-l,r-u)))
    u=max(l+pad,min(r-pad,u))
    half=min(.87,u-l-.004,r-u-.004)
    if half<.594 or (reason=='door_node' and abs(u-v0)>.692):return False
    if not approach(w,i,u,1.086 if reason=='door_node' else 1.543):return False
    if getattr(w,'residences',False):
        import street_houses
        if street_houses.portal(w,i,u,interval,tag,key,kind,reason):return True
    z=float(x.grade(i,u));h=w.height0[i]=floorheight(w,i)
    scale=min(1.083,(h-.026)/2.963);sx=half/.859
    family=['portland','residential','brick','pale','modern','brick','modern','bronze'][int(x.styleset[g])]
    mode='service' if kind=='service' else 'office' if kind in ('office','shop')or tags.get('building','')in ('office','commercial','hotel','retail','bank') else 'house'
    if mode=='office':family='bronze' if family in('portland','brick','bronze','pale') else 'modern'
    num=address_key(tag)
    if not num and reason!='door_node' and kind!='service':
        num=address_key(tags) if roadkey(street_name(i))==roadkey(tags.get('addr:street','')) else ''
    if num and len(num)>7:num=''
    left=u-half;right=u+half
    if x.househeight[i]<2.67:return False
    poly=w.parcels.get(g)
    # Use the full recessed doorway except where a side alley or a known
    # adjacent shop falls immediately behind this segment.
    deep=0.
    for depth in (.678,.562,.448,.336,.214):
        obj=rectangle(i,left,right,depth,.059)
        if poly is not None and not poly.covers(obj):continue
        if any(s.intersects(obj)for s in w.rooms[g]):continue
        deep=depth;break
    if deep<.1:
        if reason!='door_node':return False
        # Street-side fitting for a concave alley not modelled inside:
        # keep the opening solid rather than cut through a neighbour.
        deep=.0
    else:w.rooms[g].append(obj)
    w.sections[i].append((left,right))
    w.cut.reserve(i,left,right,z,2.923*scale,deep,key)
    outward=.162 if deep<=.1 else 0.
    ds=max(.242,min(1.,deep/.619))
    x.put(i,u,z,('Entry',family,mode),sx,ds,scale,outward)
    if num:
        # Contextual real building numbers only.
        legend(w,i,u+.729*sx,z+1.615*scale,-.396*ds-outward,.161*sx,.089*scale,num,'Vellum',1,key,30,.009)
        w.stats['numberedDoors']+=1
    x.stop(i,u,half*2,z,.351*ds+outward,2.624*scale)
    record_door(w,i,u,reason,mode,num,u-v0 if reason=='door_node'else 0.,key)
    if mode!='service':
        x.fixture(i,u,z+2.411*scale,.244,'Door',22,2.749,False,True)
    return True
def nodes(w):
    for i,rows in sorted(w.recorded.items()):
        for node in rows:
            key=node['id'];u=node['u']
            if key in w.used:continue
            if i in w.direct:
                w.stats['photoEntranceChecked']+=1
                continue
            if any(abs(t-u)<.955 for t in w.confirmed.get(i,())):
                w.stats['entranceConsolidated']+=1
                continue
            if not x.active[i] or x.L[i]<1.39:skip(w,i,key,'short return');continue
            options=sorted((max(0.,l-u,u-r),l,r)for l,r in available(w,i)if r-l>1.202 and l-.041<u<r+.041)
            if options:
                _,a,b=options[0]
                if house(w,i,u,(a,b),node['tags'],key,node['kind'],'door_node'):continue
            skip(w,i,key,'threshold requires manual review')
def original_shops(w):
    """At a Blender shop already authored but unidentified, frame the actual
    shop opening. Never invent a sign, an identity or a commercial use."""
    for i,bays in x.frontshop.items():
        i=int(i)
        if i in w.direct or not x.active[i] or x.househeight[i]<2.913:continue
        if i in w.unit_list:continue
        g=int(x.wing[i]);q=w.Q[g];tag=q['osmTags']
        if not (tag.get('shop') or tag.get('building') in ('shop','retail','supermarket','kiosk') or tag.get('amenity') in ('restaurant','bar','cafe','fast_food','pub','pharmacy')):continue
        if tag.get('building','')in('church','chapel','cathedral','university','school','hospital','government','civic','public'):continue
        for k,(u,width,base,h) in enumerate(bays):
            if any(abs(u-b)<width*.651 for b in w.confirmed.get(i,())):continue
            if not approach(w,i,u,1.391):continue
            gaps=[(max(l,u-width*.52),min(r,u+width*.52))for l,r in available(w,i) if l<u<r]
            if not gaps:continue
            l,r=gaps[0]
            if r-l<2.018:continue
            key='source_shop_'+str(i)+'_'+str(k)
            item=dict(i=i,id=key,wing=g,primary=q['osm'],s=l,e=r,u=u,du=None,shape='blender_shop',type='unidentified',
                 door='',sign='',cuisine='',fsa='',address=q['address'],links=[],evidence=['Blender Shopfront object'],checked='',revision='')
            shop(w,item)
            w.stats['sourceShopReveals']+=int(len(x.retail_log)>0 and x.retail_log[-1]['id']==key)
def infer_doors(w):
    """Every additional entrance here is marked as an estimate, never OSM.
    Prefer an address-matched public pavement, then a named busy frontage.
    Avoid civic/landmark reconstructions, industrial plant and roof parts."""
    already={int(x.wing[i])for i,v in w.confirmed.items() if v}
    for g,q in enumerate(w.Q):
        if g in already or not q['closed'] or not q['osm'] or w.levels[g] is None:continue
        tag=q['osmTags'];kind=tag.get('building:use',tag.get('building',''))
        # This particular footprint is on Savoy Pier, not a terraced
        # house on Victoria Embankment. It has a separate waterfront use.
        if q['osm'] in (1256346289,1412729342):continue
        if kind not in ('yes','detached','residential','house','apartments','terrace','dormitory','semi-detached','semidetached_house','townhouse','flats','hotel','commercial','office','retail','shop','bank','hostel','pub'):continue
        if q['area']<17.4 or q['area']>10600. or q['intersectionOverUnion']<.547:continue
        start=q['first'];end=q['end']
        named=roadkey(tag.get('addr:street',''))
        address=bool(named and tag.get('addr:housenumber'))
        options=[]
        for i in range(start,end):
            if not x.active[i]or x.househeight[i]<2.788 or x.L[i]<1.913 or i in w.direct:continue
            street=roadkey(street_name(i))
            match=bool(street and named and street==named)
            if named and street and not match:continue
            if not x.facade_clear[i] or x.alignment[i]<.505 or x.streetDist[i]>(27.9 if match else 19.2):continue
            if not street and not address and kind=='yes':continue
            if x.househeight[i]>62. and not match:continue
            for l,t in available(w,i):
                width=t-l
                if width<1.932:continue
                # An unfilled ground-floor gap between original windows is
                # preferred over cutting a new leaf through a surveyed sill.
                mid=(l+t)*.5;little=0.
                if x.central[i]:
                    ix=slice(x.begin[i],x.begin[i+1]);low=x.win['frames'][ix,2]<x.ground[i]+3.482
                    uu=x.win['u'][ix][low];uu=np.sort(uu[(uu>l)&(uu<t)])
                    if len(uu)>0:
                        gaps=sorted([(min(b-a,3.441)-abs((a+b)*.5-mid)*.034,(a+b)*.5) for a,b in zip([l,*uu],[*uu,t]) if b-a>2.67])
                        if gaps:mid=gaps[-1][1];little=.884
                if getattr(w,'infill',False):
                    # Prefer the clear central bay. An oblique neighbouring
                    # wall may cut off just the middle of this facade.
                    span=(t-l)*.5-.952
                    choices=[mid]+[(l+t)*.5+span*d for d in (-.51,.51,-.899,.899)]
                    pick=next((v for v in choices if approach(w,i,v,1.824) and pavement(w,i,v)),None)
                    if pick is None:continue
                    mid=pick
                elif not approach(w,i,mid,1.824):continue
                score=match*7.+float(x.alignment[i])*2.1+min(width*.097,1.716)+bool(street)*1.1-x.streetDist[i]*.125+little
                options.append((score,i,mid,l,t,match))
        for score,i,u,l,t,match in sorted(options,reverse=True):
            if score<.94:continue
            reason='address_estimate' if match and address else 'footprint_estimate'
            record=tag if reason=='address_estimate'else {}
            if house(w,i,u,(l,t),record,'footprint_'+str(q['osm'])+'_'+str(i),kind,reason):break
def install_lettering(w):
    from streets import simple_mesh
    count=0;fig=0;rows=[]
    for ij,panel in sorted(w.prints.items()):
        m=Module();origin=pk.core('Terraces',*ij)
        for i,u,z,y,width,height,label,tone,face,key,space,depth in panel:
            m.xform=rotate(x.angle[i],'z')
            xy=x.pos(i,u,-y);m.t=np.array([*xy,z])-origin
            a,b=cast(m,label,0,0,0,width,height,tone,face,space,depth,0)
            assert a>.0001 and b>.0001,(i,label,face)
            rows.append((i,key,*ij,float(u),float(xy[0]),float(xy[1]),float(z),a,b,label,tone,face))
        b=m.block()
        fig+=len(b['f'])
        for mesh,family in simple_mesh(b,'Proto'):
            pk.add('Terraces',ij,'Inscribed fasciae',mesh,pk.identity(origin),'Typeset',rawid='sign_register.csv')
            count+=1
    with (pk.root/'sign_register.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        doc=csv.writer(fp);doc.writerow(('wall','record','cell east','cell north','offset','easting','northing','height','width','nominal height','text','material','typeface'))
        doc.writerows(rows)
    w.stats['localSignMeshes']=count;w.stats['localSignTris']=fig
    pk.log('Local lettering',count,'pages',fig,'triangles')

def blank(i,l,r,z,h,k):
    if r-l<.028 or h<.079:return
    x.put(i,(l+r)*.5,z,('Plain',k),(r-l)/bricks.W,1.,h/bricks.H)
def module_widths(w,i,l,r):
    # The Metres UV inherited from the original distant material has
    # period 1/.373 m. Clip that actual grid on the two corner returns.
    ux,slope=w.wall_pitch[i]
    if r-l<1.578 or abs(slope)<.6:return []
    # The newly measured houses never had a distant shader grid. Use the
    # whole facade as the module, aligning the centre line of each sash
    # stack with its neighbours, including 4.54-4.77m narrow plots.
    if getattr(w,'infill',False) and w.Q[x.wing[i]].get('infill'):
        apt=w.Q[x.wing[i]]['osmTags']
        walls=apt.get('building','')
        pitch=2.253 if walls in ('house','terrace','detached','residential','retail','apartments') else 2.438
        return [(l,r,max(1,math.floor((r-l)/pitch+.51)))]
    a=ux*.373+l*slope*.373;b=ux*.373+r*slope*.373
    inc=1./abs(slope*.373)
    first=math.ceil(min(a,b)-.5+.753/inc)
    last=math.floor(max(a,b)-.5-.753/inc)
    if last<first:
        if r-l>2.116:return [(l,r,1)]
        return []
    cen=(first+.5-ux*.373)/(.373*slope) if slope>0 else (last+.5-ux*.373)/(.373*slope)
    count=last-first+1
    if count==1:return [(l,r,max(1,round((r-l)/2.587)))if getattr(w,'infill',False) and r-l>=4.29 else (l,r,1)]
    parts=[(l,float(cen+.5*inc),1)]
    if count>2:parts.append((float(cen+inc*.5),float(cen+inc*(count-1.5)),count-2))
    parts.append((float(cen+(count-1.5)*inc),r,1))
    return parts
def compose(w,i,l,r,z,dy,rows,k):
    if r-l<.031 or dy<.186 or rows<1:return
    columns=module_widths(w,i,l,r)
    if not columns or dy<2.319:
        blank(i,l,r,z,dy*rows,k);return
    for a,b,ncols in columns:
        spacing=(b-a)/ncols
        if getattr(w,'infill',False)and spacing>=4.541:
            ncols=max(2,round((b-a)/2.517));spacing=(b-a)/ncols
        if not (1.45<spacing<4.541):
            blank(i,a,b,z,dy*rows,k);continue
        steps=0
        while steps<rows:
            v=min(4,rows-steps)
            for j in range(0,ncols,4):
                cols=min(4,ncols-j)
                key=('Bays',k,cols,v)
                x.put(i,a+(j+cols*.5)*spacing,z+dy*steps,key,spacing/bricks.W,1.,dy/bricks.H)
                w.stats['translatedHorizonWindows']+=cols*v
            steps+=v
def spare(w,i,l,r):
    span=l
    for a,b in sorted(w.partials[i]):
        if b<span:continue
        if a>=r:break
        if span+.011<a:yield span,a
        span=max(span,b)
    if r>span+.011:yield span,r
def band(w,i,k,l,r,z,h,storeys):
    if i in w.partials:
        for a,b in spare(w,i,l,r):band0(w,i,k,a,b,z,h,storeys)
    else:band0(w,i,k,l,r,z,h,storeys)
def band0(w,i,k,l,r,z,h,storeys):
    # Restrict openings to exposed floors. On a party wall the adjoining
    # roof hides individual columns to different heights, not a whole street.
    length=float(x.L[i]);ds=x.roof[i]
    delta=float(x.w[i,4]-x.ground[i]-x.househeight[i])
    if max(ds)<z+.219:
        compose(w,i,l,r,z,h,storeys,k);return
    masks=[]
    # Roof samples refer to the original AOD surface. Apply this plot's
    # change of datum when comparing the adjacent roof height.
    for j,z0 in enumerate(ds):
        if z0>3.:z0-=delta
        skip=int(np.clip(math.ceil((z0-z)/h-.169),0,storeys)) if z0>z+.219 else 0
        masks.append(skip)
    if min(masks)==max(masks):
        m=masks[0]
        if m<storeys:compose(w,i,l,r,z+h*m,h,storeys-m,k)
        return
    a=l;current=masks[min(4,int(5*a/length))]
    for j in range(1,6):
        end=min(r,length*j/5.)
        if end<=a:continue
        if j==5 or end>=r-.001 or masks[j]!=current:
            if current<storeys:
                compose(w,i,a,end,z+h*current,h,storeys-current,k)
            if end>=r-.001:break
            current=masks[j];a=end
def upper_cladding(w):
    # The neighbouring central stock uses authentic Blender geometry,
    # 112,816 original sash transforms. No outer grid is applied over it.
    for ix in np.flatnonzero(x.active&~x.central):
        i=int(ix);g=int(x.wing[i]);q=w.Q[g]
        orig=x.reverse[int(x.w[i,5])]
        if not orig.startswith('Beyond'):continue
        h=float(x.househeight[i]);wid=float(x.L[i]);z=float(x.ground[i])
        if h<1.876 or wid<.231:continue
        k=int(x.styleset[g]);levels=int(x.subdivision[g])
        use=q['osmTags'].get('building','')
        visible=bool(min(x.roof[i])<z+.25)
        if q['osm']==1256346289:
            blank(i,0.,wid,z,h,4)
            continue
        if visible and use in ('garage','garages','shed','roof','substation','transformer_tower','construction','ruins','greenhouse','canopy','bridge','service','hut'):
            blank(i,0.,wid,z,h,k)
            continue
        if levels>0:
            if i in w.height0 or w.sections.get(i):
                groundlevel=w.height0.get(i,min(3.529,h))
                for a,b in available(w,i):
                    band(w,i,k,a,b,z,groundlevel,1)
                    if b-a>.397 and x.coverage(i,(a+b)*.5):x.stop(i,(a+b)*.5,b-a,z,.253,groundlevel)
                # Fill the solid wall from a residential lintel up to the
                # suspended floor, obscuring any ghost of the source grid.
                if groundlevel>2.964:
                    for a0 in w.cut.bays[i]:
                        if a0['h']>groundlevel-.22 or a0['full'] or a0['label'].endswith(('_right','_left')):continue
                        if a0['label'].startswith(('footprint_','n')) and abs(a0['h']-min(1.083,(groundlevel-.026)/2.963)*2.923)<.01:
                            lim=min(groundlevel-.005,a0['h']+.036)
                            blank(i,a0['a'],a0['b'],z+lim,groundlevel-lim,k)
                if levels>1:
                    band(w,i,k,0.,wid,z+groundlevel,(h-groundlevel)/(levels-1),levels-1)
                elif h>groundlevel+.046:blank(i,0.,wid,z+groundlevel,h-groundlevel,k)
            else:
                band(w,i,k,0.,wid,z,h/levels,levels)
                if visible and wid>.511:x.stop(i,wid*.5,wid,z,.238,min(3.1,h))
        # Flashing and a sill at the existing height limit. No invented
        # balconies, stair towers, extra chimneys or signs on the roofscape.
        if wid>1.317 and min(x.roof[i])<x.w[i,4]-.24 and h>3.734:
            for a,b in spare(w,i,0.,wid):
                x.put(i,(a+b)*.5,z+h,('Drip',k),b-a,1.,1.)
        if not i%16000:pk.log('Elevations',i,len(x.groups),int(x.wallcounts.sum()))
def cladding(code):
    typ=code[0]
    if typ=='Bays':return bricks.unitblock(*code[1:])
    if typ=='Plain':
        m=Module();k=code[1];wall,trim=bricks.KIT[k][:2]
        m.box((0,-.046,bricks.H*.5),(bricks.W,.316,bricks.H),wall)
        return m.block()
    if typ=='Drip':
        m=Module();k=code[1];wall,trim=bricks.KIT[k][:2]
        m.box((0,-.092,-.059),(1.,.469,.127),trim,.003)
        m.box((0,-.062,.017),(1.,.487,.036),'Dull lead',.003)
        m.box((0,-.261,-.113),(1.,.041,.092),'Nickel'if k in (4,6)else 'Reveals',.004)
        if k not in (4,6,7):
            m.box((0,-.231,-.14),(1.,.085,.077),trim,.004)
        return m.block()
_cached={}
def prototypes(code):
    if code in _cached:return _cached[code]
    obj=check_kit(code)
    if obj is None and code[0].startswith('House'):
        import row_joinery
        obj=row_joinery.kit(code)
    if obj is None:obj=cladding(code)
    if obj is None:raise KeyError(code)
    from streets import simple_mesh
    models=[key for key,_ in simple_mesh(obj,'Proto')]
    assert models
    _cached[code]=models
    return models
def ledger(w):
    with (pk.root/'doorway_review.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        y=csv.writer(fp);y.writerow(['wall','record','reason','sign']);y.writerows(w.notes)
    with (pk.root/'tenants.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        y=csv.writer(fp)
        y.writerow(['trade','wall','start','end','name displayed','address','type','fit-out class','check date','last OSM edit','FSA match','front geometry','room depth','street doorway start/end','evidence','links'])
        for a in x.retail_log:
            y.writerow([a['id'],a['i'],a['s'],a['e'],a['sign'],a['address'],a['type'],a['role'],a['checked'],a['revision'],a['fsa'],a['shape'],round(a['depthBuilt'],4),a['actualDoorSpans'],'|'.join(a['evidence']),' '.join(a['links'])])
    with (pk.root/'entrances.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        y=csv.writer(fp);y.writerow(['wall','street','offset','door use','basis','estimated position','house number','distance to record','record','east','north','level'])
        for a in x.doors:
            i=a['wall'];u=a['at']
            y.writerow([i,street_name(i),u,a['use'],a['basis'],a['estimated'],a.get('number',''),a.get('offsetToRecord',0),a.get('source',''),*x.pos(i,u,0.),a.get('threshold',x.grade(i,u))])
    by_wing=set(int(x.wing[a['wall']])for a in x.doors)
    w.stats['wingsWithEntrances']=len(by_wing)
    w.stats['needsManualReview']=len(w.notes)
    with (pk.root/'door_coverage.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        y=csv.writer(fp);y.writerow(['wing','OSM','source','address','wing or building has a new door','status'])
        for g,q in enumerate(w.Q):
            status='recorded'if g in by_wing else 'partial footprint'if not q['closed']else 'no matched footprint'if not q['osm']else 'source geometry retained'
            y.writerow([g,q['osm'],q['original'],q['address'],g in by_wing,status])
    pk.log('Survey ledger',len(x.doors),'doors',len(by_wing),'occupied wings',len(w.notes),'review items')
def plan(w):
    lv.rebase(w)
    if getattr(w,'streetslope',False):
        import city_grade
        w.terrain=city_grade.Grade(w)
    duty(w)
    if getattr(w,'survey_hosts',False):
        import street_fragments
        street_fragments.survey(w)
    for i,rows in w.unit_list.items():
        for r in rows:
            if r['id'] not in w.cut_units:shop(w,r)
    if getattr(w,'residences',False):
        import street_houses
        street_houses.load_sites(w)
    nodes(w);original_shops(w);infer_doors(w)
    if getattr(w,'residences',False):street_houses.report(w)
    pk.log('Accepted',len(x.retail_log),'windows',len(x.doors),'entrances')
    upper_cladding(w)
    ledger(w)
    pk.log('Details',dict(w.stats))
def finish(w):
    install_lettering(w)
    # All new registrations resolve through this explicit set. Legacy
    # ad-hoc shop generators are excluded, including all of their names.
    x.mesh_ids=prototypes
    x.install()
