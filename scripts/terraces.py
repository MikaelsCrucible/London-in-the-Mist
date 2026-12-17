"""Install the district joinery over the original independent survey.
Each street front keeps its original segment id, source polygon, material,
instance offsets and address references. All lateral distances are metres.
"""
from pathlib import Path
import math,sys,collections,functools,time,csv,re
sys.path.insert(0,str(Path(__file__).resolve().parent))
from workshop import *
import retail,bricks
from joinery import casement
from scipy.spatial import cKDTree
from bricks import W,H

reverse={a['id']:name for name,a in pk.palette.items()}
RNG=hash32
local=[]
sources={}
recipe={}
# Only these specified pieces are thin. Fittings on tall buildings are
# spatially loaded, just like the windows. The old skyline shell stays put.
@functools.lru_cache
def accessory(which):
    m=Module()
    if which=='Gaslight':lamp(m,0,-.038,0.,1)
    elif which=='Surround':
        bricks.archivolt(m,0,-.234,1.213,.94,.427,'Lime')
    elif which=='Bell':
        bell(m,0,-.035,0)
    elif which=='Number':
        m.tube((0,-.187,1.95),(0,-.213,1.95),.044,'Old gilt',14)
    elif which=='Grille':
        m.box((0,-.063,0),(.487,.154,.183),'Recess dark',.006)
        m.frame(0,-.143,0,.514,.213,.022,.043,'Black bronze',.009)
        for j in range(9):m.box(((j-4)*.052,-.132,0),(.012,.044,.176),'Tarred iron',.004)
        for j in range(3):m.box((0,-.152,(j-1)*.05),(.491,.047,.017),'Bronze',.004,rotate(.332,'x'))
    return m.block()
def load_piece(key):
    typ,*args=key
    fns={'Pipe':gutter,'Hopper':rainhead,'Drain':shoe,'Cornice':coping,'Belt':corbel,'Skirting':plinth,'Pots':stack,
         'Landing':lobby_wrap,'Solid':bricks.solid,'Bays':bricks.unitblock,'Gate':doorstep,'StreetNo':address,
         'Portal':office_entry,'Balcony':juliet,'Blade':retail.pendant,'Awning':retail.canopy}
    if typ in fns:
        b=fns[typ](*args)
        return (b,)
    if typ=='Display':return retail.shop(*args)
    return (accessory(typ),)
def lobby_wrap(k):return bricks.lobby(k)
@functools.lru_cache
def mesh_ids(key):
    return [pk.binary(g,'Proto',True,False) for g in load_piece(key)]
