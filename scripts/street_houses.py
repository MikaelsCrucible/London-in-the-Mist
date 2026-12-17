"""Place a complete measured residence before cutting anonymous doors.
Run only on ordinary eligible street sides. Never move a recorded entrance,
infer an address or synthesize a shop to fill a residential gap.
"""
from pathlib import Path
import sys,collections,csv,re,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from address_book import load,R
import neighbourhoods as n
import terraces as x
import pack as pk
from london_rows import Front,design,NHLE
from row_joinery import W,H
T=R/'build/tenements'
def load_sites(w):
    w.history=load(T/'historic_matches.json')['entries']
    w.age=load(T/'building_era.json')['entries']
    w.facelift={};w.pitch_sides={}
    w.frontage_tests=[]
    w.mixed={int(x.wing[i]) for i in w.unit_list if w.unit_list[i]}
    w.node_counts=collections.Counter(int(x.wing[i])for i in w.recorded for v in w.recorded[i])
    with np.load(T/'terrace_sections.npz')as data:w.returns=data['roof'];w.spread=data['spread']
    assert len(w.history)==len(w.age)==len(w.Q)and len(x.w)==len(w.returns)
def measured(w,i):
    sec=w.returns[i];spread=w.spread[i]
    a=sec[4:15]
    good=a[np.isfinite(a)&(a>3.58)&(spread[4:15]<1.4)]
    if len(good)<5:return
    q=np.percentile(good,[25,50,75])
    if q[2]-q[0]>3.09:return
    return round(float(q[1]),3)
def kind_of(w,g,i,tag,number):
    info=w.history[g];era=w.age[g];key=info.get('id')
    width=x.L[i];height=x.househeight[i]
    record=design(key,number)
    street=tag.get('addr:street','')
    if record and n.roadkey(street)==n.roadkey(n.street_name(i)):
        return record,'documented',key
    land=tag.get('building:use',tag.get('building',''))
    if not (land in ('house','residential','detached','terrace','apartments','townhouse','flats','semi-detached','semidetached_house') or (era.get('building_use')=='residential only' and land=='yes')):return None
    # Recorded type, era and constraints supply a restrained contextual
    # assembly only. Escalate to an authored elevation when photos arrive.
    if width<3.97 or width>13.881 or height<5.39 or height>26.1:return None
    if tag.get('shop') or tag.get('amenity') or tag.get('tourism'):return None
    style=int(x.styleset[g]);bands=era.get('construction_age_band')
    material={0:'stone',1:'stock',2:'red',3:'render',4:'concrete',5:'brown',6:'zinc',7:'stone'}[style]
    nf=int(x.subdivision[g])
    if nf<2 or nf>7 or not 2.602<height/nf<4.7:return None
    bays=max(2,round(width/(2.597 if nf<=4 else 2.874)))
    has_finished=bool(tag.get('building:material') or tag.get('building:colour'))
    if street=='Groom Place' and width<9.27:
        # 2026 public views, shop signs and full glazed garages. Never
        # apply a stable front to an unrelated nearby detached residence.
        return Front('Groom Place',nf,bays,'render',material,'carriage','coach','bar','mould','flat',feature='mews'),'street photo',0
    if bands in ('pre-1900','1900-1929') and nf<=5 and material not in ('zinc','concrete'):
        age0=bands=='pre-1900'
        window='margin' if material in ('render','stone') else ('bar' if age0 else 'thin')
        door=('square' if material in ('render','stone') else 'fan') if age0 else 'bracket'
        low='channel' if material=='render' else material
        top='mould' if material in ('render','stone') else 'flat'
        side=0 if bays>3 and bays%2 else -1
        return Front('Period housing',nf,bays,low,material,door,'square',window,top,top,crown='stone',side=side),'recorded era',0
    if bands in ('1930-1949','1950-1966','1967-1982','1983-1995','1996-2011','2012-onwards'):
        if bands in ('1930-1949','1950-1966'):
            return Front('Interwar or postwar',nf,bays,material,material,'bracket','square','casements',side=1),'recorded era',0
        return Front('Later housing',nf,bays,material,material,'apartment','square','plain',side=-1),'recorded era',0
    if info.get('id') and nf<=5 and material in ('stock','brown','red','render','stone'):
        return Front('Listed domestic parcel',nf,bays,material,material,'square',sash='bar',side=-1),'listed, composition estimated',info['id']
    if has_finished and land in ('house','terrace','residential','townhouse'):
        return Front('Recorded finish',nf,bays,material,material,'square',sash='plain',side=-1),'finish and plan',0
