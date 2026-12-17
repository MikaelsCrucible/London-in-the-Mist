"""Check the *usable* surveyed height at each parcel against local ground.
Homogeneous height is on the original Blender street datum here. Vertical
transport into the city ground grid is independent of this measurement.
This file makes no changes to Blender or its geodetic input.
"""
from pathlib import Path
import sys,re,collections,math,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
import terraces as x, pack as pk
from address_book import A,load
from joinery import np
# These are the material families of the existing model. Only the measured
# finish or a recorded material/colour is allowed to override that family.
STYLES={'Beyond • Stone':0,'Beyond • Pier':7,'Beyond • Ivory':3,'Beyond • Milk':3,
        'Beyond • Sky':6,'Beyond • Clay':2,'Beyond • Fawn':1,'Beyond • Lead':4,
        'Stock':1,'Portland':0,'Brick red':2,'Brick':1,'Lime':3,'Marl':1,'Stone':0,
        'Inky':6,'Nickel':4,'Steel':4,'Dressed':0,'Slate':4,'Shopfront':0}
TOP='roof_check'
def value(text):
    if not text:return 0
    text=str(text).lower().strip().replace(' metres','').replace('m','').strip()
    if re.fullmatch(r'[0-9]+(?:\.[0-9]+)?',text):return float(text)
    return 0.
def specify(tags,orig):
    wall=tags.get('building:material','').split(';')[0]
    col=tags.get('building:colour','').lower()
    base=STYLES[orig]
    if wall in ('sandstone','limestone','stone'):
        return (7 if base in (4,6,7)and tags.get('building:architecture')in('modernism','art_deco') else 0),'masonry record'
    if wall in ('brick','brickwork'):
        if col in ('red','dark_red','reddish_brown','#ab4939','darkred'):return 2,'red brick record'
        if col in ('white','cream'):return 3,'painted brick record'
        if col in ('brown','black','grey','dark_brown'):return 5,'dark brick record'
        return (base if base in(1,2,5) else 1),'brick record'
    if wall in ('plaster','stucco','render'):return 3,'render record'
    if wall=='glass':return 6,'glass record'
    if wall=='concrete':return 4,'concrete record'
    if col in ('white','cream','ivory','lightgrey')and base in(1,2,5):return 3,'recorded light colour'
    if col in ('red','darkred')and base==1:return 2,'recorded red colour'
    return base,'master'
def rebase(w):
    checks=load(getattr(w,'dataset',A)/'roof_ledger.json')['entries']
    w.levels=[]
    w.wall_pitch=np.zeros((len(x.w),2),'d')
    w.face_material=[]
    for j in np.unique(x.w[~x.central,6].astype('i')):
        i=np.flatnonzero(x.w[:,6]==j)
        b=pk.prep(pk.objs[j],True)
        ids=x.w[i,8].astype('i')
        u=b['uv'][ids,:,0].astype('d')
        w.wall_pitch[i,0]=u[:,0]
        w.wall_pitch[i,1]=(u[:,1]-u[:,0])/x.L[i]
    for g,v in enumerate(w.Q):
        first,end=v['first'],v['end']
        a=checks[g];assert g==a['wing']==v['wing']
        choices=x.ids[first:end][x.active[first:end]]
        if not len(choices):
            w.levels.append(None)
            continue
        i=int(choices[np.argmax(x.L[choices])])
        key=v['osmTags']
        orig=x.reverse[int(x.w[i,5])]
        k,origin=specify(key,orig)
        typ=key.get('building:use',key.get('building',''))
        x.styleset[g]=k
        bs=float(x.ground[i]);top=float(x.w[i,4])
        height=before=top-bs
        cause='preserve'
        specified=value(key.get('height'))
        levels=round(value(key.get('building:levels')))
        survey=bool('p'in a and a['count']>=9 and a.get('rarea',0)>.48)
        # The distant Blender facets retain AOD, whereas the reference
        # street mesh is near +5.12 even north of the Strand. Reconcile this
        # only where the EA return matches the source or tags corroborate it.
        can=bool(not v.get('infill') and not v['central']and v['closed'] and orig.startswith('Beyond') and len(choices)>2)
        if can and survey:
            agl=top-a['ground'];q75=a['p'][4]
            agreement=abs(agl-q75)
            explicit=2.66<specified<275. and abs(specified-q75)<max(3.72,.15*specified)
            if explicit:
                height=specified;cause='osm_height_confirmed'
            elif 2.89<q75<239. and agreement<max(4.46,.138*q75) and a['p'][3]>2.54:
                height=q75;cause='ea_75_above_ground'
            elif 2.8<agl<242. and agreement<max(7.6,.241*agl) and 0<levels and 2.48<agl/levels<5.41:
                height=agl;cause='aod_minus_dtm'
        elif can and 3.0<specified<233. and levels and 2.48<specified/levels<5.63 and top>specified-4.:
            height=specified;cause='osm_height_levels'
        if abs(before-height)<.192:
            height=before;cause='preserve'
        if cause!='preserve':
            real=round(bs+height,3)
            obj=int(x.w[i,6]);assert len(np.unique(x.w[choices,6]))==1
            for m in choices:
                w.cut.heights[int(m)]=real
                w.cut.objects[obj].add(int(m))
            x.househeight[choices]=real-x.ground[choices]
            w.stats['elevationAdjustedWings']+=1
        if levels>=1 and levels<86 and 2.418<=height/levels<=5.586:
            floor_basis='osm_levels'
            storeys=levels
        else:
            # Source Horizon shader has one row for every 1/.315 metres.
            # A non-commercial ground floor stays closest to that module.
            storeys=max(1,round(height*.315))
            floor_basis='source_pitch'
        if v.get('infill'):
            cause=a['method'];origin=v['finish'][1]
            w.stats['newFromMeasuredParcels']+=1
        x.subdivision[g]=storeys
        w.stats['usesSurveyStoreys' if floor_basis=='osm_levels'else 'usesSurveyPitch']+=1
        w.stats['usesSourceMaterial'if origin=='master'else 'usesRecordedFinish']+=1
        w.levels.append((g,v['osm'],first,end,round(before,3),round(height,3),cause,
                         a.get('ground',''),origin,orig,k,levels,storeys,floor_basis))
    with (pk.root/'level_audit.csv').open('w',newline='',encoding='utf-8-sig')as fp:
        f=csv.writer(fp)
        f.writerow(('wing','osm','first wall','exclusive end','original metres above base','metres above base','height evidence',
                    'measured DTM AOD','finish evidence','source palette','style id','annotated levels','display levels','storey evidence'))
        f.writerows(t for t in w.levels if t is not None)
    pk.log('Height/level audit',dict(w.stats))