def gather(dataset=None):
    source=dataset or D
    npz=np.load(source/'frontages.npz')
    globals().update(dict(npz.items()))
    reg=np.load(source/'register.npz')
    globals().update(dict(reg.items()))
    global win,begin,block,register,ground,active,facade_clear,primary,openings,cap,angle,period,posted
    global use,styleset,subdivision,frontshop,househeight,doorref,urban,selected,originH
    win=dict(np.load(D/'windows.npz').items())
    order=np.argsort(win['wall'],kind='stable')
    for k in win:win[k]=win[k][order]
    begin=np.r_[0,np.cumsum(original_count)]
    register=pk.read(source/'register.json')
    block=register['buildings']
    ground=np.median(road,axis=1);angle=np.arctan2(t[:,1],t[:,0])
    src=w[:,6].astype('i');mi=w[:,5].astype('i')
    # A narrow column on a sloped street can have the same elevation as a
    # structural wall at the back. Keep it as joinery, never as a new building.
    skip=np.array([central[i]and reverse[mi[i]]!=pk.objs[src[i]]['materials'][0] for i in range(len(w))])
    active=~skip
    househeight=w[:,4]-ground
    facade_clear=(np.min(roof-road,axis=1)<.228)&(np.max(clearance,axis=1)>1.04)
    roadok=(alignment>.415)&(streetDist<21.7)
    urban=roadok|((entrance>=0)|(occupancy>=0))
    # Street-facing score, deliberately independent of the tour distances.
    q=roadok*4.+np.minimum(clearance[:,2]/11.,1.)+np.maximum(.0,alignment)+np.minimum(19.,L)/19.-np.minimum(streetDist,63.)*.021+(entrance>=0)*6.+(occupancy>=0)*1.
    q[~active|~facade_clear|(L<2.36)|(househeight<2.52)]=-99.
    best=np.full(len(block),-99.)
    np.maximum.at(best,wing,q)
    primary=(best[wing]==q)&(q>-99.)
    posted=(entrance>=0)&(q>-99.)
    styleset=np.zeros(len(block),'i')
    subdivision=np.ones(len(block),'i')
    period=np.zeros(len(block),'i')
    use=[]
    originH=np.zeros(len(block),'d')
    first=np.r_[0,1+np.flatnonzero(wing[1:]!=wing[:-1])]
    end=np.r_[first[1:],len(w)]
    for g,start in enumerate(first):
        v=block[g]
        i=start+int(np.argmax(L[start:end[g]]))
        k=RNG(v['osm'] or (g+17569))
        period[g]=k%1000003
        orig=reverse[mi[i]]
        height=househeight[i]
        kind=v.get('building:use',v.get('building',''))
        use.append(kind)
        stone=v.get('building:material','');color=v.get('building:colour','')
        paletteMap={24:2,25:1,26:3,27:4,28:0,29:5,30:6,31:0,46:5,47:2,131:0,177:6,199:3,211:1,226:4,265:0,334:4,344:6,347:1,348:0}
        family=paletteMap.get(mi[i],k%4)
        if kind in ('house','residential','terrace','dormitory','apartments')and height<29.35:
            family=[1,2,1,5,2,3,0,1][k%8]
        if kind in ('commercial','office','hotel')and height>26.2:
            family=[7,6,4,0,7,0,4,3][k%8]
        if family in(4,6)and height<16.7:family=[1,2,5,3][k%4]
        if height>61:family=[6,4,6,7][k%4]
        if stone=='brick':family=2 if color in ('red','dark_red') else [2,5,1,1,5,2][k%6]
        if stone in ('stone','sandstone','limestone'):family=0 if height<40. or k%2 else 7
        if stone in ('render','plaster'):family=3
        if stone in ('concrete','glass','steel'):family=4 if stone=='concrete'else 6
        if central[i] and styles[i]>=0:
            family=[0,2 if mi[i]==47 else 1,6,7,5 if mi[i]==46 else 2][styles[i]]
        styleset[g]=family
        try:levels=round(float(v.get('building:levels','0')))
        except:levels=0
        if not levels or not 2.898<height/max(levels,1)<4.581:levels=max(1,int(round(height/(3.896 if family in(4,6,7) else 3.627))))
        subdivision[g]=levels
        originH[g]=ground[i]
    frontshop=original_shops()
    pk.log('Survey',len(w),'structural',int(active.sum()),'street fronts',int(urban.sum()),'visible',int(facade_clear.sum()),'main doors',int(primary.sum()),'original shop bays',sum(len(q)for q in frontshop.values()))
def original_shops():
    entries=collections.defaultdict(list)
    for j,a in enumerate(pk.objs):
        if a['layer'][:3]not in ('30a','30b','30c') or 'Shopfront'not in a['materials']:continue
        b=pk.prep(a,True)
        mask=(np.floor(b['m']*512).astype('i')==pk.palette['Shopfront']['id'])
        f=b['f'][mask]
        if not len(f):continue
        assert not len(f)%12
        solids=b['p'][f].reshape(-1,36,3)
        cluster=np.flatnonzero((w[:,6]==j)&active)
        for group in solids:
            mid=group.mean(0);v=mid[:2]-p[cluster]
            uu=np.sum(v*t[cluster],1);dd=np.sum(v*norm[cluster],1)
            score=np.abs(.164-dd)+np.maximum(0.,-uu)+np.maximum(0.,uu-L[cluster])
            row=int(np.argmin(score));i=int(cluster[row]);u=uu[row]
            width=np.ptp(group[:,:2]@t[i])/.91;height=np.ptp(group[:,2])/.823
            if abs(score[row])<.072 and width>1.83:
                entries[i].append((float(u),float(width),float(mid[2]-height*.453),float(height)))
    return entries

survey_grade=None
def grade(i,u):
    if survey_grade is not None:return survey_grade(i,u)
    # interpolate the five frontage samples without crossing the kerb
    if gradevar[i]<.015:return ground[i]
    return float(np.interp(u/L[i],(.095,.293,.50,.707,.905),road[i]))
def coverage(i,u):
    j=min(4,max(0,int(u*5/L[i])))
    return roof[i,j]<=road[i,j]+.23 and clearance[i,j]>1.04