def centreline(l,r,count):
    return (np.arange(count)+.5)*(r-l)/count+l
def recut(w,g,target):
    row=w.Q[g];start=row['first'];end=row['end'];k=int(row['obj'])
    assert np.all(x.w[start:end,6]==k)
    # Rebase the original solid once. Other elevations always share its top.
    for j in range(start,end):
        w.cut.heights[j]=target
        w.cut.objects[k].add(j)
        x.househeight[j]=target-x.ground[j]
    w.stats['measuredTerraceCaps']+=1
def propose(w,g,i):
    q=w.Q[g];tt=q['osmTags'];number=n.address_key(tt)
    if g in w.mixed or x.central[i] or not q['closed'] or i in w.direct or g not in w.parcels:return
    if w.node_counts[g]>1 or w.sections.get(i) or w.partials.get(i) or len(w.confirmed.get(i,[])):return
    if not x.active[i] or x.gradevar[i]>.581 or min(x.clearance[i])<1.087:return
    if not x.reverse[int(x.w[i,5])].startswith('Beyond'):return
    if not 3.91<x.L[i]<19.1 or x.househeight[i]<4.07 or x.alignment[i]<.54:return
    if tt.get('addr:street') and n.roadkey(tt.get('addr:street'))!=n.roadkey(n.street_name(i)):return
    return kind_of(w,g,i,tt,number)
def height_shape(w,g,i,profile,assured,z):
    real=float(x.househeight[i]+x.ground[i]-z)
    a=measured(w,i);levels=profile.floors
    proposed=real
    if assured and a is not None and w.Q[g].get('infill') and 2.55*levels<a<5.992*levels:
        proposed=a
    if profile.roof:
        depth=0.
        width=float(x.L[i])
        for reach in (11.4,10.13,9.22,8.42,7.231,6.121,5.216,4.265):
            if w.parcels[g].covers(n.rectangle(i,0.,x.L[i],reach,min(.241,x.L[i]*.039))):
                depth=reach;break
        if not depth:
            # A trapezoidal party line otherwise rejects the entire elevation.
            # Validate each swept trapezoid against its actual parcel, including
            # intermediate corners, before mapping the individual dormer bays.
            import shapely as geo
            for reach in (9.821,8.234,7.182,6.125,5.187,4.532):
                section=geo.LineString([x.pos(i,u,-reach)for u in (-width*.2,width*1.2)]).intersection(w.parcels[g])
                segs=[q for q in geo.get_parts(section) if q.geom_type=='LineString' and not q.is_empty and q.length>1.54]
                if not segs:continue
                t=max(segs,key=lambda a:a.length)
                uv=(np.asarray(t.coords)-x.p[i])@x.t[i]
                left=max(0.,float(min(uv))+.052)
                right=max(0.,width-float(max(uv))+.052)
                if left+right>.221*width:continue
                trap=geo.Polygon([x.pos(i,l,-d)for l,d in ((.041,.048),(width-.041,.048),(width-right-.021,reach),(left+.021,reach))])
                if not w.parcels[g].buffer(.005).covers(trap):continue
                w.pitch_sides[i]=(left,right)
                depth=reach;break
            if not depth:return
        roofh=min(proposed*.211,2.884)
        if profile.roof=='slate':roofh=1.024
        if profile.roof=='lowMansard':roofh=1.942
        if profile.roof=='gambrel':roofh=1.83
        if profile.roof=='gabled':roofh=2.01
        if profile.series=='Montford Place':
            roofh=min(.899,max(.39,proposed-2.54*levels))
        else:
            roofh=min(roofh,proposed-2.662*levels)
            if roofh<.671:return
    else:
        depth=0.;roofh=0.
    h=proposed-roofh
    if not 2.464<h/levels<(5.942 if profile.series in ('Belgrave Square','Eaton Square') else 5.435 if profile.series in ('Alderney Street','Cambridge Street') else 5.02):return
    return real,a,h,roofh,depth
