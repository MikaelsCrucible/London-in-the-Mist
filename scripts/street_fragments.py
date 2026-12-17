"""Full-height portions of a continuous urban block, in metres.
Order and measured tenancy widths are preserved. A section can carry separate
real upper window axes at heights obtained from the EA DSM/DTM cross-section.
"""
from pathlib import Path
import sys,functools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import streets,neighbourhoods as n,terraces as x
from address_book import load
import pack as pk

def add(w,key,fn,street,caption,photos,notes,references,ground_h,depth,top,
        display,door_positions,lights,reach=.247,extra=None,doorIds=None,roof=0.,sign='',col='hand built',side=''):
    row=w.unit[key]
    i=row['i'];g=row['wing'];l=float(row['s']);r=min(float(x.L[i]),float(row['e']))
    assert i not in w.direct and key not in w.cut_units
    w.cut_units.add(key)
    width=r-l;c=(l+r)*.5
    z=x.grade(i,l+door_positions[0]) if door_positions else x.grade(i,c)
    if roof:
        w.cut.slots[int(x.w[i,6])].append((i,l,r,roof,z+min(7.896,top-.131)))
    w.partials[i].append((l,r))
    w.sections[i].append((l,r))
    w.cut.reserve(i,l,r,z,ground_h,depth,caption,True)
    w.rooms[g].append(n.rectangle(i,l,r,depth,.018))
    w.height0[i]=n.floorheight(w,i,True)
    for k in photos:
        label='C'+str(k) if type(k)==int else k
        src=load(streets.SOURCE/(label+'.json'))
        w.photos.append(dict(site=caption,i=i,label=label,author=src['author'],date=src['date'],url=src['link'],license=src['license'],licenseURL=src['licenseURL']))
    plan=[]
    for j,u in enumerate(door_positions):
        candidates=sorted((abs(v['u']-u-l),v['id'],v['u']) for v in w.recorded.get(i,[]) if v['id']not in w.used and l<v['u']<r)
        if doorIds is not None and j<len(doorIds):
            candidates=[t for t in candidates if t[1]==doorIds[j]]
        if candidates and candidates[0][0]<.659:
            d,identifier,u0=candidates[0]
            n.record_door(w,i,u+l,'door_node',display,'',u+l-u0,identifier)
        else:n.record_door(w,i,u+l,'photo',display)
        plan.append([l+u-.503,l+u+.503])
    for at,h,dy,watts,span in lights:
        x.fixture(i,at+l,z+h,dy,caption,watts,span,True)
    w.mirror(i,c,z,width,.14)
    x.stop(i,c,width,z,reach,3.07)
    if extra:
        for at,sz,pr in extra:x.stop(i,at+l,sz,z,pr,1.36)
    info=dict(wall=i,wing=g,place=caption,street=street,start=l,end=r,base=float(z),cell=x.pos(i,c,0.).tolist(),
              reason=notes,method='Dated photography, projected tenancy and EA LiDAR. Fittings and local proportions estimated.',
              osm=key,photos=list(photos),references=list(references),entrances=list(door_positions),depth=depth,frontLimit=ground_h)
    w.large_parts.append((fn,info));w.sites.append(info)
    w.stats['photoPortions']+=1
    w.stats['foodRegister']+=int(bool(row['fsa']))
    w.stats['businessEntrances']+=len(door_positions)
    w.stats['merchantNames']+=int(bool(sign or row['sign']))
    w.stats['shopFrontages']+=1
    w.stats['tenancy_'+row['shape']]+=1
    w.stats['shopDepth3m']+=int(depth>=3.)
    data=dict(row,actualDoorSpans=plan,z=z,h=ground_h,role=display,finish=col,depthBuilt=depth,inside=[l,r],
         method='individual surveyed street elevation, representative fittings',evidence=row['evidence']+['photo front'],links=row['links']+list(references))
    if sign:data['sign']=sign
    x.retail_log.append(data)
    return info
def survey(w):
    import wardour,paifang
    wardour.street(w)
    paifang.lights()
    if getattr(w,'infill',False) and w.enable_corners:
        import lisle_street
        lisle_street.register(w)
        import east_wardour
        east_wardour.register(w)
        import gerrard
        gerrard.register(w)
        if getattr(w,'quays',False):
            import landings
            landings.register(w)
        if getattr(w,"swiss",False):
            import swiss_court
            swiss_court.register(w)