def pos(i,u,d):
    return p[i]+t[i]*u+norm[i]*d
def put(i,u,z,key,sx=1.,sy=1.,sz=1.,d=0.):
    groups[key].append((i,u,z,d,sx,sy,sz))
    wallcounts[i]+=1
def stop(i,u,width,ground,reach,h=2.93):
    if reach>.02 and width>.08:
        strips.append((i,u,width,ground,reach,h))
def fixture(i,u,z,d,name,power,r=6.,shop=False,night=False):
    east,north=pos(i,u,d);nn=norm[i]
    lights.append(dict(name=name+' | '+str(i),kind='POINT',at=pk.xyz([east,north,z]),forward=[nn[1],nn[0],0.],up=[0,0,1],
           color=([1.,.708,.433] if shop else [1.,.632,.308]),watts=round(power,4),night=night,radius=r,w=0.,h=0.,cone=55.,track=-1))
def choose_number(i):
    number=''
    if entrance[i]>=0:number=register['doors'][entrance[i]][3]
    if not number:number=block[wing[i]].get('addr:housenumber','')
    number=number.split('-')[0].strip().upper()
    if re.fullmatch('[0-9]{1,3}[A-Z]?',number):return number
    return ''
def entrance_leaf(i,u,base,wide,tall,k,modern=False,inset=0.,letter=True):
    salt=period[wing[i]]
    variant=int(RNG(salt+int(u*4))%8)
    if modern:
        sx=min(1.214,wide/2.866);sz=min(1.151,tall/3.434)
        put(i,u,base,('Portal',variant%4),sx,1.,sz,inset)
        stop(i,u,2.75*sx,base,.279+inset)
        fixture(i,u,base+2.714*sz,.627+inset,'Mews entrance',72.,12.)
        counter['modernDoors']+=1
    else:
        sx=min(1.158,wide/1.754)
        sz=min(1.139,tall/2.988)
        put(i,u,base,('Gate',variant),sx,1.,sz,inset)
        number=choose_number(i) if letter else ''
        if number:
            put(i,u,base,('StreetNo',number),sx,1.,sz,inset)
            counter['numberPlates']+=1
        else:put(i,u,base,('Number',),sx,1.,sz,inset)
        stop(i,u,1.553*sx,base,.264+inset)
        counter['panelledDoors']+=1
    doors.append((int(i),float(u),float(base),bool(modern),int(variant)))
def apron(i,u,base,width,height,choice,d,original=False,first=True):
    zscale=min(1.283,height/3.586)
    wscale=width/3.52
    # Timber, sign, individual stock and window share an identical transform.
    put(i,u,base,('Display',int(choice)),wscale,1.,zscale,d)
    if ((i+choice)%3==1 or (choice%4==2 and not i%3)) and zscale>.959 and width>2.84:
        put(i,u,base+2.722*zscale,('Awning',int(choice)),wscale,1.,zscale,d)
        counter['awnings']+=1
    if first and zscale>.935 and width>2.81 and choice%4 in(0,1,2):
        put(i,u-.449*width,base+3.264*zscale,('Blade',int(choice)),d=d+.369)
        counter['hangingSigns']+=1
    for sign in (-1,1):
        stop(i,u+sign*.297*width,width*.394,base,.448+d)
        fixture(i,u+sign*.283*width,base+1.961*zscale,.545+d,'Hospitality shop display',62.,9.,True)
    stop(i,u,width*.247,base,.276+d)
    counter['tradeBays']+=1
    counter['blenderShopBays' if original else 'extendedShopBays']+=1
    retail_log.append((int(i),int(wing[i]),round(float(u),4),int(choice),retail.NAMES[choice][0],original,round(float(width),4),round(float(height),4)))