def select_paint(w,i,g,profile):
    # A conservative finish, never an assertion about a current owner's door.
    tags=w.Q[g]['osmTags']
    key=tags.get('door:colour','').lower()
    if key in ('green','black','red','navy','white'):return key
    if profile.door in ('trellis','trellisPair'):return 'pale'
    if profile.door=='apartment':return 'anthracite'
    if profile.door=='carriage':return 'navy'
    if profile.series in ('Eaton Terrace','Eaton Square','Chester Square','Belgrave Square','St George’s Drive'):return 'black'
    return {'stock':'ink','render':'black','brown':'green','channel':'black','red':'timber','stone':'navy','grey':'iron','zinc':'iron','concrete':'anthracite'}.get(profile.G,'ink')
def portal(w,i,u,interval,tag,key,kind,reason):
    g=int(x.wing[i]);width=float(x.L[i])
    if interval[0]>.006 or interval[1]<width-.006 or kind=='service':return False
    answer=propose(w,g,i)
    if answer is None:return False
    profile,source,listId=answer
    assured=source=='documented'
    tt=w.Q[g]['osmTags']
    count=profile.gn or profile.n
    if count<2 or width/profile.n<1.435 or width/profile.n>(7.26 if profile.n==1 else 4.103 if profile.series=='Belgrave Square'else 4.018):return False
    if not 1.413<width/count<4.223:return False
    if profile.door=='carriage' and width>=6.9 and profile.series=='Bourdon Street':count=3
    axes=centreline(0.,width,count)
    if reason=='door_node':
        j=int(np.argmin(abs(axes-u)));c=float(u);axes[j]=u
        if np.min(np.diff(axes))<1.491 or c<.834 or c>width-.834:return False
    else:
        j=0 if profile.side<0 else count-1 if profile.side>0 else count//2
        if profile.side==0 and count%2==0 and profile.feature!='mews':j=0
        c=float(axes[j])
        if not n.approach(w,i,c,1.8) or not n.pavement(w,i,c,1.731):return False
    # Adapt only the width of the jamb on a surveyed off-centre entrance.
    split=np.r_[0.,(axes[:-1]+axes[1:])*.5,width]
    if reason=='door_node':
        gap=min((axes[j]-split[j]),(split[j+1]-axes[j]))
        if gap<.789:return False
        if j==0 and gap<c-.05:return False
        if j==count-1 and gap<width-c-.05:return False
        if j==0:gap=c
        if j==count-1:gap=width-c
        split[j]=c-gap;split[j+1]=c+gap
    spans=np.diff(split)
    if min(spans)<1.414 or max(spans)>4.084 or abs(split[0])>.001 or abs(split[-1]-width)>.001:return False
    deep=.638
    left=float(split[j]);right=float(split[j+1])
    edge=(right-left)*(.423 if profile.door=='trellisPair' else .307)
    if min(x.clearance[i])<2.427 and profile.door in ('doric','leafPorch','ionic'):return False
    rect=n.rectangle(i,c-edge,c+edge,deep,.021)
    if not w.parcels[g].covers(rect) or any(s.intersects(rect)for s in w.rooms[g]):return False
    z=float(x.grade(i,c))
    data=height_shape(w,g,i,profile,assured,z)
    if data is None:return False
    old,dsm,h,roof,back=data
    levels=profile.floors
    if levels<2:return False
    f0=min(4.362,max(3.011,h/levels*1.076))
    rest=(h-f0)/(levels-1)
    if profile.series=='Montford Place':f0=min(3.051,h*.36);rest=(h-f0)/(levels-1)
    if rest<2.23 or rest>(6.392 if profile.series in ('Belgrave Square','Eaton Square')else 5.913 if profile.series in ('Alderney Street','Cambridge Street') else 5.149):return False
    extra=[]
    if profile.feature=='pair':
        if reason=='door_node' or j!=0 or count!=6:return False
        slot=3
        u1=float(axes[slot]);gap=spans[slot]*.307
        rec=n.rectangle(i,u1-gap,u1+gap,deep,.021)
        if not w.parcels[g].covers(rec)or any(r.intersects(rec)for r in w.rooms[g]):return False
        if not n.approach(w,i,u1,2.)or not n.pavement(w,i,u1,2.084):return False
        extra=[(slot,u1,gap,rec)]
    if (h!=old or roof) and assured:recut(w,g,z+h)
    x.subdivision[g]=levels
    w.rooms[g].append(rect);w.direct.add(i);w.partials[i].append((0.,width));w.sections[i].append((0.,width));w.height0[i]=f0
    w.cut.reserve(i,c-edge,c+edge,z,f0,deep,key,True)
    for slot,u1,gap,rec in extra:
        w.rooms[g].append(rec);w.cut.reserve(i,u1-gap,u1+gap,z,f0,deep,key+'_second',True)
    metal=select_paint(w,i,g,profile)
    if profile.door=='trellisPair':door='trellisPair'
    else:door='square' if profile.door=='carriage' else profile.door
    # Residential elevations are placed in structural coordinates; no
    # projection on the former horizon texture UV grid.
    for k,span in enumerate(spans):
        at=float(split[k]+span*.5)
        if k==j or any(e[0]==k for e in extra):code=('HouseDoor',profile.G,door,metal)
        elif profile.ground=='coach':code=('HouseGarage',metal)
        else:
            kind0='arch' if profile.ground=='arch' else ('hood' if profile.G=='render' and profile.first=='hood' else 'flat')
            form='bay' if profile.ground=='bay' else 'lace' if profile.trim=='greekKey' else ''
            if span>2.972:form+='broad'
            code=('HouseSash',profile.G,'low',profile.sash,kind0,form)
        x.put(i,at,z,code,span/W,1.,f0/H)
    num=n.address_key(tag)
    if not num:num=n.address_key(tt) if n.roadkey(n.street_name(i))==n.roadkey(tt.get('addr:street','')) else ''
    front_number=num
    if extra:
        num=front_number.split('-')[0]
        for slot,u1,gap,rec in extra:
            second=front_number.split('-')[-1]
            n.legend(w,i,u1,z+2.304*f0/H,-.349,.308*spans[slot]/W,.091*f0/H,second,'Vellum',1,key+'_second',29,.008)
            w.stats['numberedDoors']+=1
            n.record_door(w,i,u1,reason,'house',second,.0,key+'_second')
            x.put(i,u1,z,('HousePortico',profile.door),min(1.19,spans[slot]/W),.837,f0/H)
            for s in (-1,1):x.stop(i,u1+s*.877*min(1.19,spans[slot]/W),.427,z,1.391,2.79)
            x.fixture(i,u1,z+2.346*f0/H,.182,'Door',21.1,2.93,False,True)
    if len(num)>7:num=''
    if num:
        n.legend(w,i,c,z+2.304*f0/H,-.349,.308*spans[j]/W,.091*f0/H,num,'Vellum',1,key,29,.008)
        w.stats['numberedDoors']+=1
    x.stop(i,width*.5,width,min(z,x.ground[i]),.339,f0)
    if profile.door in ('doric','leafPorch','ionic'):
        x.put(i,c,z,('HousePortico',profile.door),min(1.19,spans[j]/W),.837,f0/H)
        for s in (-1,1):
            a=c+s*.877*min(1.19,spans[j]/W)
            x.stop(i,a,.427,z,1.391,2.79)
    if profile.door in ('trellisPair','trellis'):
        for s in (-1,1):x.stop(i,c+s*(.991 if profile.door=='trellisPair' else .74)*spans[j]/W,.142,z,1.096,2.562)
    if profile.ground=='bay':
        k=1 if j==0 else 0
        x.stop(i,(split[k]+split[k+1])*.5,spans[k]*.866,z,.935,f0)
    x.fixture(i,c,z+2.346*f0/H,.182,'Door',21.1,2.93,False,True)
    if door=='trellisPair' and re.fullmatch(r'\d+-\d+',num):
        for s,v in zip((-1,1),num.split('-')):
            n.record_door(w,i,c+s*.449*spans[j]/W,reason,'house',v,.0,key+'_'+v)
    else:n.record_door(w,i,c,reason,'house',num,.0,key)
    upper(w,i,profile,z,h,f0,rest,roof,back,c,spans[j],[a[1]for a in extra])
    w.facelift[i]=dict(wing=g,street=tt.get('addr:street',n.street_name(i)),number=front_number,osm=tt.get('ref:GB:nhle',''),house_id=w.Q[g]['osm'],wall=i,series=profile.series,method=source,
        height_in=round(old,3),median_lidar_m=dsm,parapet=round(h,3),roof_add=round(roof,3),floor_count=levels,bays=profile.n,front_m=round(width,3),door_m=round(c,4),
        door_source=reason,finish=metal,ground=profile.G,upper=profile.U,window=profile.sash,entrance=profile.door,rail=profile.rail,balcony=profile.balcony,shape=profile.roof,feature=profile.feature,
        listing=NHLE+str(listId) if listId else '',era=w.age[g].get('construction_age_band',''))
    w.stats['residentialElevations']+=1;w.stats['composition_'+source]+=1
    return True
def upper(w,i,f,z,h,low,rest,roof,back,door,doorWidth,additional):
    width=float(x.L[i]);pitch=width/f.n
    cols=centreline(0.,width,f.n)
    for level in range(1,f.floors):
        first=level==1;last=level==f.floors-1
        z0=z+low+(level-1)*rest
        hasAttic=(f.trim in ('attic','balustrade')or f.floors>=4 and f.series not in ('Later housing','Interwar or postwar'))
        category='attic' if last and hasAttic else 'tall' if first and f.balcony else 'short' if last and f.floors>2 else 'main'
        lintel=f.first if first else f.head
        if f.feature=='atticArch'and last:lintel='arch'
        sash=f.feature if last and f.feature in ('shortSix','eight','casements')else f.sash
        for j,c in enumerate(cols):
            shape=''
            if f.feature=='blocked' and j==0:shape='blind'
            elif f.feature=='oriel' and j==0:shape='baycrown' if last else 'bay'
            elif f.feature=='stable':shape='apron'
            elif pitch>2.978 and f.n>1:shape='broad'
            key=('HouseSash',f.U,category,sash,lintel,shape)
            # A quiet shift of blinds between adjacent sash windows. Does
            # not alter dimensions, door colours or historic ornament.
            tilt=(int(x.period[x.wing[i]])+j+level*7)%12
            if tilt==4 and f.U in ('stock','render') and not shape and lintel in ('mould','flat'):key+=(6,)
            section=min(3.31,pitch) if f.n==1 else pitch
            if section<pitch:
                pad=(pitch-section)/2.
                for sign in (-1.,1.):x.put(i,c+sign*(pad+section)*.5,z0,('HouseCheek',f.U),pad/W,1.,rest/H)
            x.put(i,c,z0,key,section/W,1.,rest/H)
            if first and f.balcony:
                small=f.balcony in ('anthemion','bar') and f.series!='Chester Square'
                run=1.751 if small else W
                reach=.39 if small else .877 if f.balcony!='stone' else .982
                if f.door in ('leafPorch','ionic','doric') and min(abs(c-at)for at in [door,*additional])<doorWidth*.48:reach=1.503
                x.put(i,c,z0+.107,('HouseGrille',run,.0,reach,f.balcony),pitch/W)
            if first and f.trim=='greekKey':
                x.put(i,c,z0+.39*rest/H,('HouseCornice','greekKey'),pitch/W)
            if last and f.trim in ('attic','balustrade'):
                x.put(i,c,z0-.033,('HouseCornice','dentil'),pitch/W)
                if f.trim=='balustrade':x.put(i,c,z0+.09,('HouseGrille',W,.0,.517,'stone'),pitch/W,.773,.668)
        if f.order and first:
            for c in np.linspace(.319,width-.319,f.n+1):
                x.put(i,c,z0,('HouseOrder',f.order),.922,1.,rest/H)
        if f.trim=='pilaster':x.put(i,.264,z0,('HouseOrder','pilaster'),.89,1.,rest/H)
    if f.trim=='quoin':
        for zz in range(f.floors):
            for c in (.203,width-.203):
                x.put(i,c,z if not zz else z+low+(zz-1)*rest,('HouseOrder','quoin'),.733,1.,(low if not zz else rest)/H)
    for j,c in enumerate(cols):
        x.put(i,c,z+h,('HouseCornice',f.crown),pitch/W)
    if roof:
        count=1 if f.roof=='gambrel'else f.n
        for k,c in enumerate(centreline(0,width,count)):
            kind='both' if count==1 else 'left' if k==0 else 'right' if k==count-1 else 'middle'
            code=('HouseRoof',f.roof,kind,f.roof!='slate')
            if i in w.pitch_sides:
                l,r=w.pitch_sides[i]
                coef=W*count/width
                code+=(round(coef*(l-(l+r)*k/count),6),round(coef*(l-(l+r)*(k+1)/count),6))
            x.put(i,c,z+h,code,(width/count)/W,back/9.,roof/2.247)
        if f.chimneys:x.put(i,.293,z+h+.132,('HouseFlues',),.711,.931,.937,-back*.433)
        w.stats['confirmedRoofShapes']+=1
    if f.rail and min(x.clearance[i])>3.013 and n.pavement(w,i,door,1.946):
        lateral=max(.866,.393*doorWidth)
        breaks=[.067]
        for opening in sorted([door,*additional]):breaks.extend([opening-lateral,opening+lateral])
        breaks.append(width-.067)
        for l,r in zip(breaks[::2],breaks[1::2]):
            if r-l<.418:continue
            span=r-l
            pieces=max(1,round(span/1.884))
            if not all(n.pavement(w,i,v,1.767) for v in centreline(l,r,pieces)):continue
            for c in centreline(l,r,pieces):
                x.put(i,c,x.grade(i,c),('HouseGrille',1.87,.067,1.364,f.rail,True),span/pieces/1.87)
            x.stop(i,(l+r)*.5,span,min(z,x.grade(i,(l+r)*.5)),1.428,1.17)
            for border in (l,r):x.put(i,border,x.grade(i,border),('HouseReturn',1.057,f.rail))
    if f.U in ('stock','render','brown','red') and not f.order:
        x.put(i,width-.117,z,('HouseOrder','rwp'),1.,1.,h/H)
def report(w):
    real=list(w.facelift.values())
    if not real:raise AssertionError('no surveyed residential front')
    with (pk.root/'residential_fronts.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        file=csv.DictWriter(fp,fieldnames=list(real[0]));file.writeheader();file.writerows(real)
    pk.log('House fronts',len(real),dict(collections.Counter(row['method'] for row in real)))