def shopchoice(i,j):
    index=occupancy[i]
    family=retail.merch(register['shops'][index][1]) if index>=0 else None
    v=RNG(int(period[wing[i]])+int(j)*507+int(i))
    if j==0 and family!=None:return family+4*(v%6)
    return int((v%6)*4+((v//103+j)%4))
def metalwork(i,u,z0,z1,k,d):
    if z1-z0<2.592:return
    metal=2 if k in (4,6,7) else (0 if k in(0,1,2,5)else 1)
    # Fewer joints than one per storey for the taller industrial downpipes.
    height=z1-z0-.494
    n=max(1,round(height/3.596))
    h=height/n
    for j in range(n):put(i,u,z0+.195+h*j,('Pipe',metal),sz=h/3.52,d=d)
    put(i,u,z1-.127,('Hopper',metal),d=d)
    put(i,u,z0,('Drain',),d=d)
    stop(i,u,.173,z0,d+.198)
    counter['downpipes']+=1
def eaves(i,k,detailed=False):
    width=L[i]
    top=w[i,4]
    if width<.222:return
    n=int(math.ceil(width/16.))
    for j in range(n):
        u=(j+.5)*width/n;sx=width/(n*W)
        if not detailed:
            # Cornice units spaced by bays so dentils retain their true size.
            pieces=max(1,round(sx))
            for k0 in range(pieces):
                v=u+((k0+.5)/pieces-.5)*width/n
                put(i,v,top,('Cornice',k),sx/pieces)
        if facade_clear[i]:
            cut=max(1,round(sx))
            for c in range(cut):
                v=u+((c+.5)/cut-.5)*width/n
                put(i,v,grade(i,v),('Skirting',k),sx/cut)
    if not detailed and width>6.7 and househeight[i]>5.1 and k in(0,1,2,3,5):
        salt=period[wing[i]]
        if primary[i] or (i+salt)%5==0:
            n=max(1,round(width/15.6))
            for j in range(n):
                v=1.54+j*(width-2.14)/n
                # The flue is set back from the public face, at the party line.
                if width-v>1.05:
                    chimneys.append((i,v,top,int((salt+j)%4)))
def garden_light(i,u,z):
    put(i,u,z,('Gaslight',),d=.166)
    fixture(i,u,z,.538,'Mews wall lamp',86.,10.)
    counter['wallLights']+=1

def central_front(i):
    """Preserve every original field, including the positions of the bottom
    row, and insert joinery only in verified gaps or original shop bays."""
    k=int(styleset[wing[i]]);ll=L[i];hh=househeight[i];top=w[i,4]
    if ll<.193:return
    is_detail=bool(detailed[i])or bool(sourceDetailed[int(w[i,6])])
    eaves(i,k,is_detail)
    fr=win['frames'][begin[i]:begin[i+1]]
    u=win['u'][begin[i]:begin[i+1]]
    modern=styles[i]in(2,3)
    if len(fr):
        xscale=fr[:,6];zscale=fr[:,8];z=fr[:,2]
        if styles[i]==4:
            for x,ht,sx,sz in zip(u,z,xscale,zscale):
                put(i,x,ht,('Surround',),sx,1.,sz)
        if styles[i] in (0,1,4)and urban[i]and hh>7.31:
            salt=int(period[wing[i]])
            # Iron guards above the pavement on selected upper windows.
            for j in range(len(u)):
                h=z[j]-ground[i]
                if not 4.17<h<8.2 or not coverage(i,u[j]):continue
                if (salt+int(j))%5 not in (1,2):continue
                if xscale[j]>.877:
                    put(i,u[j],z[j]-1.215*zscale[j],('Balcony',int(salt%2)),xscale[j])
                    counter['guards']+=1
        if not is_detail and hh>6.65:
            rise=float(np.median(zscale))/(.391 if modern else .271)
            for j in range(1,max(1,round(hh/rise))):
                if j>2 and j*rise<hh-5.57:continue
                level=ground[i]+rise*j
                if level<top-.61:
                    put(i,ll*.5,level,('Belt',0 if k in (1,2,5) else 1),ll/W,1.,.68 if modern else .91)
    if not facade_clear[i]or ll<1.27 or hh<2.27:return
    filled=[];store=frontshop.get(i,[])
    if len(fr):
        base=z-1.27*zscale
        first=np.flatnonzero(base<ground[i]+2.31)
        for j in first:
            x=u[j]
            if styles[i]==0:w0=1.128
            elif styles[i]==1:w0=1.008
            elif styles[i]==4:w0=1.044
            else:w0=.844
            filled.append((max(0,x-w0*xscale[j]),min(ll,x+w0*xscale[j])))
            if coverage(i,x):
                stop(i,x,2.*w0*xscale[j],grade(i,x),.379 if modern else .463)
                if k in (1,2,5)and base[j]-ground[i]>.61 and (i+j)%3==0:
                    put(i,x,grade(i,x)+.457,('Grille',),d=.062)
    store=sorted(store)
    for j,(x,width,floor,rise)in enumerate(store):
        filled.append((max(0.,x-width*.5),min(ll,x+width*.5)))
        if not coverage(i,x):continue
        base0=grade(i,x)
        apex=floor+rise*.934
        height=max(2.78,apex-base0)
        if height>4.57:height=4.57
        idx=shopchoice(i,j)
        apron(i,x,base0,width*.998,height,idx,.415,True,j==0)
    intervals=[];last=.161 if is_detail else .062
    for a,b in sorted(filled):
        if a>last:intervals.append((last,a))
        last=max(last,b)
    if last<ll-.084:intervals.append((last,ll-.083))
    door=posted[i] or primary[i]or ((i%4==1 or ll>15.)and urban[i])
    if ll>4.81 and not store and not modern and coverage(i,ll*.5):door|=urban[i]
    available=[]
    for left,right in intervals:
        x=(left+right)*.5
        if not coverage(i,x):continue
        target=doorOffset[i]if posted[i]else ll*.316
        scale=right-left
        if scale>=1.195:available.append((abs(target-x)-min(scale,1.83)*.425,left,right))
    used=[]
    if door and available and (not store or len(filled)>len(store)):
        _,a,b=min(available)
        width=min(1.979,b-a-.019)
        x=max(a+width*.5,min(b-width*.5,doorOffset[i])) if posted[i]else .5*(b+a)
        h=min(hh-.21,3.242)
        if h>2.417:
            entrance_leaf(i,x,grade(i,x),width,h,k,False,.041)
            used.append((x-.51*width,x+.51*width))
            if h>2.996 and grade(i,x)+3.57<top and (hh<4.13 or not modern):garden_light(i,x,grade(i,x)+min(3.415,h+.14))
    elif door and not store and modern and len(fr) and hh>3.12:
        choices=[j for j in first if 1.382<u[j]<ll-1.382 and coverage(i,u[j])]
        if choices:
            x0=doorOffset[i]if posted[i]else ll*.45
            j=min(choices,key=lambda j:abs(u[j]-x0))
            x=u[j]
            entrance_leaf(i,x,grade(i,x),min(3.081,xscale[j]*1.6),min(3.82,hh-.067),k,True,.314)
    elif door and not len(fr) and ll>2.89 and not store and coverage(i,ll*.5):
        entrance_leaf(i,ll*.5,grade(i,ll*.5),min(ll,2.824),min(hh-.11,3.43),k,modern,.079)
    elif door and not modern and not store:
        possible=[(b-a,a,b)for a,b in intervals if b-a>1.039 and coverage(i,(a+b)*.5)]
        if possible and hh>2.77:
            width,a,b=max(possible);x=(a+b)*.5
            entrance_leaf(i,x,grade(i,x),width,min(3.019,hh-.13),k,False,.063)
            used.append((a,b))
    if hh<3.16:return
    possible=[]
    for a,b in intervals:
        if b-a<.326:continue
        for x in (a+.18,b-.18):
            if x<.211 or x>ll-.211 or not coverage(i,x) or any(l-.197<=x<=r+.197 for l,r in used):continue
            possible.append(x)
    if possible and (not is_detail or i%4==1):
        target=1 if int(period[wing[i]])%2 else ll-1
        for j in range(max(1,round(ll/19.61))):
            x=min(possible,key=lambda v:abs(v-(j*18.61+target if target==1 else target-j*18.61)))
            metalwork(i,x,grade(i,x),top,k,.098 if is_detail else .06)
            possible=[u0 for u0 in possible if abs(x-u0)>5.662]
            if not possible:break

def pieces(n):
    # All widths divide exactly into complete units; avoid singleton
    # residues when two adjoining subunits can have similar spans.
    if n<=4:
        if n>0:yield n
        return
    while n:
        h=(3 if n in (5,6,9) else min(4,n))
        yield h;n-=h

def outer_front(i):
    ll=L[i];g=wing[i];k=int(styleset[g])
    hh=househeight[i]
    if hh<.58 or ll<.133:return
    top=w[i,4];z0=ground[i]
    eaves(i,k,False)
    roadDoor=primary[i] or posted[i]
    modern=k in (4,6,7)
    is_clear=bool(facade_clear[i]);hasstreet=bool(urban[i])
    sector=use[g]
    s=int(period[g]);hist=k in (0,1,2,3,5)
    # Keep the floors within the OSM volume. Historic structures generally
    # have a narrower frontage than framed post-war buildings.
    floors=int(subdivision[g])
    if not 2.729<hh/floors<4.937:floors=max(1,round(hh/(3.929 if modern else 3.581)))
    rise=hh/floors
    if ll<2.261 or hh<2.723 or (ll<2.657 and not roadDoor and i%4==0):
        # Narrow returns, triangles in a party wall and very low sheds get
        # real masonry surfaces too. Do not squeeze a full window into them.
        n=max(1,round(ll/W));dh=max(1,round(hh/3.41))
        for x in range(n):
            for j in range(dh):
                put(i,ll*(x+.5)/n,z0+j*hh/dh,('Solid',k,False),ll/n/W,1.,hh/dh/H)
        if is_clear and ll>.786:
            stop(i,ll*.5,ll,z0,.17)
            if ll>1.128:put(i,ll*.5,z0+.535,('Grille',),d=.101)
        counter['outerReturns']+=1
        return
    dw=(3.856 if modern else (3.372 if k in(1,2,5)else 3.832))+(s%17-8)*.038
    bays=max(1,min(round(ll/dw),int(ll/2.576)))
    pitch=ll/bays
    sx=pitch/W;sz=rise/H
    # Entrances are selected using OSM and actual positive pavement depth.
    ok=[j for j in range(bays)if coverage(i,(j+.5)*pitch)]
    anchor=doorOffset[i] if posted[i] else (ll*.5 if modern else min(ll*.433,pitch*(.563+s%3)))
    service=occupancy[i]>=0 or (sector in('restaurant','shop','bar','retail','cafe') and hasstreet)
    service|=bool(hasstreet and primary[i]and sector in ('commercial','hotel') and s%4==0)
    service&=bool(rise>2.923 and pitch>2.66)
    opens=set();trades=set()
    if ok and service:
        a=min(ok,key=lambda j:abs((j+.5)*pitch-anchor))
        if a in ok:trades.add(a)
        if sector in('retail','commercial','shop') and urban[i]and len(ok)>2:
            for j in ok:
                if abs(j-a)>=2 and (j+i)%3==1:trades.add(j)
    if roadDoor and ok and not trades and pitch>2.28:
        opens.add(min(ok,key=lambda j:abs((j+.5)*pitch-anchor)))
        if ll>42. and hist and sector in('terrace','residential','apartments','house','yes'):
            opens.update(j for j in ok if (s+j)%5==2 and not any(abs(u-j)<2 for u in opens))
    first=opens|trades
    if not is_clear and np.min(roof[i])>top+.241:
        # Even where the whole face is embedded, retain proper opaque wall
        # covering for oblique corner views and roof access.
        first=set()
    # Group contiguous openings at full density. The obstructed face itself
    # remains clad. There is no camera-radius selection in this procedure.
    startfloor=1 if first else 0
    if first:
        j=0;trade=0
        while j<bays:
            u=(j+.5)*pitch;base0=grade(i,u)
            if j in opens:
                put(i,u,z0,('Landing',k),sx,1.,sz)
                entrance_leaf(i,u,base0,min(pitch*.862,3.09 if modern else 1.897),min(rise*.952,3.767 if modern else 3.27),k,modern,.089,letter=len(opens)==1)
                if hist:fixture(i,u+1.212*sx,z0+2.247*sz,.703,'Mews wall lamp',112.,11.)
                j+=1
            elif j in trades:
                put(i,u,z0,('Solid',k,True),sx,1.,sz)
                idx=shopchoice(i,trade)
                apron(i,u,base0,pitch*.997,rise,idx,.168,False,True)
                trade+=1;j+=1
            else:
                end=min([bays]+[j1 for j1 in first if j1>j])
                for count in pieces(end-j):
                    put(i,(j+count*.5)*pitch,z0,('Bays',k,count,1),sx,1.,sz)
                    counter['newSashes']+=count;j+=count
    row=startfloor
    for n in pieces(floors-startfloor):
        j=0
        for count in pieces(bays):
            put(i,(j+.5*count)*pitch,z0+row*rise,('Bays',k,count,n),sx,1.,sz)
            counter['newSashes']+=count*n
            j+=count
        row+=n
    if is_clear:
        # Keep collisions continuous, including short returns, soffits and
        # sills so a free player can walk the street at camera height.
        stop(i,ll*.5,ll,ground[i],.345 if modern else .309)
        for j in ok:
            u=pitch*(j+.5)
            if j not in first:
                if hist:stop(i,u,min(pitch*.65,2.03*sx),grade(i,u),.493)
                if hist and (s+j)%4==1:put(i,u,grade(i,u)+.464,('Grille',),d=.108)
            if floors>=2 and k in(0,1,2,3,5)and hasstreet and (s%6==1 or (s+j*7)%9==3):
                put(i,u,z0+rise+(bricks.KIT[k][-1]-bricks.KIT[k][-2]*1.262)*sz,('Balcony',int(s%2)),sx)
                counter['guards']+=1
        if ll>3.1 and (hist or s%3==2):
            for j in range(max(1,round(ll/16.8))):
                v=(.336 if hist else .168)+min(j*17.22,ll-.761)
                if not coverage(i,v):continue
                if int(v/pitch)in first:continue
                metalwork(i,v,z0,top,k,.219 if hist else .271)
        # Lights over wider secondary entrances and mews.
        if hasstreet and not opens and not trades and hh>3.54 and i%3==1 and hist:
            v=ll-.328
            if coverage(i,v):garden_light(i,v,z0+2.716)
    counter['outerWindowWalls']+=1

def flues():
    if not chimneys:return
    import frontages as fac
    candidates=np.array(chimneys)
    ii=candidates[:,0].astype('i')
    foot=p[ii]+t[ii]*candidates[:,1,None]-norm[ii]*1.211
    test=foot[:,None]+np.array([-.706,.706,.706,-.706])[None,:,None]*t[ii,None]+np.array([.424,.424,-.424,-.424])[None,:,None]*norm[ii,None]
    fac.trace_scene({'30a','30b','30c','30f','30h'})
    z=fac.project(test,candidates[:,2,None]+3.63,candidates[:,2,None]-.329)
    fac.c.lib.th_end()
    fits=(np.max(z,axis=1)-np.min(z,axis=1)<.358)&(np.min(z,axis=1)>=candidates[:,2]-.282)
    for j in np.flatnonzero(fits):
        i,u,top,k=chimneys[j]
        put(i,u,float(np.median(z[j])),('Pots',int(k)),d=-1.211)
        counter['stacks']+=1
def reset(stats):
    global groups,strips,lights,retail_log,chimneys,doors,wallcounts,counter,gradevar,sourceDetailed
    counter=stats;groups=collections.defaultdict(list)
    strips=[];lights=[];retail_log=[];chimneys=[];doors=[]
    wallcounts=np.zeros(len(w),'i')
    gradevar=np.ptp(road,axis=1)
    sourceDetailed=np.zeros(len(pk.objs),'?')
    sourceDetailed[w[detailed>0,6].astype('i')]=True
def plan(stats):
    gather();reset(stats)
    for j in ids[central&active]:central_front(int(j))
    pk.log('In town',len(groups),'kits',wallcounts.sum(),'placements',len(lights),'fixtures',dict(stats))
    for j in ids[(~central)&active]:
        outer_front(int(j))
        if j%16000==0:pk.log('outer',j,wallcounts.sum(),'placements')
    flues()
    counter.update({'wallsWithDetails':int(np.sum(wallcounts>0)),'centralBuildingsWithDetails':len(np.unique(w[central&(wallcounts>0),6])),
       'outerWingsWithDetails':len(np.unique(wing[(~central)&(wallcounts>0)])),'roofWindows':int(np.sum(original_count)),
       'extensions':int(wallcounts.sum()),'facadeKits':len(groups),'collisionReturns':len(strips),'additionalLights':len(lights)})
    pk.log('Finished plan',dict(stats))

def collisions(rows,prefix='Sills'):
    if not rows:return
    # Point-sampled visible wall and reveal depth, including side returns.
    v=np.array(rows,dtype='d')
    i=v[:,0].astype('i')
    t0=t[i];n0=norm[i]
    base=p[i]+t0*v[:,1,None]
    hs=t0*v[:,2,None]*.5
    protrude=n0*v[:,4,None]
    ends=np.stack((base-hs-.031*n0,base-hs+protrude,base+hs+protrude,base+hs-.031*n0),axis=1)
    q=np.empty((len(rows),8,3),dtype='f')
    q[:,:4,:2]=q[:,4:,:2]=ends
    q[:,:4,2]=v[:,3,None]-.199
    q[:,4:,2]=v[:,3,None]+v[:,5,None]
    panels=np.asarray([(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6)],'i')
    faces=panels[None]+np.arange(len(q),dtype='i')[:,None,None]*8
    num=0;count=0
    for (cx,cy),ii in pk.grid(np.floor(base/96.).astype('i')):
        at=np.array([(cx+.5)*96,(cy+.5)*96,0.])
        pp=(q[ii].reshape(-1,3)-at).astype('f')
        ff=(panels[None]+np.arange(len(ii),dtype='i')[:,None,None]*8).reshape(-1,3)
        nav=dict(p=pp,f=ff,nav=True,id=np.full(len(ff),pk.groups['Walk'],'u1'))
        mesh=pk.binary(nav,'Tile',False,False)
        if not mesh:continue
        label=(prefix+'_%+04d_%+04d'%(cx,cy)).replace('-','n').replace('+','p')
        assert label not in pk.actors
        pk.actors[label]=dict(label=label,tier='Walk',cell=[cx,cy],at=pk.xyz(at),builder=False,
             components=[dict(mesh=mesh,proxy='',kind=0,items=[pk.identity(at)])])
        pk.indexes.append([label,mesh,'','Street grade','Envelope of projecting sills','frontages.npz',0,1])
        num+=1;count+=len(ff)
    pk.log(prefix,num,count)
def install():
    catalogue=[]
    instances=0
    records=[]
    for index,(key,rows)in enumerate(groups.items()):
        array=np.array(rows,'d')
        if not len(array):continue
        m=mesh_ids(key)
        i=array[:,0].astype('i')
        records.append(np.column_stack((array,np.full(len(i),index))).astype('f'))
        xy=p[i]+t[i]*array[:,1,None]+norm[i]*array[:,3,None]
        poses=np.zeros((len(xy),9),'d')
        poses[:,:2]=xy;poses[:,2]=array[:,2];poses[:,5]=angle[i];poses[:,6:]=array[:,4:]
        if not np.isfinite(poses).all() or poses[:,6:].min()<=0:
            raise ValueError((key,poses[:,6:].min(axis=0)))
        xf=pk.placements(poses)
        area='Terraces'
        tag=' / '.join(map(str,key))
        ref='register/'+str(index)
        for grid,ii in pk.grid(np.floor(xy/pk.sector_size(area)).astype('i')):
            lists=xf[ii].tolist()
            for md in m:
                pk.add(area,grid,tag,md,lists,'Street elevation',rawid=ref)
            instances+=len(ii)
        catalogue.append(dict(code=index,name=tag,meshes=m,instances=len(i),recipe=key))
        if index%75==0:pk.log('kit',index,tag,len(pk.actors),'chains',len(pk.indexes))
    assert instances==int(wallcounts.sum())
    pk.write(pk.root/'architecture.json',dict(sources='build/fabric/frontages.npz',roles=catalogue,
        placements='placements.npy',columns=['wall','offset','z','setout','sx','sy','sz','code'],units='m',
        sales=retail_log,entrances=doors))
    np.save(pk.root/'placements.npy',np.concatenate(records))
    np.savez(pk.root/'ownership.npz',style=styleset,storeys=subdivision,counts=wallcounts,primary=primary,structural=active,omitted=np.flatnonzero((wallcounts==0)&active))
    with (pk.root/'districts.csv').open('w',encoding='utf-8-sig',newline='')as fp:
        out=csv.writer(fp)
        out.writerow(['wall','wing','Blender name','mesh','triangle','wall material','street','OSM footprint candidate','confidence score','district style','anchored units','source windows','entry','structural'])
        for i in ids:
            a=pk.objs[int(w[i,6])];g=wing[i]
            out.writerow([i,g,a['name'],a['geometry'],int(w[i,8]),reverse[w[i,5]],register['streetNames'][roadIndex[i]][1],block[g].get('osm'),block[g].get('weight'),styleset[g],wallcounts[i],original_count[i],int(primary[i]),int(active[i])])
    pk.log('Placed',instances,'instances')
    groups.clear()
    path=pk.root/'Survey'/'Lights.json'
    fixtures=pk.read(path)
    fixtures['fixtures'].extend(lights)
    pk.write(path,fixtures)
    collisions(strips)

def borough_kits():
    total=collections.Counter();plan(total)
    for key in groups:mesh_ids(key)
def add_districts(stats):
    plan(stats)
    install()

if __name__=='__main__':
    stats=collections.Counter();plan(stats)
    if '--verify'in sys.argv:
        for key in groups:mesh_ids(key)
        print(len(pk.all_meshes),'unit meshes')
